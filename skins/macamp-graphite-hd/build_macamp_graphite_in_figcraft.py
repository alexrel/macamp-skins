"""MacAmp Graphite: MacAmp's own skin in the look of its plug-in windows (graphite, smoked glass, amber LEDs).

Not a remaster of anybody's art: the places come from the Base 2.91 Remaster HD builder (every button, slider, well
and frame where Winamp 2.95 has it, already audited), the look from the plug-in kit, plugins/tools/figcraft_skin.py.
This module loads the Base builder as a private copy, swaps its look functions for the kit's, and runs every sheet
through restyle(): navy slate becomes graphite, green phosphor and gold become amber, black glass becomes the warm LCD
of the plug-in windows. Built like the remasters: python3 build.py <stage> macamp-graphite-hd
"""
import colorsys
import importlib.util
import os
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(os.environ.get("MACAMP", HERE.parents[2] / "MacAmp")) / "plugins/tools"))  # MacAmp checkout: the plug-in kit
import figcraft_skin as kit  # noqa: E402
from figcraft_skin import AMBER, AMBER_HOT, DIM, LABEL, OUTLINE, TITLE_GAP, TITLE_SIZE, TITLE_TRACKING, f, hline, vline  # noqa: E402

_spec = importlib.util.spec_from_file_location("macamp_hd_base", HERE.parent / "base-2.91-hd/build_hd_skin_in_figcraft.py")
b = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(b)

LCD = "#0d0b07"            # every display's glass: wells, NUMBERS/TEXT/PLAYPAUS cells, playlist and vis backgrounds
KEEP = {"#00c6ff"}         # GEN letter delimiters and the GENEX sentinel: MacAmp reads them, they must stay exact
# The plug-in palette is final: restyle() greys only Base's colours (filtered, the kit's graphite came out darker than on the plug-ins)
OWN = {"#2a2d33", "#2a2e35", "#1b1d22", "#363a42", "#40454e", "#4a515b", "#5a3407", "#6b5326", "#ff8a00", "#3d2b0e"}
TITLES = {"MACAMPEQUALIZER": "MACAMP EQUALIZER", "MACAMPPLAYLIST": "MACAMP PLAYLIST"}


KIT = {c.lower() for c in re.findall(r"#[0-9a-fA-F]{6}\b", Path(kit.__file__).read_text())}


def restyle(svg):
    """One palette for every sheet: greys and navy to graphite, gold/yellow/green to amber, black to LCD glass"""
    def swap(match):
        code = match.group(0).lower()
        if code == "#000000":  # display glass; the kit's shadows are black at low opacity, the tint doesn't show
            return LCD
        if code in KEEP or code in KIT or code in OWN:
            return code
        r, g, bl = (int(code[i:i + 2], 16) for i in (1, 3, 5))
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, bl / 255)
        deg = h * 360
        if s < 0.12 or 190 <= deg <= 290:
            lum = 0.299 * r + 0.587 * g + 0.114 * bl
            return "#" + "".join(f"{min(255, round(lum * k)):02x}" for k in (0.97, 0.99, 1.05))
        if 40 <= deg <= 170:
            return "#" + "".join(f"{round(c * 255):02x}" for c in colorsys.hsv_to_rgb(38 / 360, min(s, 0.92), v))
        return code
    return re.sub(r"#[0-9a-fA-F]{6}\b", swap, svg)


# --- defs: the Base gradients, a graphite deck and title, plus the kit's own (key, cap, segOn...) ---

BASE_DEFS, BASE_GEN, BASE_GENEX = b.build_defs(), b.build_gen_svg, b.build_genex_svg
_DECK = ('<linearGradient id="bodyGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#40454e"/>'
         '<stop offset="12%" stop-color="#363a42"/><stop offset="60%" stop-color="#262a31"/><stop offset="100%" stop-color="#1b1d22"/></linearGradient>')
_TITLE = ('<linearGradient id="titleBgGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#2b3037"/>'
          '<stop offset="55%" stop-color="#16181c"/><stop offset="100%" stop-color="#0d0e11"/></linearGradient>')


def defs():
    out = re.sub(r'<linearGradient id="bodyGrad".*?</linearGradient>', _DECK, BASE_DEFS, flags=re.S)
    out = re.sub(r'<linearGradient id="titleBgGrad".*?</linearGradient>', _TITLE, out, flags=re.S)
    own = kit.defs().strip()
    return out.replace("</defs>", own[len("<defs>"):-len("</defs>")] + "</defs>")


