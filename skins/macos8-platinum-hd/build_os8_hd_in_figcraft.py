#!/usr/bin/env python3
"""OS8 AMP Remaster HD: OS8 AMP v1.5 (DeeLight, after The Mad Yeti's OS8 AMP) in Mac OS 8 Platinum, as FigCraft vectors.

Built by build.py (python3 build.py <stage> macos8-platinum-hd): build_sheets(decoded) returns the sheets and the
preview. Lettering that the classic has is carried over pixel for pixel from its own sheets (ink); new lettering is
set in the skin's own pixel fonts (TEXT.bmp and the title capitals)."""
import re
from pathlib import Path

from PIL import Image

CLASSIC = None  # decoded classic sheets (<NAME>_decoded.png), set by build_sheets


# ---------------------------------------------------------------------------
# Helpers & Authentic Mac OS 8 Platinum Primitives
# ---------------------------------------------------------------------------

def hline(x, y, w, stroke, sw=1.0, opacity=1.0):
    op = f' opacity="{opacity}"' if opacity < 1.0 else ""
    return f'<line x1="{x:.2f}" y1="{y + sw/2:.2f}" x2="{x + w:.2f}" y2="{y + sw/2:.2f}" stroke="{stroke}" stroke-width="{sw}"{op}/>'


def vline(x, y, h, stroke, sw=1.0, opacity=1.0):
    op = f' opacity="{opacity}"' if opacity < 1.0 else ""
    return f'<line x1="{x + sw/2:.2f}" y1="{y:.2f}" x2="{x + sw/2:.2f}" y2="{y + h:.2f}" stroke="{stroke}" stroke-width="{sw}"{op}/>'


def build_defs():
    return """
  <defs>
    <!-- Authentic Mac OS 8 Platinum button surface -->
    <linearGradient id="platBtn" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f4f4f4"/>
      <stop offset="50%" stop-color="#dedede"/>
      <stop offset="100%" stop-color="#c6c6c6"/>
    </linearGradient>
    <linearGradient id="platBtnDown" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a8a8a8"/>
      <stop offset="50%" stop-color="#c4c4c4"/>
      <stop offset="100%" stop-color="#d8d8d8"/>
    </linearGradient>

    <!-- Classic OS 8 Platinum radio circle gradient -->
    <linearGradient id="radioOff" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="55%" stop-color="#e0e0e0"/>
      <stop offset="100%" stop-color="#a4a4a4"/>
    </linearGradient>
    <linearGradient id="radioOn" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#888888"/>
      <stop offset="55%" stop-color="#c8c8c8"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>

    <!-- Authentic Mac OS 8 Lavender/Periwinkle scrollbar thumb -->
    <linearGradient id="lavThumb" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#c8c8ff"/>
      <stop offset="45%" stop-color="#9d9dff"/>
      <stop offset="100%" stop-color="#7676e0"/>
    </linearGradient>
    <linearGradient id="lavThumbDown" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6e6ed4"/>
      <stop offset="50%" stop-color="#8b8bf2"/>
      <stop offset="100%" stop-color="#b4b4ff"/>
    </linearGradient>

    <!-- Periwinkle LCD digits & icon 3D metallic fill -->
    <linearGradient id="numsLavGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9ca2ff"/>
      <stop offset="45%" stop-color="#6e74e4"/>
      <stop offset="100%" stop-color="#484cb8"/>
    </linearGradient>
    <linearGradient id="cbtnGlyphGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#adadad"/>
      <stop offset="50%" stop-color="#808080"/>
      <stop offset="100%" stop-color="#646464"/>
    </linearGradient>
    <linearGradient id="eqSlotWell" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#6e6e6e"/>
      <stop offset="45%" stop-color="#989898"/>
      <stop offset="100%" stop-color="#b2b2b2"/>
    </linearGradient>

    <!-- Classic 6-stripe Rainbow Apple gradient (for crisp vector Apple logo!) -->
    <linearGradient id="rainbowApple" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#61bb46"/>
      <stop offset="28%" stop-color="#61bb46"/>
      <stop offset="28.1%" stop-color="#fdb827"/>
      <stop offset="44%" stop-color="#fdb827"/>
      <stop offset="44.1%" stop-color="#f5821f"/>
      <stop offset="58%" stop-color="#f5821f"/>
      <stop offset="58.1%" stop-color="#e03a3e"/>
      <stop offset="72%" stop-color="#e03a3e"/>
      <stop offset="72.1%" stop-color="#963d97"/>
      <stop offset="86%" stop-color="#963d97"/>
      <stop offset="86.1%" stop-color="#009ddc"/>
      <stop offset="100%" stop-color="#009ddc"/>
    </linearGradient>
    <!-- Title-bar box centres: dark top-left to light bottom-right, as the classic's boxes -->
    <linearGradient id="winBox" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#9e9e9e"/>
      <stop offset="100%" stop-color="#f1f1f1"/>
    </linearGradient>
    <linearGradient id="winBoxDown" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#bebebe"/>
      <stop offset="100%" stop-color="#6b6b6b"/>
    </linearGradient>
  </defs>
"""


def svg_wrap(w, h, body, bg=None):
    bg_el = f'  <rect x="0" y="0" width="{w}" height="{h}" fill="{bg}"/>\n' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n{build_defs()}\n{bg_el}{body}\n</svg>\n'


CLASSIC_KEY = (20, 100, 200)  # the classic sheets' transparent colour


def classic_sheet(name):
    decoded = CLASSIC / f"{name}_decoded.png"
    if not decoded.exists():  # sheets the audit doesn't decode: the classic's own BMP next to _decoded
        decoded, = (f for f in CLASSIC.parent.iterdir() if f.name.lower() == f"{name.lower()}.bmp")
    return Image.open(decoded).convert("RGB")


def classic_copy(sheet, box, dx=0, dy=0):
    """The classic's pixels inside box, all but the transparent colour"""
    return ink(sheet, box, lambda p: p != CLASSIC_KEY, dx=dx, dy=dy)


def pixel_paths(pixels, fill=None):
    """Pixel squares {(x, y): colour} as one path per colour, run by run on the 1x grid, so they stay crisp at 4x"""
    by_colour = {}
    for xy, colour in pixels.items():
        by_colour.setdefault(fill or colour, set()).add(xy)
    out = []
    for colour, points in by_colour.items():
        d = []
        for y in sorted({y for _, y in points}):
            xs = sorted(x for x, row in points if row == y)
            start = end = xs[0]
            for x in xs[1:] + [None]:
                if x == end + 1:
                    end = x
                    continue
                d.append(f"M{start} {y}h{end - start + 1}v1h-{end - start + 1}z")
                start = end = x
        out.append(f'<path d="{"".join(d)}" fill="{colour}"/>')
    return "".join(out)


def ink(sheet, box, keep, fill=None, dx=0, dy=0):
    """The classic's own lettering inside box (x0, y0, x1, y1) of sheet: the pixels keep() accepts, at the same place
    (moved by dx, dy), in their own colour or in fill"""
    im = classic_sheet(sheet)
    x0, y0, x1, y1 = box
    return pixel_paths({(x + dx, y + dy): "#%02x%02x%02x" % im.getpixel((x, y))
                        for y in range(y0, y1) for x in range(x0, x1) if keep(im.getpixel((x, y)))}, fill)


def dark(p):
    return sum(p) < 270


def ink_and_shade(p):
    """Lettering with its grey edge pixels, on the light Platinum face"""
    return sum(p) < 500


def not_face(p):
    """Anything that isn't the #cccccc title face: pinstripes, lettering, its grey edges"""
    return abs(sum(p) - 612) > 30


def lilac(p):
    return p[2] > 100 and p[2] > p[0] + 40


# Bold title capitals, 7 rows: '#' ink, '+' its grey edge. Taken from the classic's EQUALIZER, PLAYLIST and
# OS8 AMP lettering; B C F J K V W X aren't in the classic and are drawn the same way.
BOLD = {
    "A": ["+##+.", "#+.#+", "#+.#+", "####+", "#+.#+", "#+.#+", "#+.#+"],
    "B": ["###+.", "#+.#+", "#+.#+", "####.", "#+.#+", "#+.#+", "####."],
    "C": ["+##+.", "#+.#+", "#+...", "#+...", "#+...", "#+.#+", "+##+."],
    "D": ["###+.", "#+.#+", "#+.#+", "#+.#+", "#+.#+", "#+.#+", "###+."],
    "E": ["###+", "#+..", "#+..", "##+.", "#+..", "#+..", "###+"],
    "F": ["###+", "#+..", "#+..", "##+.", "#+..", "#+..", "#+.."],
    "G": ["+##+.", "#+.#+", "#+...", "#+##+", "#+.#+", "#+.#+", "+###."],
    "H": ["#+.#+", "#+.#+", "#+.#+", "####+", "#+.#+", "#+.#+", "#+.#+"],
    "I": ["#+"] * 7,
    "J": ["...#+", "...#+", "...#+", "...#+", "...#+", "#+.#+", "+##+."],
    "K": ["#+.#+", "#+.#+", "#+#+.", "##+..", "#+#+.", "#+.#+", "#+.#+"],
    "L": ["#+.."] * 6 + ["###+"],
    "M": ["#+...#+", "##+.##+", "#+##+#+", "#+.+.#+", "#+...#+", "#+...#+", "#+...#+"],
    "N": ["#+..#+", "##+.#+", "#+#+#+", "#+.##+", "#+..#+", "#+..#+", "#+..#+"],
    "O": ["+##+.", "#+.#+", "#+.#+", "#+.#+", "#+.#+", "#+.#+", "+##+."],
    "P": ["###+.", "#+.#+", "#+.#+", "###+.", "#+...", "#+...", "#+..."],
    "Q": ["+##+.", "#+.#+", "#+.#+", "#+.#+", "#+.#+", "#+##+", "+##+#"],  # the classic's tail hangs below 7 rows
    "R": ["###+.", "#+.#+", "#+.#+", "####.", "#+.#+", "#+.#+", "#+.#+"],
    "S": ["+##+.", "#+.#+", "#+...", "+##+.", "...#+", "#+.#+", "+##+."],
    "T": ["+###+", ".+#+.", ".+#+.", ".+#+.", ".+#+.", ".+#+.", ".+#+."],
    "U": ["#+.#+", "#+.#+", "#+.#+", "#+.#+", "#+.#+", "#+.#+", "+###."],
    "V": ["#+.#+", "#+.#+", "#+.#+", "#+.#+", "#+.#+", "+#+#.", ".+#+."],
    "W": ["#+...#+", "#+...#+", "#+...#+", "#+.+.#+", "#+##+#+", "##+.##+", "#+...#+"],
    "X": ["#+.#+", "#+.#+", "+#+#.", ".##+.", "+#+#.", "#+.#+", "#+.#+"],
    "Y": ["#+.#+", "#+.#+", "#+.#+", "+###.", ".+#..", ".+#..", ".+#.."],
    "Z": ["####+", "...#+", "..+#.", ".+#+.", ".#+..", "+#...", "####+"],
    "8": ["+##+.", "#+.#+", "#+.#+", "+##+.", "#+.#+", "#+.#+", "+##+."],  # OS8 AMP's title
}
BOLD_INK = {"#": "#000000", "+": "#676767"}  # the classic title's ink and its commonest edge grey


def bold_width(text):
    return sum(len(BOLD[ch][0]) + 1 if ch in BOLD else 3 for ch in text) - 1


def bold_text(text, x, y):
    """Title capitals as crisp pixel paths, top-left at (x, y)"""
    px = {}
    for ch in text:
        glyph = BOLD.get(ch)
        assert glyph or ch == " ", f"No BOLD glyph for {ch!r}"
        if glyph is None:  # space
            x += 3
            continue
        for r, row in enumerate(glyph):
            for c, v in enumerate(row):
                if v in BOLD_INK:
                    px[(x + c, y + r)] = BOLD_INK[v]
        x += len(glyph[0]) + 1
    return pixel_paths(px)


SMALL_ROWS = ['ABCDEFGHIJKLMNOPQRSTUVWXYZ"@', "0123456789"]  # TEXT.bmp layout, 5x6 cells


def small_text(text, x, y, fill="#000000"):
    """The skin's own TEXT.bmp letters (4x6, lilac in the classic) as pixel paths in fill, top-left at (x, y)"""
    sheet = classic_sheet("TEXT")
    px = {}
    for ch in text.upper():
        row = next(i for i, chars in enumerate(SMALL_ROWS) if ch in chars)
        sx, sy = SMALL_ROWS[row].index(ch) * 5, row * 6
        px.update({(x + c, y + r): fill for r in range(6) for c in range(4) if lilac(sheet.getpixel((sx + c, sy + r)))})
        x += 5
    return pixel_paths(px)


OS8_K, OS8_W, OS8_F, OS8_S, OS8_D, OS8_B = "#000000", "#ffffff", "#cccccc", "#999999", "#888888", "#dedede"
# The playlist's scroll groove (5 px right of the list), rows 17..19 are its rounded top, then the plain groove
OS8_GROOVE = {17: ["#cacaca", "#a4a4a4", "#a4a4a4", "#a4a4a4", "#cacaca", "#cacaca"],
              18: ["#a4a4a4", "#808080", OS8_K, OS8_K, "#808080", "#cacaca"],
              19: ["#a4a4a4", OS8_K, "#808080", "#808080", OS8_K, OS8_W]}
OS8_GROOVE_BODY = ["#a4a4a4", OS8_K, OS8_S, OS8_S, OS8_K, OS8_W]


