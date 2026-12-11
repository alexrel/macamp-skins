#!/usr/bin/env python3
"""
Verifies an exported HD skin (.msz / PNG folder) against its classic 1x .wsz source
and (optionally) verifies the live FigCraft document has zero spurious ELLIPSE nodes.

Usage:
  python3 verify_hd_skin.py <orig_1x_dir> <hd_png_dir> <out.msz> [--scale 2] [--figcraft-port 19876]
"""
import argparse
import json
import os
from pathlib import Path
import socket
import struct
import sys
import zipfile
from PIL import Image


def rpc(port, method, params={}):
    s = socket.create_connection(("127.0.0.1", port), timeout=10.0)
    f = s.makefile("r", encoding="utf-8")
    s.sendall((json.dumps({"id": 1, "method": method, "params": params}) + "\n").encode())
    line = f.readline()
    s.close()
    return json.loads(line)


def bmp_dims(path):
    data = open(path, "rb").read()
    w, h = struct.unpack_from("<ii", data, 18)
    return w, abs(h)


MACAMP_SHEETS = {
    "MAIN", "TITLEBAR", "CBUTTONS", "VOLUME", "BALANCE", "POSBAR", "PLAYPAUS",
    "NUMBERS", "NUMS_EX", "TEXT", "MONOSTER", "SHUFREP", "EQMAIN", "EQ_EX",
    "PLEDIT", "GEN", "GENEX", "MB", "VIDEO",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("orig_dir", help="Unpacked original 1x skin directory")
    ap.add_argument("hd_dir", help="Directory containing exported HD PNG sheets")
    ap.add_argument("msz_path", help="Packaged .msz archive path")
    ap.add_argument("--resources", type=Path, help="Directory of intentionally remastered source resources")
    ap.add_argument("--scale", type=int, choices=(2, 3, 4), default=2, help="Expected HD integer scale")
    ap.add_argument("--figcraft-port", type=int, default=0, help="Optional FigCraft control port to check for spurious ellipses")
    args = ap.parse_args()

    errors = []

    # 1. Check 100% MacAmp BMP -> PNG coverage & exact scale * (w, h)
    all_bmps = sorted(f for f in os.listdir(args.orig_dir) if f.upper().endswith(".BMP"))
    bmps = []
    for bmp in all_bmps:
        stem = os.path.splitext(bmp)[0].upper()
        if stem not in MACAMP_SHEETS:
            print(f"[INFO] Non-MacAmp plugin BMP ignored: {bmp}")
        else:
            bmps.append(bmp)
    hd_files = {f.upper(): f for f in os.listdir(args.hd_dir) if f.upper().endswith(".PNG")}
    for bmp in bmps:
        bw, bh = bmp_dims(os.path.join(args.orig_dir, bmp))
        target = os.path.splitext(bmp)[0].upper() + ".PNG"
        if target not in hd_files:
            errors.append(f"Missing HD sheet for {bmp}")
            continue
        im = Image.open(os.path.join(args.hd_dir, hd_files[target]))
        expected = (bw * args.scale, bh * args.scale)
        if im.size != expected:
            errors.append(f"{target}: expected {expected}, got {im.size}")
        else:
            print(f"[PASS] {target:14s}: 1x=({bw:3d}x{bh:3d}) -> {args.scale}x={im.size}")

    # 1b. If region.txt defines shaped windows, verify true alpha=0 outer corners
    reg_files = [f for f in os.listdir(args.orig_dir) if f.upper() == "REGION.TXT"]
    if reg_files:
        with open(os.path.join(args.orig_dir, reg_files[0]), errors="ignore") as region:
            sections = {line.split(";", 1)[0].strip().lower() for line in region}
        for section, sheet in [("[normal]", "MAIN.PNG"), ("[equalizer]", "EQMAIN.PNG")]:
            if section in sections and sheet in hd_files:
                im = Image.open(os.path.join(args.hd_dir, hd_files[sheet])).convert("RGBA")
                a0 = im.getpixel((0, 0))[3]
                if a0 != 0:
                    errors.append(f"{sheet}: expected transparent alpha=0 corner (0,0) for {section}, got alpha={a0}")
                else:
                    print(f"[PASS] {sheet:14s}: true alpha=0 transparent corner verified for {section}")

    # 2. Check GENEX 22 palette swatches if present
    genex_orig = os.path.join(args.orig_dir, "_decoded", "GENEX_decoded.png")
    if os.path.exists(genex_orig) and "GENEX.PNG" in hd_files:
        g1 = Image.open(genex_orig).convert("RGB")
        g2 = Image.open(os.path.join(args.hd_dir, hd_files["GENEX.PNG"])).convert("RGB")
        for slot in range(22):
            sx = 48 + slot * 2
            if sx < g1.width:
                c1 = g1.getpixel((sx, 0))
                c2 = g2.getpixel((sx * args.scale, 0))
                if c1 != c2:
                    errors.append(f"GENEX slot {slot} at x={sx}: expected {c1}, got {c2}")
        if not any("GENEX slot" in e for e in errors):
            print("[PASS] GENEX.PNG: all 22 palette swatches match 1:1")

    # 3. Check GEN 26 letter ranges if present
    if "GEN.PNG" in hd_files:
        g2 = Image.open(os.path.join(args.hd_dir, hd_files["GEN.PNG"])).convert("RGB")
        all_ranges = []
        for row in (88, 96):
            ry = row * args.scale
            if ry >= g2.height:
                errors.append(f"GEN.PNG has no letter row at y={ry}")
                continue
            bg = g2.getpixel((0, ry))
            ranges, start = [], None
            for x in range(g2.width + 1):
                gap = x == g2.width or g2.getpixel((x, ry)) == bg
                if not gap and start is None:
                    start = x
                if gap and start is not None:
                    ranges.append((start, x - 1))
                    start = None
            all_ranges.append(ranges)
            if len(ranges) != 26:
                errors.append(f"GEN.PNG: expected 26 A..Z letters at y={ry}, found {len(ranges)}")
            else:
                print(f"[PASS] GEN.PNG: all 26 titlebar letters delimited at y={ry}")
        if len(all_ranges) == 2 and all_ranges[0] != all_ranges[1]:
            errors.append("GEN.PNG: active and inactive letters occupy different columns")

    # 4. Compare the shipped bytes to the exports and original resources.
    with zipfile.ZipFile(args.msz_path) as zf:
        names = {n.upper(): n for n in zf.namelist()}
        if len(names) != len(zf.namelist()):
            errors.append("Archive has duplicate file names")
        resources = {fn.upper(): os.path.join(args.orig_dir, fn) for fn in os.listdir(args.orig_dir)
                     if fn.upper().endswith((".TXT", ".CUR", ".XML"))}
        if args.resources:
            for path in args.resources.iterdir():
                if path.name.upper() in resources and path.is_file():
                    resources[path.name.upper()] = path
                else:
                    errors.append(f"Archive resource override has no original: {path.name}")
        pngs = {key: os.path.join(args.hd_dir, fn) for key, fn in hd_files.items() if key[:-4] in MACAMP_SHEETS}
        for key, path in (pngs | resources).items():
            if key not in names:
                errors.append(f"Archive missing {key}")
                continue
            with open(path, "rb") as source:
                if source.read() != zf.read(names[key]):
                    errors.append(f"Archive content differs from verified file {key}")
    if not any(e.startswith("Archive") for e in errors):
        print(f"[PASS] Archive {os.path.basename(args.msz_path)}: {len(names)} files, matching export and verified resources")

    # 5. Optional FigCraft spurious thin-bevel ELLIPSE check
    if args.figcraft_port:
        res = rpc(args.figcraft_port, "engine.execute", {"command": "node.find", "params": {"type": "ELLIPSE"}})
        eids = res.get("result", {}).get("ids", [])
        bad = []
        for eid in eids:
            nd = rpc(args.figcraft_port, "node.get", {"id": eid}).get("result", {})
            w, h = nd.get("width", 0), nd.get("height", 0)
            if max(w, h) > 30 and min(w, h) <= 2.0:
                bad.append((eid, w, h))
        if bad:
            errors.append(f"FigCraft has {len(bad)} spurious thin-bevel ELLIPSE nodes: {bad[:5]}")
        else:
            print(f"[PASS] FigCraft geometry: 0 spurious thin-bevel ellipses ({len(eids)} intentional circles/ovals)")

    if errors:
        print("\n[FAIL] Verification errors:")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print("\nALL HD SKIN VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