# --- chassis and title bars ---

BODY = "#2a2e35"  # the playlist's even body (its tiles repeat)


def frame_lines(w, h, *, top=True, bottom=True, left=True, right=True, title=False):
    """The plug-in chassis edge: one dark outline, a faint light line inside it; under a title the amber hairline"""
    out = []
    if top:
        out += [hline(0, 0, w, OUTLINE), (hline(0, 15, w, "#ffffff", 0.5, 0.14) if h > 15 else "") if title else hline(0, 1, w, "#ffffff", 0.5, 0.10)]
    if title:
        out += [hline(0, 13.5, w, "#ff9a00", 0.5, 0.45), hline(0, 14, w, "#000000", 0.5, 0.6)]
    if bottom:
        out += [hline(0, h - 1, w, OUTLINE), hline(0, h - 1.5, w, "#ffffff", 0.5, 0.06)]
    # the side's light line runs to the tile's ends unless an edge closes it there: side tiles repeat without notches
    y0, y1 = (15 if title else 1) if top else 0, h - 1.5 if bottom else h
    if left:
        out += [vline(0, 0, h, OUTLINE), vline(1, y0, y1 - y0, "#ffffff", 0.5, 0.10)]
    if right:
        out += [vline(w - 1, 0, h, OUTLINE), vline(w - 1.5, y0, y1 - y0, "#ffffff", 0.5, 0.10)]
    return "\n".join(out)


def title_chrome(w=275, h=14, is_shade=False):
    """A title strip as on the plug-ins: graphite bar, outline, the amber hairline under it (shade: outlined all round)"""
    return "\n".join([f'<rect width="{w}" height="{h}" fill="url(#titleBgGrad)"/>',
                      frame_lines(w, h, bottom=is_shade, title=not is_shade)])


def pl_piece(x, y, w, h, *, corner=None, edge=None, rail=False):
    """A playlist (and GEN) frame tile with the plug-in edge; a dark rim where the list's well begins"""
    left, right, top, bottom = corner == "left", corner == "right", edge == "top", edge == "bottom"
    out = [f'<g transform="translate({f(x)} {f(y)})">', f'<rect width="{w}" height="{h}" fill="{BODY}"/>']
    if top:
        out.append(f'<rect width="{w}" height="14" fill="url(#titleBgGrad)"/>')
        out.append(hline(11 if left else 0, h - 1, w - (11 if left else 0) - (20 if right else 0), OUTLINE, 1, 0.9))
    if bottom:
        out.append(hline(11 if left else 0, 0, w - (11 if left else 0) - (20 if right else 0), "#5a616b", 0.5, 0.55))
    if left and not top and not bottom:
        out.append(vline(w - 1, 0, h, OUTLINE, 1, 0.9))
    if right and not top and not bottom:
        out.append(vline(0, 0, h, "#5a616b", 0.5, 0.35))
    out.append(frame_lines(w, h, top=top, bottom=bottom, left=left, right=right, title=top))
    if rail:  # the scroll groove, flat as in Base: the tile repeats down the window, a gradient would show steps
        out += ['<rect x="5" width="8" height="29" fill="#0a0c0f"/>', vline(5, 0, 29, "#000000", 0.6, 0.6), vline(12.5, 0, 29, "#4a515b", 0.5, 0.6)]
    out.append("</g>")
    return "\n".join(out)


def chassis_frame(w=275, h=116):
    """The plug-in chassis: graphite all the way to one outline (no inner bevel), brushed lines across it"""
    out = [f'<rect width="{w}" height="{h}" fill="url(#chassis)"/>', frame_lines(w, h, title=True)]
    rng = random.Random(1997)
    x0, x1, y0, y1 = 1.5, w - 1.5, 15.5, h - 2
    for _ in range(int(140 * w * h / (275 * 116))):
        y, start = rng.uniform(y0 + 0.4, y1 - 0.4), rng.uniform(x0 - 40, x1)
        end = min(x1, start + rng.uniform(30, 140))
        start = max(x0, start)
        if end - start > 2:
            out.append(hline(start, y, end - start, "#ffffff" if rng.random() < 0.5 else "#000000", 0.25, rng.uniform(0.03, 0.07)))
    return "\n".join(out)


