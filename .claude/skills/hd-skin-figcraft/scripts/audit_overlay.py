#!/usr/bin/env python3
"""
Audit a Remaster HD skin against its classic original: each HD sheet, greyed, with the classic sheet's edges drawn
on it as thin red lines where they belong at 4x. A red line that doesn't sit on an HD edge marks a place where the
remaster moved, stretched or reshaped something (a button, a line, a label, a frame bevel).

Usage:
  # Whole skin: every sheet of a built .msz → <out>/<SHEET>.png
  audit_overlay.py skin <classic.wsz> <remaster.msz> <out_dir> [SHEET ...]

  # MacAmp snapshots, one overlay per matching 4x state plus controls.md, frames.md and alpha.md
  audit_overlay.py windows <render dir> <out_dir>

  # Fix loop: build SHEETs from a skin's FigCraft build script, export them at 4x through FigCraft as scratch frames
  # (imported off-canvas into the open document and deleted at once), overlay → <out>/<SHEET>.png
  audit_overlay.py build <classic.wsz> <build_*_in_figcraft.py> <out_dir> SHEET [SHEET ...]

  # Close-up of an overlay by logical sheet coordinates → <out>/crop.png
  audit_overlay.py crop <out_dir> SHEET x0 y0 x1 y1 [zoom]

The classic is decoded with inspect_wsz.py (Pillow can't read the RLE BMPs many skins use).
"""
import base64
import importlib.util
import io
import json
import socket
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance

HERE = Path(__file__).resolve().parent
DENSITY = 4          # HD sheets carry 4x the classic pixels along each axis
ZOOM = 2             # extra nearest-neighbour zoom of the overlay picture
EDGE_STEP = 28       # luminance jump that counts as an edge in the classic sheet
KEYS = ((0, 198, 255), (255, 0, 255))  # MacAmp's transparent key colours
RED = (255, 40, 40)
FIGCRAFT_PORT = 19876


def decode_classic(wsz, work):
    subprocess.run([sys.executable, HERE / "inspect_wsz.py", wsz, work], check=True, capture_output=True)
    decoded, = Path(work).rglob("_decoded")
    return decoded


def overlay(classic_png, hd, out_png):
    """Greyed HD sheet with the classic sheet's edges in red at their 4x positions."""
    draw_overlay(Image.open(classic_png).convert("RGBA"), hd, out_png)


def draw_overlay(c, hd, out_png):
    def transparent(p): return p[3] < 128 or p[:3] in KEYS
    def lum(p): return (p[0] * 299 + p[1] * 587 + p[2] * 114) / 1000
    def edge(p, q): return transparent(p) != transparent(q) or abs(lum(p) - lum(q)) > EDGE_STEP

    cp = c.load()
    base = Image.new("RGBA", hd.size, (40, 40, 40, 255))
    base.alpha_composite(hd)
    base = ImageEnhance.Color(base.convert("RGB")).enhance(0.25)
    out = base.resize((hd.width * ZOOM, hd.height * ZOOM), Image.NEAREST)
    draw = ImageDraw.Draw(out)
    k = DENSITY * ZOOM
    for y in range(c.height):
        for x in range(c.width):
            if x + 1 < c.width and edge(cp[x, y], cp[x + 1, y]):
                draw.line([((x + 1) * k, y * k), ((x + 1) * k, (y + 1) * k - 1)], fill=RED)
            if y + 1 < c.height and edge(cp[x, y], cp[x, y + 1]):
                draw.line([(x * k, (y + 1) * k), ((x + 1) * k - 1, (y + 1) * k)], fill=RED)
    out.save(out_png)


def sheet_names(decoded, wanted):
    names = sorted(f.name.split("_decoded")[0] for f in decoded.glob("*_decoded.png"))
    return [n for n in names if not wanted or n in wanted]


def audit_skin(wsz, msz, out, wanted):
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        decoded = decode_classic(wsz, work)
        archive = zipfile.ZipFile(msz)
        members = {Path(n).name.upper(): n for n in archive.namelist()}
        for name in sheet_names(decoded, wanted):
            member = members.get(f"{name.upper()}.PNG")
            if not member:
                continue
            overlay(decoded / f"{name}_decoded.png", Image.open(io.BytesIO(archive.read(member))).convert("RGBA"), out / f"{name}.png")
            print(name)


def rpc(method, **params):
    with socket.create_connection(("127.0.0.1", FIGCRAFT_PORT), timeout=90) as sock:
        sock.sendall((json.dumps({"id": 1, "method": method, "params": params}) + "\n").encode())
        with sock.makefile(encoding="utf-8") as stream:
            response = json.loads(stream.readline())
    if not response["ok"]:
        raise RuntimeError(f"{params.get('command', method)}: {response['error']}")
    return response["result"]


