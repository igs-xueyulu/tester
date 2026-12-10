#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""量截圖的版面位置與用色（對照 references/layout-color-logic.md 的 P1～P9、C1～C8）。

用法：
  python ui_measure.py palette <圖檔>               量化成 8 色，列佔比與 HSV；另算近白、深色、高彩度像素佔比
  python ui_measure.py find <圖檔> <色碼> [上限% 下限%]  找這個顏色的大色塊（例如主按鈕），回報上下緣、中心、寬、高各佔螢幕的百分比
  python ui_measure.py sample <圖檔> <x> <y>        取某一點周圍 9×9 的中位色
  python ui_measure.py sheet <輸出檔> <圖檔> [圖檔…]  縮成同寬並排，左側畫每 10% 的紅色刻度

只需要 Pillow。位置一律回報「佔螢幕高（或寬）的百分比」，方便跨解析度比較。
"""
import colorsys
import statistics
import sys

from PIL import Image, ImageDraw


def hsv(r, g, b):
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return round(h * 360), round(s * 100), round(v * 100)


def fmt(r, g, b):
    return '#%02x%02x%02x（H%d S%d V%d）' % ((r, g, b) + hsv(r, g, b))


def cmd_palette(path, k=8):
    im = Image.open(path).convert('RGB')
    small = im.resize((100, max(1, round(im.size[1] * 100 / im.size[0]))))
    q = small.quantize(k, method=Image.MEDIANCUT)
    pal = q.getpalette()
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    print('原圖', im.size)
    for c, i in counts:
        r, g, b = pal[i * 3:i * 3 + 3]
        print('  %5.1f%%  %s' % (c / total * 100, fmt(r, g, b)))
    px = list(small.getdata()) if not hasattr(small, 'get_flattened_data') else list(small.get_flattened_data())
    n = len(px)
    white = sum(1 for r, g, b in px if min(r, g, b) > 200)
    dark = sum(1 for r, g, b in px if max(r, g, b) < 70)
    sat = sum(1 for r, g, b in px if max(r, g, b) > 90 and hsv(r, g, b)[1] > 45)
    print('近白（三原色都 > 200）%.1f%%　深色（三原色都 < 70）%.1f%%　高彩度（S > 45%%）%.1f%%' % (white / n * 100, dark / n * 100, sat / n * 100))


def cmd_find(path, hexc, lo=0.0, hi=100.0, tol=28):
    im = Image.open(path).convert('RGB')
    w, h = im.size
    tr, tg, tb = (int(hexc.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
    px = im.load()
    y0, y1 = int(h * lo / 100), int(h * hi / 100)
    rows = []
    for y in range(y0, y1):
        hit = 0
        for x in range(0, w, 2):
            r, g, b = px[x, y]
            if abs(r - tr) + abs(g - tg) + abs(b - tb) < tol:
                hit += 2
        if hit > w * 0.25:      # 這一列有四分之一以上是這個顏色，才算大色塊
            rows.append(y)
    if not rows:
        print('找不到夠大的色塊（放寬容差或確認色碼）')
        return
    top, bot = rows[0], rows[-1]
    xs = []
    for x in range(w):
        hit = 0
        for y in range(top, bot + 1, 2):
            r, g, b = px[x, y]
            if abs(r - tr) + abs(g - tg) + abs(b - tb) < tol:
                hit += 2
        if hit > (bot - top) * 0.3:
            xs.append(x)
    print('上緣 %.0f%%　下緣 %.0f%%　中心 %.0f%%　寬 %.0f%%　高 %.1f%%' % (
        top / h * 100, bot / h * 100, (top + bot) / 2 / h * 100, (xs[-1] - xs[0]) / w * 100 if xs else 0, (bot - top) / h * 100))


def cmd_sample(path, x, y):
    im = Image.open(path).convert('RGB')
    pts = [im.getpixel((min(im.size[0] - 1, max(0, x + dx)), min(im.size[1] - 1, max(0, y + dy)))) for dx in range(-4, 5) for dy in range(-4, 5)]
    r, g, b = (int(statistics.median(p[i] for p in pts)) for i in range(3))
    print(fmt(r, g, b), '　位置 x %.0f%%、y %.0f%%' % (x / im.size[0] * 100, y / im.size[1] * 100))


def cmd_sheet(out, paths, width=400, gap=20):
    ims = []
    for p in paths:
        im = Image.open(p).convert('RGB')
        ims.append(im.resize((width, round(im.size[1] * width / im.size[0])), Image.LANCZOS))
    height = max(i.size[1] for i in ims)
    sheet = Image.new('RGB', (width * len(ims) + gap * (len(ims) - 1), height), 'white')
    d = ImageDraw.Draw(sheet)
    for k, im in enumerate(ims):
        x0 = k * (width + gap)
        sheet.paste(im, (x0, 0))
        for pct in range(10, 100, 10):
            y = round(im.size[1] * pct / 100)
            d.line([(x0, y), (x0 + 14, y)], fill=(255, 0, 0), width=2)
            d.text((x0 + 16, y - 6), str(pct), fill=(255, 0, 0))
    sheet.save(out, quality=88)
    print('已存', out, sheet.size)


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    cmd = argv[1]
    if cmd == 'palette':
        cmd_palette(argv[2])
    elif cmd == 'find' and len(argv) >= 4:
        lo = float(argv[4]) if len(argv) > 4 else 0.0
        hi = float(argv[5]) if len(argv) > 5 else 100.0
        cmd_find(argv[2], argv[3], lo, hi)
    elif cmd == 'sample' and len(argv) >= 5:
        cmd_sample(argv[2], int(argv[3]), int(argv[4]))
    elif cmd == 'sheet' and len(argv) >= 4:
        cmd_sheet(argv[2], argv[3:])
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