def label(text, x, y, size, *, title=False, active=True, anchor="middle"):
    if title:
        return (kit.glow_text(x, y, text, size, anchor, TITLE_TRACKING) if active
                else kit.text(x, y, text, size, DIM, anchor, TITLE_TRACKING))
    return kit.text(x, y, text, size * 1.12, LABEL, anchor, 0.3)


# --- title bars: the kit's standard (stripes, nameplate, keys), the same as on the plug-in windows ---

def rails(x, y, w, active=True, *, tile=False):
    """Base's gold rails become the kit's pin stripes (Base passes the bar's top + TITLE_RAIL_Y);
    GEN and MB/VIDEO keep Base's tile stripes, moved to the kit's gaps"""
    top = y - b.TITLE_RAIL_Y
    # shortcut: Base's GEN/MB corner tiles by their (x, width), redraw those sheets' title rows if they ever change
    x, w = {(6, 19): (1 + TITLE_GAP, 24 - TITLE_GAP), (130, 12): (130, 14 - TITLE_GAP), (153, 12): (153, 14 - TITLE_GAP)}.get((x, w), (x, w))
    return kit.pinstripes(x, w, active, top)


def title_plate(text, x, size, active=True):
    return kit.title_plate(TITLES.get(text, text), x, active)


_BASE_STRIP = b.titlebar_strip_svg


def main_title(x, y, title, active=True, is_shade=False):
    """The player's bar: options key, nameplate centred, minimize/shade/close (shade mode and the llama bar as in Base)"""
    if is_shade or len(title) > 12:
        return _BASE_STRIP(x, y, title, active, is_shade)
    keys = [kit.title_key(kind, kx, 3, active) for kind, kx in (("options", 6), ("minimize", 244), ("shade", 254), ("close", 264))]
    return "\n".join([f'<g transform="translate({x}, {y})">', title_chrome(), *keys, kit.plate_row(15, 244, 137.5, title, active), "</g>"])


def eq_title(x, y, active=True):
    keys = [kit.title_key(kind, kx, 3, active) for kind, kx in (("shade", 254), ("close", 264))]
    return "\n".join([f'<g transform="translate({x}, {y})">', title_chrome(), *keys,
                      kit.plate_row(1, 254, 137.5, TITLES["MACAMPEQUALIZER"], active), "</g>"])


def pl_title(y, active=True):
    """The playlist's top tiles (corner 25, title 100, filler 25, corner 25): stripes run to the tile edges so the
    tiles join at any width, and stop TITLE_GAP clear of the frame, the nameplate and the shade key"""
    title, cx = TITLES["MACAMPPLAYLIST"], 76
    pw = kit.plate_width(title)
    return "\n".join([
        f'<g transform="translate(0 {y})">',
        pl_piece(0, 0, 25, 20, corner="left", edge="top"), pl_piece(26, 0, 100, 20, edge="top"),
        pl_piece(127, 0, 25, 20, edge="top"), pl_piece(153, 0, 25, 20, corner="right", edge="top"),
        kit.pinstripes(1 + TITLE_GAP, 24 - TITLE_GAP, active),
        kit.pinstripes(26, cx - pw / 2 - TITLE_GAP - 26, active), kit.pinstripes(cx + pw / 2 + TITLE_GAP, 126 - cx - pw / 2 - TITLE_GAP, active),
        kit.pinstripes(127, 25, active), kit.pinstripes(153, 4 - TITLE_GAP, active),
        kit.title_plate(title, cx, active), kit.title_key("shade", 157, 3, active), kit.title_key("close", 167, 3, active),
        "</g>"])


# --- keys, LEDs, wells ---

def dark_key(x, y, w, h, pressed=False):
    """Base's metal cap becomes the plug-ins' dark key: sunk when pressed"""
    r = min(2, h / 4)
    out = [f'<rect x="{f(x + 0.3)}" y="{f(y + 0.7)}" width="{f(w - 0.3)}" height="{f(h - 0.4)}" rx="{f(r)}" fill="#000000" opacity="0.55"/>',
           f'<rect x="{f(x + 0.3)}" y="{f(y + 0.3)}" width="{f(w - 0.8)}" height="{f(h - 0.9)}" rx="{f(r)}" '
           f'fill="url(#{"keyPressed" if pressed else "key"})" stroke="#07080a" stroke-width="0.5"/>']
    if not pressed:
        out.append(hline(x + 2, y + 0.8, w - 4.5, "#ffffff", 0.4, 0.22))
    return "\n".join(out)