def os8_px(x, y, W, H, wells=(), grow=0, groove=False):
    """Colour of pixel (x, y) of a W x H Platinum window, measured on the classic OS8 AMP playlist: outer black line,
    white and grey bevel, the face band (title in rows 2..11), an engraved line, the inner black line, its bevel and
    the body. wells: black areas (left, top, right, bottom insets[, shadow]) with an engraved edge; grow: size of
    the grow box in the bottom-right corner; groove: the playlist's scroll groove. Every frame piece of a sheet is
    cut from one such window, so the pieces meet wherever MacAmp puts them."""
    r, b = W - 1 - x, H - 1 - y
    if min(x, y, r, b) == 0:
        return OS8_K
    if x == 1 or y == 1:
        return OS8_F if r == 1 or b == 1 else OS8_W
    if r == 1 or b == 1:
        return OS8_S
    for well in wells:
        left, top, right, bottom = well[:4]
        x1, y1 = W - 1 - right, H - 1 - bottom
        if left <= x <= x1 and top <= y <= y1:
            return OS8_K
        if left - 1 <= x <= x1 + 1 and top - 1 <= y <= y1 + 1:
            if (x == left - 1 and y == y1 + 1) or (y == top - 1 and x == x1 + 1):
                return OS8_B
            return (well[4] if len(well) > 4 else OS8_D) if x == left - 1 or y == top - 1 else OS8_W
    if x == 2 or r == 2 or b == 2 or y < 12:
        return OS8_F
    if grow and r <= grow and b <= grow:
        if (r == grow or b == grow) and r > 3 and b > 3:
            return OS8_K
        if r == grow - 1 or b == grow - 1 or ((r == grow or b == grow) and (r == 3 or b == 3)):
            return OS8_W
        d = r + b  # the grip's diagonal lines, as the classic's: white, grey, dark, grey
        return {1: "#777777", 3: OS8_W}.get(d % 4, "#cacaca") if grow - 5 <= d <= grow + 5 else OS8_F
    if x == 3 or y == 12:
        return OS8_F if r == 3 or b == 3 else OS8_S
    if r == 3 or b == 3:
        return OS8_W
    if x == 4 or y == 13 or r == 4 or b == 4:
        return OS8_K
    if grow and r <= grow + 1 and b <= grow + 1:
        return OS8_D
    if x == 5 or y == 14:
        return OS8_B if r == 5 or b == 5 else OS8_W
    if r == 5 or b == 5:
        return OS8_D
    if groove and 8 <= r <= 13 and 17 <= y <= H - 39:
        return OS8_GROOVE.get(y, OS8_GROOVE_BODY)[13 - r]
    return OS8_B


def os8_piece(sx, sy, w, h, wx, wy, **window):
    """The w x h piece of the window at (wx, wy), drawn at (sx, sy) of the sheet"""
    return pixel_paths({(sx + i, sy + j): os8_px(wx + i, wy + j, **window) for i in range(w) for j in range(h)})


