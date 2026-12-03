"""掃描資料夾內 mp4 的影格時間戳（只讀封包、不解碼），統計影格間隔與大缺口。"""
import os, sys, statistics
import av
d = sys.argv[1]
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
    if len(pts) < 3:
        rows.append((f, "few", len(pts))); continue
    g = [(b - a) * 1000 for a, b in zip(pts, pts[1:])]
    big = [x for x in g if x > 200]
    rows.append((f, f"{pts[-1]-pts[0]:.1f}s", len(pts), f"med {statistics.median(g):.0f}ms", f"p95 {sorted(g)[int(len(g)*.95)]:.0f}", f"max {max(g):.0f}", f">200ms x{len(big)}"))
for r in rows:
    print(" | ".join(map(str, r)))