def led(cx, cy, on):
    if not on:
        return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="1.3" fill="#2e220d" stroke="#000000" stroke-width="0.3"/>'
    return (f'<circle cx="{f(cx)}" cy="{f(cy)}" r="3" fill="url(#amberHalo)"/>'
            f'<circle cx="{f(cx)}" cy="{f(cy)}" r="1.3" fill="{AMBER}"/>'
            f'<circle cx="{f(cx - 0.35)}" cy="{f(cy - 0.4)}" r="0.45" fill="#fff6dc"/>')


REPEAT_ARROW = ("M2.58 .09H7.41Q8.2 .09 8.75 .63L9.38 1.27Q9.78 1.67 9.78 2.21V3.02Q9.78 3.57 9.36 3.98L8.72 4.62Q8.2 5.14 7.43 5.14H2.66"
                "Q2.06 5.14 1.51 4.61L.49 5.63Q.25 5.86 .25 5.52V2.93Q.25 2.79 .39 2.79H3.05Q3.24 2.79 3.1 2.94L2.15 3.94Q2.38 4.14 2.68 4.14H7.43"
                "Q7.78 4.14 8.02 3.91L8.66 3.27Q8.78 3.15 8.78 3.02V2.21Q8.78 2.08 8.68 1.97L8.04 1.33Q7.8 1.09 7.41 1.09H2.58C1.88 1.09 1.47 1.43 1.25 1.97"
                "Q1.05 2.43 .63 2.24Q.2 2.05 .37 1.64C.76 .67 1.53 .09 2.58 .09Z")  # Base's repeat mark, the original's bent arrowhead


def toggle(x, y, w, h, text, led_on=False, pressed=False, is_repeat=False):
    """A dark key with an amber LED on the left; on: LED and legend lit (the plug-ins' keys)"""
    kx, ky, kw, kh = (x, y + 0.85, w, h - 1.85) if h == 15 else (x, y, w, h)
    off = 0.4 if pressed else 0
    out = [dark_key(kx, ky, kw, kh, pressed), led(kx + 4.3 + off, ky + kh / 2 - 0.15 + off, led_on)]
    if is_repeat:
        fill = AMBER_HOT if led_on else LABEL
        glow = f'<path d="{REPEAT_ARROW}" fill="none" stroke="#ff9a00" stroke-width="1.2" opacity="0.25"/>' if led_on else ""
        out.append(f'<g transform="translate({f(x + 11.65 + off)} {f(y + 4.74 + off)})">{glow}<path d="{REPEAT_ARROW}" fill="{fill}"/></g>')
    else:
        size = 7.0 if text == "SHUFFLE" else 6.6
        cx, base = kx + 7.4 + (kw - 8.4) / 2 + off, ky + kh / 2 + size * 0.36 + off
        out.append(kit.glow_text(cx, base, text, size, spacing=0.3, strength=0.8) if led_on else kit.text(cx, base, text, size, LABEL, "middle", 0.3))
    return "\n".join(out)


TRANSPORT = {  # Base's glyph outlines, centred on the key
    "prev": "M-5.1 -4.3H-3.37V4.3H-5.1ZM3.66 -4.38Q4.1 -4.6 4.1 -4.15V4.2Q4.1 4.6 3.66 4.35L-2.45 .32Q-2.86 0 -2.45 -.32Z",
    "play": "M-3.95 -4.48Q-3.95 -4.93 -3.5 -4.74L4.24 -.34Q4.78 0 4.24 .34L-3.5 4.74Q-3.95 4.93 -3.95 4.48Z",
    "pause": "M-4 -4.38H-1.46L-1.11 -4.03V4.05L-1.46 4.4H-4L-4.35 4.05V-4.03ZM1.48 -4.38H4.01L4.36 -4.03V4.05L4.01 4.4H1.48L1.13 4.05V-4.03Z",
    "stop": "M-3.93 -4.24H3.9L4.25 -3.89V3.9L3.9 4.25H-3.93L-4.28 3.9V-3.89Z",
    "next": "M-3.66 -4.38Q-4.1 -4.6 -4.1 -4.15V4.2Q-4.1 4.6 -3.66 4.35L2.45 .32Q2.86 0 2.45 -.32ZM3.37 -4.3H5.1V4.3H3.37Z",
    "eject": "M-.37 -4.09Q0 -4.47 .37 -4.09L4.42 .13Q4.71 .48 4.2 .48H-4.2Q-4.71 .48 -4.42 .13ZM-4.3 2.48H4.3L4.55 2.73V4.05H-4.55V2.73Z",
}


