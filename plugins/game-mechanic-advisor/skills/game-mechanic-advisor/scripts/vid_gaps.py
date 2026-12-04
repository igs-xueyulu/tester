"""掃描資料夾內 mp4 的影格時間戳（只讀封包、不解碼），統計影格間隔與大缺口。

用法：python vid_gaps.py <影片資料夾> [--skip-tail] [--over <毫秒>]
  --skip-tail   不算最後一個間隔。web_ctl.js 錄的 H5 影片，片尾會補一格當結束點（約 0.4 秒），要加這個選項，
                否則每段的最大值都是那個補格。
  --over <毫秒> 另外列出每段影片裡超過這個門檻的間隔與它開始的秒數（例如 --over 80），方便避開那幾段。
"""
import os, sys, statistics
import av

args = sys.argv[1:]
skip_tail = "--skip-tail" in args
over = None
if "--over" in args:
    over = float(args[args.index("--over") + 1])
    del args[args.index("--over"):args.index("--over") + 2]
args = [a for a in args if a != "--skip-tail"]
if not args:
    sys.exit(__doc__)
d = args[0]
rows = []
for f in sorted(os.listdir(d)):
    if not f.endswith(".mp4"):
        continue
    try:
        c = av.open(os.path.join(d, f))
        st = c.streams.video[0]
        tb = float(st.time_base)
        pts = sorted(p.pts * tb for p in c.demux(st) if p.pts is not None)
        c.close()
    except Exception as e:
        rows.append((f, "ERR", str(e)[:40])); continue
    if skip_tail:
        pts = pts[:-1]
    if len(pts) < 3:
        rows.append((f, "few", len(pts))); continue
    g = [(b - a) * 1000 for a, b in zip(pts, pts[1:])]
    big = [x for x in g if x > 200]
    row = [f, f"{pts[-1]-pts[0]:.1f}s", len(pts), f"med {statistics.median(g):.0f}ms", f"p95 {sorted(g)[int(len(g)*.95)]:.0f}", f"max {max(g):.0f}", f">200ms x{len(big)}"]
    if over is not None:
        hits = [f"{pts[i]:.3f}s+{x:.0f}" for i, x in enumerate(g) if x > over]
        row.append(f">{over:.0f}ms x{len(hits)}" + (": " + ", ".join(hits[:12]) + (" …" if len(hits) > 12 else "") if hits else ""))
    rows.append(tuple(row))
for r in rows:
    print(" | ".join(map(str, r)))