def control_cases():
    """Pairs of MacAmp states and control rectangles in logical coordinates."""
    for window, name, rect in [
        ("main", "EQ", (219, 58, 23, 12)), ("main", "PL", (242, 58, 23, 12)),
        ("main", "Shuffle", (164, 89, 46, 15)), ("main", "Repeat", (211, 89, 27, 15)),
        ("eq", "ON", (14, 18, 26, 12)), ("eq", "AUTO", (40, 18, 32, 12)),
    ]:
        for start, end in [("off", "on"), ("off", "off-down"), ("on", "on-down"), ("off-down", "on-down")]:
            yield name, f"{window}-{start}", f"{window}-{end}", rect
        side, other = ("left", "right") if name in ("EQ", "Shuffle", "ON") else ("right", "left")
        for suffix in ("", "-down"):
            yield name, f"{window}-off{suffix}", f"{window}-{side}{suffix}", rect
            # Only the neighbour switches. Check the unlit and lit face independently.
            yield name + " held off", f"{window}-off{suffix}", f"{window}-{other}{suffix}", rect
            yield name + " held on", f"{window}-on{suffix}", f"{window}-{side}{suffix}", rect
    for start, end in [("main", "main-mono"), ("main", "main-stereo"), ("main-mono", "main-stereo")]:
        yield "MONOSTER", start, end, (212, 41, 56, 12)
    for window, shade in [("main-on", 254), ("eq-on", 254), ("playlist-title", 255)]:
        yield window + " shade", window, window + "-down", (shade, 3, 9, 9)
        yield window + " close", window, window + "-down", (264, 3, 9, 9)
    yield "Options", "main-on", "main-on-down", (6, 3, 9, 9)
    yield "Minimize", "main-on", "main-on-down", (244, 3, 9, 9)
    for letter, y, height in zip("OAIDV", (25, 33, 40, 47, 55), (8, 7, 7, 8, 7)):
        for state in ("active", "hidden"):
            yield "Clutter " + letter, "main", "clutter-" + state, (10, y, 8, height)
    for w, h in [(47, 15), (74, 21), (91, 18)]:
        yield f"GENEX {w}", f"b-{w}", f"p-{w}", (0, 0, w, h)
    for label, row in [("plus", 20), ("minus", 32)]:
        yield "PREAMP stroke", "eq-on", "eq-preamp-" + label, (86, row, 113, 1)
    yield "Presets", "eq-on", "eq-on-down", (217, 18, 44, 12)
    for name, x, width in zip(("Previous", "Play", "Pause", "Stop", "Next"), (16, 39, 62, 85, 108), (23, 23, 23, 23, 22)):
        yield name, "main", "pressed", (x, 88, width, 18)
    yield "Eject", "main", "pressed", (136, 89, 22, 16)
    for window in ("gen", "mb", "video"):
        yield window + " close", window + "-275", window + "-p", (264, 3, 9, 9)
        if window != "gen":
            for i in range(5):
                yield f"{window} button {i+1}", window + "-275", window + "-p", (9 + 15*i, 87, 15, 18)
    for name, x, count in [("add", 14, 3), ("remove", 43, 4), ("select", 72, 3), ("misc", 101, 3), ("list", 231, 3)]:
        for i in range(count):
            yield f"{name} row {i+1}", f"menu-{name}-idle", f"menu-{name}-{i}", (x, 104-18*(count-i), 22, 18)
    sliders = [("main", "Seek", (16, 72, 248, 10)), ("main", "Volume", (107, 57, 68, 13)),
               ("main", "Balance", (177, 57, 38, 13)), ("eq", "Preamp", (21, 38, 14, 63))]
    sliders.extend(("eq", f"Band {i+1}", (78+18*i, 38, 14, 63)) for i in range(10))
    for window, name, rect in sliders:
        for start, end in [("low", "on"), ("on", "high"), ("low", "low-down"), ("on", "on-down"), ("high", "high-down")]:
            yield name, f"{window}-{start}", f"{window}-{end}", rect