def transport_glyph(kind, x, y, w, h, pressed=False):
    cx, cy = x + w / 2 + (0.4 if pressed else 0), y + (h - 1) / 2 + (0.46 if pressed else 0)
    d = TRANSPORT[kind]
    glow = f'<path d="{d}" fill="none" stroke="#ff9a00" stroke-width="1.6" stroke-linejoin="round" opacity="0.3"/>' if pressed else ""
    return (f'<g transform="translate({f(cx)} {f(cy)}) scale(.8 .74)">{glow}'
            f'<path d="{d}" fill="{AMBER_HOT if pressed else LABEL}"/></g>')


def well_box(x, y, w, h, fill="#000000"):
    """Base's inset box as a plug-in well: LCD glass for displays, a groove for the rest"""
    face = LCD if fill == "#000000" else "url(#groove)"
    return "\n".join([
        f'<rect x="{f(x - 1)}" y="{f(y - 1)}" width="{f(w + 2)}" height="{f(h + 2)}" rx="0.8" fill="#050607"/>',
        f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{face}"/>',
        hline(x, y, w, "#000000", 0.5, 0.6),
        hline(x - 0.5, y + h + 0.6, w + 1, "#5a616b", 0.5, 0.55),
        vline(x + w + 0.5, y, h + 0.6, "#5a616b", 0.4, 0.35),
    ])


# --- thumbs and LED meters ---

def cap(x, y, w, h, pressed, grips="v"):
    """The Enhancer's silver slider cap; pressed: amber, as on the plug-ins"""
    # centred in the sprite (MacAmp centres the sprite on the track), the shadow inside it: a cut shadow reads as a seam
    out = [f'<rect x="{f(x + 0.5)}" y="{f(y + 0.9)}" width="{f(w - 1)}" height="{f(h - 0.9)}" rx="1.4" fill="#000000" opacity="0.5"/>',
           f'<rect x="{f(x + 0.5)}" y="{f(y + 0.3)}" width="{f(w - 1)}" height="{f(h - 1.3)}" rx="1.4" '
           f'fill="url(#{"capPressed" if pressed else "cap"})" stroke="#0a0b0d" stroke-width="0.5"/>',
           hline(x + 1.5, y + 0.8, w - 3, "#ffffff", 0.5, 0.9)]
    dark = "#5a3407" if pressed else "#2a2d33"
    if grips == "v":
        mid = x + w / 2
        for gx in (mid - 1.6, mid - 0.45, mid + 0.7):
            out.append(vline(gx, y + 2.6, h - 5.2, dark, 0.45, 0.85))
            out.append(vline(gx + 0.45, y + 2.6, h - 5.2, "#ffffff", 0.3, 0.5))
    else:
        mid = y + (h - 0.7) / 2  # the body runs y+0.3 .. y+h-1
        for gy in (mid - 1.4, mid + 0.6):  # two grooves 2 points apart, a light edge under each (as Base HD's "=")
            out.append(hline(x + 2.8, gy, w - 5.6, dark, 0.55, 0.9))
            out.append(hline(x + 2.8, gy + 0.55, w - 5.6, "#ffffff", 0.35, 0.6))
    return "\n".join(out)


def segment(x, y, w, h, lit):
    if not lit:
        return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="0.5" fill="url(#segOff)"/>'
                + hline(x + 0.4, y + 0.3, w - 0.8, "#6b5326", 0.4, 0.35))
    return (f'<rect x="{f(x - 0.6)}" y="{f(y - 0.6)}" width="{f(w + 1.2)}" height="{f(h + 1.2)}" rx="1" fill="#ff8a00" opacity="0.28"/>'
            f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="0.5" fill="url(#segOn)"/>'
            + hline(x + 0.4, y + 0.4, w - 0.8, "#fff6dc", 0.6, 0.85))


