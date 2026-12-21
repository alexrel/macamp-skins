#!/usr/bin/env python3
"""Assemble playlist, GEN (Library, plug-ins), MB and VIDEO windows from a skin's sheets the way MacAmp lays them
out, at several sizes, and find colour or alpha jumps above the local gradient at sprite joins.
Red marks jumps along a run. Amber marks transitions at rail ends and GEN title caps.
Green marks non-opaque pixels inside the frame, including gaps away from joins.
The -states pairs show normal controls on the left and their pressed patches on the right.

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
            return Image.open(p).convert("RGBA")
    return None


class Window:
    def __init__(self, sheet_img, w, h):
        self.sheet, self.w, self.h = sheet_img, w, h
        self.img = Image.new("RGBA", (w * S, h * S), "#252936")
        self.rects = []
        self.title_ends = ()
        self.rail_ends = (20, h-38)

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

    def steps(self):
        """Check every exported pixel across a join. Report logical coordinates."""
        def covered(px, py):
            return any(x <= px < x + w and y <= py < y + h for x, y, w, h in self.rects)

        def jump(a, b, c, d):
            for p, q, r, s in zip(a, b, c, d):
                edge = r - q
                if abs(edge) <= 5:  # Ignore rounding in the export and resampling.
                    continue
                if abs(edge) > max(abs(q-p), abs(s-r)) + 5:
                    return True
                # A hairline that immediately returns to the surrounding ramp.
                if abs(p-r) <= 5 or abs(q-s) <= 5:
                    return True
            return False

        found = set()
        self.transitions = set()
        px = self.img.load()
        for x, y, w, h in self.rects:
            u, v = x*S, y*S
            if 2 <= u < self.w*S-1:
                for j in range(v, v+h*S):
                    if covered(x-1, j//S) and jump(px[u-2,j], px[u-1,j], px[u,j], px[u+1,j]):
                        target = self.transitions if x in self.title_ends and j < 20*S else found
                        target.add((x, j//S))
            if 2 <= v < self.h*S-1:
                for i in range(u, u+w*S):
                    if covered(i//S, y-1) and jump(px[i,v-2], px[i,v-1], px[i,v], px[i,v+1]):
                        target = self.transitions if y in self.rail_ends else found
                        target.add((i//S, y))
        return found


def playlist(w, h, img):
    win = Window(img, w, h)
    title_x = (w - 100 + 1) // 2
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


def gen(w, h, img):
    win = Window(img, w, h)
    title_w = 75
    start = max(50, (w - title_w + 1) // 2)
    win.rail_ends = (20, h-38, h-14)
    win.title_ends = (start, start + title_w)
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


def video(w, h, img):
    win = Window(img, w, h)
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


def control_states(win, label):
    """Place non-overlapping pressed patches over the actual toolbar and title."""
    w, h = win.w, win.h
    normal = win.img.copy()
    pressed = normal.copy()

    def patch(image, sx, sy, width, height, x, y):
        tile = win.sheet.crop((sx*S, sy*S, (sx+width)*S, (sy+height)*S)).convert("RGBA")
        # Match SkinLoader's colour keys. Leave blended fringes visible for inspection.
        for i in range(tile.width):
            for j in range(tile.height):
                r, g, b, _ = tile.getpixel((i, j))
                if (r >= 250 and g <= 5 and b >= 250) or (r <= 10 and (abs(g-198) <= 10 or g >= 245) and b >= 245):
                    tile.putpixel((i, j), (0, 0, 0, 0))
        image.alpha_composite(tile, (x*S, y*S))

    if label == "playlist":
        patch(pressed, 52, 42, 9, 9, w-11, 3)
        patch(pressed, 62, 42, 9, 9, w-20, 3)
        patch(normal, 52, 53, 8, 18, w-15, 20)
        patch(pressed, 61, 53, 8, 18, w-15, 20)
    else:
        patch(pressed, 148, 42, 9, 9, w-11, 3)
        if label in ("video", "mb"):
            for i in range(5):
                patch(pressed, 158+15*i, 42, 15, 18, 9+15*i, h-29)
    pair = Image.new("RGBA", (2*w*S, h*S))
    pair.paste(normal)
    pair.paste(pressed, (w*S, 0))
    pair.save(out / f"{label}-states.png")


total = 0
for label, make in (("playlist", playlist), ("gen", gen), ("video", video), ("mb", video)):
    img = sheet("PLEDIT" if label == "playlist" else label.upper())
    if img is None:
        print(f"{label}: UNTESTED missing sheet. Check the MacAmp fallback.")
        continue
    for w, h in ((275, 116), (300, 145), (325, 174), (337, 161), (350, 174), (400, 203)):
        win = make(w, h, img)
        if w == 275:
            control_states(win, label)
        repeats = win.steps()
        turns = win.transitions - repeats
        total += len(repeats)
        stem = f"{label}-{w}x{h}"
        win.img.save(out / f"{stem}.png")
        marked = win.img.copy()
        # The content placeholder is opaque, so only the assembled frame contributes alpha gaps.
        alpha = win.img.getchannel("A")
        translucent = sum(alpha.histogram()[:-1])
        if translucent:
            marked.paste("#00ff66", (0, 0, *marked.size), alpha.point(lambda a: 255 if a < 255 else 0))
        for x, y in repeats | turns:
            color = "#ffab00" if (x, y) in turns else "#ff1744"
            marked.paste(color, (x*S, y*S, (x+1)*S, (y+1)*S))
        marked.save(out / f"{stem}-joins.png")
        where = sorted(repeats)[:12]
        print(f"{label:9s} {w}x{h}: {len(repeats):4d} steps, {len(turns)} transition points, {translucent} non-opaque pixels" +
              (f"  e.g. {where}" if repeats else ""))
print(f"{total} steps along repeating runs. Inspect the marked transitions and pressed states separately.")
