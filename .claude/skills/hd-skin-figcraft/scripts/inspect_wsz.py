#!/usr/bin/env python3
"""
Unpacks a classic Winamp .wsz skin, decodes ALL BMPs (including BI_RLE8 & BI_RLE4
without relying on Pillow's broken RLE BMP decoder), prints pixel-verified contracts,
and saves zoomed inspection crops of key UI elements.

Usage:
  python3 inspect_wsz.py <path/to/skin.wsz> <out_dir>
"""
import os
import struct
import sys
import zipfile
from PIL import Image


def decode_bmp(path, out_png):
    """Pure-Python BMP decoder handling uncompressed, BI_RLE8 (1), and BI_RLE4 (2)."""
    data = open(path, "rb").read()
    bfOffBits, = struct.unpack_from("<I", data, 10)
    biSize, biWidth, biHeight, _, biBitCount, biCompression = struct.unpack_from("<IiiHHI", data, 14)
    w, h = biWidth, abs(biHeight)
    top_down = biHeight < 0

    if biCompression == 0:
        im = Image.open(path).convert("RGBA")
        im.save(out_png)
        return w, h, biBitCount, biCompression

    pal_off = 14 + biSize
    ncolors = max(1, (bfOffBits - pal_off) // 4)
    palette = []
    for i in range(ncolors):
        b, g, r, _ = struct.unpack_from("<BBBB", data, pal_off + i * 4)
        palette.append((r, g, b, 255))

    pix = [(0, 0, 0, 0)] * (w * h)
    x = y = 0
    pos = bfOffBits
    while pos + 1 < len(data):
        c, v = data[pos], data[pos + 1]
        pos += 2
        if c > 0:
            if biCompression == 1:  # RLE8
                for _ in range(c):
                    if 0 <= x < w and 0 <= y < h:
                        pix[(y if top_down else h - 1 - y) * w + x] = palette[v % len(palette)]
                    x += 1
            elif biCompression == 2:  # RLE4
                hi, lo = (v >> 4) & 0xF, v & 0xF
                for i in range(c):
                    if 0 <= x < w and 0 <= y < h:
                        idx = hi if i % 2 == 0 else lo
                        pix[(y if top_down else h - 1 - y) * w + x] = palette[idx % len(palette)]
                    x += 1
        else:
            if v == 0:  # EOL
                x = 0
                y += 1
            elif v == 1:  # EOF
                break
            elif v == 2:  # Delta
                if pos + 1 >= len(data):
                    break
                x += data[pos]
                y += data[pos + 1]
                pos += 2
            else:  # Absolute run
                if biCompression == 1:
                    for _ in range(v):
                        if pos >= len(data):
                            break
                        idx = data[pos]
                        pos += 1
                        if 0 <= x < w and 0 <= y < h:
                            pix[(y if top_down else h - 1 - y) * w + x] = palette[idx % len(palette)]
                        x += 1
                    if v % 2 == 1:
                        pos += 1
                elif biCompression == 2:
                    nbytes = (v + 1) // 2
                    raw = data[pos : pos + nbytes]
                    pos += nbytes + (nbytes % 2)
                    for i in range(v):
                        b = raw[i // 2]
                        idx = (b >> 4) & 0xF if i % 2 == 0 else b & 0xF
                        if 0 <= x < w and 0 <= y < h:
                            pix[(y if top_down else h - 1 - y) * w + x] = palette[idx % len(palette)]
                        x += 1

    im = Image.new("RGBA", (w, h))
    im.putdata(pix)
    im.save(out_png)
    return w, h, biBitCount, biCompression


def resolve_skin_dir(root):
    key = {"MAIN", "TITLEBAR", "PLEDIT", "EQMAIN"}
    for dirpath, _, filenames in os.walk(root):
        for fn in filenames:
            stem, ext = os.path.splitext(fn)
            if stem.upper() in key and ext.upper() in (".BMP", ".PNG"):
                return dirpath
    return root


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 inspect_wsz.py <skin.wsz> <out_dir>")
        sys.exit(2)

    wsz_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    with zipfile.ZipFile(wsz_path, "r") as zf:
        zf.extractall(out_dir)

    skin_dir = resolve_skin_dir(out_dir)
    decoded_dir = os.path.join(out_dir, "_decoded")
    os.makedirs(decoded_dir, exist_ok=True)

    print(f"Skin dir: {skin_dir}")
    bmps = sorted(f for f in os.listdir(skin_dir) if f.upper().endswith(".BMP"))
    decoded_map = {}
    for fn in bmps:
        stem = os.path.splitext(fn)[0].upper()
        out_png = os.path.join(decoded_dir, f"{stem}_decoded.png")
        w, h, bpp, comp = decode_bmp(os.path.join(skin_dir, fn), out_png)
        decoded_map[stem] = out_png
        tag = f"RLE{8 if comp == 1 else 4}" if comp in (1, 2) else "RAW"
        print(f"  {fn:16s} -> {w:3d}x{h:3d} ({bpp:2d}bpp, {tag})")

    # Inspect GENEX palette swatches if present
    if "GENEX" in decoded_map:
        im = Image.open(decoded_map["GENEX"]).convert("RGB")
        sw = [
            "#{:02x}{:02x}{:02x}".format(*im.getpixel((48 + s * 2, 0)))
            for s in range(22) if 48 + s * 2 < im.width
        ]
        print(f"GENEX swatches ({len(sw)}):", sw)

    # Inspect GEN letter ranges if present
    if "GEN" in decoded_map:
        im = Image.open(decoded_map["GEN"]).convert("RGB")
        if im.height > 88:
            bg = im.getpixel((0, 88))
            ranges, start = [], None
            for x in range(im.width):
                gap = im.getpixel((x, 88)) == bg
                if not gap and start is None:
                    start = x
                if gap and start is not None:
                    ranges.append((start, x - 1))
                    start = None
            if start is not None:
                ranges.append((start, im.width - 1))
            print(f"GEN A..Z ranges ({len(ranges)} found, bg=#{bg[0]:02x}{bg[1]:02x}{bg[2]:02x}): {ranges}")

    # Inspect VOLUME 28-step color ramp if present
    if "VOLUME" in decoded_map:
        im = Image.open(decoded_map["VOLUME"]).convert("RGB")
        if im.height >= 418:
            ramp = ["#{:02x}{:02x}{:02x}".format(*im.getpixel((im.width // 2, f * 15 + 6))) for f in range(28)]
            print("VOLUME 28-step ramp:", ramp)

    # Save zoomed crops for visual inspection
    crops = [
        ("CBUTTONS", (0, 0, 136, 36), 4, "zoom_cbuttons.png"),
        ("POSBAR", (248, 0, 307, 10), 6, "zoom_posbar_thumbs.png"),
        ("PLEDIT", (9, 78, 125, 102), 4, "zoom_pledit_buttons.png"),
    ]
    for stem, box, factor, out_name in crops:
        if stem in decoded_map:
            im = Image.open(decoded_map[stem]).convert("RGBA")
            x0, y0, x1, y1 = box
            if x1 <= im.width and y1 <= im.height:
                c = im.crop(box).resize(((x1 - x0) * factor, (y1 - y0) * factor), Image.Resampling.NEAREST)
                c.save(os.path.join(decoded_dir, out_name))
                print(f"  Saved inspection crop: {os.path.join(decoded_dir, out_name)}")


if __name__ == "__main__":
    main()
