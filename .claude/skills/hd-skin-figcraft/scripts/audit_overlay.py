#!/usr/bin/env python3
"""
Audit a Remaster HD skin against its classic original: each HD sheet, greyed, with the classic sheet's edges drawn
on it as thin red lines where they belong at 4x. A red line that doesn't sit on an HD edge marks a place where the
remaster moved, stretched or reshaped something (a button, a line, a label, a frame bevel).

Usage:
  # Whole skin: every sheet of a built .msz → <out>/<SHEET>.png
  audit_overlay.py skin <classic.wsz> <remaster.msz> <out_dir> [SHEET ...]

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
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance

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
    def transparent(p): return p[3] < 128 or p[:3] in KEYS
    def lum(p): return (p[0] * 299 + p[1] * 587 + p[2] * 114) / 1000
    def edge(p, q): return transparent(p) != transparent(q) or abs(lum(p) - lum(q)) > EDGE_STEP

    c = Image.open(classic_png).convert("RGBA")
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
    elif mode == "build" and len(args) >= 4:
        audit_build(args[0], args[1], Path(args[2]), args[3:])
    elif mode == "crop" and len(args) >= 6:
        crop(Path(args[0]), args[1], *map(float, args[2:7]))
    else:
        sys.exit(__doc__)
