"""把 CDP screencast 的 jpg 影格依真實時間戳編成 mp4（時間基 1/1000 秒，變動影格率）。
用法：python web_enc.py <list.json> <輸出.mp4>
list.json：[[檔名, 相對秒數], ...]，最後一筆是結束時刻（檔名重複最後一格）。"""
import json
import sys
from fractions import Fraction

import av
from PIL import Image

try:  # 轉檔用低優先權，避免吃滿 CPU 影響另一個代理的錄影
    import ctypes
    ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)  # BELOW_NORMAL
except Exception:
    pass

items = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
first = Image.open(items[0][0])
w, h = first.width // 2 * 2, first.height // 2 * 2
c = av.open(out, "w")
s = c.add_stream("libx264", rate=1000)
s.width, s.height, s.pix_fmt = w, h, "yuv420p"
s.time_base = Fraction(1, 1000)
s.codec_context.time_base = Fraction(1, 1000)
s.options = {"crf": "20", "preset": "veryfast", "threads": "2"}
last = -1
for fn, t in items:
    pts = int(round(t * 1000))
    if pts <= last:
        pts = last + 1
    last = pts
    im = Image.open(fn).convert("RGB")
    if im.size != (w, h):
        im = im.crop((0, 0, w, h))
    fr = av.VideoFrame.from_image(im)
    fr.pts = pts
    fr.time_base = Fraction(1, 1000)
    for p in s.encode(fr):
        c.mux(p)
for p in s.encode():
    c.mux(p)
c.close()
print(out)