def meter(x, y, w, color=None, frame=None, balance=None):
    """VOLUME/BALANCE frame: the Enhancer's LED track, lit up to the thumb (volume) or from the centre (balance)"""
    frame = b.VOLUME_28_COLORS.index(color) if frame is None else frame
    balance = w < 40 if balance is None else balance
    gx, gy, gw, gh = x, y + 3.35, w, 6.4
    out = [f'<rect x="{f(gx)}" y="{f(gy)}" width="{f(gw)}" height="{f(gh)}" rx="1.6" fill="url(#groove)"/>',
           hline(gx + 1.5, gy + gh, gw - 3, "#4a515b", 0.5, 0.6)]
    n = round((gw - 2) / 3.2)
    step = (gw - 2) / n
    frac = frame / 27
    for i in range(n):
        sx = gx + 1 + i * step + 0.45
        centre = sx - gx + (step - 0.9) / 2
        if balance:  # thumb centre 7 + pos * 24 in the 38-wide slider: |balance| moves it frac * 12 from the middle
            lit = abs(centre - gw / 2) < frac * 12
        else:        # thumb centre 7 + frac * 54 in the 68-wide slider, the groove starting 2 in
            lit = frame > 0 and centre < 5 + frac * 54
        out.append(segment(sx, gy + 1, step - 0.9, gh - 2, lit))
    return "\n".join(out)


def vol_or_bal(is_balance=False):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="68" height="433" viewBox="0 0 68 433">', defs()]
    for frame in range(28):
        parts.append(meter(10 if is_balance else 2, frame * 15, 36 if is_balance else 64, frame=frame, balance=is_balance))
    parts += [cap(0, 422, 14, 11, True), cap(15, 422, 14, 11, False), "</svg>"]
    return "\n".join(parts)


def eq_track(x, y, color):
    """A vertical LED column lit from 0 dB to the band's level: boosts up, cuts down"""
    frame = b.EQ_28_COLORS.index(color)
    gx, gy, gw, gh = x + 3, y + 2, 7, 59  # centred at 6.5 of the 14-point slot, under the thumb MacAmp draws at x 1
    out = [f'<rect x="{f(gx)}" y="{f(gy)}" width="{f(gw)}" height="{f(gh)}" rx="1.6" fill="url(#groove)"/>',
           vline(gx + gw, gy + 1.5, gh - 3, "#4a515b", 0.5, 0.6)]
    n = 18
    step = (gh - 2) / n
    level = 6.5 + (27 - frame) / 27 * 50  # thumb centre, from the track's top (where MacAmp draws the thumb)
    lo, hi = sorted((31.5, level))
    for i in range(n):
        sy = gy + 1 + i * step + 0.45
        centre = sy - y + (step - 0.9) / 2
        out.append(segment(gx + 1, sy, gw - 2, step - 0.9, lo - step / 2 < centre < hi + step / 2 and abs(level - 31.5) > 1))
    return f'<g>{"".join(out)}</g>'


# --- swap the look, keep the places ---

_GEN_LETTER = re.compile(r'<text x="[^"]*" y="(\d+)\.1" text-anchor="middle" fill="[^"]*" font-family="Arial Black[^>]*>([A-Z])</text>')


def gen_sheet():
    """Base's GEN with the title face of the windows: each letter clipped to its cell, so the glow never reaches the
    delimiters MacAmp cuts the alphabet by. Active row lit amber, inactive unlit."""
    cells = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", b.GEN_LETTER_RANGES))

    def letter(match):
        row_y, ch = int(match.group(1)) - 6, match.group(2)
        x0, x1 = cells[ch]
        cx, clip = (x0 + x1 + 1) / 2, f"gen{ch}{row_y}"
        glyph = (kit.glow_text(cx, row_y + 6, ch, TITLE_SIZE, spacing=0) if row_y == 88
                 else kit.text(cx, row_y + 6, ch, TITLE_SIZE, DIM, "middle", 0))
        return (f'<clipPath id="{clip}"><rect x="{x0}" y="{row_y}" width="{x1 + 1 - x0}" height="7"/></clipPath>'
                f'<g clip-path="url(#{clip})">{glyph}</g>')
    svg, count = _GEN_LETTER.subn(letter, BASE_GEN())
    assert count == 52, count
    return svg