def engraved_well(x0, y0, x1, y1, shadow=OS8_S):
    """A black area x0..x1, y0..y1 cut into the body: grey edge above and left, white below and right"""
    px = {(x, y): OS8_K for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
    px.update({(x, y0 - 1): shadow for x in range(x0 - 1, x1 + 1)})
    px.update({(x0 - 1, y): shadow for y in range(y0, y1 + 1)})
    px.update({(x, y1 + 1): OS8_W for x in range(x0, x1 + 2)})
    px.update({(x1 + 1, y): OS8_W for y in range(y0, y1 + 1)})
    px[(x1 + 1, y0 - 1)] = px[(x0 - 1, y1 + 1)] = OS8_B
    return pixel_paths(px)


def draw_rainbow_apple(x, y, pressed=False):
    """Iconic 6-stripe Rainbow Apple logo inside 9x9 titlebar box."""
    dy = 0.5 if pressed else 0.0
    return (
        f'<g transform="translate({x + 0.5:.1f}, {y + 0.3 + dy:.1f})">'
        # Leaf
        f'<path d="M 4.1,1.7 Q 4.3,0.4 5.5,0.2 Q 5.3,1.5 4.1,1.7 Z" fill="#61bb46"/>'
        # Classic bitten Apple silhouette
        f'<path d="M 4.0,2.3 C 2.9,1.8 1.5,2.2 1.1,3.5 C 0.6,5.0 1.4,7.5 2.6,8.2 C 3.2,8.5 3.6,8.0 4.2,8.0 '
        f'C 4.8,8.0 5.1,8.5 5.8,8.2 C 6.6,7.8 7.2,6.7 7.4,6.1 C 6.2,5.6 6.0,4.0 7.1,3.3 '
        f'C 6.5,2.3 5.4,1.9 4.5,2.2 Z" fill="url(#rainbowApple)"/>'
        f'</g>'
    )


def draw_os8_winbox(x, y, kind="close", pressed=False, engraved=False):
    """The classic's 9x9 title-bar box on the pixel grid: an 8x8 black square at (x, y) with a white edge right
    and below, a bevelled centre and the zoom or shade mark; engraved adds the grey cut in the title bar around it."""
    px = {}
    if engraved:
        px.update({(x - 1, y + i): OS8_D for i in range(-1, 8)})
        px.update({(x + i, y - 1): OS8_D for i in range(8)})
        px[(x + 8, y - 1)] = px[(x - 1, y + 8)] = OS8_F
    px.update({(x + 8, y + i): OS8_W for i in range(9)})
    px.update({(x + i, y + 8): OS8_W for i in range(8)})
    px.update({(x + i, y + j): OS8_K for i in range(8) for j in range(8) if i in (0, 7) or j in (0, 7)})
    lit, dim = ("#555555", "#999999") if pressed else (OS8_F, OS8_D)
    px.update({(x + 1 + i, y + 1): lit for i in range(6)})
    px.update({(x + 1, y + 1 + i): lit for i in range(6)})
    px.update({(x + 6, y + 1 + i): dim for i in range(1, 6)})
    px.update({(x + 1 + i, y + 6): dim for i in range(1, 6)})
    px[(x + 1, y + 1)] = "#555555" if pressed else OS8_W
    if kind == "shade":
        px.update({(x + 1 + i, y + j): OS8_K for i in range(6) for j in (2, 4)})
    elif kind == "zoom":
        px.update({(x + 4, y + j): OS8_K for j in range(1, 5)})
        px.update({(x + i, y + 4): OS8_K for i in range(1, 5)})
    centre = f'<rect x="{x + 2}" y="{y + 2}" width="4" height="4" fill="url(#{"winBoxDown" if pressed else "winBox"})"/>'
    return centre + pixel_paths(px)


def draw_pinstripes(x, y, w, active=True):
    """Classic Mac OS 8 Platinum horizontal pinstripes (5 crisp alternating white/grey lines)."""
    if not active:
        return ""
    top = int(y) + 1  # callers pass the bar top + 2.5
    white = "".join(f"M{x} {top + 2 * i}h{w}v1h-{w}z" for i in range(4))
    grey = "".join(f"M{x} {top + 1 + 2 * i}h{w}v1h-{w}z" for i in range(4))
    return f'<path d="{white}" fill="#ffffff"/><path d="{grey}" fill="#737375"/>'


def band_title(sheet, x0, x1, lx0, lx1, y, title):
    """The classic's pinstripes from x0 to x1 without its title at lx0..lx1, and the title in BOLD centred there:
    the classic's letters carry a dozen greys of smoothing that blur at 200%, BOLD has one grey edge like GEN's"""
    return (ink(sheet, (x0, y + 2, lx0 - 2, y + 12), not_face) + ink(sheet, (lx1 + 2, y + 2, x1, y + 12), not_face)
            + bold_text(title, (lx0 + lx1 - bold_width(title)) // 2, y + 3))


def draw_os8_titlebar(x, y, w=275, h=14, title="OS8 AMP", active=True,
                      has_min=True, has_shade=True, has_close=True, band=None, window_h=116):
    """Classic Mac OS 8 Platinum titlebar with Rainbow Apple, 5 pinstripes, Charcoal title, OS8 boxes."""
    # Rows 0..13 of the window (or a whole 14 px shade bar): its bottom is the engraved line and the inner black
    # line, set in from the edges as on the playlist, so the body below continues the same bevel
    parts = [
        os8_piece(x, y, w, h, 0, 0, W=w, H=window_h),
        draw_rainbow_apple(x + 5.5, y + 2.5),
    ]
    if band and len(band) == 5:  # (sheet, x0, x1, lx0, lx1): the classic's pinstripes, the title set in BOLD over
        parts.append(band_title(*band, y, title))  # its letters at lx0..lx1 (the classic's are soft-edged)
    elif band:  # (sheet, x0, x1): the classic's pinstripes and lettering between the apple and the boxes, as they are
        sheet, x0, x1 = band
        parts.append(ink(sheet, (x0, y + 2, x1, y + 12), not_face))
    elif title:  # windows the classic doesn't have: pinstripes flanking a centered title
        tw = bold_width(title) + 22  # the title and an 11 px gap to the stripes on each side, as in the classic
        cx = x + w / 2.0
        lx1 = x + 17.0
        lw = max(8.0, cx - tw / 2.0 - lx1)
        rx1 = cx + tw / 2.0
        right_edge = x + w - (33.0 if has_min else (23.0 if has_shade else 13.0))
        rw = max(8.0, right_edge - rx1)
        parts.append(draw_pinstripes(lx1, y + 2.5, lw, active=active))
        parts.append(draw_pinstripes(rx1, y + 2.5, rw, active=active))
        parts.append(bold_text(title, int(cx - tw / 2.0) + 11, y + 3))

    if has_min:
        parts.append(draw_os8_winbox(x + w - 31, y + 3, "zoom", engraved=True))
    if has_shade:
        parts.append(draw_os8_winbox(x + w - 21, y + 3, "shade", engraved=True))
    if has_close:
        parts.append(draw_os8_winbox(x + w - 11, y + 3, "close", engraved=True))
    return "\n  ".join(parts)


def draw_plat_btn(x, y, w, h, pressed=False, r=2.6):
    """
    Authentic Mac OS 8 Platinum 3D rounded push button built strictly from nested concentric
    rounded rects (zero straight lines protruding over rounded corners!).
    """
    r_in = max(0.6, r - 0.6)
    r_face = max(0.5, r - 1.1)
    if pressed:
        return "\n  ".join([
            f'<rect x="{x + 0.35:.2f}" y="{y + 0.35:.2f}" width="{w - 0.7:.2f}" height="{h - 0.7:.2f}" rx="{r:.2f}" fill="#101014"/>',
            f'<rect x="{x + 0.95:.2f}" y="{y + 0.95:.2f}" width="{w - 1.9:.2f}" height="{h - 1.9:.2f}" rx="{r_in:.2f}" fill="#ececec"/>',
            f'<rect x="{x + 0.95:.2f}" y="{y + 0.95:.2f}" width="{w - 2.65:.2f}" height="{h - 2.65:.2f}" rx="{r_in:.2f}" fill="#666666"/>',
            f'<rect x="{x + 1.65:.2f}" y="{y + 1.65:.2f}" width="{w - 3.3:.2f}" height="{h - 3.3:.2f}" rx="{r_face:.2f}" fill="#9a9a9a"/>',
            f'<rect x="{x + 1.75:.2f}" y="{y + 1.75:.2f}" width="{w - 3.5:.2f}" height="{h - 3.5:.2f}" rx="{r_face:.2f}" fill="url(#platBtnDown)"/>',
        ])
    return "\n  ".join([
        # 1. Crisp outer rounded black contour
        f'<rect x="{x + 0.35:.2f}" y="{y + 0.35:.2f}" width="{w - 0.7:.2f}" height="{h - 0.7:.2f}" rx="{r:.2f}" fill="#101014"/>',
        # 2. Outer bottom-right metallic bevel (#747474)
        f'<rect x="{x + 0.95:.2f}" y="{y + 0.95:.2f}" width="{w - 1.9:.2f}" height="{h - 1.9:.2f}" rx="{r_in:.2f}" fill="#747474"/>',
        # 3. Crisp top-left white highlight (#ffffff), inset away from BR shadow
        f'<rect x="{x + 0.95:.2f}" y="{y + 0.95:.2f}" width="{w - 2.65:.2f}" height="{h - 2.65:.2f}" rx="{r_in:.2f}" fill="#ffffff"/>',
        # 4. Inner 2nd-step BR metallic cushion (#aeaeae)
        f'<rect x="{x + 1.65:.2f}" y="{y + 1.65:.2f}" width="{w - 2.9:.2f}" height="{h - 2.9:.2f}" rx="{r_face:.2f}" fill="#aeaeae"/>',
        # 5. Smooth Platinum main face
        f'<rect x="{x + 1.70:.2f}" y="{y + 1.70:.2f}" width="{w - 3.45:.2f}" height="{h - 3.45:.2f}" rx="{r_face:.2f}" fill="url(#platBtn)"/>',
    ])


def draw_os8_led(cx, cy, on=False):
    """Deeply recessed 3D Platinum LED well (#7a7a7a TL shadow, #ffffff BR lip, periwinkle/black core)."""
    core = "#6870e8" if on else "#0a0a10"
    parts = [
        f'<rect x="{cx - 1.95:.2f}" y="{cy - 1.95:.2f}" width="3.9" height="3.9" rx="0.2" fill="#ffffff"/>',
        f'<rect x="{cx - 1.95:.2f}" y="{cy - 1.95:.2f}" width="3.25" height="3.25" rx="0.2" fill="#7c7c7c"/>',
        f'<rect x="{cx - 1.30:.2f}" y="{cy - 1.30:.2f}" width="2.6" height="2.6" fill="{core}"/>',
    ]
    if on:
        parts.append(f'<rect x="{cx - 0.95:.2f}" y="{cy - 0.95:.2f}" width="1.05" height="1.05" fill="#aeb4ff" opacity="0.9"/>')
    return "\n  ".join(parts)


def draw_os8_tech_word(cx, cy, word, h=5.2, char_w=3.8, gap=1.3, col="#080810", sw=0.92):
    """
    Precision filled (zero-stroke) squared-techno vector glyphs for Mac OS 8 Winamp buttons
    (ON, AUTO, EQ, PL, PRESETS): mathematically aligned baselines, uniform stroke thickness,
    and clean 45-deg exterior corner chamfers!
    """
    total_w = len(word) * char_w + max(0, len(word) - 1) * gap
    x = cx - total_w / 2.0
    y = cy - h / 2.0
    t = sw
    c = 0.72
    parts = []
    for ch in word:
        w = char_w
        if ch == "O":
            parts.append(
                f'<path d="M {x+c:.2f},{y:.2f} L {x+w-c:.2f},{y:.2f} L {x+w:.2f},{y+c:.2f} L {x+w:.2f},{y+h-c:.2f} '
                f'L {x+w-c:.2f},{y+h:.2f} L {x+c:.2f},{y+h:.2f} L {x:.2f},{y+h-c:.2f} L {x:.2f},{y+c:.2f} Z '
                f'M {x+t:.2f},{y+t:.2f} L {x+t:.2f},{y+h-t:.2f} L {x+w-t:.2f},{y+h-t:.2f} L {x+w-t:.2f},{y+t:.2f} Z" '
                f'fill="{col}" fill-rule="evenodd"/>'
            )
        elif ch == "N":
            parts.append(
                f'<path d="M {x:.2f},{y:.2f} L {x+t*1.05:.2f},{y:.2f} L {x+w-t:.2f},{y+h-t*1.6:.2f} '
                f'L {x+w-t:.2f},{y:.2f} L {x+w:.2f},{y:.2f} L {x+w:.2f},{y+h:.2f} '
                f'L {x+w-t*1.05:.2f},{y+h:.2f} L {x+t:.2f},{y+t*1.6:.2f} L {x+t:.2f},{y+h:.2f} L {x:.2f},{y+h:.2f} Z" fill="{col}"/>'
            )
        elif ch == "A":
            my = y + h * 0.50
            parts.append(
                f'<path d="M {x+c:.2f},{y:.2f} L {x+w-c:.2f},{y:.2f} L {x+w:.2f},{y+c:.2f} L {x+w:.2f},{y+h:.2f} '
                f'L {x+w-t:.2f},{y+h:.2f} L {x+w-t:.2f},{my+t:.2f} L {x+t:.2f},{my+t:.2f} L {x+t:.2f},{y+h:.2f} '
                f'L {x:.2f},{y+h:.2f} L {x:.2f},{y+c:.2f} Z '
                f'M {x+t:.2f},{y+t:.2f} L {x+t:.2f},{my:.2f} L {x+w-t:.2f},{my:.2f} L {x+w-t:.2f},{y+t:.2f} Z" '
                f'fill="{col}" fill-rule="evenodd"/>'
            )
        elif ch == "U":
            parts.append(
                f'<path d="M {x:.2f},{y:.2f} L {x+t:.2f},{y:.2f} L {x+t:.2f},{y+h-t:.2f} '
                f'L {x+w-t:.2f},{y+h-t:.2f} L {x+w-t:.2f},{y:.2f} L {x+w:.2f},{y:.2f} '
                f'L {x+w:.2f},{y+h-c:.2f} L {x+w-c:.2f},{y+h:.2f} L {x+c:.2f},{y+h:.2f} L {x:.2f},{y+h-c:.2f} Z" fill="{col}"/>'
            )
        elif ch == "T":
            mx = x + w / 2.0
            parts.append(
                f'<path d="M {x-0.15:.2f},{y:.2f} L {x+w+0.15:.2f},{y:.2f} L {x+w+0.15:.2f},{y+t:.2f} '
                f'L {mx+t/2:.2f},{y+t:.2f} L {mx+t/2:.2f},{y+h:.2f} L {mx-t/2:.2f},{y+h:.2f} '
                f'L {mx-t/2:.2f},{y+t:.2f} L {x-0.15:.2f},{y+t:.2f} Z" fill="{col}"/>'
            )
        elif ch == "E":
            my = y + h * 0.50
            parts.append(
                f'<path d="M {x:.2f},{y:.2f} L {x+w:.2f},{y:.2f} L {x+w:.2f},{y+t:.2f} L {x+t:.2f},{y+t:.2f} '
                f'L {x+t:.2f},{my-t/2:.2f} L {x+w*0.82:.2f},{my-t/2:.2f} L {x+w*0.82:.2f},{my+t/2:.2f} '
                f'L {x+t:.2f},{my+t/2:.2f} L {x+t:.2f},{y+h-t:.2f} L {x+w:.2f},{y+h-t:.2f} L {x+w:.2f},{y+h:.2f} L {x:.2f},{y+h:.2f} Z" fill="{col}"/>'
            )
        elif ch == "Q":
            parts.append(
                f'<path d="M {x+c:.2f},{y:.2f} L {x+w-c:.2f},{y:.2f} L {x+w:.2f},{y+c:.2f} L {x+w:.2f},{y+h-c:.2f} '
                f'L {x+w-c:.2f},{y+h:.2f} L {x+c:.2f},{y+h:.2f} L {x:.2f},{y+h-c:.2f} L {x:.2f},{y+c:.2f} Z '
                f'M {x+t:.2f},{y+t:.2f} L {x+t:.2f},{y+h-t:.2f} L {x+w-t:.2f},{y+h-t:.2f} L {x+w-t:.2f},{y+t:.2f} Z" '
                f'fill="{col}" fill-rule="evenodd"/>'
            )
            parts.append(f'<polygon points="{x+w*0.52:.2f},{y+h*0.62:.2f} {x+w*0.72:.2f},{y+h*0.62:.2f} {x+w+0.35:.2f},{y+h+0.35:.2f} {x+w-0.35:.2f},{y+h+0.35:.2f}" fill="{col}"/>')
        elif ch == "P":
            my = y + h * 0.54
            parts.append(
                f'<path d="M {x:.2f},{y:.2f} L {x+w-c:.2f},{y:.2f} L {x+w:.2f},{y+c:.2f} L {x+w:.2f},{my-c:.2f} '
                f'L {x+w-c:.2f},{my:.2f} L {x+t:.2f},{my:.2f} L {x+t:.2f},{y+h:.2f} L {x:.2f},{y+h:.2f} Z '
                f'M {x+t:.2f},{y+t:.2f} L {x+t:.2f},{my-t:.2f} L {x+w-t:.2f},{my-t:.2f} L {x+w-t:.2f},{y+t:.2f} Z" '
                f'fill="{col}" fill-rule="evenodd"/>'
            )
        elif ch == "L":
            parts.append(
                f'<path d="M {x:.2f},{y:.2f} L {x+t:.2f},{y:.2f} L {x+t:.2f},{y+h-t:.2f} '
                f'L {x+w:.2f},{y+h-t:.2f} L {x+w:.2f},{y+h:.2f} L {x:.2f},{y+h:.2f} Z" fill="{col}"/>'
            )
        elif ch == "R":
            my = y + h * 0.54
            parts.append(
                f'<path d="M {x:.2f},{y:.2f} L {x+w-c:.2f},{y:.2f} L {x+w:.2f},{y+c:.2f} L {x+w:.2f},{my-c:.2f} '
                f'L {x+w-c:.2f},{my:.2f} L {x+w*0.65:.2f},{my:.2f} L {x+w:.2f},{y+h:.2f} L {x+w-t*1.1:.2f},{y+h:.2f} '
                f'L {x+w*0.46:.2f},{my:.2f} L {x+t:.2f},{my:.2f} L {x+t:.2f},{y+h:.2f} L {x:.2f},{y+h:.2f} Z '
                f'M {x+t:.2f},{y+t:.2f} L {x+t:.2f},{my-t:.2f} L {x+w-t:.2f},{my-t:.2f} L {x+w-t:.2f},{y+t:.2f} Z" '
                f'fill="{col}" fill-rule="evenodd"/>'
            )
        elif ch == "S":
            my = y + h * 0.50
            parts.append(
                f'<path d="M {x+c:.2f},{y:.2f} L {x+w-c:.2f},{y:.2f} L {x+w:.2f},{y+c:.2f} L {x+w:.2f},{y+t+0.2:.2f} '
                f'L {x+w-t:.2f},{y+t+0.2:.2f} L {x+w-t:.2f},{y+t:.2f} L {x+t:.2f},{y+t:.2f} L {x+t:.2f},{my-t/2:.2f} '
                f'L {x+w-c:.2f},{my-t/2:.2f} L {x+w:.2f},{my+t/2:.2f} L {x+w:.2f},{y+h-c:.2f} L {x+w-c:.2f},{y+h:.2f} '
                f'L {x+c:.2f},{y+h:.2f} L {x:.2f},{y+h-c:.2f} L {x:.2f},{y+h-t-0.2:.2f} L {x+t:.2f},{y+h-t-0.2:.2f} '
                f'L {x+t:.2f},{y+h-t:.2f} L {x+w-t:.2f},{y+h-t:.2f} L {x+w-t:.2f},{my+t/2:.2f} L {x+c:.2f},{my+t/2:.2f} '
                f'L {x:.2f},{my-t/2:.2f} L {x:.2f},{y+c:.2f} Z" fill="{col}"/>'
            )
        x += w + gap
    return "\n  ".join(parts)


def draw_os8_capsule_pair(x, y, w1, w2, h, lbl1, lbl2, on1=False, on2=False, pr1=False, pr2=False):
    """
    Authentic unified Mac OS 8 Platinum double-pill capsule (ON | AUTO, EQ | PL)
    with concentric rounded bevels, inner-bounded center groove, recessed 3D LEDs, and filled techno glyphs!
    """
    w = w1 + w2
    parts = [draw_plat_btn(x, y, w, h, pressed=(pr1 and pr2), r=2.6)]
    if pr1 != pr2:
        px, pw = (x + 1.5, w1 - 2.0) if pr1 else (x + w1 + 0.5, w2 - 2.0)
        parts.append(f'<rect x="{px:.2f}" y="{y + 1.6:.2f}" width="{pw:.2f}" height="{h - 3.2:.2f}" rx="1.2" fill="url(#platBtnDown)"/>')
    # Engraved center divider groove strictly inside the inner face (y+1.8 .. y+h-2.0)
    gx = x + w1
    parts.append(vline(gx - 0.55, y + 1.8, h - 3.8, "#7c7c7c", sw=0.65))
    parts.append(vline(gx + 0.15, y + 1.8, h - 3.8, "#ffffff", sw=0.65))

    # Left half: LED + word
    dy1 = 0.45 if pr1 else 0.0
    parts.append(draw_os8_led(x + 6.2, y + h / 2.0 + dy1, on=on1))
    if lbl1:
        parts.append(draw_os8_tech_word(x + 6.2 + (w1 - 6.2) / 2.0 + 1.2, y + h / 2.0 + dy1, lbl1, h=5.0, char_w=3.5, gap=1.25))

    # Right half: LED + word
    dy2 = 0.45 if pr2 else 0.0
    parts.append(draw_os8_led(x + w1 + 5.6, y + h / 2.0 + dy2, on=on2))
    if lbl2:
        parts.append(draw_os8_tech_word(x + w1 + 5.6 + (w2 - 5.6) / 2.0 + 1.0, y + h / 2.0 + dy2, lbl2, h=5.0, char_w=3.4, gap=1.15))
    return "\n  ".join(parts)


def draw_lav_thumb(x, y, w, h, vertical=False, pressed=False):
    """Authentic Mac OS 8 Platinum Periwinkle/Lavender thumb with embossed grip grooves."""
    fill = "url(#lavThumbDown)" if pressed else "url(#lavThumb)"
    hi = "#5555b8" if pressed else "#e2e2ff"
    sh = "#d8d8ff" if pressed else "#5555b8"
    parts = [
        f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1.0}" height="{h - 1.0}" fill="{fill}" stroke="#0c0c20" stroke-width="0.9"/>',
        hline(x + 1.2, y + 1.2, w - 2.4, hi, sw=0.8),
        vline(x + 1.2, y + 1.2, h - 2.4, hi, sw=0.8),
        hline(x + 1.2, y + h - 1.9, w - 2.4, sh, sw=0.8),
        vline(x + w - 1.9, y + 1.2, h - 2.4, sh, sw=0.8),
    ]
    cx, cy = x + w / 2.0, y + h / 2.0
    if vertical:
        for dy in [-2.4, 0.0, 2.4]:
            parts.append(hline(x + 2.0, cy + dy - 0.3, w - 4.0, "#3a3a8c", sw=0.7))
            parts.append(hline(x + 2.0, cy + dy + 0.3, w - 4.0, "#e2e2ff", sw=0.6))
    else:
        for dx in [-2.2, 0.0, 2.2]:
            parts.append(vline(cx + dx - 0.3, y + 2.2, h - 4.4, "#3a3a8c", sw=0.7))
            parts.append(vline(cx + dx + 0.3, y + 2.2, h - 4.4, "#e2e2ff", sw=0.6))
    return "\n  ".join(parts)


def draw_os8_sunken_well(x, y, w, h, fill="#000000"):
    """The classic's recessed display on the pixel grid: grey edge at column x and row y, white at x + w and
    y + h, black between"""
    return engraved_well(x + 1, y + 1, x + w - 1, y + h - 1, shadow=OS8_D)


def draw_os8_clutter_glyph(cx, cy, ch, lit=False):
    """
    Custom 1:1 squared-techno vector glyphs for Mac OS 8 Clutterbar (O A I D V)
    with bevelled dark-blue corner accents matching the original os8 TITLEBAR.BMP!
    """
    main_c = "#a6acff" if lit else "#5c60cc"
    corner_c = "#565cc4" if lit else "#2b2e8a"
    x0 = cx - 2.3
    y0 = cy - 3.0
    if ch == "O":
        return "\n  ".join([
            f'<rect x="{x0:.2f}" y="{y0:.2f}" width="4.6" height="6.0" fill="none" stroke="{main_c}" stroke-width="1.1"/>',
            f'<rect x="{x0 - 0.5:.2f}" y="{y0 - 0.5:.2f}" width="1.1" height="1.1" fill="{corner_c}"/>',
            f'<rect x="{x0 + 4.0:.2f}" y="{y0 - 0.5:.2f}" width="1.1" height="1.1" fill="{corner_c}"/>',
            f'<rect x="{x0 - 0.5:.2f}" y="{y0 + 5.4:.2f}" width="1.1" height="1.1" fill="{corner_c}"/>',
            f'<rect x="{x0 + 4.0:.2f}" y="{y0 + 5.4:.2f}" width="1.1" height="1.1" fill="{corner_c}"/>',
        ])
    if ch == "A":
        return "\n  ".join([
            f'<path d="M {x0:.2f},{y0+6.4:.2f} L {x0:.2f},{y0:.2f} L {x0+4.6:.2f},{y0:.2f} L {x0+4.6:.2f},{y0+6.4:.2f} M {x0:.2f},{y0+3.0:.2f} L {x0+4.6:.2f},{y0+3.0:.2f}" fill="none" stroke="{main_c}" stroke-width="1.1"/>',
            f'<rect x="{x0 - 0.5:.2f}" y="{y0 - 0.5:.2f}" width="1.1" height="1.1" fill="{corner_c}"/>',
            f'<rect x="{x0 + 4.0:.2f}" y="{y0 - 0.5:.2f}" width="1.1" height="1.1" fill="{corner_c}"/>',
        ])
    if ch == "I":
        return "\n  ".join([
            f'<line x1="{cx - 1.9:.2f}" y1="{y0:.2f}" x2="{cx + 1.9:.2f}" y2="{y0:.2f}" stroke="{main_c}" stroke-width="1.15"/>',
            f'<line x1="{cx:.2f}" y1="{y0:.2f}" x2="{cx:.2f}" y2="{y0 + 6.0:.2f}" stroke="{main_c}" stroke-width="1.25"/>',
            f'<line x1="{cx - 1.9:.2f}" y1="{y0 + 6.0:.2f}" x2="{cx + 1.9:.2f}" y2="{y0 + 6.0:.2f}" stroke="{main_c}" stroke-width="1.15"/>',
        ])
    if ch == "D":
        d_main = "#c8ccff" if lit else main_c
        d_cor = "#6c70dc" if lit else corner_c
        return "\n  ".join([
            # Sharp straight left vertical bar + flat top/bottom bars + chamfered ONLY on top-right & bottom-right!
            f'<path d="M {x0-0.4:.2f},{y0-0.4:.2f} L {x0+3.2:.2f},{y0-0.4:.2f} L {x0+4.6:.2f},{y0+1.0:.2f} '
            f'L {x0+4.6:.2f},{y0+5.0:.2f} L {x0+3.2:.2f},{y0+6.4:.2f} L {x0-0.4:.2f},{y0+6.4:.2f} Z '
            f'M {x0+0.8:.2f},{y0+0.8:.2f} L {x0+0.8:.2f},{y0+5.2:.2f} L {x0+3.2:.2f},{y0+5.2:.2f} '
            f'L {x0+3.4:.2f},{y0+1.2:.2f} L {x0+3.2:.2f},{y0+0.8:.2f} Z" fill="{d_main}" fill-rule="evenodd"/>',
            f'<rect x="{x0 + 3.4:.2f}" y="{y0 - 0.4:.2f}" width="1.1" height="1.1" fill="{d_cor}"/>',
            f'<rect x="{x0 + 3.4:.2f}" y="{y0 + 5.3:.2f}" width="1.1" height="1.1" fill="{d_cor}"/>',
        ])
    if ch == "V":
        return "\n  ".join([
            f'<path d="M {x0:.2f},{y0-0.4:.2f} L {x0:.2f},{y0+5.0:.2f} L {cx:.2f},{y0+6.0:.2f} L {x0+4.6:.2f},{y0+5.0:.2f} L {x0+4.6:.2f},{y0-0.4:.2f}" fill="none" stroke="{main_c}" stroke-width="1.1" stroke-linejoin="miter"/>',
            f'<rect x="{x0 - 0.5:.2f}" y="{y0 + 4.8:.2f}" width="1.1" height="1.1" fill="{corner_c}"/>',
            f'<rect x="{x0 + 4.0:.2f}" y="{y0 + 4.8:.2f}" width="1.1" height="1.1" fill="{corner_c}"/>',
        ])
    return ""


def draw_happy_mac(x, y):
    """Iconic Mac OS 8 Finder 'Happy Mac' two-tone purple-blue smiling icon (17x15)."""
    return (
        f'<g transform="translate({x:.1f},{y:.1f})">'
        f'<rect x="0.5" y="1.5" width="15.0" height="11.5" fill="#7c7ce2" stroke="#080814" stroke-width="0.9"/>'
        # Right lighter lavender face half (classic Picasso split face!)
        f'<path d="M 8.5,1.8 L 15.2,1.8 L 15.2,12.7 L 9.5,12.7 Q 7.2,10.0 7.2,7.2 Q 7.2,4.2 8.5,1.8 Z" fill="#b4b4ff"/>'
        # Classic center nose profile line extending slightly above & below box
        f'<path d="M 9.6,0.2 Q 7.0,4.2 7.0,7.4 L 9.4,7.4 L 9.4,11.2 Q 9.6,13.6 11.4,14.8" fill="none" stroke="#080814" stroke-width="1.05" stroke-linecap="round"/>'
        # Two eyes & warm Finder smile
        f'<rect x="4.0" y="4.2" width="1.3" height="1.8" fill="#080814"/>'
        f'<rect x="11.0" y="4.2" width="1.3" height="1.8" fill="#080814"/>'
        f'<path d="M 4.0,9.5 Q 8.0,12.0 12.2,9.5" fill="none" stroke="#080814" stroke-width="1.0" stroke-linecap="round"/>'
        f'</g>'
    )


# ---------------------------------------------------------------------------
# 1. MAIN.PNG (275x116)
# ---------------------------------------------------------------------------

def build_main_svg():
    parts = [
        # The window's frame, measured on the classic: same model as the playlist, so it meets the title bar
        os8_piece(0, 0, 275, 116, 0, 0, W=275, H=116),

        # Clutterbar recessed well (10, 22, 8, 42)
        draw_os8_sunken_well(10, 22, 8, 42, "#000000"),

        # Left Black LCD Display (20, 22, 83, 42) — Time & Spectrum Analyzer
        draw_os8_sunken_well(20, 22, 83, 42, "#000000"),
        # Periwinkle colon & dotted bottom analyzer baseline
        '<rect x="72" y="29" width="3.5" height="2.2" fill="#6363ce"/>',
        '<rect x="72" y="34" width="3.5" height="2.2" fill="#6363ce"/>',
        '<line x1="23" y1="60.5" x2="101" y2="60.5" stroke="#4848a8" stroke-width="1.0" stroke-dasharray="1.0,2.0"/>',

        # Right Black LCD Display (110, 22, 156, 30) — Track Marquee, KBPS, KHZ, Monoster
        draw_os8_sunken_well(110, 22, 156, 30, "#000000"),
        ink("MAIN", (128, 42, 187, 51), lilac),

        # Full-width classic OS 8 Platinum horizontal slider trough (16, 74, 247, 5)
        '<rect x="16.5" y="74.5" width="246.0" height="4.2" rx="2.1" fill="#9a9a9a" stroke="#080810" stroke-width="1.0"/>',
        hline(18, 79.0, 243, "#ffffff", sw=0.9),

        # Iconic Finder Happy Mac smiling icon at bottom-right (248, 92)
        draw_happy_mac(248, 92),
    ]
    return svg_wrap(275, 116, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 2. TITLEBAR.PNG (344x87)
# ---------------------------------------------------------------------------

def build_titlebar_svg():
    parts = [
        # Top-left 9x9 buttons: Rainbow Apple menu, OS8 zoom/min, OS8 close, OS8 shade/unshade
        draw_rainbow_apple(0, 0, pressed=False),
        draw_rainbow_apple(0, 9, pressed=True),
        draw_os8_winbox(9, 0, "zoom", pressed=False),
        draw_os8_winbox(9, 9, "zoom", pressed=True),
        draw_os8_winbox(18, 0, "close", pressed=False),
        draw_os8_winbox(18, 9, "close", pressed=True),
        draw_os8_winbox(0, 18, "shade", pressed=False),
        draw_os8_winbox(9, 18, "shade", pressed=True),
        draw_os8_winbox(0, 27, "shade", pressed=False),
        draw_os8_winbox(9, 27, "shade", pressed=True),
        # Shade seekbar track (0,36,17,7) & 3 lavender thumbs (17..26,36,3,7)
        '<rect x="0" y="36" width="17" height="7" fill="#cccccc"/>',
        '<rect x="1.5" y="37.8" width="14.0" height="3.2" rx="1.6" fill="#9a9a9a" stroke="#080810" stroke-width="0.9"/>',
        *[f'<rect x="{tx}" y="36" width="3" height="7" fill="#9d9dff" stroke="#080810" stroke-width="0.6"/>' for tx in [17, 20, 23]],

        # Active (27, 0) & Inactive (27, 15) OS8 AMP Titlebars
        draw_os8_titlebar(27, 0, 275, 14, active=True, band=("TITLEBAR", 41, 269, 136, 176)),
        draw_os8_titlebar(27, 15, 275, 14, active=False, band=("TITLEBAR", 41, 269, 136, 176)),
    ]

    # Active (27, 29) & Inactive (27, 42) WindowShade Titlebars
    for sy, act in [(29, True), (42, False)]:
        parts.append(draw_os8_titlebar(27, sy, 275, 14, title="", active=act, window_h=14))
        parts.append(ink("TITLEBAR", (48, sy + 2, 90, sy + 12), not_face))
        # Black LCD wells for marquee, time, and mini-transport icons
        parts.append(f'<rect x="108" y="{sy + 2.5}" width="40" height="9" fill="#000000" stroke="#ffffff" stroke-width="0.6"/>')
        parts.append(f'<rect x="152.7" y="{sy + 2.5}" width="32.6" height="9" fill="#000000" stroke="#ffffff" stroke-width="0.6"/>')
        parts.append(f'<rect x="171" y="{sy + 5.0}" width="1.5" height="1.5" fill="#7c7ce8"/><rect x="171" y="{sy + 8.0}" width="1.5" height="1.5" fill="#7c7ce8"/>')
        parts.append(f'<rect x="195" y="{sy + 2.5}" width="57" height="9" fill="#000000" stroke="#ffffff" stroke-width="0.6"/>')
        # Periwinkle mini-transport icons
        iy = sy + 7.0
        parts.append(f'<path d="M 197.5,{iy-2.4} L 197.5,{iy+2.4} M 198.5,{iy} L 201.5,{iy-2.4} L 201.5,{iy+2.4} Z" fill="#7c7ce8" stroke="#7c7ce8" stroke-width="0.6"/>')
        parts.append(f'<path d="M 207.0,{iy-2.4} L 211.5,{iy} L 207.0,{iy+2.4} Z" fill="#7c7ce8"/>')
        parts.append(f'<rect x="216.0" y="{iy-2.2}" width="1.6" height="4.4" fill="#7c7ce8"/><rect x="218.6" y="{iy-2.2}" width="1.6" height="4.4" fill="#7c7ce8"/>')
        parts.append(f'<rect x="224.5" y="{iy-2.1}" width="4.4" height="4.4" fill="#7c7ce8"/>')
        parts.append(f'<path d="M 233.5,{iy-2.4} L 236.5,{iy} L 233.5,{iy+2.4} Z M 237.5,{iy-2.4} L 237.5,{iy+2.4}" fill="#7c7ce8" stroke="#7c7ce8" stroke-width="0.6"/>')
        parts.append(f'<path d="M 245.5,{iy-2.2} L 248.5,{iy+0.8} L 242.5,{iy+0.8} Z" fill="#7c7ce8"/><rect x="242.5" y="{iy+1.6}" width="6.0" height="1.0" fill="#7c7ce8"/>')
        parts.append(f'<rect x="254.5" y="{sy + 5.2}" width="14.5" height="3.2" rx="1.6" fill="#9a9a9a" stroke="#080810" stroke-width="0.8"/>')

    # Easter egg bars (y=57, y=72)
    # Easter-egg bars: the authors' title and their addresses, as the classic has them
    parts.append(draw_os8_titlebar(27, 57, 275, 14, active=True, band=("TITLEBAR", 41, 269)))
    parts.append(ink("TITLEBAR", (27, 72, 302, 87), lambda p: True))

    # Clutterbar (x=304..344, y=0..87): Black vertical strip with multi-step depth bevel & custom techno O A I D V
    def draw_clutter(cx, cy, lit_idx=-1, disabled=False):
        if disabled:
            return f'<rect x="{cx}" y="{cy}" width="8" height="43" fill="#dedede"/>'
        out = [
            f'<rect x="{cx}" y="{cy}" width="8" height="43" fill="#000000"/>',
            hline(cx, cy, 7.6, "#727272", sw=0.8),
            vline(cx, cy, 43, "#9c9c9c", sw=0.9),
            vline(cx + 0.55, cy, 43, "#545454", sw=0.55),
            vline(cx + 7.1, cy, 43, "#e4e4e4", sw=0.9),
            vline(cx + 7.55, cy, 43, "#ffffff", sw=0.6),
            hline(cx, cy + 42.3, 8, "#ffffff", sw=0.7),
        ]
        out.append(ink("TITLEBAR", (cx + 1, cy + 1, cx + 7, cy + 42), lambda p: p not in ((0, 0, 0), (255, 255, 255))))
        return "\n  ".join(out)

    parts.append(draw_clutter(304, 0, lit_idx=-1, disabled=False))
    parts.append(draw_clutter(312, 0, lit_idx=-1, disabled=True))
    for i in range(5):
        parts.append(draw_clutter(304 + i * 8, 44, lit_idx=i, disabled=False))

    return svg_wrap(344, 87, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 3. CBUTTONS.PNG (136x36) — Classic Mac OS 8 Platinum 3D Push Buttons!
# ---------------------------------------------------------------------------

# Transport glyphs as the classic draws them (sprite-local, normal row, x edges of the 1x grid):
# (outline polygon, inside polygon). The tips stay 2 px flat like the classic's.
TRI_RIGHT = lambda x: ([(x, 5), (x + 2, 5), (x + 5, 8), (x + 5, 10), (x + 2, 13), (x, 13)],
                       [(x + 1, 6), (x + 2, 6), (x + 4, 8), (x + 4, 10), (x + 2, 12), (x + 1, 12)])
TRI_LEFT = lambda x: ([(x + 5, 5), (x + 3, 5), (x, 8), (x, 10), (x + 3, 13), (x + 5, 13)],
                      [(x + 4, 6), (x + 3, 6), (x + 1, 8), (x + 1, 10), (x + 3, 12), (x + 4, 12)])
BOX = lambda x0, y0, x1, y1: ([(x0, y0), (x1, y0), (x1, y1), (x0, y1)],
                              [(x0 + 1, y0 + 1), (x1 - 1, y0 + 1), (x1 - 1, y1 - 1), (x0 + 1, y1 - 1)])
CB_GLYPHS = [  # (sprite x, normal y, pressed y, shapes)
    (0, 0, 18, [BOX(8, 5, 11, 13), TRI_LEFT(12)]),
    (23, 0, 18, [TRI_RIGHT(32)]),
    (46, 0, 18, [BOX(53, 5, 56, 13), BOX(59, 5, 62, 13)]),
    (69, 0, 18, [BOX(76, 5, 84, 13)]),
    (92, 0, 18, [TRI_RIGHT(98), BOX(104, 5, 107, 13)]),
    (114, 0, 16, [([(124, 4), (126, 4), (128, 6), (128, 8), (122, 8), (122, 6)],
                   [(124, 5), (126, 5), (127, 6), (127, 7), (123, 7), (123, 6)]), BOX(121, 9, 129, 12)]),
]


def poly(points, dx, dy, fill):
    d = " ".join(f"{x + dx},{y + dy}" for x, y in points)
    return f'<polygon points="{d}" fill="{fill}" stroke="{fill}" stroke-width="0.25" stroke-linejoin="round"/>'


def build_cbuttons_svg():
    """The classic's transport block pixel for pixel (one rounded block, bevelled seams, pressed segments), with the
    debossed glyphs redrawn: shadow above-left, light below-right, black outline, grey gradient inside"""
    parts = [classic_copy("CBUTTONS", (0, 0, 136, 36))]
    for row in (0, 1):
        for sx, y0, y1, shapes in CB_GLYPHS:
            dx, dy = (1, y1 + 1) if row else (0, y0)
            xs = [x for outline, _ in shapes for x, _ in outline]
            ys = [y for outline, _ in shapes for _, y in outline]
            # clear the classic's glyph with its shadow and light before drawing it again
            parts.append(f'<rect x="{min(xs) - 1 + dx}" y="{min(ys) - 1 + dy}" width="{max(xs) - min(xs) + 2}" '
                         f'height="{max(ys) - min(ys) + 2}" fill="#dedede"/>')
            parts += [poly(o, dx + 1, dy + 1, "#ffffff") for o, _ in shapes]
            parts += [poly(o, dx - 1, dy - 1, "#adadad") for o, _ in shapes]
            parts += [poly(o, dx, dy, "#000000") + poly(i, dx, dy, "url(#cbtnGlyphGrad)") for o, i in shapes]
    return svg_wrap(136, 36, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 4. SHUFREP.PNG (92x85) — Authentic Mac OS 8 Platinum Radio Buttons + EQ/PL!
# ---------------------------------------------------------------------------

def draw_os8_radio(cx, cy, on=False):
    if on:
        return "\n  ".join([
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.4" fill="#d8d8d8" stroke="#181818" stroke-width="0.95"/>',
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.3" fill="url(#radioOn)" stroke="#505050" stroke-width="0.5"/>',
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.8" fill="#080810"/>',
        ])
    return "\n  ".join([
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.4" fill="url(#radioOff)" stroke="#181818" stroke-width="0.95"/>',
        f'<circle cx="{cx - 1.3:.1f}" cy="{cy - 1.3:.1f}" r="2.0" fill="#ffffff" opacity="0.65"/>',
    ])


def build_shufrep_svg():
    parts = []
    # 4 rows of Repeat (0..28) & Shuffle (28..74): OFF (row 0), ON/pressed (rows 1,2,3)
    for idx, on in [(0, False), (1, True), (2, True), (3, True)]:
        ry = idx * 15
        parts.append(f'<rect x="0" y="{ry}" width="74" height="15" fill="#dedede"/>')
        # Repeat curved arrow + OS8 radio circle
        parts.append(f'<path d="M 4.4,{ry+7.2} A 2.5,2.5 0 1 1 8.6,{ry+9.0}" fill="none" stroke="#080810" stroke-width="1.1"/>')
        parts.append(f'<path d="M 8.4,{ry+7.0} L 10.6,{ry+9.2} L 7.8,{ry+10.0} Z" fill="#080810"/>')
        parts.append(draw_os8_radio(19.5, ry + 7.5, on=on))
        # SHUFFLE label + OS8 radio circle
        parts.append(ink("SHUFREP", (29, ry + 3, 60, ry + 12), ink_and_shade))
        parts.append(draw_os8_radio(66.5, ry + 7.5, on=on))

    # Bottom EQ (23x12) & PL (23x12): Unified Mac OS 8 Platinum capsule with recessed LEDs & techno lettering
    for row_idx, on in [(0, False), (1, True)]:
        by = 61 + row_idx * 12
        for col_idx, pr in [(0, False), (1, True)]:
            bx0 = col_idx * 46
            parts.append(draw_os8_capsule_pair(bx0, by, 23, 23, 12, "", "", on1=on, on2=on, pr1=pr, pr2=pr))
            parts.append(ink("SHUFREP", (bx0 + 9, by + 2, bx0 + 19, by + 10), ink_and_shade))
            parts.append(ink("SHUFREP", (bx0 + 31, by + 2, bx0 + 41, by + 10), ink_and_shade))

    return svg_wrap(92, 85, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 5. POSBAR (307x10), 6. VOLUME (68x433), 7. BALANCE (68x433)
# ---------------------------------------------------------------------------

def build_posbar_svg():
    parts = [
        '<rect x="0" y="0" width="248" height="10" fill="#dedede"/>',
        '<rect x="0.5" y="2.5" width="247.0" height="4.2" rx="2.1" fill="#9a9a9a" stroke="#080810" stroke-width="1.0"/>',
        hline(2, 7.2, 244, "#ffffff", sw=0.9),
        draw_lav_thumb(248, 0, 29, 10, vertical=True, pressed=False),
        draw_lav_thumb(278, 0, 29, 10, vertical=True, pressed=True),
    ]
    return svg_wrap(307, 10, "\n  ".join(parts))


def build_vol_or_bal_svg(is_balance=False):
    parts = []
    for i in range(28):
        fy = i * 15
        if is_balance:
            parts.append(f'<rect x="9" y="{fy}" width="38" height="13" fill="#dedede"/>')
            parts.append(f'<rect x="10.0" y="{fy + 4.2}" width="36.0" height="4.0" rx="2.0" fill="#9a9a9a" stroke="#080810" stroke-width="0.95"/>')
            parts.append(hline(11.5, fy + 8.6, 33.0, "#ffffff", sw=0.8))
        else:
            parts.append(f'<rect x="0" y="{fy}" width="68" height="13" fill="#dedede"/>')
            parts.append(f'<rect x="1.5" y="{fy + 4.2}" width="62.0" height="4.0" rx="2.0" fill="#9a9a9a" stroke="#080810" stroke-width="0.95"/>')
            parts.append(hline(3.0, fy + 8.6, 59.0, "#ffffff", sw=0.8))
    parts.append(draw_lav_thumb(0, 422, 14, 11, vertical=False, pressed=True))
    parts.append(draw_lav_thumb(15, 422, 14, 11, vertical=False, pressed=False))
    return svg_wrap(68, 433, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 8. MONOSTER (58x24), 9. PLAYPAUS (42x9), 10. NUMS_EX (108x13), 11. TEXT (155x18)
# ---------------------------------------------------------------------------

def build_monoster_svg():
    # The sprites end the info display as the classic's do: its white bottom edge in row 11, and stereo (drawn
    # at x 239) carries the display's white right edge and one column of the body after it
    parts = ['<rect x="0" y="0" width="58" height="24" fill="#000000"/>',
             pixel_paths({**{(x, y): OS8_W for x in range(58) for y in (11, 23)},
                          **{(27, y): OS8_W for y in range(24)}, **{(28, y): OS8_B for y in range(24)}})]
    # Glyphs in rows 1..8 like the classic's (1 px clear above, 2 above the white edge), clear of the sides too
    for row_idx, active in [(0, True), (1, False)]:
        cy = 5.0 + row_idx * 12.0
        outer_c = "#565cc4" if active else "#585858"
        mid_c = "#8a90ff" if active else "#888888"
        arc_c = "#6c72dc" if active else "#666666"

        def ring(cx):
            return (f'<circle cx="{cx}" cy="{cy}" r="2.6" fill="none" stroke="{outer_c}" stroke-width="1.2"/>'
                    f'<circle cx="{cx}" cy="{cy}" r="2.35" fill="none" stroke="{mid_c}" stroke-width="0.55"/>')

        def arc(x, bulge):
            return f"M {x},{cy - 2.6} Q {x + bulge},{cy} {x},{cy + 2.6} "  # as tall as the rings

        # STEREO (0..26, centre 13.5): twin rings and two sound arcs each side ((oo))
        parts.append(ring(11.7) + ring(15.3))
        parts.append(f'<path d="{arc(7.9, -1.3)}{arc(5.8, -1.3)}{arc(19.1, 1.3)}{arc(21.2, 1.3)}" fill="none" '
                     f'stroke="{arc_c}" stroke-width="1.1" stroke-linecap="round"/>')
        # MONO (29..55): one ring and one arc each side (o)
        parts.append(ring(43.0))
        parts.append(f'<path d="{arc(39.1, -1.3)}{arc(46.9, 1.3)}" fill="none" stroke="{arc_c}" stroke-width="1.1" '
                     f'stroke-linecap="round"/>')
    return svg_wrap(58, 24, "\n  ".join(parts))


def build_playpaus_svg():
    parts = [
        '<rect x="0" y="0" width="42" height="9" fill="#000000"/>',
        '<path d="M 2.5,1.0 L 8.2,4.5 L 2.5,8.0 Z" fill="url(#numsLavGrad)"/>',
        '<rect x="10.2" y="1.4" width="2.4" height="6.2" fill="url(#numsLavGrad)"/>',
        '<rect x="14.6" y="1.4" width="2.4" height="6.2" fill="url(#numsLavGrad)"/>',
        '<rect x="19.8" y="1.8" width="5.4" height="5.4" fill="url(#numsLavGrad)"/>',
        '<rect x="36.2" y="0.4" width="2.6" height="3.2" fill="#8288ff"/>',
        '<rect x="39.2" y="5.4" width="2.6" height="3.2" fill="#e02424"/>',
    ]
    return svg_wrap(42, 9, "\n  ".join(parts))


def draw_os8_digit(ox, oy, ch):
    """
    Custom 1:1 bold geometric vector paths traced from os8 NUMS_EX_decoded.png (9x13 per cell):
    Matches the thick rounded-rectangular periwinkle digits and diagonal slash inside '0'!
    """
    x, y = float(ox), float(oy)
    fill = "url(#numsLavGrad)"
    if ch == " ":
        return ""
    if ch == "-":
        return f'<rect x="{x + 1.4:.2f}" y="{y + 5.4:.2f}" width="6.2" height="1.9" rx="0.6" fill="{fill}"/>'
    if ch == "0":
        p = (
            f"M {x+2.4:.2f},{y+1.2:.2f} L {x+6.6:.2f},{y+1.2:.2f} Q {x+7.8:.2f},{y+1.2:.2f} {x+7.8:.2f},{y+2.5:.2f} "
            f"L {x+7.8:.2f},{y+10.5:.2f} Q {x+7.8:.2f},{y+11.8:.2f} {x+6.6:.2f},{y+11.8:.2f} "
            f"L {x+2.4:.2f},{y+11.8:.2f} Q {x+1.2:.2f},{y+11.8:.2f} {x+1.2:.2f},{y+10.5:.2f} "
            f"L {x+1.2:.2f},{y+2.5:.2f} Q {x+1.2:.2f},{y+1.2:.2f} {x+2.4:.2f},{y+1.2:.2f} Z "
            f"M {x+3.1:.2f},{y+2.9:.2f} L {x+3.1:.2f},{y+10.1:.2f} L {x+5.9:.2f},{y+10.1:.2f} L {x+5.9:.2f},{y+2.9:.2f} Z"
        )
        return "\n  ".join([
            f'<path d="{p}" fill="{fill}" fill-rule="evenodd"/>',
            f'<line x1="{x+2.5:.2f}" y1="{y+9.8:.2f}" x2="{x+6.5:.2f}" y2="{y+3.2:.2f}" stroke="#767ce8" stroke-width="1.25" stroke-linecap="round"/>',
        ])
    if ch == "1":
        return f'<path d="M {x+3.0:.2f},{y+2.4:.2f} L {x+4.8:.2f},{y+1.2:.2f} L {x+6.3:.2f},{y+1.2:.2f} L {x+6.3:.2f},{y+11.8:.2f} L {x+4.2:.2f},{y+11.8:.2f} L {x+4.2:.2f},{y+3.3:.2f} L {x+3.0:.2f},{y+3.8:.2f} Z" fill="{fill}"/>'
    if ch == "2":
        return (
            f'<path d="M {x+1.3:.2f},{y+2.6:.2f} Q {x+1.3:.2f},{y+1.2:.2f} {x+2.8:.2f},{y+1.2:.2f} '
            f'L {x+6.4:.2f},{y+1.2:.2f} Q {x+7.8:.2f},{y+1.2:.2f} {x+7.8:.2f},{y+2.7:.2f} '
            f'L {x+7.8:.2f},{y+5.8:.2f} Q {x+7.8:.2f},{y+7.2:.2f} {x+6.2:.2f},{y+7.2:.2f} '
            f'L {x+3.2:.2f},{y+7.2:.2f} L {x+3.2:.2f},{y+10.0:.2f} L {x+7.8:.2f},{y+10.0:.2f} '
            f'L {x+7.8:.2f},{y+11.8:.2f} L {x+1.2:.2f},{y+11.8:.2f} L {x+1.2:.2f},{y+6.8:.2f} '
            f'Q {x+1.2:.2f},{y+5.5:.2f} {x+2.8:.2f},{y+5.5:.2f} L {x+5.8:.2f},{y+5.5:.2f} '
            f'L {x+5.8:.2f},{y+2.9:.2f} L {x+1.3:.2f},{y+2.9:.2f} Z" fill="{fill}"/>'
        )
    if ch == "3":
        return (
            f'<path d="M {x+1.4:.2f},{y+1.2:.2f} L {x+6.5:.2f},{y+1.2:.2f} Q {x+7.8:.2f},{y+1.2:.2f} {x+7.8:.2f},{y+2.6:.2f} '
            f'L {x+7.8:.2f},{y+5.4:.2f} Q {x+7.8:.2f},{y+6.3:.2f} {x+6.7:.2f},{y+6.5:.2f} '
            f'Q {x+7.8:.2f},{y+6.7:.2f} {x+7.8:.2f},{y+7.7:.2f} L {x+7.8:.2f},{y+10.4:.2f} '
            f'Q {x+7.8:.2f},{y+11.8:.2f} {x+6.5:.2f},{y+11.8:.2f} L {x+1.4:.2f},{y+11.8:.2f} '
            f'L {x+1.4:.2f},{y+10.0:.2f} L {x+5.8:.2f},{y+10.0:.2f} L {x+5.8:.2f},{y+7.3:.2f} '
            f'L {x+2.8:.2f},{y+7.3:.2f} L {x+2.8:.2f},{y+5.7:.2f} L {x+5.8:.2f},{y+5.7:.2f} '
            f'L {x+5.8:.2f},{y+2.9:.2f} L {x+1.4:.2f},{y+2.9:.2f} Z" fill="{fill}"/>'
        )
    if ch == "4":
        return (
            f'<path d="M {x+1.2:.2f},{y+1.2:.2f} L {x+3.1:.2f},{y+1.2:.2f} L {x+3.1:.2f},{y+5.7:.2f} '
            f'L {x+5.9:.2f},{y+5.7:.2f} L {x+5.9:.2f},{y+1.2:.2f} L {x+7.8:.2f},{y+1.2:.2f} '
            f'L {x+7.8:.2f},{y+11.8:.2f} L {x+5.9:.2f},{y+11.8:.2f} L {x+5.9:.2f},{y+7.4:.2f} '
            f'L {x+1.2:.2f},{y+7.4:.2f} Z" fill="{fill}"/>'
        )
    if ch == "5":
        return (
            f'<path d="M {x+1.3:.2f},{y+1.2:.2f} L {x+7.7:.2f},{y+1.2:.2f} L {x+7.7:.2f},{y+2.9:.2f} '
            f'L {x+3.2:.2f},{y+2.9:.2f} L {x+3.2:.2f},{y+5.4:.2f} L {x+6.4:.2f},{y+5.4:.2f} '
            f'Q {x+7.8:.2f},{y+5.4:.2f} {x+7.8:.2f},{y+6.8:.2f} L {x+7.8:.2f},{y+10.4:.2f} '
            f'Q {x+7.8:.2f},{y+11.8:.2f} {x+6.4:.2f},{y+11.8:.2f} L {x+1.3:.2f},{y+11.8:.2f} '
            f'L {x+1.3:.2f},{y+10.0:.2f} L {x+5.8:.2f},{y+10.0:.2f} L {x+5.8:.2f},{y+7.1:.2f} '
            f'L {x+1.3:.2f},{y+7.1:.2f} Z" fill="{fill}"/>'
        )
    if ch == "6":
        p = (
            f"M {x+2.6:.2f},{y+1.2:.2f} L {x+7.5:.2f},{y+1.2:.2f} L {x+7.5:.2f},{y+2.9:.2f} "
            f"L {x+3.1:.2f},{y+2.9:.2f} L {x+3.1:.2f},{y+5.4:.2f} L {x+6.5:.2f},{y+5.4:.2f} "
            f"Q {x+7.8:.2f},{y+5.4:.2f} {x+7.8:.2f},{y+6.8:.2f} L {x+7.8:.2f},{y+10.4:.2f} "
            f"Q {x+7.8:.2f},{y+11.8:.2f} {x+6.4:.2f},{y+11.8:.2f} L {x+2.5:.2f},{y+11.8:.2f} "
            f"Q {x+1.2:.2f},{y+11.8:.2f} {x+1.2:.2f},{y+10.4:.2f} L {x+1.2:.2f},{y+2.6:.2f} "
            f"Q {x+1.2:.2f},{y+1.2:.2f} {x+2.6:.2f},{y+1.2:.2f} Z "
            f"M {x+3.1:.2f},{y+7.1:.2f} L {x+3.1:.2f},{y+10.1:.2f} L {x+5.9:.2f},{y+10.1:.2f} L {x+5.9:.2f},{y+7.1:.2f} Z"
        )
        return f'<path d="{p}" fill="{fill}" fill-rule="evenodd"/>'
    if ch == "7":
        return (
            f'<path d="M {x+1.2:.2f},{y+1.2:.2f} L {x+7.8:.2f},{y+1.2:.2f} L {x+7.8:.2f},{y+3.0:.2f} '
            f'L {x+4.8:.2f},{y+11.8:.2f} L {x+2.7:.2f},{y+11.8:.2f} L {x+5.6:.2f},{y+3.0:.2f} '
            f'L {x+1.2:.2f},{y+3.0:.2f} Z" fill="{fill}"/>'
        )
    if ch == "8":
        p = (
            f"M {x+2.5:.2f},{y+1.2:.2f} L {x+6.5:.2f},{y+1.2:.2f} Q {x+7.8:.2f},{y+1.2:.2f} {x+7.8:.2f},{y+2.6:.2f} "
            f"L {x+7.8:.2f},{y+5.4:.2f} Q {x+7.8:.2f},{y+6.2:.2f} {x+6.9:.2f},{y+6.5:.2f} "
            f"Q {x+7.8:.2f},{y+6.8:.2f} {x+7.8:.2f},{y+7.6:.2f} L {x+7.8:.2f},{y+10.4:.2f} "
            f"Q {x+7.8:.2f},{y+11.8:.2f} {x+6.5:.2f},{y+11.8:.2f} L {x+2.5:.2f},{y+11.8:.2f} "
            f"Q {x+1.2:.2f},{y+11.8:.2f} {x+1.2:.2f},{y+10.4:.2f} L {x+1.2:.2f},{y+7.6:.2f} "
            f"Q {x+1.2:.2f},{y+6.8:.2f} {x+2.1:.2f},{y+6.5:.2f} Q {x+1.2:.2f},{y+6.2:.2f} {x+1.2:.2f},{y+5.4:.2f} "
            f"L {x+1.2:.2f},{y+2.6:.2f} Q {x+1.2:.2f},{y+1.2:.2f} {x+2.5:.2f},{y+1.2:.2f} Z "
            f"M {x+3.1:.2f},{y+2.8:.2f} L {x+3.1:.2f},{y+5.6:.2f} L {x+5.9:.2f},{y+5.6:.2f} L {x+5.9:.2f},{y+2.8:.2f} Z "
            f"M {x+3.1:.2f},{y+7.4:.2f} L {x+3.1:.2f},{y+10.2:.2f} L {x+5.9:.2f},{y+10.2:.2f} L {x+5.9:.2f},{y+7.4:.2f} Z"
        )
        return f'<path d="{p}" fill="{fill}" fill-rule="evenodd"/>'
    if ch == "9":
        p = (
            f"M {x+2.6:.2f},{y+1.2:.2f} L {x+6.4:.2f},{y+1.2:.2f} Q {x+7.8:.2f},{y+1.2:.2f} {x+7.8:.2f},{y+2.6:.2f} "
            f"L {x+7.8:.2f},{y+10.4:.2f} Q {x+7.8:.2f},{y+11.8:.2f} {x+6.4:.2f},{y+11.8:.2f} "
            f"L {x+1.5:.2f},{y+11.8:.2f} L {x+1.5:.2f},{y+10.1:.2f} L {x+5.9:.2f},{y+10.1:.2f} "
            f"L {x+5.9:.2f},{y+7.4:.2f} L {x+2.5:.2f},{y+7.4:.2f} Q {x+1.2:.2f},{y+7.4:.2f} {x+1.2:.2f},{y+6.0:.2f} "
            f"L {x+1.2:.2f},{y+2.6:.2f} Q {x+1.2:.2f},{y+1.2:.2f} {x+2.6:.2f},{y+1.2:.2f} Z "
            f"M {x+3.1:.2f},{y+2.9:.2f} L {x+3.1:.2f},{y+5.7:.2f} L {x+5.9:.2f},{y+5.7:.2f} L {x+5.9:.2f},{y+2.9:.2f} Z"
        )
        return f'<path d="{p}" fill="{fill}" fill-rule="evenodd"/>'
    return ""


def build_nums_ex_svg():
    parts = ['<rect x="0" y="0" width="108" height="13" fill="#000000"/>']
    for i, ch in enumerate("0123456789 -"):
        parts.append(draw_os8_digit(i * 9, 0, ch))
    return svg_wrap(108, 13, "\n  ".join(parts))


def build_text_svg():
    im = classic_sheet("TEXT")
    w, h = im.size
    parts = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="#000000"/>']
    for y in range(h):
        for x in range(w):
            r, g, b = im.getpixel((x, y))
            if b > 90:
                col = "#9090f2" if b > 170 else "#5a5ac4"
                parts.append(f'<rect x="{x + 0.03:.2f}" y="{y + 0.03:.2f}" width="0.94" height="0.94" rx="0.14" fill="{col}"/>')
    return svg_wrap(w, h, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 12. EQMAIN.PNG (275x315)
# ---------------------------------------------------------------------------

def draw_os8_eq_slot(x, y):
    cx = x + 7.0
    return (
        f'<rect x="{x}" y="{y}" width="14" height="63" fill="#dedede"/>'
        f'<rect x="{cx - 2.0:.1f}" y="{y + 1.5}" width="4.0" height="60.0" rx="2.0" fill="url(#eqSlotWell)" stroke="#080810" stroke-width="0.95"/>'
        + vline(cx + 2.5, y + 2.5, 58.0, "#ffffff", sw=0.85)
    )


def build_eqmain_body_parts(knob_vals=None):
    parts = [
        os8_piece(0, 0, 275, 116, 0, 0, W=275, H=116),  # the window's frame, as MAIN's
        # Black EQ Graph well (85, 16, 115, 20)
        draw_os8_sunken_well(85, 16, 115, 20, "#000000"),
        # Ticks, dB scale and band names: the classic's own pixels
        ink("EQMAIN", (6, 37, 269, 111), dark),
    ]
    if knob_vals is not None:
        sxs = [21, 78, 96, 114, 132, 150, 168, 186, 204, 222, 240]
        for sx, fv in zip(sxs, knob_vals):
            parts.append(draw_os8_eq_slot(sx, 38))
            ky = 38.0 + (1.0 - fv) * 50.0
            parts.append(draw_lav_thumb(sx + 1.5, ky, 11, 11, vertical=False))
    return parts


def build_eqmain_svg():
    parts = build_eqmain_body_parts(knob_vals=None)
    # Close button normal (0,116,9,9) & pressed (0,125,9,9)
    parts.append(draw_os8_winbox(0, 116, "close", pressed=False))
    parts.append(draw_os8_winbox(0, 125, "close", pressed=True))

    # ON / AUTO unified Platinum capsule pills (y=119, h=12)
    for bx, on, pr in [(10, False, False), (69, True, False), (128, False, True), (187, True, True)]:
        parts.append(draw_os8_capsule_pair(bx, 119, 25, 33, 12, "", "", on1=on, on2=on, pr1=pr, pr2=pr))
        parts.append(ink("EQMAIN", (bx + 11, 121, bx + 22, 129), ink_and_shade))
        parts.append(ink("EQMAIN", (bx + 34, 121, bx + 55, 129), ink_and_shade))

    # Active (y=134) & Inactive (y=149) OS8 EQUALIZER Titlebars
    parts.append(draw_os8_titlebar(0, 134, 275, 14, active=True, has_min=False, has_shade=False, has_close=True, band=("EQMAIN", 14, 263, 104, 153), title="EQUALIZER"))
    parts.append(draw_os8_titlebar(0, 149, 275, 14, active=False, has_min=False, has_shade=False, has_close=True, band=("EQMAIN", 14, 263, 104, 153), title="EQUALIZER"))

    # Lavender EQ slider thumbs normal (0,164,11,11) & pressed (0,176,11,11)
    parts.append(draw_lav_thumb(0, 164, 11, 11, vertical=False, pressed=False))
    parts.append(draw_lav_thumb(0, 176, 11, 11, vertical=False, pressed=True))

    # 28 vertical slider frames (14 cols x 2 rows) over solid #dedede backing (zero white 1px gaps!)
    parts.append('<rect x="13" y="164" width="210" height="128" fill="#dedede"/>')
    for row in range(2):
        for col in range(14):
            parts.append(draw_os8_eq_slot(13 + col * 15, 164 + row * 65))

    # PRESETS normal (224,164,44,12) & pressed (224,176,44,12)
    for py, pr in [(164, False), (176, True)]:
        parts.append(draw_plat_btn(224, py, 44, 12, pressed=pr, r=2.6))
        parts.append(ink("EQMAIN", (227, py + 2, 265, py + 9), ink_and_shade))

    # EQ Graph background (0,294,113,19), 19-color periwinkle ramp (115,294,1,19), zero-line (0,314,113,1)
    parts.append('<rect x="0" y="294" width="113" height="19" fill="#000000"/>')
    for i in range(19):
        parts.append(f'<rect x="115" y="{294 + i}" width="1" height="1" fill="#6363ce"/>')
    parts.append(hline(0, 314, 113, "#30309c", sw=1.0))

    return svg_wrap(275, 315, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 13. PLEDIT.PNG (280x186)
# ---------------------------------------------------------------------------

def draw_os8_pl_btn(x, y, w=25, h=18):
    """The classic's playlist button pixel for pixel: the 3 px bar on its left, then the bevelled 22 px button"""
    return classic_copy("PLEDIT", (x, y, x + w, y + h))


PL_W, PL_H = 275, 116  # the classic's smallest playlist: every frame piece of PLEDIT is cut from this window
PL_WINDOW = dict(W=PL_W, H=PL_H, wells=[(10, 20, 19, 37)], grow=18, groove=True)  # song list, grow box, scroll groove
PL_SHADE = dict(W=PL_W, H=14, wells=[(3, 3, 28, 3, OS8_S)])  # the shaded playlist's black strip


def build_pledit_svg():
    parts = []
    # Title bar, active (y 0) and inactive (y 21): corner, title, fill, corner with the boxes
    for y in (0, 21):
        for sx, w, wx in ((0, 25, 0), (26, 100, 25), (127, 25, 125), (153, 25, PL_W - 25)):
            parts.append(os8_piece(sx, y, w, 20, wx, 0, **PL_WINDOW))
        parts.append(draw_rainbow_apple(5.5, y + 2.5))
        parts.append(band_title("PLEDIT", 14, 155, 47, 89, y, "PLAYLIST"))
        parts.append(draw_os8_winbox(157, y + 3, "shade", engraved=True))
        parts.append(draw_os8_winbox(167, y + 3, "close", engraved=True))

    # Bottom fill (179, 0) and, for wide playlists, the visualizer piece (205, 0) with its black well
    parts.append(os8_piece(179, 0, 25, 38, 100, PL_H - 38, **PL_WINDOW))
    parts.append(os8_piece(205, 0, 75, 38, 25, PL_H - 38, **PL_WINDOW))
    parts.append(engraved_well(207, 7, 278, 30))
    parts.append(pixel_paths({(x, 29): "#4848a8" for x in range(209, 277, 2)}))

    # Sides: left (0, 42, 12 x 29), right with the scroll groove (31, 42, 20 x 29)
    parts.append(os8_piece(0, 42, 12, 29, 0, 20, **PL_WINDOW))
    parts.append(os8_piece(31, 42, 20, 29, PL_W - 20, 20, **PL_WINDOW))

    # Pressed close (52,42), pressed shade (62,42), pressed unshade (150,42)
    parts.append(draw_os8_winbox(52, 42, "close", pressed=True))
    parts.append(draw_os8_winbox(62, 42, "shade", pressed=True))
    parts.append(draw_os8_winbox(150, 42, "shade", pressed=True))

    # Lavender scrollbar thumbs normal (52,53,8,18) & pressed (61,53,8,18)
    parts.append(draw_lav_thumb(52, 53, 8, 18, vertical=True, pressed=False))
    parts.append(draw_lav_thumb(61, 53, 8, 18, vertical=True, pressed=True))

    # Shaded playlist: left end (72, 42), fill (72, 57), right end active (99, 42) and inactive (99, 57)
    parts.append(os8_piece(72, 42, 25, 14, 0, 0, **PL_SHADE))
    parts.append(os8_piece(72, 57, 25, 14, 50, 0, **PL_SHADE))
    for sy in (42, 57):
        parts.append(os8_piece(99, sy, 50, 14, PL_W - 50, 0, **PL_SHADE))
        parts.append(ink("PLEDIT", (122, sy + 3, 127, sy + 11), ink_and_shade))  # the classic's unshade arrow
        parts.append(draw_os8_winbox(128, sy + 3, "shade", engraved=True))
        parts.append(draw_os8_winbox(138, sy + 3, "close", engraved=True))

    # Bottom left (0, 72, 125 x 38): the four buttons where the classic has them, 25 x 18 from y 80
    parts.append(os8_piece(0, 72, 125, 38, 0, PL_H - 38, **PL_WINDOW))
    for bx in (11, 40, 69, 98):  # ADD, REM, SEL, MISC where the classic has them: 25 x 18 from y 80
        parts.append(draw_os8_pl_btn(bx, 80))

    # Bottom right (126, 72, 150 x 38): time and transport wells, LOAD LIST, scroll arrows, grow box
    parts.append(os8_piece(126, 72, 150, 38, PL_W - 150, PL_H - 38, **PL_WINDOW))
    parts.append(draw_os8_sunken_well(129, 80, 95, 10, "#000000"))
    parts.append(draw_os8_sunken_well(129, 93, 95, 10, "#000000"))
    iy = 98.0
    parts.append(f'<path d="M 132,{iy-2.4} L 132,{iy+2.4} M 133,{iy} L 136,{iy-2.4} L 136,{iy+2.4} Z" fill="#7c7ce8" stroke="#7c7ce8" stroke-width="0.6"/>')
    parts.append(f'<path d="M 141.5,{iy-2.4} L 146.0,{iy} L 141.5,{iy+2.4} Z" fill="#7c7ce8"/>')
    parts.append(f'<rect x="150.5" y="{iy-2.2}" width="1.6" height="4.4" fill="#7c7ce8"/><rect x="153.2" y="{iy-2.2}" width="1.6" height="4.4" fill="#7c7ce8"/>')
    parts.append(f'<rect x="159.5" y="{iy-2.1}" width="4.4" height="4.4" fill="#7c7ce8"/>')
    parts.append(f'<path d="M 168.5,{iy-2.4} L 171.5,{iy} L 168.5,{iy+2.4} Z M 172.5,{iy-2.4} L 172.5,{iy+2.4}" fill="#7c7ce8" stroke="#7c7ce8" stroke-width="0.6"/>')
    parts.append(f'<path d="M 181.5,{iy-2.2} L 184.5,{iy+0.8} L 178.5,{iy+0.8} Z" fill="#7c7ce8"/><rect x="178.5" y="{iy+1.6}" width="6.0" height="1.0" fill="#7c7ce8"/>')
    parts.append(f'<rect x="209.5" y="{iy-2.0}" width="1.5" height="1.5" fill="#7c7ce8"/><rect x="209.5" y="{iy+0.8}" width="1.5" height="1.5" fill="#7c7ce8"/>')
    parts.append(draw_os8_pl_btn(229, 80))
    # Scroll arrows box where the classic has it: 11 x 14 under the groove
    parts.append(draw_plat_btn(259, 72, 11, 14, pressed=False, r=1.0))
    parts.append('<path d="M 264.5,74.5 L 267.5,77.5 L 261.5,77.5 Z M 264.5,83.5 L 267.5,80.5 L 261.5,80.5 Z" fill="#080810"/>')

    # Popup menus: the classic's buttons (normal, pressed) and the 3 px bars MacAmp draws on their left
    parts.append(classic_copy("PLEDIT", (0, 111, 280, 186)))

    return svg_wrap(280, 186, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 14. GEN.PNG (194x109), 15. GENEX.PNG (130x75), 16. VIDEO.PNG (234x119)
# ---------------------------------------------------------------------------

def gen_letter_ranges():
    """(x0, x1) of each GEN letter cell: glyph + 1 face column, cells 1 px apart from x 1"""
    ranges, x = [], 1
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        w = len(BOLD[ch][0]) + 1
        ranges.append((x, x + w - 1))
        x += w + 1
    return ranges


GEN_LETTER_RANGES = gen_letter_ranges()


GEN_WINDOW = dict(W=275, H=116, wells=[(11, 20, 8, 14)], grow=12)  # content inside GEN's 20/11/8/14 frame


def build_gen_svg():
    """Mac OS 8 Platinum GEN.PNG (194x109): Media Library and plug-in window frame + A..Z letters."""
    parts = ['<rect width="194" height="109" fill="#00c6ff"/>']
    W = GEN_WINDOW["W"]
    # Title pieces 0..5 (corner, left end, title, right end, fill, corner with close), active y 0, inactive y 21
    for y in (0, 21):
        for i, wx in enumerate((0, 25, 100, 125, 50, W - 25)):
            parts.append(os8_piece(i * 26, y, 25, 20, wx, 0, **GEN_WINDOW))
        parts.append(draw_rainbow_apple(5.5, y + 2.5))
        parts.append(draw_pinstripes(17, y + 2.5, 8))
        parts.append(draw_pinstripes(26, y + 2.5, 22))
        parts.append(draw_pinstripes(81, y + 2.5, 22))
        parts.append(draw_pinstripes(104, y + 2.5, 25))
        parts.append(draw_pinstripes(130, y + 2.5, 10))
        parts.append(draw_os8_winbox(144, y + 3, "close", engraved=True))

    # Bottom left (0, 42), bottom right with the grow box (0, 57), bottom fill (127, 72): 125 / 25 x 14
    parts.append(os8_piece(0, 42, 125, 14, 0, 116 - 14, **GEN_WINDOW))
    parts.append(os8_piece(0, 57, 125, 14, W - 125, 116 - 14, **GEN_WINDOW))
    parts.append(os8_piece(127, 72, 25, 14, 125, 116 - 14, **GEN_WINDOW))
    # Sides: 29 px tiles (127, 42) and (139, 42), then the 24 px ends that meet the bottom bar (158, 42), (170, 42)
    parts.append(os8_piece(127, 42, 11, 29, 0, 20, **GEN_WINDOW))
    parts.append(os8_piece(139, 42, 8, 29, W - 8, 20, **GEN_WINDOW))
    parts.append(os8_piece(158, 42, 11, 24, 0, 116 - 38, **GEN_WINDOW))
    parts.append(os8_piece(170, 42, 8, 24, W - 8, 116 - 38, **GEN_WINDOW))

    # Close pressed (148, 42, 9x9)
    parts.append(draw_os8_winbox(148, 42, "close", pressed=True))

    # Title letters A..Z: active at y 88, inactive at y 96 (the classic keeps its title black when inactive).
    # Each cell is the glyph plus a face column after it; the cyan column between cells is MacAmp's separator.
    for row_y in (88, 96):
        for ch, (x0, x1) in zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", GEN_LETTER_RANGES):
            parts.append(f'<rect x="{x0}" y="{row_y}" width="{x1 - x0 + 1}" height="7" fill="#cccccc"/>')
            parts.append(bold_text(ch, x0, row_y))
    return svg_wrap(194, 109, "\n  ".join(parts))


OS8_GENEX_SWATCHES = [
    (0, "#f4f4f4"),   # itemBackground (clean Mac OS 8 Finder list white)
    (1, "#101018"),   # itemForeground
    (2, "#dedede"),   # windowBackground (Platinum grey)
    (3, "#080810"),   # buttonText
    (4, "#080810"),   # windowText
    (5, "#787878"),   # divider
    (6, "#8c94f0"),   # playlistSelection (OS 8 Periwinkle highlight)
    (7, "#d4d4d4"),   # headerBackground
    (8, "#080810"),   # headerText
    (9, "#ffffff"),   # headerFrameTop
    (10, "#9a9a9a"),  # headerFrameMiddle
    (11, "#4a4a4a"),  # headerFrameBottom
    (12, "#c8c8c8"),  # headerEmpty
    (13, "#b8b8b8"),  # scrollbarForeground
    (14, "#d4d4d4"),  # scrollbarBackground
    (15, "#686868"),  # scrollbarInverseForeground
    (16, "#888888"),  # scrollbarInverseBackground
    (17, "#c8c8c8"),  # scrollbarDeadArea
    (18, "#ffffff"),  # selectionText
    (19, "#6363ce"),  # selectionBackground (deep OS 8 Periwinkle selection)
    (20, "#101018"),  # inactiveSelectionText
    (21, "#c4c8f0"),  # inactiveSelectionBackground
]


def draw_genex_os8_arrow(x, y, direction, pressed=False):
    parts = [draw_plat_btn(x, y, 14, 14, pressed=pressed, r=0.5)]
    off = 0.45 if pressed else 0.0
    cx, cy = x + 7.0 + off, y + 7.0 + off
    if direction == "up":
        pts = f"{cx},{cy-2.8} {cx+3.6},{cy+2.2} {cx-3.6},{cy+2.2}"
    elif direction == "down":
        pts = f"{cx-3.6},{cy-2.2} {cx+3.6},{cy-2.2} {cx},{cy+2.8}"
    elif direction == "left":
        pts = f"{cx-2.8},{cy} {cx+2.2},{cy-3.6} {cx+2.2},{cy+3.6}"
    else:
        pts = f"{cx-2.2},{cy-3.6} {cx+2.8},{cy} {cx-2.2},{cy+3.6}"
    parts.append(f'<polygon points="{pts}" fill="#080810"/>')
    return "\n  ".join(parts)


def build_genex_svg():
    """Mac OS 8 Platinum GENEX.PNG (130x75): Finder/Library palette + Platinum buttons + lavender scrollbars."""
    parts = [
        '<rect width="130" height="75" fill="#00c6ff"/>',
        draw_plat_btn(0, 0, 47, 15, pressed=False, r=2.0),
        draw_plat_btn(0, 15, 47, 15, pressed=True, r=2.0),
    ]
    for slot, hex_col in OS8_GENEX_SWATCHES:
        parts.append(f'<rect x="{48 + slot * 2}" y="0" width="1" height="1" fill="{hex_col}"/>')

    for ax, d_n, pr in [(0, "up", False), (14, "down", False), (28, "up", True), (42, "down", True)]:
        parts.append(draw_genex_os8_arrow(ax, 31, d_n, pressed=pr))
    for ax, d_n, pr in [(0, "left", False), (14, "right", False), (28, "left", True), (42, "right", True)]:
        parts.append(draw_genex_os8_arrow(ax, 45, d_n, pressed=pr))

    parts.append(draw_lav_thumb(56, 31, 14, 28, vertical=True, pressed=False))
    parts.append(draw_lav_thumb(70, 31, 14, 28, vertical=True, pressed=True))
    parts.append(draw_lav_thumb(84, 31, 28, 14, vertical=False, pressed=False))
    parts.append(draw_lav_thumb(84, 45, 28, 14, vertical=False, pressed=True))
    return svg_wrap(130, 75, "\n  ".join(parts))


def small_text_centered(text, cx, cy, fill="#000000"):
    """small_text whose ink is centred on (cx, cy), edges of the 1x grid"""
    probe = small_text(text, 0, 0)
    pts = [tuple(map(int, m)) for m in re.findall(r"M(-?\d+) (-?\d+)", probe)]
    ends = [int(x) + int(w) for x, w in re.findall(r"M(-?\d+) -?\d+h(\d+)", probe)]
    x0, x1 = min(x for x, _ in pts), max(ends)
    y0, y1 = min(y for _, y in pts), max(y for _, y in pts) + 1
    return small_text(text, round(cx - (x1 - x0) / 2) - x0, round(cy - (y1 - y0) / 2) - y0, fill)


# The video window's five buttons as one block, built from the classic transport block's columns:
# its left end, a segment's light left edge and dark right edge, its right end. Faces centred per segment.
VIDEO_BTN_COLS = ([0, 1, 2, 3] + [26] * 10 + [22]
                  + ([23] + [26] * 13 + [22]) * 3
                  + [23] + [26] * 10 + [110, 111, 112, 113])
VIDEO_BTN_CENTRES = [8.5, 22.5, 37.5, 52.5, 66.0]  # middle of each segment's face


def draw_os8_video_btns(x, y, pressed=False):
    """One bevelled block of five 15 x 18 buttons (pressed: every segment pressed, MacAmp cuts the one it needs)
    with debossed glyphs: screen, 1X, 2X, TV, menu"""
    cb = classic_sheet("CBUTTONS")
    sy = 18 if pressed else 0
    parts = [pixel_paths({(x + i, y + j): "#%02x%02x%02x" % cb.getpixel((src, sy + j))
                          for i, src in enumerate(VIDEO_BTN_COLS) for j in range(18)
                          if cb.getpixel((src, sy + j)) != CLASSIC_KEY})]
    d = 1 if pressed else 0
    for i, cx in enumerate(VIDEO_BTN_CENTRES):
        cx, cy = x + cx + d, y + 9 + d
        if i == 0:
            screen = BOX(cx - 4.5, cy - 3.5, cx + 4.5, cy + 3.5)
            parts += [poly(screen[0], 1, 1, "#ffffff"), poly(screen[0], -1, -1, "#adadad"), poly(screen[0], 0, 0, "#000000"),
                      poly(screen[1], 0, 0, "#6363ce"), poly(BOX(cx - 2.5, cy - 1.5, cx - 0.5, cy - 0.5)[0], 0, 0, "#aaaaf0")]
        elif i == 4:
            tri = ([(cx - 4, cy - 2), (cx + 4, cy - 2), (cx + 1, cy + 2), (cx - 1, cy + 2)],
                   [(cx - 2.6, cy - 1), (cx + 2.6, cy - 1), (cx + 0.6, cy + 1.2), (cx - 0.6, cy + 1.2)])
            parts += [poly(tri[0], 1, 1, "#ffffff"), poly(tri[0], -1, -1, "#adadad"),
                      poly(tri[0], 0, 0, "#000000"), poly(tri[1], 0, 0, "url(#cbtnGlyphGrad)")]
        else:
            label = ("1X", "2X", "TV")[i - 1]
            parts += [small_text_centered(label, cx + 1, cy + 1, "#ffffff"), small_text_centered(label, cx, cy)]
    return "\n  ".join(parts)


VIDEO_WINDOW = dict(W=275, H=116, wells=[(11, 20, 8, 38), (89, 116 - 29, 24, 10, OS8_S)], grow=18)  # picture, info line


def build_video_svg():
    """Mac OS 8 Platinum VIDEO.PNG (234x119): Video window frame, cut from one window like GEN."""
    parts = ['<rect width="234" height="119" fill="#00c6ff"/>']
    W, H = VIDEO_WINDOW["W"], VIDEO_WINDOW["H"]
    for y in (0, 21):
        for sx, w, wx in ((0, 25, 0), (26, 100, 25), (127, 25, 125), (153, 25, W - 25)):
            parts.append(os8_piece(sx, y, w, 20, wx, 0, **VIDEO_WINDOW))
        parts.append(draw_rainbow_apple(5.5, y + 2.5))
        parts.append(draw_pinstripes(17, y + 2.5, 8))
        parts.append(draw_pinstripes(26, y + 2.5, 25))
        parts.append(draw_pinstripes(101, y + 2.5, 25))
        parts.append(draw_pinstripes(127, y + 2.5, 25))
        parts.append(draw_pinstripes(153, y + 2.5, 10))
        parts.append(bold_text("VIDEO", 76 - (bold_width("VIDEO") + 1) // 2, y + 3))
        parts.append(draw_os8_winbox(167, y + 3, "close", engraved=True))

    # Sides (127, 42) and (139, 42); bottom left with the buttons (0, 42), fill (127, 81), right with the grow box (0, 81)
    parts.append(os8_piece(127, 42, 11, 29, 0, 20, **VIDEO_WINDOW))
    parts.append(os8_piece(139, 42, 8, 29, W - 8, 20, **VIDEO_WINDOW))
    parts.append(os8_piece(0, 42, 125, 38, 0, H - 38, **VIDEO_WINDOW))
    parts.append(os8_piece(127, 81, 25, 38, 125, H - 38, **VIDEO_WINDOW))
    parts.append(os8_piece(0, 81, 125, 38, W - 125, H - 38, **VIDEO_WINDOW))
    parts.append(draw_os8_video_btns(9, 51, pressed=False))

    # Pressed close and the pressed 5-button strip
    parts.append(draw_os8_winbox(148, 42, "close", pressed=True))
    parts.append(draw_os8_video_btns(158, 42, pressed=True))
    return svg_wrap(234, 119, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 17. Full 3-Window Stacked Preview (275x348)
# ---------------------------------------------------------------------------

def build_preview_stack_svg():
    parts = []
    # 1. Main Window (y=0..116)
    main_body = build_main_svg().split("</defs>")[1].rsplit("</svg>", 1)[0]
    parts.append(f'<g transform="translate(0, 0)">{main_body}')
    parts.append(draw_os8_titlebar(0, 0, 275, 14, title="OS8 AMP", active=True))
    # Clutterbar O A I D V + Play + Periwinkle time 01:42 + Periwinkle gradient spectrum bars
    for i, ch in enumerate("OAIDV"):
        parts.append(draw_os8_clutter_glyph(14.0, 26.8 + i * 8.1, ch, lit=(ch == "D")))
    parts.append('<path d="M 27.5,27.0 L 33.2,30.5 L 27.5,34.0 Z" fill="#7c7ce8"/>')
    for dx, ch in [(48, "0"), (60, "1"), (78, "4"), (90, "2")]:
        parts.append(draw_os8_digit(dx, 24.5, ch))
    spec_cols = ["#333366", "#424284", "#5151a2", "#6060c0", "#6666cc", "#7878d5", "#8a8ade", "#9c9ce7", "#b4b4f3", "#ccccff"]
    for i, bh in enumerate([11, 14, 10, 15, 13, 15, 12, 9, 6, 4, 8, 6, 3, 5, 4, 6, 4, 2, 2]):
        bx = 24 + i * 4
        for row in range(bh):
            c = spec_cols[min(len(spec_cols) - 1, int(row / 15.0 * len(spec_cols)))]
            parts.append(f'<rect x="{bx}" y="{58 - row}" width="3" height="1" fill="{c}"/>')
    parts.append('<text x="114" y="33.5" font-family="Geneva, Helvetica Neue, sans-serif" font-size="6.8" font-weight="700" fill="#7c7ce8">1. Mac OS 8 Platinum - Startup</text>')
    parts.append('<text x="114" y="48.5" font-family="Geneva, Helvetica Neue, sans-serif" font-size="6.8" font-weight="700" fill="#7c7ce8">192</text>')
    parts.append('<text x="157" y="48.5" font-family="Geneva, Helvetica Neue, sans-serif" font-size="6.8" font-weight="700" fill="#7c7ce8">44</text>')
    # Stereo soundwaves active, Mono dim
    parts.append('<circle cx="222" cy="46.5" r="3.0" fill="none" stroke="#666666" stroke-width="1.1"/>')
    parts.append('<circle cx="247" cy="46.5" r="3.0" fill="none" stroke="#7c7ce8" stroke-width="1.2"/>')
    parts.append('<circle cx="252" cy="46.5" r="3.0" fill="none" stroke="#7c7ce8" stroke-width="1.2"/>')
    # Volume, Balance, EQ/PL, Posbar lavender thumbs
    parts.append('<rect x="108.5" y="61.2" width="62.0" height="4.0" rx="2.0" fill="#9a9a9a" stroke="#080810" stroke-width="0.9"/>')
    parts.append(draw_lav_thumb(145, 58, 14, 11, vertical=False))
    parts.append('<rect x="187.0" y="61.2" width="28.0" height="4.0" rx="2.0" fill="#9a9a9a" stroke="#080810" stroke-width="0.9"/>')
    parts.append(draw_lav_thumb(194, 58, 14, 11, vertical=False))
    parts.append(draw_os8_capsule_pair(219, 58, 23, 23, 12, "EQ", "PL", on1=True, on2=True))
    parts.append(draw_lav_thumb(102, 72, 29, 10, vertical=True))
    # Transport Platinum buttons + Radio Shuffle/Repeat
    cb_inner = build_cbuttons_svg().split("</defs>")[1].rsplit("</svg>", 1)[0]
    parts.append('<g transform="translate(16, 88)">')
    for bx, bw, bk in [(0, 23, "prev"), (23, 23, "play"), (46, 23, "pause"), (69, 23, "stop"), (92, 22, "next"), (120, 22, "eject")]:
        bh = 16 if bk == "eject" else 18
        by = 1 if bk == "eject" else 0
        parts.append(draw_plat_btn(bx, by, bw, bh, r=2.0))
        cx, cy = bx + bw / 2.0, by + bh / 2.0
        if bk == "prev":
            parts.append(f'<rect x="{cx-4.2}" y="{cy-3.8}" width="2.0" height="7.6" fill="#8e8e8e" stroke="#080810" stroke-width="0.9"/><path d="M {cx-0.8},{cy} L {cx+4.0},{cy-3.8} L {cx+4.0},{cy+3.8} Z" fill="#8e8e8e" stroke="#080810" stroke-width="0.9"/>')
        elif bk == "play":
            parts.append(f'<path d="M {cx-2.6},{cy-4.0} L {cx+3.6},{cy} L {cx-2.6},{cy+4.0} Z" fill="#8e8e8e" stroke="#080810" stroke-width="0.95"/>')
        elif bk == "pause":
            parts.append(f'<rect x="{cx-3.4}" y="{cy-3.8}" width="2.2" height="7.6" fill="#8e8e8e" stroke="#080810" stroke-width="0.9"/><rect x="{cx+1.2}" y="{cy-3.8}" width="2.2" height="7.6" fill="#8e8e8e" stroke="#080810" stroke-width="0.9"/>')
        elif bk == "stop":
            parts.append(f'<rect x="{cx-3.5}" y="{cy-3.5}" width="7.0" height="7.0" fill="#8e8e8e" stroke="#080810" stroke-width="0.95"/>')
        elif bk == "next":
            parts.append(f'<path d="M {cx-4.0},{cy-3.8} L {cx+0.8},{cy} L {cx-4.0},{cy+3.8} Z" fill="#8e8e8e" stroke="#080810" stroke-width="0.9"/><rect x="{cx+2.2}" y="{cy-3.8}" width="2.0" height="7.6" fill="#8e8e8e" stroke="#080810" stroke-width="0.9"/>')
        elif bk == "eject":
            parts.append(f'<path d="M {cx},{cy-4.0} L {cx+4.2},{cy+0.2} L {cx-4.2},{cy+0.2} Z" fill="#8e8e8e" stroke="#080810" stroke-width="0.9"/><rect x="{cx-4.0}" y="{cy+1.6}" width="8.0" height="2.2" fill="#8e8e8e" stroke="#080810" stroke-width="0.9"/>')
    parts.append('</g>')
    parts.append('<text x="180" y="99.5" text-anchor="middle" font-family="Charcoal, Geneva, sans-serif" font-size="6.4" font-weight="700" fill="#080810">SHUFFLE</text>')
    parts.append(draw_os8_radio(202, 97, on=False))
    parts.append(draw_os8_radio(230, 97, on=True))
    parts.append('</g>')

    # 2. Equalizer Window (y=116..232)
    eq_body = "\n  ".join(build_eqmain_body_parts(knob_vals=[0.5, 0.62, 0.75, 0.58, 0.35, 0.30, 0.48, 0.62, 0.74, 0.80, 0.85]))
    parts.append(f'<g transform="translate(0, 116)">{eq_body}')
    parts.append(draw_os8_titlebar(0, 0, 275, 14, title="EQUALIZER", active=True, has_min=False, has_shade=False, has_close=True))
    parts.append(draw_os8_capsule_pair(14, 18, 25, 33, 12, "ON", "AUTO", on1=True, on2=False))
    parts.append(draw_plat_btn(217, 18, 44, 12, r=2.6))
    parts.append(draw_os8_tech_word(239.0, 24.0, "PRESETS", h=4.8, char_w=3.2, gap=1.2))
    parts.append('</g>')

    # 3. Playlist Window (y=232..348, 275x116)
    parts.append('<g transform="translate(0, 232)">')
    parts.append('<rect x="0" y="0" width="275" height="116" fill="#cccccc" stroke="#080810" stroke-width="1.0"/>')
    parts.append(draw_os8_titlebar(0, 0, 275, 14, title="PLAYLIST", active=True, has_min=False, has_shade=True, has_close=True))
    parts.append('<rect x="4.5" y="14.5" width="266.0" height="97.0" fill="#dedede" stroke="#080810" stroke-width="1.0"/>')
    parts.append(draw_os8_sunken_well(9, 19, 248, 58, "#000000"))
    parts.append('<rect x="259" y="19" width="8" height="58" fill="#b4b4b4" stroke="#666666" stroke-width="0.7"/>')
    parts.append(draw_lav_thumb(259, 25, 8, 18, vertical=True))
    tracks = [
        ("1. Mac OS 8 Platinum - Startup", "2:14", False, True),
        ("2. System 7 - Sosumi Remix", "3:42", True, False),
        ("3. QuickTime 4 - Brushed Metal", "4:18", False, False),
        ("4. PowerPC G3 - Bondi Blue", "5:05", False, False),
        ("5. Apple Desktop Bus - Classic", "3:29", False, False),
    ]
    for idx, (nm, dur, sel, cur) in enumerate(tracks):
        ty = 21 + idx * 10.5
        if sel:
            parts.append(f'<rect x="10" y="{ty - 1}" width="246" height="10" fill="#1f1f61"/>')
        col = "#ababe5" if cur else "#6363ce"
        parts.append(f'<text x="13" y="{ty + 7}" font-family="Geneva, Tahoma, sans-serif" font-size="6.8" fill="{col}">{nm}</text>')
        parts.append(f'<text x="253" y="{ty + 7}" text-anchor="end" font-family="Geneva, Tahoma, sans-serif" font-size="6.8" fill="{col}">{dur}</text>')
    for px, bx in ((13, 11), (42, 40), (71, 69), (100, 98), (231, 229)):  # the sheet's buttons, moved into the mock
        parts.append(classic_copy("PLEDIT", (bx, 80, bx + 25, 98), dx=px - bx, dy=6))
    parts.append(draw_os8_sunken_well(129, 85, 95, 10, "#000000"))
    parts.append('<text x="176.5" y="92.2" text-anchor="middle" font-family="Geneva, sans-serif" font-size="6.2" font-weight="700" fill="#7c7ce8">01:42 / 18:48</text>')
    parts.append(draw_os8_sunken_well(129, 98, 95, 10, "#000000"))
    parts.append('</g>')

    return svg_wrap(275, 348, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# Main FigCraft Pipeline
# ---------------------------------------------------------------------------


def build_sheets(decoded):
    global CLASSIC
    CLASSIC = Path(decoded)
    return [
        ("01. PREVIEW_FULL_STACK_HD (275x348)", None, build_preview_stack_svg(), 0, 0),
        ("MAIN", "MAIN", build_main_svg(), 320, 0),
        ("TITLEBAR", "TITLEBAR", build_titlebar_svg(), 320, 145),
        ("POSBAR", "POSBAR", build_posbar_svg(), 320, 260),
        ("CBUTTONS", "CBUTTONS", build_cbuttons_svg(), 320, 295),
        ("SHUFREP", "SHUFREP", build_shufrep_svg(), 480, 295),
        ("MONOSTER", "MONOSTER", build_monoster_svg(), 320, 355),
        ("PLAYPAUS", "PLAYPAUS", build_playpaus_svg(), 395, 355),
        ("NUMS_EX", "NUMS_EX", build_nums_ex_svg(), 320, 405),
        ("TEXT", "TEXT", build_text_svg(), 320, 445),
        ("EQMAIN", "EQMAIN", build_eqmain_svg(), 700, 0),
        ("PLEDIT", "PLEDIT", build_pledit_svg(), 1015, 0),
        ("GEN", "GEN", build_gen_svg(), 1015, 215),
        ("GENEX", "GENEX", build_genex_svg(), 1015, 345),
        ("VIDEO", "VIDEO", build_video_svg(), 1235, 215),
        ("VOLUME", "VOLUME", build_vol_or_bal_svg(False), 1335, 0),
        ("BALANCE", "BALANCE", build_vol_or_bal_svg(True), 1430, 0),
    ]


if __name__ == "__main__":  # self-check of the pixel runs
    assert pixel_paths({(1, 0): "#000", (2, 0): "#000", (4, 0): "#000"}) == '<path d="M1 0h2v1h-2zM4 0h1v1h-1z" fill="#000"/>'
    print("ok")
