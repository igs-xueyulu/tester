r"""操作 Android 模擬器、量測特效的小工具（遊戲實玩檢測用，給外部代理呼叫）。

用法（座標一律以截圖的 540x1200 畫面為準，工具會自動換算成實機 1080x2400）：
  python phone.py shot <輸出.png>          截圖（縮成 540x1200）
  python phone.py zoom <輸出.png> <x> <y> <寬> <高> [格距=20]
      以實機原解析度截取局部並放大（最長邊約 1080），疊上 540x1200 座標格線，判讀密集盤面、精準點擊用
  python phone.py tap <x> <y>               點擊
  python phone.py doubletap <x> <y>         雙擊（兩下間隔約 80 毫秒）
  python phone.py swipe <x1> <y1> <x2> <y2> [毫秒]   滑動／拖曳
  python phone.py back                      返回鍵
  python phone.py wait <秒>                 等待（最多 10 秒）
  python phone.py burst <輸出前綴> <張數> <間隔毫秒>  連拍，用來觀察動畫與特效
  python phone.py record <輸出.mp4> <秒>    錄影（最多 30 秒），之後可用 frames 抽格
  python phone.py recdo <輸出.mp4> <秒> "<動作1>,<動作2>,..."   邊錄影邊操作（最多 30 秒）
      動作可用：doubletap X Y / tap X Y / swipe X1 Y1 X2 Y2 [毫秒] / back / wait 秒
      例：recdo videos/L05_win.mp4 12 "swipe 200 700 260 700 150"  （做最後一步交換並錄下過關演出）
  三消交換：swipe 從一格中心滑到相鄰格中心，150 毫秒左右；點特殊塊或道具用 tap
  python phone.py frames <影片.mp4> <輸出前綴> <張數>  從影片平均抽格成 png
  python phone.py text <英數字>              在已聚焦的輸入框輸入文字（僅限 20 字內英數字，例如測試用名稱）
  python phone.py fxsheet <影片> <輸出.png> <起秒> <迄秒> [間隔毫秒=40] [x y 寬 高]
      依影片真實時間戳抽格拼表，每格標「秒數（距起點毫秒）」；建議裁切到特效附近
  python phone.py trail <影片> <輸出.png> <起秒> <迄秒> [間隔毫秒=33] [x y 寬 高]
      把移動物每格位置疊在一張圖（背景壓暗），看路徑形狀與加減速；青色數字＝距起點毫秒
  python phone.py launch                    啟動遊戲（套件名從環境變數 GAME_PKG 讀取）
  python phone.py activity                  顯示目前前景畫面（Activity）
  python phone.py logcat <輸出.txt>          匯出最近的系統紀錄（看廣告、排行榜、網路事件）
環境變數：PHONE_SERIAL（裝置序號，預設 emulator-5554）、GAME_PKG（遊戲套件名）、
ADB_PATH（adb.exe 路徑；未設時依序找本檔旁的 platform-tools、%LOCALAPPDATA%\Android\Sdk\platform-tools、PATH 上的 adb）、
PHONE_SCALE（實機解析度÷截圖解析度，預設 2，即 1080x2400 → 540x1200；錄影尺寸也依此換算）。
需要 Pillow；frames／fxsheet／trail 另需 PyAV（pip install pillow av）。
"""
import os
import subprocess
import sys
import time

def _find_adb():
    import shutil
    cands = [os.environ.get("ADB_PATH"),
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "platform-tools", "adb.exe"),
             os.path.join(os.environ.get("LOCALAPPDATA", ""), "Android", "Sdk", "platform-tools", "adb.exe"),
             shutil.which("adb")]
    for c in cands:
        if c and os.path.exists(c):
            return c
    return "adb"


ADB = _find_adb()
SERIAL = os.environ.get("PHONE_SERIAL", "emulator-5554")
SCALE = int(os.environ.get("PHONE_SCALE", "2"))
PKG = os.environ.get("GAME_PKG", "")