def genex_arrow(x, y, direction, pressed=False):
    """A scrollbar arrow on a dark key: light glyph, amber while pressed (Base's was dark, for its silver key)"""
    off = 0.5 if pressed else 0.0
    cx, cy = x + 7 + off, y + 7 + off
    points = {"up": ((0, -3), (3.6, 2.2), (-3.6, 2.2)), "down": ((-3.6, -2.2), (3.6, -2.2), (0, 3)),
              "left": ((-2.8, 0), (2.4, -3.6), (2.4, 3.6)), "right": ((-2.4, -3.6), (2.8, 0), (-2.4, 3.6))}[direction]
    pts = " ".join(f"{f(cx + dx)},{f(cy + dy)}" for dx, dy in points)
    return dark_key(x, y, 14, 14, pressed) + f'<polygon points="{pts}" fill="{AMBER_HOT if pressed else LABEL}" stroke-linejoin="round"/>'


def genex_sheet():
    """Base's GENEX with the sprite cells on the colours they're drawn over: the cyan key colour MacAmp reads round
    them otherwise showed in the rounded corners of the keys. Buttons on the window, scrollbar art on the scrollbar."""
    svg = BASE_GENEX()
    key = '<rect width="130" height="75" fill="#00c6ff"/>'
    assert svg.count(key) == 1
    under = ('<rect x="0" y="0" width="47" height="30" fill="#383757"/>'  # GENEX windowBackground (slot 2)
             '<rect x="0" y="31" width="112" height="28" fill="#24243c"/>')  # scrollbarBackground (slot 14)
    return svg.replace(key, key + under)


def _ramp(n, top, bottom):
    a = [int(top[i:i + 2], 16) for i in (1, 3, 5)]
    z = [int(bottom[i:i + 2], 16) for i in (1, 3, 5)]
    return ["#" + "".join(f"{round(a[c] + (z[c] - a[c]) * k / (n - 1)):02x}" for c in range(3)) for k in range(n)]


b.EQ_GRAPH_19_COLORS = _ramp(19, AMBER_HOT, "#c25400")
b.SPEC_16_PALETTE = _ramp(16, AMBER_HOT, "#9a4a00")
b.build_defs = defs
b.window_chassis_frame_svg = chassis_frame
b.gold_rail_svg = rails
b.window_title_label = title_plate
b.hardware_label = label
b.titlebar_btn_svg = kit.title_key
b.titlebar_strip_svg = main_title
b.eq_titlebar_svg = eq_title
b.pl_top_row_svg = pl_title
b.silver_button_svg = dark_key
b.toggle_button_svg = toggle
b.transport_button_glyph_svg = transport_glyph
b.inset_box_svg = well_box
b.slider_thumb_svg = lambda x, y, w=14, h=11, pressed=False: cap(x, y, w, h, pressed)
b.eq_slider_thumb_svg = lambda x, y, pressed=False: cap(x, y, 11, 11, pressed, "h")
b.posbar_thumb_svg = lambda x, y, pressed=False: cap(x, y, 29, 10, pressed)
b.playlist_scroll_thumb_svg = lambda x, pressed=False: cap(x, 53, 8, 18, pressed, "h")
b.horizontal_meter_svg = meter
b.build_vol_or_bal_svg = vol_or_bal
b.eq_track_svg = eq_track
b.titlebar_chrome_bg_svg = title_chrome
b.pl_frame_piece_svg = pl_piece
b.build_gen_svg = gen_sheet
b.genex_arrow_btn_svg = genex_arrow
b.build_genex_svg = genex_sheet


def build_sheets(decoded):
    """The Base sheets and preview, drawn with the swapped look, in one palette"""
    return [(label_, name, restyle(svg.replace("#1724f3", "#3d2b0e")), x, y)  # preview's selected row: PLEDIT.TXT's SelectedBG
            for label_, name, svg, x, y in b.build_sheets(decoded)]


if __name__ == "__main__":  # self-check of the palette rules
    assert restyle("#00fc00") == "#fca714" and restyle("#000000") == LCD and restyle("#00c6ff") == "#00c6ff"
    assert restyle("#131528").startswith("#") and restyle("#e02c15") == "#e02c15"  # navy greyed, red kept
    assert restyle("#454b55") == "#454b55" and restyle(BODY) == BODY  # the plug-ins' graphite passes as it is
    print("ok")
