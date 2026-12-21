"""Exercise HD seams and pressed patches without any local skin files."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
import sys
from unittest.mock import patch

from PIL import Image

from review_frames import frame_groups, measure_frame, review_alpha, review_frames
from verify_hd_skin import check_regions, region_paths

script = Path(__file__).with_name("seam_check.py")
with TemporaryDirectory() as tmp:
    src = Path(tmp)
    sheet = Image.new("RGBA", (234*4, 119*4), "#333333")
    sheet.paste("#00c6ff", (148*4, 42*4, 157*4, 51*4))
    sheet.putpixel((148*4+1, 42*4+1), (0, 148, 190, 255))
    sheet.putpixel((17, 16), (51, 51, 51, 16))
    sheet.save(src / "MB.png")
    with patch.object(sys, "argv", [str(script), tmp, "4", tmp]), redirect_stdout(StringIO()):
        helpers = runpy.run_path(str(script))
        Window = helpers["Window"]
    gen = helpers["gen"](337, 161, sheet)
    gen.img.putpixel((8, (161-38)*4), (222, 51, 51, 255))
    assert (2, 161-38) not in gen.steps()
    assert (2, 161-38) in gen.transitions
    with Image.open(src / "mb-states.png") as pair:
        x, y = (275*2-11)*4, 3*4
        assert pair.getpixel((x, y)) == pair.getpixel((x-275*4, y))
        assert pair.getpixel((x+1, y+1)) == (0, 148, 190, 255)
    with Image.open(src / "mb-337x161-joins.png") as marked:
        assert marked.getpixel((17, 16)) == (0, 255, 102, 255)
        assert marked.getpixel((18, 16)) == (51, 51, 51, 255)
    with Image.open(src / "mb-337x161.png") as clean:
        assert clean.getpixel((17, 16))[3] == 16

    ramp = Image.new("RGBA", (32, 32))
    for x in range(32):
        for y in range(32):
            ramp.putpixel((x, y), (x*4, y*4, 80, 255))
    win = Window(ramp, 8, 8)
    for x in (0, 4):
        for y in (0, 4):
            win.put(x, y, 4, 4, x, y)
    assert not win.steps()
    win.img.putpixel((16, 0), (64, 0, 80, 0))
    win.img.putpixel((1, 15), (4, 60, 130, 255))
    assert win.steps() == {(4, 0), (0, 4)}
    for x in range(16, 32):
        win.img.putpixel((x, 31), (x*4+24, 124, 80, 255))
    assert win.steps() == {(4, 0), (0, 4), (4, 7)}
print("Smooth ramp, shifted ramp, alpha gap, hairline and pressed colour key passed.")

for k, (w, h) in [(3, (1012, 484)), (4, (1348, 644))]:
    frame = Image.new("RGBA", (w, h), "#444444")
    frame.paste(0, (11*k, 20*k, w-8*k, h-14*k))
    assert measure_frame(frame, "gen", k) == (0, (0, 0, 0), (0, 0, 0), (0, 0, 0))
    frame.putpixel((w-12*k, 7*k), (68, 68, 68, 254))
    frame.putpixel((2, h-38*k), (68, 18, 68, 255))
    frame.putpixel((w-1, h-14*k), (120, 68, 68, 255))
    frame.paste("#888888", (0, h-3*k, w, h))
    gaps, left, right, foot = measure_frame(frame, "gen", k)
    assert gaps == 1 and left == (50, 2, h-38*k) and right == (52, w-1, h-14*k)
    assert foot[0] == 68 and foot[2] == h-3*k

assert sum(len(names) for *_, names in frame_groups()) == 396
with TemporaryDirectory() as tmp:
    src = Path(tmp)
    frame = Image.new("RGBA", (1728, 436), "#232323")
    frame.putpixel((0, 0), (0, 0, 0, 0))
    for skin in ("classic", "hd"):
        frame.save(src / f"{skin}-dim-playlist-575-retina150-3x.png")
    with redirect_stdout(StringIO()):
        review_frames(src, src)
    assert "1 frame pairs, 1 REVIEW, 395 UNTESTED" in (src / "frames.md").read_text()
    with Image.open(src / "edges-dim-playlist-575-retina150-3x.png") as strip:
        assert strip.getpixel((0, 0)) == (0, 255, 102)
        assert strip.getpixel((2*28*3+4, 0)) == (32, 36, 44)
print("Retina dimensions, corners, GEN end pieces, lower bevel and missing captures passed.")

path = b"NumPoints=3,3\r\nPointList=0,0,20,0,20,14\r\nPointList=0,0 0,14 20,14 ; two triangles"
region = region_paths(b"[EqualizerWindowShade]\r\n" + path)
assert region == region_paths(b"[EqualizerWS]\n" + path)
assert region != region_paths(b"[EqualizerWS]\n" + path.replace(b"0,14 20,14", b"20,14 0,14"))
single = b"[Equalizer]\n" + path
legacy = single + b"\n" + single
with redirect_stdout(StringIO()) as log:
    assert not check_regions(legacy, legacy) and "REVIEW" in log.getvalue()
    assert check_regions(single, legacy)
    assert check_regions(single, b"")
try:
    region_paths(b"[WindowShade]\n" + path.replace(b"3,3", b"3,4"))
except ValueError:
    pass
else:
    raise AssertionError("Truncated second polygon was accepted")

with TemporaryDirectory() as tmp:
    src = Path(tmp)
    (src / "hosted").mkdir()
    shade = Image.new("RGBA", (826, 42), "#997755")
    shade.paste(0, (5, 0, 16, 6))
    library = Image.new("RGBA", (1576, 1218), "#405468")
    # Both skins leaked inside the content well, one column before the right rail.
    library.putpixel((1551, 60), (64, 84, 104, 254))
    assert measure_frame(library, "gen", 3)[0] == 0
    for skin in ("classic", "hd"):
        shade.save(src / f"{skin}-main-shade-retina150-3x.png")
        shade.save(src / f"{skin}-eq-shade-retina150-3x.png")
        library.save(src / "hosted" / f"{skin}-library-empty-525-150-2x.png")
    shade.putpixel((5, 0), (99, 77, 55, 255))
    shade.putpixel((18, 1), (99, 77, 55, 0))
    shade.save(src / "hd-eq-shade-retina150-3x.png")
    with redirect_stdout(StringIO()):
        review_alpha(src, src)
    report = (src / "alpha.md").read_text()
    assert "3 alpha pairs, 2 REVIEW" in report and "UNTESTED | dim-eq-" in report
    assert "| OK | [main-shade-" in report and "(1551, 60, 1552, 61)" in report
    with Image.open(src / "alpha-eq-shade-retina150-3x.png") as marked:
        assert marked.getpixel((5, 0)) == (0, 255, 255)
        assert marked.getpixel((18, 1)) == (255, 0, 0)
print("Compound regions, shifted shade cutouts and shared one-pixel library leaks passed.")
