#!/usr/bin/env python3
"""Assemble the playlist, GEN (Library, plug-ins) and VIDEO windows from a skin's sheets the way MacAmp lays them
out, at several sizes, and find the joins where the frame steps: a column (or row) that is steady on both sides of
a join between two pieces but changes exactly at the join. Saves the assembled windows for a look.

usage: seam_check.py <sheet dir> <scale> <out dir>
  sheet dir: the skin's PNG/BMP sheets (an HD build's 4x/ folder, or a decoded classic with scale 1)
"""
import sys
from pathlib import Path
from PIL import Image

src, S, out = Path(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)


def sheet(name):
    for p in (src / f"{name}.png", src / f"{name}_decoded.png", src / f"{name}.bmp"):
        if p.exists():
            return Image.open(p).convert("RGB")
    return None


class Window:
    def __init__(self, sheet_img, w, h):
        self.sheet, self.w, self.h = sheet_img, w, h
        self.img = Image.new("RGB", (w * S, h * S), (255, 0, 255))
        self.rects = []

    def put(self, sx, sy, sw, sh, x, y, w=None, crop_left=False):
        """Sprite (sx, sy, sw, sh) at (x, y), cut to width w (from the left, or keeping its right part)"""
        w = sw if w is None else min(w, sw)
        if w <= 0:
            return
        x0 = sx + (sw - w if crop_left else 0)
        self.img.paste(self.sheet.crop((x0 * S, sy * S, (x0 + w) * S, (sy + sh) * S)), (x * S, y * S))
        self.rects.append((x, y, w, sh))

    def htile(self, sx, sy, sw, sh, a, b, y):
        x = a
        while x < b:
            self.put(sx, sy, sw, sh, x, y, w=b - x)
            x += sw

    def vtile(self, sx, sy, sw, sh, x, a, b):
        y = a
        while y < b:
            h = min(sh, b - y)
            self.img.paste(self.sheet.crop((sx * S, sy * S, (sx + sw) * S, (sy + h) * S)), (x * S, y * S))
            self.rects.append((x, y, sw, h))
            y += sh

    def px(self, x, y):
        return self.img.getpixel((x * S + S // 2, y * S + S // 2))

    def steps(self):
        """Pixels where the frame jumps exactly at a join between two pieces"""
        found = set()
        for x, y, w, h in self.rects:
            if x >= 2:  # vertical join at x: compare the 2 columns left with the 2 right, row by row
                for j in range(y, y + h):
                    a, b = self.px(x - 2, j), self.px(x - 1, j)
                    c, d = self.px(x, j), self.px(min(x + 1, self.w - 1), j)
                    if a == b and c == d and b != c:
                        found.add((x, j))
            if y >= 2:
                for i in range(x, x + w):
                    a, b = self.px(i, y - 2), self.px(i, y - 1)
                    c, d = self.px(i, y), self.px(i, min(y + 1, self.h - 1))
                    if a == b and c == d and b != c:
                        found.add((i, y))
        return found


def playlist(w, h):
    win = Window(sheet("PLEDIT"), w, h)
    title_x = round((w - 100) / 2)
    win.put(0, 0, 25, 20, 0, 0)
    win.htile(127, 0, 25, 20, 25, title_x, 0)
    win.put(26, 0, 100, 20, title_x, 0)
    win.htile(127, 0, 25, 20, title_x + 100, w - 25, 0)
    win.put(153, 0, 25, 20, w - 25, 0)
    win.vtile(0, 42, 12, 29, 0, 20, h - 38)
    win.vtile(31, 42, 20, 29, w - 20, 20, h - 38)
    win.put(0, 72, 125, 38, 0, h - 38)
    win.htile(179, 0, 25, 38, 125, w - 150, h - 38)
    win.put(126, 72, 150, 38, w - 150, h - 38)
    return win


def gen(w, h, name="GEN"):
    win = Window(sheet(name), w, h)
    title_w = 75
    start = max(50, round((w - title_w) / 2))
    win.htile(4 * 26, 0, 25, 20, 25, start - 25, 0)
    win.put(26, 0, 25, 20, start - 25, 0)
    win.htile(52, 0, 25, 20, start, start + title_w, 0)
    win.put(78, 0, 25, 20, start + title_w, 0)
    win.htile(4 * 26, 0, 25, 20, start + title_w + 25, w - 25, 0)
    win.put(0, 0, 25, 20, 0, 0)
    win.put(130, 0, 25, 20, w - 25, 0)
    bottom = h - 14 - 24
    win.vtile(127, 42, 11, 29, 0, 20, bottom)
    win.vtile(139, 42, 8, 29, w - 8, 20, bottom)
    win.put(158, 42, 11, 24, 0, bottom)
    win.put(170, 42, 8, 24, w - 8, bottom)
    win.htile(127, 72, 25, 14, 125, w - 125, h - 14)
    win.put(0, 42, 125, 14, 0, h - 14, w=min(125, w // 2), crop_left=True)
    win.put(0, 57, 125, 14, max(w // 2, w - 125), h - 14, w=min(125, w // 2))
    return win


def video(w, h, name="VIDEO"):
    win = Window(sheet(name), w, h)
    fill = (w - 150) // 2
    win.put(0, 0, 25, 20, 0, 0)
    win.htile(127, 0, 25, 20, 25, 25 + fill, 0)
    win.put(26, 0, 100, 20, 25 + fill, 0)
    win.htile(127, 0, 25, 20, 125 + fill, w - 25, 0)
    win.put(153, 0, 25, 20, w - 25, 0)
    win.vtile(127, 42, 11, 29, 0, 20, h - 38)
    win.vtile(139, 42, 8, 29, w - 8, 20, h - 38)
    win.put(0, 42, 125, 38, 0, h - 38)
    win.htile(127, 81, 25, 38, 125, w - 125, h - 38)
    win.put(0, 81, 125, 38, w - 125, h - 38)
    return win


total = 0
for label, make in (("playlist", playlist), ("gen", gen), ("video", video)):
    for w, h in ((275, 116), (325, 174), (400, 203)):
        try:
            win = make(w, h)
        except AttributeError:  # the skin has no such sheet
            continue
        steps = win.steps()
        total += len(steps)
        win.img.save(out / f"{label}-{w}x{h}.png")
        where = sorted(steps)[:12]
        print(f"{label:9s} {w}x{h}: {len(steps):4d} steps" + (f"  e.g. {where}" if steps else ""))
print("seams clean" if total == 0 else f"{total} frame steps at piece joins: look at the saved windows")
