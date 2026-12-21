"""Regression examples for the fixed EQ grid and adjacent controls."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from audit_overlay import review_controls
from verify_hd_skin import check_eq_graph


def sheet(row=None):
    image = Image.new("RGBA", (275, 315), "#252638")
    if row is not None:
        image.paste("#87adee", (0, row, 113, row+1))
    image.paste("white", (0, 314, 113, 315))
    return image


original = sheet(303)
baked = sheet()
baked.paste("#00c6ff", (0, 294, 113, 313))
baked.paste("#87adee", (86, 26, 199, 27))
missing = sheet(303)
missing.paste("#ff00ff", (0, 314, 113, 315))
with redirect_stdout(StringIO()):
    for scale in (2, 3, 4):
        def check(hd, source=original):
            return check_eq_graph(source, hd.resize((275*scale, 315*scale), Image.NEAREST), scale)

        assert check(original) is None
        assert check(baked) is None
        assert check(sheet(), sheet()) is None
        assert "fixed 0 dB" in check(sheet())
        assert "fixed 0 dB" in check(sheet(304))
        assert "PREAMP" in check(missing)

with TemporaryDirectory() as tmp:
    src = Path(tmp)
    for skin, left in [("classic", 219), ("hd", 242)]:
        view = Image.new("RGB", (275*4, 116*4))
        view.save(src / f"{skin}-main-mono-4x.png")
        view.putpixel((239*4, 42*4), (100 if skin == "classic" else 0, 0, 0))
        view.save(src / f"{skin}-main-stereo-4x.png")
        view.save(src / f"{skin}-main-off-4x.png")
        view.paste("white", (left*4, 58*4, 265*4, 70*4))
        view.save(src / f"{skin}-main-on-4x.png")
        view.paste("black", (219*4, 58*4, 242*4, 70*4))
        if skin == "hd":
            view.putpixel((220*4, 59*4), (240, 230, 0))
        view.save(src / f"{skin}-main-right-4x.png")
    for suffix, width, k in [("retina150-3x", 826, 3), ("4x", 1100, 4)]:
        menu = Image.new("RGBA", (width, 116*k), "#204060")
        menu.save(src / f"hd-menu-list-idle-{suffix}.png")
        menu.putpixel((width-22*k-1, 51*k), (0, 0, 0, 255))
        menu.save(src / f"hd-menu-list-0-{suffix}.png")
        menu.putpixel((width-22*k-1, 51*k), (32, 64, 96, 255))
        menu.putpixel((width-22*k-1, 70*k), (0, 0, 0, 255))
        menu.putpixel((width-45*k, 70*k), (32, 64, 96, 127))
        menu.save(src / f"hd-menu-list-1-{suffix}.png")
    with redirect_stdout(StringIO()):
        review_controls(src, src)
    rows = (src / "controls.md").read_text().splitlines()
    for suffix in ("retina150-3x", "4x"):
        assert f"- list row 1 · {suffix} · inside row" in rows
        assert f"- list row 2 · {suffix} · REVIEW outside row" in rows
        assert f"- list row 3 · {suffix} · UNTESTED" in rows
    assert "REVIEW missing HD change" in next(r for r in rows if r.startswith("| EQ |"))
    assert "REVIEW neighbour changed" in next(r for r in rows if r.startswith("| EQ held off |"))
    assert "both change" in next(r for r in rows if r.startswith("| PL |"))
    assert any("MONOSTER" in r and "REVIEW missing HD change" in r for r in rows)
    assert "UNTESTED" in next(r for r in rows if r.startswith("| AUTO |"))
print("EQ grid, PREAMP, MONOSTER, adjacent toggles and missing snapshots passed.")