def adb(*args, binary=False, timeout=60):
    r = subprocess.run([ADB, "-s", SERIAL, *args], capture_output=True, timeout=timeout)
    return r.stdout if binary else r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")


def adb_rc(*args, timeout=60):
    """同 adb()，但連回傳碼一起回傳：(回傳碼, 輸出文字)。"""
    r = subprocess.run([ADB, "-s", SERIAL, *args], capture_output=True, timeout=timeout)
    return r.returncode, r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")


def _ensure_dir(path):
    os.makedirs(os.path.dirname(os.path.abspath(path)) or ".", exist_ok=True)


def _parse_wm_size(text):
    """解析 `wm size` 輸出，優先取 Override size，回傳 (寬, 高) 或 None。"""
    import re
    found = {}
    for kind, w, h in re.findall(r"(Physical|Override) size:\s*(\d+)\s*x\s*(\d+)", text or ""):
        found[kind] = (int(w), int(h))
    return found.get("Override") or found.get("Physical")


def _rec_size():
    """錄影尺寸＝實機解析度÷PHONE_SCALE（取偶數）；讀不到實機解析度就用 540x1200。"""
    try:
        wh = _parse_wm_size(adb("shell", "wm", "size", timeout=15))
    except Exception:
        wh = None
    if not wh or SCALE <= 0:
        return "540x1200"
    w, h = (v // SCALE // 2 * 2 for v in wh)
    return f"{w}x{h}" if w > 0 and h > 0 else "540x1200"


def _pull_record(remote, out):
    """把遠端錄影拉回本機；成功印「已存」，失敗印錯誤並以非 0 退出。"""
    local = os.path.abspath(out)
    tmp = local + ".part"  # 先拉到暫存檔，確認成功才覆蓋，避免失敗時誤把舊檔當成新錄影
    if os.path.exists(tmp):
        os.remove(tmp)
    rc, msg = adb_rc("pull", remote, tmp, timeout=120)
    if rc != 0 or not os.path.isfile(tmp) or os.path.getsize(tmp) == 0:
        if os.path.exists(tmp):
            os.remove(tmp)
        print(f"錯誤：拉回錄影失敗（adb pull 回傳碼 {rc}）\n{msg.strip()}", file=sys.stderr)
        sys.exit(1)
    os.replace(tmp, local)
    print(f"已存 {out}")


def shot(path):
    from io import BytesIO
    from PIL import Image
    data = adb("exec-out", "screencap", "-p", binary=True)
    img = Image.open(BytesIO(data)).convert("RGB")
    img = img.resize((img.width // SCALE, img.height // SCALE))
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    img.save(path)
    print(f"已存 {path}（{img.width}x{img.height}）")


def zoom(path, x, y, w, h, grid=20):
    """以實機原解析度截取 (x,y,w,h)（540x1200 座標）並放大，疊上座標格線，方便判讀密集盤面與精準點擊。"""
    from io import BytesIO
    from PIL import Image, ImageDraw
    if w <= 0 or h <= 0 or grid <= 0:
        print("錯誤：寬、高、格距都要大於 0", file=sys.stderr)
        sys.exit(1)
    data = adb("exec-out", "screencap", "-p", binary=True)
    img = Image.open(BytesIO(data)).convert("RGB")
    box = (x * SCALE, y * SCALE, (x + w) * SCALE, (y + h) * SCALE)
    crop = img.crop(box)
    k = max(1.0, 1080 / max(crop.width, crop.height))
    crop = crop.resize((int(crop.width * k), int(crop.height * k)), Image.LANCZOS)
    f = crop.width / w  # 每 1 個 540 座標單位在輸出圖上的像素數
    d = ImageDraw.Draw(crop, "RGBA")
    for gx in range((x // grid + 1) * grid, x + w, grid):
        px = (gx - x) * f
        major = gx % (grid * 2) == 0
        d.line([(px, 0), (px, crop.height)], fill=(255, 0, 255, 110 if major else 55), width=1)
        if major:
            d.rectangle([px + 1, 0, px + 26, 12], fill=(0, 0, 0, 160))
            d.text((px + 2, 0), str(gx), fill=(255, 255, 0, 255))
    for gy in range((y // grid + 1) * grid, y + h, grid):
        py = (gy - y) * f
        major = gy % (grid * 2) == 0
        d.line([(0, py), (crop.width, py)], fill=(0, 200, 255, 110 if major else 55), width=1)
        if major:
            d.rectangle([0, py + 1, 30, py + 13], fill=(0, 0, 0, 160))
            d.text((1, py + 1), str(gy), fill=(0, 255, 255, 255))
    _ensure_dir(path)
    crop.save(path)
    print(f"已存 {path}（{crop.width}x{crop.height}，範圍 x{x}～{x + w} y{y}～{y + h}，格線每 {grid}，標籤為 540x1200 座標）")


def _timed_frames(video, t0, t1, step_ms):
    """依真實時間戳（PTS）取 t0～t1 秒間、每 step_ms 毫秒最接近的一格。回傳 [(秒, PIL影像)]。"""
    import av
    if step_ms <= 0:
        raise ValueError("間隔毫秒必須大於 0")
    out, nxt = [], t0
    with av.open(video) as c:
        s = c.streams.video[0]
        prev = None
        for fr in c.decode(s):
            t = float(fr.pts * fr.time_base) if fr.pts is not None else 0.0
            if t < t0:
                prev = (t, fr)
                continue
            if t > t1 + 0.0005:
                break
            while nxt <= t + 0.0005 and nxt <= t1 + 0.0005:
                # 螢幕錄影是變動影格率，取最接近 nxt 的已解碼格
                cand = (t, fr)
                if prev and abs(prev[0] - nxt) < abs(t - nxt):
                    cand = prev
                if not out or out[-1][0] != cand[0]:
                    out.append((cand[0], cand[1].to_image()))
                nxt += step_ms / 1000
            prev = (t, fr)
        if not out and prev:
            # 區間內沒有新影格（變動影格率畫面靜止，或影片在 t0 前就結束）：
            # 這段時間顯示的就是上一格，時間戳照實標上一格的 PTS
            out.append((prev[0], prev[1].to_image()))
    return out


def fx_tool(cmd, a):
    """fxsheet 影片 輸出.png 起秒 迄秒 [間隔毫秒=40] [x y w h]
       trail   影片 輸出.png 起秒 迄秒 [間隔毫秒=33] [x y w h]"""
    from PIL import Image, ImageDraw, ImageChops, ImageFont
    default_step = 40 if cmd == "fxsheet" else 33
    if len(a) not in (4, 5, 8, 9):
        print(f"用法：python phone.py {cmd} <影片> <輸出.png> <起秒> <迄秒> [間隔毫秒={default_step}] [x y 寬 高]",
              file=sys.stderr)
        sys.exit(2)
    video, outp, t0, t1 = a[0], a[1], float(a[2]), float(a[3])
    if len(a) == 8:    # 省略間隔、直接給裁切框
        step, crop = default_step, tuple(int(v) for v in a[4:8])
    elif len(a) == 9:
        step, crop = int(a[4]), tuple(int(v) for v in a[5:9])
    else:
        step, crop = (int(a[4]) if len(a) == 5 else default_step), None
    if step <= 0:
        print(f"錯誤：間隔毫秒必須大於 0（收到 {step}）", file=sys.stderr)
        sys.exit(2)
    fr = _timed_frames(video, t0, t1, step)
    if not fr:
        print("該時段沒有影格")
        return
    if crop:
        x, y, w, h = crop
        fr = [(t, im.crop((x, y, x + w, y + h))) for t, im in fr]
    os.makedirs(os.path.dirname(os.path.abspath(outp)) or ".", exist_ok=True)
    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except Exception:
        font = ImageFont.load_default()
    W, H = fr[0][1].size
    if cmd == "fxsheet":
        fr = fr[:48]
        cols = 6 if W <= 300 else 4 if W <= 540 else 3
        sc = min(1.0, 1600 / (cols * W))
        tw, th = int(W * sc), int(H * sc)
        rows = (len(fr) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * (th + 24)), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for i, (t, im) in enumerate(fr):
            cx, cy = (i % cols) * tw, (i // cols) * (th + 24)
            sheet.paste(im.convert("RGB").resize((tw, th)), (cx, cy + 24))
            d.text((cx + 4, cy + 2), f"{i:02d}  {t:.3f}s  (+{(t - fr[0][0]) * 1000:.0f}ms)", fill=(255, 255, 0), font=font)
        sheet.save(outp)
        print(f"已存 {outp}：{len(fr)} 格，{fr[0][0]:.3f}～{fr[-1][0]:.3f} 秒")
    else:
        base = fr[0][1].convert("RGB")
        comp = Image.blend(base, Image.new("RGB", base.size, (0, 0, 0)), 0.55)
        d = ImageDraw.Draw(comp)
        for i, (t, im) in enumerate(fr[1:], 1):
            im = im.convert("RGB")
            diff = ImageChops.difference(im, base).convert("L").point(lambda v: 255 if v > 40 else 0)
            comp.paste(im, (0, 0), diff)
            bb = diff.getbbox()
            if bb and i % max(1, len(fr) // 8) == 0:
                d.text((bb[0], max(0, bb[1] - 18)), f"+{(t - fr[0][0]) * 1000:.0f}", fill=(0, 255, 255), font=font)
        comp.save(outp)
        print(f"已存 {outp}：疊合 {len(fr)} 格（{fr[0][0]:.3f}～{fr[-1][0]:.3f} 秒），青色數字＝該位置距起點毫秒")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    cmd, a = sys.argv[1], sys.argv[2:]
    if cmd == "shot":
        shot(a[0])
    elif cmd == "zoom":
        if len(a) not in (5, 6):
            print("用法：zoom <輸出.png> <x> <y> <寬> <高> [格距=20]", file=sys.stderr)
            sys.exit(2)
        zoom(a[0], *(int(float(v)) for v in a[1:]))
    elif cmd == "tap":
        x, y = (int(float(v) * SCALE) for v in a[:2])
        print(adb("shell", "input", "tap", str(x), str(y)) or "ok")
    elif cmd == "doubletap":
        x, y = (int(float(v) * SCALE) for v in a[:2])
        print(adb("shell", f"input tap {x} {y}; input tap {x} {y}") or "ok")
    elif cmd == "swipe":
        p = [str(int(float(v) * SCALE)) for v in a[:4]]
        ms = a[4] if len(a) > 4 else "150"
        print(adb("shell", "input", "swipe", *p, ms) or "ok")
    elif cmd == "back":
        print(adb("shell", "input", "keyevent", "4") or "ok")
    elif cmd == "wait":
        time.sleep(min(float(a[0]), 10))
        print("ok")
    elif cmd == "burst":
        prefix, n, gap = a[0], min(int(a[1]), 20), int(a[2]) / 1000
        for i in range(n):
            shot(f"{prefix}_{i:02d}.png")
            time.sleep(gap)
    elif cmd == "record":
        out, sec = a[0], min(int(a[1]), 30)
        remote = "/sdcard/_rec.mp4"
        _ensure_dir(out)
        adb("shell", "rm", "-f", remote)
        rc, msg = adb_rc("shell", "screenrecord", "--time-limit", str(sec), "--size", _rec_size(), remote,
                         timeout=sec + 30)
        if rc != 0:
            print(f"錯誤：screenrecord 失敗（回傳碼 {rc}）\n{msg.strip()}", file=sys.stderr)
            sys.exit(1)
        _pull_record(remote, out)
    elif cmd == "recdo":
        out, sec, actions = a[0], min(int(a[1]), 30), a[2] if len(a) > 2 else ""
        remote = "/sdcard/_recdo.mp4"
        # 先把全部動作解析好，格式錯就不開錄
        steps = []
        for act in [s.strip() for s in actions.split(",") if s.strip()]:
            w = act.split()
            try:
                if w[0] == "wait" and len(w) >= 2:
                    steps.append(("wait", min(float(w[1]), 10)))
                elif w[0] in ("tap", "doubletap") and len(w) >= 3:
                    steps.append((w[0], *(int(float(v) * SCALE) for v in w[1:3])))
                elif w[0] == "swipe" and len(w) >= 5:
                    pts = [str(int(float(v) * SCALE)) for v in w[1:5]]
                    steps.append(("swipe", pts, str(int(float(w[5]))) if len(w) > 5 else "150"))
                elif w[0] == "back":
                    steps.append(("back",))
                else:
                    raise ValueError
            except ValueError:
                print(f"錯誤：無法解析的動作「{act}」（可用：doubletap X Y / tap X Y / "
                      f"swipe X1 Y1 X2 Y2 [毫秒] / back / wait 秒）", file=sys.stderr)
                sys.exit(2)
        _ensure_dir(out)
        size = _rec_size()
        adb("shell", "rm", "-f", remote)
        rec = subprocess.Popen([ADB, "-s", SERIAL, "shell", "screenrecord", "--time-limit", str(sec),
                                "--size", size, remote], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            time.sleep(1.0)
            for st in steps:
                if st[0] == "wait":
                    time.sleep(st[1])
                elif st[0] == "doubletap":
                    adb("shell", f"input tap {st[1]} {st[2]}; input tap {st[1]} {st[2]}")
                elif st[0] == "tap":
                    adb("shell", "input", "tap", str(st[1]), str(st[2]))
                elif st[0] == "swipe":
                    adb("shell", "input", "swipe", *st[1], st[2])
                elif st[0] == "back":
                    adb("shell", "input", "keyevent", "4")
            rec.wait(timeout=sec + 30)
        finally:
            if rec.poll() is None:  # 動作出錯或逾時：確保背景錄影行程結束
                rec.terminate()
                try:
                    rec.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    rec.kill()
        if rec.returncode != 0:
            print(f"錯誤：screenrecord 失敗（回傳碼 {rec.returncode}）", file=sys.stderr)
            sys.exit(1)
        time.sleep(1)
        _pull_record(remote, out)
    elif cmd == "frames":
        os.makedirs(os.path.dirname(os.path.abspath(a[1])) or ".", exist_ok=True)
        import av
        video, prefix, n = a[0], a[1], int(a[2])
        with av.open(video) as c:  # 第一趟只數格數（不轉圖，省記憶體）
            total = sum(1 for _ in c.decode(c.streams.video[0]))
        step = max(1, total // n)
        saved = 0
        with av.open(video) as c:
            for i, fr in enumerate(c.decode(c.streams.video[0])):
                if saved >= n:
                    break
                if i % step == 0:
                    fr.to_image().convert("RGB").save(f"{prefix}_{saved:02d}.png")
                    saved += 1
        print(f"抽出 {saved} 張，共 {total} 格")
    elif cmd == "text":
        s = a[0] if a else ""
        if not s.isalnum() or not s.isascii() or len(s) > 20:
            print("只接受 20 字以內的英數字")
            return
        print(adb("shell", "input", "text", s) or "ok")
    elif cmd in ("fxsheet", "trail"):
        fx_tool(cmd, a)
    elif cmd == "launch" and not PKG:
        print("請先設定環境變數 GAME_PKG（遊戲套件名）")
    elif cmd == "launch":
        print(adb("shell", "monkey", "-p", PKG, "-c", "android.intent.category.LAUNCHER", "1"))
    elif cmd == "activity":
        out = adb("shell", "dumpsys", "activity", "activities")
        print("\n".join(l.strip() for l in out.splitlines() if "mResumedActivity" in l or "topResumedActivity" in l))
    elif cmd == "logcat":
        out = adb("logcat", "-d", "-t", "3000", timeout=60)
        _ensure_dir(a[0])
        with open(a[0], "w", encoding="utf-8") as f:
            f.write(out)
        print(f"已存 {a[0]}（{len(out.splitlines())} 行）")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
