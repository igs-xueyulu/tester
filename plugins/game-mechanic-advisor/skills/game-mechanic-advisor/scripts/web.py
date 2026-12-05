r"""操作 H5 網頁遊戲、量測特效的小工具（給實玩代理呼叫，對應模擬器版的 phone.py）。
它只是把指令轉給主持人事先啟動的控制伺服器 web_ctl.js；登入狀態在伺服器那邊，這支工具碰不到帳號密碼。

座標一律是 CSS 像素（預設畫面 402×874）。截圖是「像素比」倍（預設 2 倍，804×1748），用看圖工具看時座標要除以像素比。
  python web.py open                         開啟瀏覽器（主持人已登入好的狀態）；之後才能做其他事
  python web.py goto <網址>                  前往網址（代理模式只能到主持人允許的主機）
  python web.py url                          目前網址
  python web.py shot <名稱>                  截圖，存到 shots/<名稱>.png（只給名稱，不能給路徑）
  python web.py zoom <名稱> <x> <y> <寬> <高> [格距=20]
      截圖後裁切局部放大，疊上 CSS 座標格線，存到 shots/<名稱>.png（判讀密集盤面、精準點擊用）
  python web.py tap <x> <y>                  觸控點擊
  python web.py click <x> <y>                滑鼠點擊
  python web.py drag <x1> <y1> <x2> <y2> [步數=12] [按住毫秒=0]   拖曳
  python web.py key <Escape|Enter|Space|ArrowUp|ArrowDown|ArrowLeft|ArrowRight|Backspace>
  python web.py clicktext <文字> [第幾個=0]  點畫面上的文字
  python web.py text                         讀頁面文字（DOM；畫在 canvas 上的字讀不到）
  python web.py logs [筆數=50] [關鍵字]      主控台紀錄（很多遊戲會印出音效名稱、事件）
  python web.py wait <毫秒>                  等待（最多 15000）
  python web.py rec <名稱>                   開始錄影（videos/<名稱>.mp4，停止時產生）
  python web.py mark <文字>                  在錄影中記一個時間點（寫進 videos/<名稱>_marks.txt）
  python web.py stop                         停止錄影並轉成 mp4（保留真實影格時間）
  python web.py recact <名稱> <x> <y> [前置毫秒=500] [後置毫秒=1500]
      邊錄邊點：錄影 → 等前置 → 點一下 → 等後置 → 停；回傳「送出點擊前」記下的標記時刻（相對影片起點）。
      它不是瀏覽器實際收到輸入的時間，當 0 ms 用可以，但不要拿它斷定幾毫秒的輸入延遲。
  python web.py recdrag <名稱> <x1> <y1> <x2> <y2> [前置=500] [後置=1500] [步數=12]
      邊錄邊拖曳
  python web.py fxsheet <影片> <輸出.png> <起秒> <迄秒> [間隔毫秒=40] [x y 寬 高]
  python web.py trail   <影片> <輸出.png> <起秒> <迄秒> [間隔毫秒=33] [x y 寬 高]
      同 phone.py：依影片真實時間戳抽格拼表／疊出移動軌跡。
      裁切座標是「影片像素」。影片大小由瀏覽器實際送出的影格決定，工具只設了上限：《拆毛線》那次錄出來是
      CSS 尺寸（402×874），裁切直接填 CSS 座標、不乘 2。換了環境先看影片本身的寬高再換算
      （fxsheet 的輸出圖會縮放拼欄，不能拿它的寬高反推）。
控制行程回報錯誤（不支援的指令、參數錯、被擋下的網址）時，這支工具把訊息印到標準錯誤，並以非 0 結束。
這支工具沒有 save、quit、eval：那些只在主持人行程上，主持人直接呼叫 http://127.0.0.1:<埠>/save、/quit。
環境變數 WEB_PORT（代理各自的埠，由主持人在提示裡告訴你）；WEB_DSF（截圖的像素比，預設 2，可以是小數；
控制行程改了 CTL_DSF 時要設成同一個值，否則 zoom 會裁錯位置）。需要 Pillow、PyAV，以及同資料夾的 phone.py。
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

if not os.environ.get("WEB_PORT"):
    sys.exit("WEB_PORT 沒有設定：請設成你自己的控制行程埠（不要連主持人的埠）")
PORT = int(os.environ["WEB_PORT"])
HERE = os.path.dirname(os.path.abspath(__file__))
DSF = float(os.environ.get("WEB_DSF", "2"))


def call(cmd, **q):
    url = f"http://127.0.0.1:{PORT}/{cmd}?" + urllib.parse.urlencode({k: v for k, v in q.items() if v is not None})
    try:
        # 本機控制伺服器一律直連，不吃 HTTP_PROXY 等環境變數
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(url, timeout=120) as r:
            return r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        # 控制行程回 400／500：訊息印到標準錯誤並以非 0 結束，啟動器才不會把失敗當成功
        print(e.read().decode("utf-8", "replace"), file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"連不到控制行程（埠 {PORT}）：{e.reason}", file=sys.stderr)
        sys.exit(1)


def zoom(name, x, y, w, h, grid=20):
    from PIL import Image, ImageDraw
    rel = call("shot", name=name)
    if rel.startswith("ERR") or not rel.endswith(".png"):
        print(rel, file=sys.stderr)
        sys.exit(1)
    # shot 回傳相對於工作資料夾的路徑；從工作資料夾執行這支工具
    p = os.path.join(os.getcwd(), rel)
    img = Image.open(p).convert("RGB")
    crop = img.crop(tuple(int(round(v * DSF)) for v in (x, y, x + w, y + h)))
    k = max(1.0, 1080 / max(crop.width, crop.height))
    crop = crop.resize((int(crop.width * k), int(crop.height * k)), Image.LANCZOS)
    f = crop.width / w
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
    crop.save(p)
    print(f"已存 {rel}（範圍 x{x}～{x + w} y{y}～{y + h}，格線每 {grid}，標籤為 CSS 座標）")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return
    c = a[0]
    if c in ("fxsheet", "trail"):
        sys.path.insert(0, HERE)
        import phone  # 同資料夾的 phone.py（只用它的抽格函式，不碰 adb）
        phone.fx_tool(c, a[1:])
        return
    if c == "zoom":
        zoom(a[1], *[int(v) for v in a[2:6]], *([int(a[6])] if len(a) > 6 else []))
        return
    simple = {
        "open": lambda: call("open"),
        "url": lambda: call("url"),
        "goto": lambda: call("goto", url=a[1]),
        "shot": lambda: call("shot", name=a[1] if len(a) > 1 else None),
        "tap": lambda: call("tap", x=a[1], y=a[2]),
        "click": lambda: call("click", x=a[1], y=a[2]),
        "drag": lambda: call("drag", x1=a[1], y1=a[2], x2=a[3], y2=a[4], steps=a[5] if len(a) > 5 else None, hold=a[6] if len(a) > 6 else None),
        "key": lambda: call("key", key=a[1]),
        "clicktext": lambda: call("clicktext", text=a[1], n=a[2] if len(a) > 2 else None),
        "text": lambda: call("text"),
        "logs": lambda: call("logs", n=a[1] if len(a) > 1 else None, grep=a[2] if len(a) > 2 else None),
        "wait": lambda: call("wait", ms=a[1]),
        "rec": lambda: call("rec", name=a[1]),
        "mark": lambda: call("mark", text=" ".join(a[1:])),
        "stop": lambda: call("stop"),
        "recact": lambda: call("recact", name=a[1], x=a[2], y=a[3], pre=a[4] if len(a) > 4 else None, post=a[5] if len(a) > 5 else None),
        "recdrag": lambda: call("recact", name=a[1], x=a[2], y=a[3], x2=a[4], y2=a[5], pre=a[6] if len(a) > 6 else None, post=a[7] if len(a) > 7 else None, steps=a[8] if len(a) > 8 else None),
    }
    if c not in simple:
        print("不支援的指令：" + c)
        print(__doc__)
        sys.exit(2)
    try:
        print(simple[c]())
    except IndexError:
        print("參數不足")
        print(__doc__)
        sys.exit(2)


if __name__ == "__main__":
    main()
