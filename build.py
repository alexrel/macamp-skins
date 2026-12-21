#!/usr/bin/env python3
"""Build editable FigCraft projects and exact-density MacAmp archives into a staging folder.

Needs a MacAmp checkout (env MACAMP, default ../MacAmp): the plug-in kit plugins/tools/figcraft_skin.py and the
classic originals in skin/ (Base 2.91 falls back to MacAmp/Resources/base-2.91.wsz)."""
import argparse
import base64
import importlib.util
import os
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from PIL import Image

HERE = Path(__file__).resolve().parent
MACAMP = Path(os.environ.get("MACAMP", HERE.parent / "MacAmp"))
SCRIPTS = HERE / ".claude/skills/hd-skin-figcraft/scripts"
sys.path.insert(0, str(MACAMP / "plugins/tools"))
from figcraft_skin import rpc  # noqa: E402  (sends the token newer FigCraft builds require)
EXPORT_SCALE = 4
SKINS = {
    "base-2.91-hd": ("base-2.91.wsz", "MacAmp Base 2.91 Remaster HD"),
    "nucleo-nlog-hd": ("Nucleo_NLog_v102_.wsz", "Nucleo NLog Remaster HD"),
    "neox-hd": ("NeoX.wsz", "NeoX Remaster HD"),
    "winamp5-classified-hd": ("Winamp5_Classified_v5.5.wsz", "Winamp 5 Classified Remaster HD"),
    "macamp-graphite-hd": ("base-2.91.wsz", "MacAmp Graphite"),  # our own skin: Base's places, the plug-in windows' look
    "macos8-platinum-hd": ("os8_amp_v1_5.wsz", "OS8 AMP Remaster HD"),
}


def classic(source):
    # MacAmp's skin/ is not in its git; Base 2.91 is, in MacAmp/Resources
    path = MACAMP / "skin" / source
    return path if path.exists() else MACAMP / "MacAmp/Resources" / source


def build(port, key, out):
    source, title = SKINS[key]
    stage = out / key
    stage.mkdir()
    original = stage / "original"
    report = subprocess.run(
        [sys.executable, SCRIPTS / "inspect_wsz.py", classic(source), original],
        check=True, capture_output=True, text=True,
    )
    (stage / "source-audit.txt").write_text(report.stdout)
    decoded, = original.rglob("_decoded")
    skin_dir = HERE / "skins" / key
    builder, = skin_dir.glob("build*.py")
    if key == "neox-hd":
        # NeoX uses the FigCraft CLI and exports four editable mask frames alongside the skin sheets.
        subprocess.run([sys.executable, builder, classic(source), stage], check=True)
        return
    spec = importlib.util.spec_from_file_location(key, builder)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    sheets = module.build_sheets(decoded)

    def command(name, /, **params):
        return rpc(port, "engine.execute", command=name, params=params)

    previous = rpc(port, "document.inspect").get("id")  # none when no tab is open
    command("file.new")
    doc = rpc(port, "document.inspect")
    assert doc["id"] != previous and not doc["dirty"], "Expected a new FigCraft tab"
    command("page.setBackground", color="#1E1F29")

    frames = {}
    for label, name, svg, x, y in sheets:
        root = ET.fromstring(svg)
        width, height = int(root.attrib["width"]), int(root.attrib["height"])
        # Overlapping SVG import bounds can shift if the canvas places imports automatically.
        fid = command("file.import", name=f"{label}.svg", data=base64.b64encode(svg.encode()).decode(), x=x, y=y)["id"]
        command("node.set", id=fid, name=label, x=x, y=y)
        assert name not in frames, name
        frames[name] = (fid, width, height)
    command("view.zoomFit")

    png_dir = stage / f"{EXPORT_SCALE}x"
    png_dir.mkdir()
    archive = stage / f"{title}.msz"
    with ZipFile(archive, "w", ZIP_DEFLATED) as pack:
        for name, (fid, width, height) in frames.items():
            path = png_dir / f"{name or 'PREVIEW'}.png"
            command("file.export", ids=[fid], format="png", scale=EXPORT_SCALE, path=str(path))
            with Image.open(path) as image:
                assert image.size == (width * EXPORT_SCALE, height * EXPORT_SCALE), (name, image.size, EXPORT_SCALE)
            subprocess.run(["optipng", "-quiet", "-o7", path], check=True)
            if name:
                pack.write(path, path.name)
        resource_types = {".txt", ".cur", ".xml"}
        resources = {
            path.name.lower(): (path.name, path)
            for path in sorted(decoded.parent.iterdir())
            if path.is_file() and path.suffix.lower() in resource_types
        }
        for path in sorted((skin_dir / "resources").glob("*")):
            if path.is_file() and path.suffix.lower() in resource_types:
                key = path.name.lower()
                resources[key] = (resources.get(key, (path.name, path))[0], path)
        for filename, path in resources.values():
            pack.write(path, filename)
    print(f"{title} · {len(frames) - 1} sheets", flush=True)
    command("file.saveAs", path=str(stage / f"{title}.figcraft"))
    command("file.close")  # a tab left open would block the next build's saveAs of the same name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, help="Staging folder inside a FigCraft automation write root")
    parser.add_argument("skins", nargs="*", metavar="skin", help="Folders to build (default: Base 2.91)")
    parser.add_argument("--port", type=int, default=19876)
    args = parser.parse_args()
    unknown = set(args.skins) - SKINS.keys()
    if unknown:
        parser.error(f"Unknown skin: {', '.join(sorted(unknown))}")
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    for key in args.skins or ("base-2.91-hd",):
        build(args.port, key, out)


if __name__ == "__main__":
    main()