def review_controls(src, out):
    """Flag lost changes in each control even when other controls in the window respond."""
    @lru_cache(maxsize=12)
    def snapshot(skin, state, suffix="4x"):
        path = src / f"{skin}-{state}-{suffix}.png"
        if path.exists():
            with Image.open(path) as image:
                return image.convert("RGBA")

    rows = ["# MacAmp control review", "",
            "Compare each pair against the original. A pixel change alone does not verify artwork or alignment.", "",
            "| Control | First overlay | Second overlay | Peak change (classic / HD) |",
            "|---|---|---|---|"]
    counts = Counter()
    for name, first, second, (x, y, w, h) in control_cases():
        box = tuple(t * DENSITY for t in (x, y, x+w, y+h))

        def peak(skin):
            before, after = snapshot(skin, first), snapshot(skin, second)
            if before is None or after is None:
                return None
            delta = ImageChops.difference(before.crop(box), after.crop(box))
            return max(high for low, high in delta.getextrema())

        original, hd = peak("classic"), peak("hd")
        if original is None or hd is None:
            result = "UNTESTED"
        elif original > 10 and hd == 0:
            result = "REVIEW missing HD change"
        elif original > 0 and hd == 0:
            # Classified's identical caps include a few background samples differing by up to 10.
            result = "subtle classic difference"
        elif hd and not original:
            result = "REVIEW neighbour changed" if " held " in name else "HD only"
        else:
            result = "both change" if hd else "both unchanged"
        if result.startswith("REVIEW"):
            print(f"[{result}] {name} from {first} to {second} ({original} / {hd})")
        counts[result] += 1

        def link(state):
            return state if result == "UNTESTED" else f"[{state}]({state}-4x.png)"

        detail = "" if result == "UNTESTED" else f" ({original} / {hd})"
        rows.append(f"| {name} | {link(first)} | {link(second)} | {result}{detail} |")
    rows.extend(["", "## HD popup hover bounds", "",
                 "The changed pixels must stay within the selected row, clear of the hinge and other rows.", ""])
    for name, first, second, (x, y, w, h) in control_cases():
        if not first.startswith("menu-"):
            continue
        for k, suffix in [(3, "retina150-3x"), (4, "4x")]:
            idle, hover = (snapshot("hd", state, suffix) for state in (first, second))
            result = "UNTESTED"
            if idle and hover:
                left = idle.width - 44*k if first == "menu-list-idle" else x*k
                delta = ImageChops.difference(idle, hover)
                box = (left, y*k, left+w*k, (y+h)*k)
                result = "inside row" if any(hi for _, hi in delta.crop(box).getextrema()) else "REVIEW no change"
                delta.paste(0, box)
                if any(hi for _, hi in delta.getextrema()):
                    result = "REVIEW outside row"
            rows.append(f"- {name} · {suffix} · {result}")
    summary = ", ".join(f"{total} {label}" for label, total in counts.items())
    rows[2:2] = [f"{sum(counts.values())} comparisons ({summary}).", ""]
    (out / "controls.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print("MacAmp control comparisons", dict(counts))


def audit_windows(src, out):
    from review_frames import review_alpha, review_frames

    out.mkdir(parents=True, exist_ok=True)
    pairs = sorted(src.glob("hd-*-4x.png"))
    if not pairs:
        sys.exit(f"No MacAmp render pairs in {src}")
    hd_states = {p.name.removeprefix("hd-") for p in pairs}
    classic_states = {p.name.removeprefix("classic-") for p in src.glob("classic-*-4x.png")}
    if hd_states != classic_states:
        sys.exit(f"Unpaired MacAmp states in {src}: {sorted(hd_states ^ classic_states)}")
    for path in pairs:
        state = path.name.removeprefix("hd-")
        hd = Image.open(path).convert("RGBA")
        classic = Image.open(src / ("classic-" + state)).convert("RGBA")
        if classic.size != hd.size or hd.width % DENSITY or hd.height % DENSITY:
            sys.exit(f"Unaligned render pair for {state}")
        # The classic bitmap has already been enlarged by MacAmp to the same display scale.
        ref = classic.resize((hd.width // DENSITY, hd.height // DENSITY), Image.NEAREST)
        draw_overlay(ref, hd, out / state)
    print(f"{len(pairs)} MacAmp state overlays in {out}")
    review_controls(src, out)
    review_frames(src, out)
    review_alpha(src, out)


def audit_build(wsz, builder, out, wanted):
    """Exports go to a staging folder inside FigCraft's automation write root (next to the build script)."""
    out.mkdir(parents=True, exist_ok=True)
    stage = Path(builder).resolve().parents[1] / "_staging-check"
    stage.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        decoded = decode_classic(wsz, work)
        spec = importlib.util.spec_from_file_location("skin_builder", builder)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        svgs = {name: svg for _, name, svg, *_ in module.build_sheets(decoded) if name}
        for name in wanted:
            data = base64.b64encode(svgs[name].encode()).decode()
            frame = rpc("engine.execute", command="file.import", params={"name": f"check-{name}.svg", "data": data, "x": -6000, "y": 0})["id"]
            try:
                rpc("engine.execute", command="file.export", params={"ids": [frame], "format": "png", "scale": DENSITY, "path": str(stage / f"{name}.png")})
            finally:
                rpc("engine.execute", command="edit.delete", params={"ids": [frame]})
            overlay(decoded / f"{name}_decoded.png", Image.open(stage / f"{name}.png").convert("RGBA"), out / f"{name}.png")
            print(name)


def crop(out, name, x0, y0, x1, y1, zoom=1.0):
    k = DENSITY * ZOOM
    im = Image.open(out / f"{name}.png").crop((int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k)))
    if zoom != 1:
        im = im.resize((int(im.width * zoom), int(im.height * zoom)), Image.NEAREST)
    im.save(out / "crop.png")
    print(out / "crop.png", im.size)


if __name__ == "__main__":
    mode, *args = sys.argv[1:] or ["help"]
    if mode == "skin" and len(args) >= 3:
        audit_skin(args[0], args[1], Path(args[2]), set(args[3:]))
    elif mode == "windows" and len(args) == 2:
        audit_windows(Path(args[0]), Path(args[1]))
    elif mode == "build" and len(args) >= 4:
        audit_build(args[0], args[1], Path(args[2]), args[3:])
    elif mode == "crop" and len(args) >= 6:
        crop(Path(args[0]), args[1], *map(float, args[2:7]))
    else:
        sys.exit(__doc__)
