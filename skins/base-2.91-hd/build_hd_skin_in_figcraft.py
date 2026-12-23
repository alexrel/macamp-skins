"""Editable 1× vector sheets for the base-2.91-hd remaster."""

from PIL import Image

# ---------------------------------------------------------------------------
# Authentic 28-Step Color Ramps & Palette Constants (sampled from base-2.91)
# ---------------------------------------------------------------------------

VOLUME_28_COLORS = [
    "#229809", "#39b719", "#4bc61d", "#5ed51a", "#72e01a", "#86e814", "#95e916",
    "#a3e91b", "#a7e91e", "#bae51b", "#c9e220", "#d5e01f", "#dede21", "#dfd71c",
    "#e0da30", "#e0c930", "#e0c930", "#e0c930", "#e0b228", "#e09228", "#e09228",
    "#d97c1f", "#c6780f", "#e0721e", "#e05c1e", "#e04c1e", "#e02c15", "#e00e15",
]

EQ_28_COLORS = [
    "#69e509", "#71ef07", "#7cf706", "#86fc06", "#91ff07", "#9dff06", "#aaff07",
    "#b1ff08", "#baff09", "#c4ff08", "#ceff09", "#d8fe09", "#f2fd06", "#fff206",
    "#ffe50a", "#ffdb08", "#ffca03", "#ffae00", "#ff9b02", "#ff9200", "#ff8700",
    "#ff7e00", "#ff7501", "#ff6901", "#ff6104", "#ff5206", "#ff450b", "#fa3c0d",
]

EQ_GRAPH_19_COLORS = [
    "#d3221b", "#ef5221", "#ef7b21", "#e09228", "#e09228", "#e09228", "#e0b228",
    "#efdc31", "#efdc31", "#efdc31", "#d2eb35", "#d2eb35", "#a4e238", "#a4e238",
    "#89e230", "#71cd34", "#5ab02c", "#2a9a16", "#2a9a16",
]

SPEC_16_PALETTE = [
    "#ef3110", "#ce2910", "#d65a00", "#d66600",
    "#d67300", "#c67b08", "#dea518", "#d6b521",
    "#bdde29", "#94de21", "#29ce10", "#32be10",
    "#39b510", "#319c08", "#299400", "#188408",
]


# ---------------------------------------------------------------------------
# Shared SVG Defs & Reusable Classic Winamp 2.91 Vector Primitives
# ---------------------------------------------------------------------------

def build_defs():
    return """
  <defs>
    <!-- Main body horizontal metallic slate gradient (matches MAIN.BMP cross-section) -->
    <linearGradient id="bodyGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#202036"/>
      <stop offset="14%" stop-color="#272940"/>
      <stop offset="44%" stop-color="#36395a"/>
      <stop offset="66%" stop-color="#303351"/>
      <stop offset="86%" stop-color="#2a2d49"/>
      <stop offset="100%" stop-color="#22243e"/>
    </linearGradient>

    <linearGradient id="footerSlate" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#30324f"/>
      <stop offset="55%" stop-color="#2b2d47"/>
      <stop offset="100%" stop-color="#24263c"/>
    </linearGradient>

    <!-- Titlebar deep slate background gradient -->
    <linearGradient id="titleBgGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#525775"/>
      <stop offset="16%" stop-color="#353851"/>
      <stop offset="68%" stop-color="#2a2c47"/>
      <stop offset="88%" stop-color="#22243b"/>
      <stop offset="100%" stop-color="#171829"/>
    </linearGradient>

    <!-- Active gold cylindrical bar gradient -->
    <linearGradient id="goldBarGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#5e360a"/>
      <stop offset="14%" stop-color="#d3a741"/>
      <stop offset="23%" stop-color="#fff2a4"/>
      <stop offset="38%" stop-color="#ffe274"/>
      <stop offset="49%" stop-color="#b17921"/>
      <stop offset="71%" stop-color="#edb743"/>
      <stop offset="85%" stop-color="#fff6b8"/>
      <stop offset="100%" stop-color="#5d350d"/>
    </linearGradient>

    <!-- Inactive dimmed bronze bar gradient -->
    <linearGradient id="dimBarGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#44300f"/>
      <stop offset="15%" stop-color="#896d35"/>
      <stop offset="28%" stop-color="#d7be77"/>
      <stop offset="39%" stop-color="#c7a963"/>
      <stop offset="51%" stop-color="#78541f"/>
      <stop offset="75%" stop-color="#ad853b"/>
      <stop offset="88%" stop-color="#e2ca87"/>
      <stop offset="100%" stop-color="#46300e"/>
    </linearGradient>

    <linearGradient id="btnNormalGrad" x1="0" y1="0" x2="0.08" y2="1">
      <stop offset="0%" stop-color="#c1cddd"/>
      <stop offset="19%" stop-color="#b6c3d3"/>
      <stop offset="46%" stop-color="#b2bfd0"/>
      <stop offset="74%" stop-color="#b8c5d5"/>
      <stop offset="100%" stop-color="#c0cddd"/>
    </linearGradient>
    <linearGradient id="btnPressedGrad" x1="0" y1="0" x2="0.12" y2="1">
      <stop offset="0%" stop-color="#69778e"/>
      <stop offset="43%" stop-color="#8c9caf"/>
      <stop offset="100%" stop-color="#acb9c9"/>
    </linearGradient>
    <linearGradient id="capTop" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8797aa"/>
      <stop offset="15%" stop-color="#becbd5"/>
      <stop offset="39%" stop-color="#e3ebf2"/>
      <stop offset="57%" stop-color="#fbfdff"/>
      <stop offset="72%" stop-color="#f6fbff"/>
      <stop offset="92%" stop-color="#c6d5e5"/>
      <stop offset="100%" stop-color="#b7c4d3"/>
    </linearGradient>
    <linearGradient id="capLeft" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#9aacc2"/>
      <stop offset="16%" stop-color="#c4d0e0"/>
      <stop offset="45%" stop-color="#f6fbff"/>
      <stop offset="63%" stop-color="#fafdff"/>
      <stop offset="76%" stop-color="#e7eef9"/>
      <stop offset="93%" stop-color="#bccbdd"/>
      <stop offset="100%" stop-color="#aab9cc"/>
    </linearGradient>
    <linearGradient id="capRight" x1="0" y1="0" x2="1" y2="0.18">
      <stop offset="0%" stop-color="#b8c5d5"/>
      <stop offset="24%" stop-color="#a4b3c8"/>
      <stop offset="54%" stop-color="#798ca6"/>
      <stop offset="80%" stop-color="#526787"/>
      <stop offset="100%" stop-color="#38445c"/>
    </linearGradient>
    <linearGradient id="capBottom" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a3b2c7"/>
      <stop offset="29%" stop-color="#919fb5"/>
      <stop offset="51%" stop-color="#7888a1"/>
      <stop offset="73%" stop-color="#52637e"/>
      <stop offset="100%" stop-color="#3c4963"/>
    </linearGradient>
    <linearGradient id="pressedTop" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#2a3144"/>
      <stop offset="63%" stop-color="#56657c"/>
      <stop offset="100%" stop-color="#a9bbce"/>
    </linearGradient>
    <linearGradient id="pressedLeft" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2d3648"/>
      <stop offset="62%" stop-color="#5e6e86"/>
      <stop offset="100%" stop-color="#9bacbe"/>
    </linearGradient>

    <!-- Vertical gold scrollbar handle gradient -->
    <linearGradient id="goldVertGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#49300e"/>
      <stop offset="17%" stop-color="#ce9a46"/>
      <stop offset="33%" stop-color="#fff2a7"/>
      <stop offset="53%" stop-color="#dfad4d"/>
      <stop offset="77%" stop-color="#99641f"/>
      <stop offset="100%" stop-color="#342009"/>
    </linearGradient>

    <linearGradient id="titleType" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fbfdff"/>
      <stop offset="48%" stop-color="#e2e9f5"/>
      <stop offset="85%" stop-color="#b7c4dc"/>
      <stop offset="100%" stop-color="#a2b0ca"/>
    </linearGradient>

    <!-- Vertical 3D metallic tab bar next to Playlist ADD/REM/SEL/MISC/LIST buttons -->
    <linearGradient id="plTabGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#344258"/>
      <stop offset="22%" stop-color="#8296af"/>
      <stop offset="48%" stop-color="#bccde0"/>
      <stop offset="70%" stop-color="#e2edf8"/>
      <stop offset="100%" stop-color="#607490"/>
    </linearGradient>

    <!-- Lightning badge gold gradient -->
    <linearGradient id="boltGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffe98a"/>
      <stop offset="45%" stop-color="#e89a20"/>
      <stop offset="100%" stop-color="#8c4606"/>
    </linearGradient>
    <linearGradient id="capBevel" x1="0" y1="0" x2="0.45" y2="1">
      <stop offset="0%" stop-color="#f0f6fa"/>
      <stop offset="34%" stop-color="#b2bfca"/>
      <stop offset="68%" stop-color="#768493"/>
      <stop offset="100%" stop-color="#4a5767"/>
    </linearGradient>
    <linearGradient id="wellGlass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0a0d17"/>
      <stop offset="24%" stop-color="#030407"/>
      <stop offset="100%" stop-color="#020305"/>
    </linearGradient>
    <linearGradient id="deckLight" x1="0" y1="0" x2="0.18" y2="1">
      <stop offset="0%" stop-color="#8a8db9" stop-opacity="0.17"/>
      <stop offset="28%" stop-color="#64719a" stop-opacity="0.09"/>
      <stop offset="68%" stop-color="#464a79" stop-opacity="0"/>
      <stop offset="100%" stop-color="#0d0f21" stop-opacity="0.24"/>
    </linearGradient>
    <linearGradient id="ledSocket" x1="0" y1="0" x2="0.75" y2="1">
      <stop offset="0%" stop-color="#2b3548"/>
      <stop offset="38%" stop-color="#66788c"/>
      <stop offset="65%" stop-color="#cad4e1"/>
      <stop offset="100%" stop-color="#f2fbff"/>
    </linearGradient>
    <linearGradient id="ledOn" x1="0" y1="0" x2="0.04" y2="1">
      <stop offset="0%" stop-color="#287500"/>
      <stop offset="26%" stop-color="#71ff14"/>
      <stop offset="54%" stop-color="#8cff00"/>
      <stop offset="73%" stop-color="#35f600"/>
      <stop offset="100%" stop-color="#169400"/>
    </linearGradient>
    <linearGradient id="ledOff" x1="0" y1="0" x2="0.45" y2="1">
      <stop offset="0%" stop-color="#0c1b13"/>
      <stop offset="48%" stop-color="#25452d"/>
      <stop offset="100%" stop-color="#122716"/>
    </linearGradient>
    <linearGradient id="letterInk" x1="0" y1="0" x2="0.2" y2="1">
      <stop offset="0%" stop-color="#151e2d"/>
      <stop offset="100%" stop-color="#293347"/>
    </linearGradient>
    <linearGradient id="phosphor" x1="0" y1="0" x2="0.05" y2="1">
      <stop offset="0%" stop-color="#b5ff73"/>
      <stop offset="28%" stop-color="#6bff24"/>
      <stop offset="62%" stop-color="#52ff0a"/>
      <stop offset="100%" stop-color="#33dc05"/>
    </linearGradient>
    <linearGradient id="glyphFloor" x1="0" y1="0" x2="0.22" y2="1">
      <stop offset="0%" stop-color="#8291a8"/>
      <stop offset="60%" stop-color="#8e9eb3"/>
      <stop offset="100%" stop-color="#a7b6c9"/>
    </linearGradient>
    <linearGradient id="goldSlideFace" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#806127"/>
      <stop offset="24%" stop-color="#d4ad56"/>
      <stop offset="36%" stop-color="#ffe4a2"/>
      <stop offset="58%" stop-color="#cc9d43"/>
      <stop offset="100%" stop-color="#70501e"/>
    </linearGradient>
    <linearGradient id="seekMetal" x1="0" y1="0" x2=".12" y2="1">
      <stop offset="0%" stop-color="#fff3bd"/>
      <stop offset="23%" stop-color="#edc871"/>
      <stop offset="68%" stop-color="#ae7d32"/>
      <stop offset="92%" stop-color="#f6d78a"/>
      <stop offset="100%" stop-color="#b5853c"/>
    </linearGradient>
    <linearGradient id="seekGrip" x1="0" y1="0" x2="0.15" y2="1">
      <stop offset="0%" stop-color="#9b6520"/>
      <stop offset="23%" stop-color="#fff2aa"/>
      <stop offset="43%" stop-color="#e7b550"/>
      <stop offset="74%" stop-color="#ffdc82"/>
      <stop offset="100%" stop-color="#87541c"/>
    </linearGradient>
    <linearGradient id="trackRecess" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#070813"/>
      <stop offset="13%" stop-color="#0c0e1e"/>
      <stop offset="29%" stop-color="#181a31"/>
      <stop offset="68%" stop-color="#272b49"/>
      <stop offset="86%" stop-color="#30344c"/>
      <stop offset="97%" stop-color="#8189a2"/>
      <stop offset="100%" stop-color="#abb5ce"/>
    </linearGradient>
    <linearGradient id="verticalMeterLight" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#331909" stop-opacity=".49"/>
      <stop offset="15%" stop-color="#59320e" stop-opacity=".14"/>
      <stop offset="29%" stop-color="#faff1e" stop-opacity=".18"/>
      <stop offset="48%" stop-color="#ffff54" stop-opacity=".42"/>
      <stop offset="62%" stop-color="#ffef33" stop-opacity=".27"/>
      <stop offset="80%" stop-color="#ffc607" stop-opacity=".11"/>
      <stop offset="100%" stop-color="#361907" stop-opacity=".50"/>
    </linearGradient>
    <linearGradient id="horizontalMeterLight" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#212229" stop-opacity="0.76"/>
      <stop offset="19%" stop-color="#2a4721" stop-opacity="0.29"/>
      <stop offset="39%" stop-color="#d6ff76" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="#f2ff9f" stop-opacity="0.65"/>
      <stop offset="73%" stop-color="#b8ff2f" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="#0a2c09" stop-opacity="0.48"/>
    </linearGradient>
    <linearGradient id="previewCurve" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffae19"/>
      <stop offset="27%" stop-color="#ffdd25"/>
      <stop offset="44%" stop-color="#d8f51b"/>
      <stop offset="76%" stop-color="#ffb014"/>
      <stop offset="100%" stop-color="#ff8f13"/>
    </linearGradient>
    <linearGradient id="faceReflection" x1="0" y1="0" x2="1" y2="0.14">
      <stop offset="0%" stop-color="#c7dbef" stop-opacity="0.13"/>
      <stop offset="23%" stop-color="#f4faff" stop-opacity="0.38"/>
      <stop offset="42%" stop-color="#f0f8ff" stop-opacity="0.28"/>
      <stop offset="57%" stop-color="#e4eef9" stop-opacity="0.08"/>
      <stop offset="84%" stop-color="#101a2b" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="#374458" stop-opacity="0.18"/>
    </linearGradient>
    <linearGradient id="goldPocket" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#391b04"/>
      <stop offset="26%" stop-color="#81501b"/>
      <stop offset="65%" stop-color="#b47d2a"/>
      <stop offset="90%" stop-color="#d3a546"/>
      <stop offset="100%" stop-color="#fff0a0"/>
    </linearGradient>
    <linearGradient id="meterSocket" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#080a13"/>
      <stop offset="17%" stop-color="#25283e"/>
      <stop offset="68%" stop-color="#35425e"/>
      <stop offset="88%" stop-color="#65748d"/>
      <stop offset="100%" stop-color="#bdc7dc"/>
    </linearGradient>
  </defs>
"""


def hline_svg(x, y, w, color):
    """Crisp 1px horizontal line at integer row y (avoids FigCraft's SVG importer misclassifying thin wide rects as ELLIPSE)."""
    return f'<line x1="{x}" y1="{y + 0.5}" x2="{x + w}" y2="{y + 0.5}" stroke="{color}" stroke-width="1"/>'


def vline_svg(x, y, h, color):
    """Crisp 1px vertical line at integer column x."""
    return f'<line x1="{x + 0.5}" y1="{y}" x2="{x + 0.5}" y2="{y + h}" stroke="{color}" stroke-width="1"/>'


RIM_LIGHT = {
    'north': [(0.0, '090b17'), (0.17, '525872'), (0.29, 'ccd5ed'), (0.38, 'f3f6ff'), (0.5, '7b84a3'), (0.74, '4a516c'), (1.0, '181c30')],
    'west': [(0.0, '0a0c17'), (0.17, '5d6583'), (0.29, 'd3dbf1'), (0.4, 'a4aecb'), (0.73, '4e566e'), (1.0, '171b2e')],
    'east': [(0.0, '141729'), (0.43, '4c5571'), (0.59, '8b95b0'), (0.75, 'c9d2ed'), (0.83, '69728e'), (1.0, '0a0b17')],
    'south': [(0.0, '121426'), (0.36, '48506a'), (0.56, '929cb8'), (0.64, 'e2ebfc'), (0.76, '7e89a4'), (0.91, '343952'), (1.0, '0a0c18')],
}


def rim_strip_svg(side, cross_start, cross_end, axis_start, axis_end, trim_start=(0, 0), trim_end=(0, 0)):
    """Parallel strokes keep the bevel flat in FigCraft and join along the corner cut."""
    stops = RIM_LIGHT[side]
    horizontal = side in ("north", "south")
    count = round((cross_end - cross_start) * 8)
    step = (cross_end - cross_start) / count
    strips = []
    for i in range(count):
        t = (i + .5) / count
        position = cross_start + (i + .5) * step
        (a, low), (b, high) = next((p, q) for p, q in zip(stops, stops[1:]) if p[0] <= t <= q[0])
        opacity = (t - a) / (b - a)
        color = "".join(f"{round(int(low[j:j+2], 16) * (1-opacity) + int(high[j:j+2], 16) * opacity):02x}"
                        for j in (0, 2, 4))
        start = axis_start + trim_start[0] + t * (trim_start[1] - trim_start[0])
        end = axis_end - trim_end[0] - t * (trim_end[1] - trim_end[0])
        x1, y1, x2, y2 = (start, position, end, position) if horizontal else (position, start, position, end)
        strips.append(f'<line x1="{x1:.4f}" y1="{y1:.4f}" x2="{x2:.4f}" y2="{y2:.4f}" stroke="#{color}" stroke-width="{step+.037:.4f}"/>')
    return "".join(strips)


def window_chassis_frame_svg(w=275, h=116):
    """Two inset bevels occupy the stock edge and meet at mitred corners."""
    outer = (0, 2.25)
    inner = (0, 1.57)
    outer_lo = (2.25, 0)
    return f"""
    <rect width="{w}" height="{h}" fill="#080a13"/>
    <rect x="2.68" y="2.68" width="{w-5.36}" height="{h-5.36}" fill="#131528"/>
    <rect x="6.72" y="16.15" width="{w-13.44}" height="{h-22.52}" fill="url(#bodyGrad)"/>
    <rect x="6.72" y="16.15" width="{w-13.44}" height="{h-22.52}" fill="url(#deckLight)"/>
    {rim_strip_svg("north", .45, 2.7, .45, w-.45, outer, outer)}
    {rim_strip_svg("south", h-2.7, h-.45, .45, w-.45, outer_lo, outer_lo)}
    {rim_strip_svg("west", .45, 2.7, .45, h-.45, outer, outer)}
    {rim_strip_svg("east", w-2.7, w-.45, .45, h-.45, outer_lo, outer_lo)}
    {rim_strip_svg("north", 14.6, 16.15, 5.15, w-5.15, inner, inner)}
    {rim_strip_svg("south", h-6.37, h-4.82, 5.15, w-5.15, inner[::-1], inner[::-1])}
    {rim_strip_svg("west", 5.15, 6.72, 14.6, h-4.82, (0, 1.55), (0, 1.55))}
    {rim_strip_svg("east", w-6.72, w-5.15, 14.6, h-4.82, (1.55, 0), (1.55, 0))}
    """


def tile_inner_corner_svg(x, y, horizontal_end, vertical_end, *, right=False, bottom=False):
    """Join the two one-pixel frame faces within their original corner footprint."""
    sx, ex = x - .20, x + 1.12
    sy, ey = y - .22, y + (1.33 if not bottom else 1.14)
    horizontal_trim = (1.32, 0) if bottom else (0, 1.32)
    vertical_trim = (ey-sy, 0) if right else (0, ey-sy)
    horizontal = rim_strip_svg(
        "south" if bottom else "north", sy, ey,
        horizontal_end if right else sx, ex if right else horizontal_end,
        trim_start=(0, 0) if right else horizontal_trim,
        trim_end=horizontal_trim if right else (0, 0),
    )
    vertical = rim_strip_svg(
        "east" if right else "west", sx, ex,
        vertical_end if bottom else sy, ey if bottom else vertical_end,
        trim_start=(0, 0) if bottom else vertical_trim,
        trim_end=vertical_trim if bottom else (0, 0),
    )
    return horizontal + vertical


def custom_right_frame_svg(right, top, bottom, *, footer=False):
    """Use the playlist's right-edge cross-section on the custom window tiles."""
    outer_end = bottom - .45 if footer else bottom
    inner_end = bottom - 4.82 if footer else bottom
    parts = [
        f'<rect x="{right-3.32}" y="{top}" width="3.32" height="{bottom-top}" fill="#131528"/>',
        rim_strip_svg("east", right-2.7, right-.45, top, outer_end,
                      (0, 0), (2.25, 0) if footer else (0, 0)),
        rim_strip_svg("east", right-6.72, right-5.15, top, inner_end,
                      (0, 0), (1.55, 0) if footer else (0, 0)),
    ]
    if footer:
        parts.append(rim_strip_svg("south", bottom-2.7, bottom-.45, right-125, right-.45, trim_end=(2.25,0)))
        parts.append(rim_strip_svg("south", bottom-6.37, bottom-4.82, right-125, right-5.15, trim_end=(1.57,0)))
    return "".join(parts)


def content_edge_svg(x0, x1, y0, y1, side):
    """Winamp's one-pixel rim round a window's content, so it sits inside the window: dark above and to the left,
    lit below and to the right. `side` is the content's edge this row or column runs along."""
    if side == "top":
        return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="1" fill="#141420"/>'
    if side == "left":
        return f'<rect x="{x0}" y="{y0}" width="1" height="{y1-y0}" fill="#141420"/>'
    if side == "right":
        return rim_strip_svg("east", x0, x0 + .88, y0, y1)
    return rim_strip_svg("south", y0, y0 + .88, x0, x1)


def eq_graph_grid_svg(x, y):
    """The equalizer graph's grid (113 × 19) as in the original: ten lines every 12 px from x 2 to 110 (2 px left over
    on both sides), and the middle 0 dB line. No fill: the window's own background shows through."""
    grid = 'stroke="#65748d" stroke-width=".6"'  # the middle line too: MacAmp's preamp line marks the level itself
    lines = "".join(f'<line x1="{x + 2.5 + 12 * i}" y1="{y}" x2="{x + 2.5 + 12 * i}" y2="{y + 19}" {grid}/>' for i in range(10))
    return lines + f'<line x1="{x}" y1="{y + 9.5}" x2="{x + 113}" y2="{y + 9.5}" {grid}/>'


def resize_grip_svg(x, y, lengths=(12, 8, 4)):
    parts = []
    for n, length in enumerate(lengths):
        top = y - length
        start = x - length
        parts.extend([
            f'<path d="M{start-.12} {y+.20}L{x+.18} {top-.10}" stroke="#111522" stroke-width="1.24" stroke-linecap="round"/>',
            f'<path d="M{start-.14} {y-.27}L{x-.14} {top-.27}" stroke="#b6c3dc" stroke-width=".38" stroke-linecap="round" opacity="{.81-n*.09}"/>',
            f'<path d="M{start+.27} {y+.17}L{x+.24} {top+.20}" stroke="#515c76" stroke-width=".32" stroke-linecap="round"/>',
        ])
    return "".join(parts)


def pl_vertical_tab_svg(x, y, h=18, flush_right=True):
    """Tapered metal shoulder in the existing three-pixel strip."""
    end = 3 if flush_right else 2.84
    return f"""
    <g transform="translate({x}, {y})">
      <path d="M{end} .32 L1.35 1.22 .35 2.64 V{h-2.65} L1.45 {h-1.14} {end} {h-.32} Z" fill="#101726"/>
      <path d="M{end} .76 L1.52 1.58 .65 2.88 V{h-2.9} L1.53 {h-1.56} {end} {h-.77}Z" fill="url(#plTabGrad)"/>
      <path d="M{end} .76 L1.52 1.58 .65 2.88 1.28 3.1 1.94 2.21 {end} 1.77 Z" fill="#e7f0fc" opacity=".85"/>
      <path d="M.65 {h-2.9} L1.53 {h-1.56} {end} {h-.77} V{h-1.92} L1.84 {h-2.23} 1.23 {h-3.05}Z" fill="#465978"/>
      <path d="M1.31 3.49 Q1.1 {h*.48} 1.31 {h-3.45}" fill="none" stroke="#ecf4ff" stroke-opacity=".44" stroke-width=".22"/>
    </g>
    """


def inset_box_svg(x, y, w, h, fill="#000000"):
    face = "url(#wellGlass)" if fill == "#000000" else fill
    return f"""
    <rect x="{x-1}" y="{y-1}" width="{w+2}" height="{h+2}" rx="0.7" fill="#10131d"/>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{face}"/>
    <path d="M {x-.48} {y+h-.35} V {y-.48} H {x+w-.35}" fill="none" stroke="#080a10" stroke-width=".62"/>
    <path d="M {x-.3} {y+h+.5} H {x+w+.5} V {y+.3}" fill="none" stroke="#8e9aac" stroke-opacity=".66" stroke-width=".64"/>
"""


def silver_button_svg(x, y, w, h, pressed=False):
    """A recessed metal cap with shared miter vertices on every facet."""
    edge = .50 if pressed else .37
    e, r, b = edge, w-edge, h-edge
    bevel = 1.65 if h < 13 else 2.15
    left, top = e+bevel, e+bevel
    right, bottom = r-bevel-.35, b-bevel-.38
    cut = .67
    half = cut/2
    tl, tr = (e+half,e+half), (r-half,e+half)
    bl, br = (e+half,b-half), (r-half,b-half)
    flt, frt, flb, frb = (left,top),(right,top),(left,bottom),(right,bottom)
    upper = "pressedTop" if pressed else "capTop"
    side = "pressedLeft" if pressed else "capLeft"
    face = "btnPressedGrad" if pressed else "btnNormalGrad"
    facets = [
        (upper, [tl,(e+cut,e),(r-cut,e),tr,frt,flt]),
        (side, [tl,flt,flb,bl,(e,b-cut),(e,e+cut)]),
        ("capRight", [tr,(r,e+cut),(r,b-cut),br,frb,frt]),
        ("capBottom", [bl,flb,frb,br,(r-cut,b),(e+cut,b)]),
    ]
    bevels = "".join(
        f'<polygon points="{" ".join(f"{px:.3f},{py:.3f}" for px,py in points)}" fill="url(#{fill})"/>'
        for fill, points in facets
    )
    return f"""
    <g transform="translate({x} {y})">
      <path d="M.65 0H{w-.65}Q{w} 0 {w} .65V{h-.65}Q{w} {h} {w-.65} {h}H.65Q0 {h} 0 {h-.65}V.65Q0 0 .65 0Z" fill="#161c2c"/>
      <path d="M{e+cut} {e}H{r-cut}L{r} {e+cut}V{b-cut}L{r-cut} {b}H{e+cut}L{e} {b-cut}V{e+cut}Z" fill="#77879c"/>
      {bevels}
      <path d="M{left} {top}H{right}V{bottom}H{left}Z" fill="url(#{face})"/>
      <path d="M{left} {top}H{right}V{bottom}H{left}Z" fill="url(#faceReflection)" opacity="{.42 if pressed else .88}"/>
      <path d="M{left-.22} {bottom-.44}V{top+.28}Q{left-.22} {top-.22} {left+.28} {top-.22}H{right-.42}" fill="none" stroke="#f8fcff" stroke-width=".27" stroke-linecap="round" opacity="{.17 if pressed else .62}"/>
      <path d="M{left+.34} {bottom+.20}H{right-.33}" fill="none" stroke="#bdcbe0" stroke-width=".27" stroke-opacity=".52"/>
    </g>
    """


def slider_thumb_svg(x, y, w=14, h=11, pressed=False):
    base = silver_button_svg(x, y, w, h, pressed=pressed)
    grooves = []
    for gx in [x + 4.5, x + 6.8, x + 9.1]:
        grooves.append(f'<line x1="{gx}" y1="{y+3.0}" x2="{gx}" y2="{y+h-3.0}" stroke="#192537" stroke-width="0.8"/>')
        grooves.append(f'<line x1="{gx+0.6}" y1="{y+3.0}" x2="{gx+0.6}" y2="{y+h-3.0}" stroke="#eef4fa" stroke-width="0.5"/>')
    return base + "\n" + "\n".join(grooves)


def eq_slider_thumb_svg(x, y, pressed=False):
    """Authentic 11x11 EQ slider thumb with two horizontal grip grooves (=)."""
    base = silver_button_svg(x, y, 11, 11, pressed=pressed)
    grooves = []
    for gy in [y + 4.2, y + 6.4]:
        grooves.append(f'<line x1="{x+3.0}" y1="{gy}" x2="{x+8.0}" y2="{gy}" stroke="#192537" stroke-width="1"/>')
        grooves.append(f'<line x1="{x+3.0}" y1="{gy+0.6}" x2="{x+8.0}" y2="{gy+0.6}" stroke="#eef4fa" stroke-width="0.5"/>')
    art = base + "\n" + "\n".join(grooves)
    return f'<g transform="translate({x + .4} {y + .4}) scale({10.2 / 11}) translate({-x} {-y})">{art}</g>'



def titlebar_btn_svg(kind, x, y, active=True, pressed=False):
    opacity = 1 if active or pressed else .64
    pressed_rim = ('<rect x=".63" y=".63" width="7.74" height="7.74" rx=".72" '
                   'fill="none" stroke="url(#boltGrad)" stroke-width=".71"/>') if pressed else ""
    if kind == "options":
        if pressed:
            # The menu trace already lives in the titlebar; this sprite only adds the rim.
            return f'''<g transform="translate({x} {y})">
              <path d="M.63 3V1.35Q.63 .63 1.35 .63H7.65Q8.37 .63 8.37 1.35V3.9
                       M8.37 5.05V7.65Q8.37 8.37 7.65 8.37H1.35Q.63 8.37 .63 7.65V5.13"
                    fill="none" stroke="url(#boltGrad)" stroke-width=".71"/>
            </g>'''
        # Preserve the stepped gold trace from the original TITLEBAR menu cell.
        trace = "M.12 3.19H1.07V2.21H2.04V1.16H2.95V2.24H3.88V4.11H8.86V4.92H7.92V6.9H6.35V7.81H5.14V6.92H4.08V4.92H.12Z M1.13 4.11H3.04V2.92H2.16V3.32H1.13Z M5.01 4.92V6.04H5.96V6.83H6.22V6.03H7.02V4.92Z"
        return f"""
        <g transform="translate({x} {y})" opacity="{opacity}">
          <path d="{trace}" fill="url(#boltGrad)" fill-rule="evenodd"/>
          <path d="M.46 4.27H3.43M4.3 4.34H8.55" stroke="#ffe6a1" stroke-width=".24"/>
        </g>
        """
    if kind in ("minimize", "shade"):
        # The original uses opposite bright faces for minimize and windowshade.
        silver_y = 4.82 if kind == "minimize" else 1.72
        gold_y = 1.72 if kind == "minimize" else 4.82
        face = f"""
          <rect x="1.65" y="{gold_y}" width="5.7" height="2.46" rx=".48" fill="url(#boltGrad)"/>
          <rect x="1.65" y="{silver_y}" width="5.7" height="2.46" rx=".48" fill="url(#capBevel)"/>
          <path d="M2.04 {silver_y+.33}H6.96" stroke="#f4f8fd" stroke-opacity=".8" stroke-width=".26"/>
        """
    elif kind == "expand":
        face = """
          <path d="M3.72 3.08V1.92H7.18V5.05H6.40" fill="none" stroke="#d39c28" stroke-width=".65" stroke-linejoin="round"/>
          <path d="M4.02 2.12H6.94" stroke="#fff0ad" stroke-width=".29"/>
          <rect x="1.8" y="3.72" width="4.08" height="3.32" rx=".26" fill="#1a1921" stroke="#efb333" stroke-width=".71"/>
          <path d="M2.04 4.43H5.64" stroke="#f5c453" stroke-width=".38"/>
          <path d="M2.12 3.57H5.55" stroke="#fff0ad" stroke-width=".26"/>
        """
    else:
        face = """
          <path d="M2.57 2.56 6.43 6.44M6.43 2.56 2.57 6.44" stroke="#805417" stroke-width="1.54" stroke-linecap="round"/>
          <path d="M2.57 2.56 6.43 6.44M6.43 2.56 2.57 6.44" stroke="url(#boltGrad)" stroke-width="1.06" stroke-linecap="round"/>
          <path d="M2.56 2.32 6.43 6.2M6.42 2.32 2.57 6.2" stroke="#ffe692" stroke-width=".26" stroke-linecap="round"/>
        """
    return f"""
    <g transform="translate({x} {y})" opacity="{opacity}">
      {'<rect x=".56" y=".56" width="7.88" height="7.88" rx=".70" fill="#211a13"/>' if pressed else ''}
      <g opacity="{.78 if pressed else 1}">{face}</g>
      {pressed_rim}
    </g>
    """


def mini_gold_transport_svg(x, y, active=True):
    """The six tiny gold transport icons (|◀ ▶ || ■ ▶| ⏏) of the Main Shade and the playlist's bottom bar. Each fills
    the original's box, outline included: rows 0..7 from `y`, columns (from `x`, the original's 132 in PLEDIT) prev
    0..6, play 8..15, pause 18..26, stop 28..35, next 37..43, eject 46..53."""
    col = "#f4dc88" if active else "#8c7f5a"
    sh = "#403212"
    return f"""
    <g transform="translate({x}, {y})" stroke="{sh}" stroke-width="0.3" stroke-linejoin="round" fill="{col}">
      <rect x=".25" y=".35" width="1.3" height="6.3"/>
      <polygon points="5.75,.35 1.85,3.5 5.75,6.65"/>
      <polygon points="8.25,.35 14.75,3.5 8.25,6.65"/>
      <rect x="18.25" y=".35" width="3.3" height="6.3"/>
      <rect x="22.45" y=".35" width="3.3" height="6.3"/>
      <rect x="28.25" y=".35" width="6.5" height="6.3"/>
      <polygon points="37.25,.35 41.15,3.5 37.25,6.65"/>
      <rect x="41.45" y=".35" width="1.3" height="6.3"/>
      <polygon points="49.5,1.25 52.75,4.6 46.25,4.6"/>
      <rect x="46.25" y="5.55" width="6.5" height="1.1"/>
    </g>
    """


def transport_button_glyph_svg(kind, x, y, w, h, pressed=False):
    glyphs = {
        "prev": "M-5.1 -4.3H-3.37V4.3H-5.1ZM3.66 -4.38Q4.1 -4.6 4.1 -4.15V4.2Q4.1 4.6 3.66 4.35L-2.45 .32Q-2.86 0 -2.45 -.32Z",
        "play": "M-3.95 -4.48Q-3.95 -4.93 -3.5 -4.74L4.24 -.34Q4.78 0 4.24 .34L-3.5 4.74Q-3.95 4.93 -3.95 4.48Z",
        "pause": "M-4 -4.38H-1.46L-1.11 -4.03V4.05L-1.46 4.4H-4L-4.35 4.05V-4.03ZM1.48 -4.38H4.01L4.36 -4.03V4.05L4.01 4.4H1.48L1.13 4.05V-4.03Z",
        "stop": "M-3.93 -4.24H3.9L4.25 -3.89V3.9L3.9 4.25H-3.93L-4.28 3.9V-3.89Z",
        "next": "M-3.66 -4.38Q-4.1 -4.6 -4.1 -4.15V4.2Q-4.1 4.6 -3.66 4.35L2.45 .32Q2.86 0 2.45 -.32ZM3.37 -4.3H5.1V4.3H3.37Z",
        "eject": "M-.37 -4.09Q0 -4.47 .37 -4.09L4.42 .13Q4.71 .48 4.2 .48H-4.2Q-4.71 .48 -4.42 .13ZM-4.3 2.48H4.3L4.55 2.73V4.05H-4.55V2.73Z",
    }
    d = glyphs[kind]
    cx = x + w / 2 + (.4 if pressed else 0)
    cy = y + (h - 1) / 2 + (.46 if pressed else 0)
    return f"""
    <g transform="translate({cx} {cy}) scale(.92 .83)">
      <path d="{d}" transform="translate(.23 .37)" fill="#f2f8ff" stroke="#eaf5ff" stroke-width=".62" opacity=".96"/>
      <path d="{d}" transform="translate(-.21 -.26)" fill="#44546a" stroke="#46586f" stroke-width=".68" stroke-linejoin="round"/>
      <path d="{d}" fill="url(#glyphFloor)" stroke="#627389" stroke-width=".29" stroke-linejoin="round"/>
    </g>
    """


def transport_button_svg(kind, x, y, w, h, pressed=False):
    """Recess the cap within its cell so the deck shows between transport keys."""
    return (silver_button_svg(x + .38, y + .12, w - 1.10, h - 1.12, pressed)
            + transport_button_glyph_svg(kind, x, y, w, h, pressed))


def hardware_label(label, x, y, size, *, title=False, active=True, anchor="middle"):
    """The printed legends and title lettering use the rounder face of the earlier HD."""
    ink = "url(#titleType)" if title and active else "#8a93ad" if title else "#172132"
    shade = "#0d1019" if title else "#e9f2fa"
    family = "Arial Black, Helvetica, sans-serif" if title else "Helvetica, Arial, sans-serif"
    offset = .44 if title else .23
    return f"""
    <g font-family="{family}" font-size="{size}" font-weight="bold" text-anchor="{anchor}">
      <text x="{x+.14}" y="{y+offset}" fill="{shade}">{label}</text>
      <text x="{x}" y="{y}" fill="{ink}">{label}</text>
    </g>
    """


def indicator_lens(x, y, on, narrow=False):
    width = 4.0 if narrow else 5.0
    fill = "ledOn" if on else "ledOff"
    return f"""
    <g transform="translate({x} {y})">
      <path d="M.2 0H{width-.14}L{width} .15V3.9L{width-.1} 4H.16L0 3.85V.22Z" fill="url(#ledSocket)"/>
      <path d="M.45 .61H{width-.51}V3.32H.45Z" fill="#293e42"/>
      <path d="M1 .93H{width-.97}L{width-.84} 1.06V2.86L{width-1.01} 3.01H.96V1.11Z" fill="url(#{fill})"/>
      <path d="M1.24 1.22H{width-1.20}" fill="none" stroke="#c8ffa9" stroke-opacity="{.52 if on else .18}" stroke-width=".26"/>
      <path d="M.46 3.65H{width-.33}V.55" fill="none" stroke="#edf5ff" stroke-opacity=".58" stroke-width=".28"/>
    </g>
    """


def toggle_button_svg(x, y, w, h, label, led_on=False, pressed=False, is_repeat=False):
    out = [silver_button_svg(x, y + .85, w, h - 1.85, pressed=pressed) if h == 15
           else silver_button_svg(x, y, w, h, pressed=pressed)]
    off = .42 if pressed else 0.0
    narrow = label in {"EQ", "PL"}
    out.append(indicator_lens(x + (4.1 if h == 15 else 3.4) + off, y + (4.8 if h == 15 else 3.45) + off,
                              led_on, narrow))
    if is_repeat:
        arrow = (
            "M2.58 .09H7.41Q8.2 .09 8.75 .63L9.38 1.27Q9.78 1.67 9.78 2.21"
            "V3.02Q9.78 3.57 9.36 3.98L8.72 4.62Q8.2 5.14 7.43 5.14H2.66"
            "Q2.06 5.14 1.51 4.61L.49 5.63Q.25 5.86 .25 5.52V2.93Q.25 2.79 .39 2.79H3.05"
            "Q3.24 2.79 3.1 2.94L2.15 3.94Q2.38 4.14 2.68 4.14H7.43Q7.78 4.14 8.02 3.91L8.66 3.27"
            "Q8.78 3.15 8.78 3.02V2.21Q8.78 2.08 8.68 1.97L8.04 1.33Q7.8 1.09 7.41 1.09"
            "H2.58C1.88 1.09 1.47 1.43 1.25 1.97Q1.05 2.43 .63 2.24Q.2 2.05 .37 1.64C.76 .67 1.53 .09 2.58 .09Z"
        )
        out.append(f"""
        <g transform="translate({x+11.65+off} {y+4.74+off})">
          <path d="{arrow}" transform="translate(.08 .24)" fill="#edf6ff"/>
          <path d="{arrow}" fill="#263246"/>
        </g>
        """)
    else:
        out.append(hardware_label(label, x + (w + 7.05) / 2 + off,
                                   y + (9.78 if h == 15 else 8.06) + off,
                                   6.38 if label == "SHUFFLE" else 6.02))
    return "\n".join(out)


def posbar_thumb_svg(x, y, pressed=False):
    shift = .26 if pressed else 0
    insert = "#95723c" if pressed else "url(#seekGrip)"
    specular = .42 if pressed else .86
    return f"""
    <g transform="translate({x} {y})">
      <path d="M1 0H28.4L29 .62V9.36L28.4 10H1L0 8.93V1.26Z" fill="#2a231b"/>
      <path d="M1.64 .75H27.82L28.32 1.27V8.41L27.75 9.05H1.55L.72 8.32V1.63Z" fill="url(#seekMetal)"/>
      <path d="M1.12 7.65V2.13Q1.12 1.15 2.17 1.15H27.28" fill="none" stroke="#fff5d3" stroke-width=".48" stroke-linecap="round" opacity="{specular}"/>
      <path d="M2.1 8.52H26.99Q27.73 8.52 27.73 7.78V2.78" fill="none" stroke="#704a1b" stroke-width=".40" opacity=".72"/>
      <g transform="translate({shift} {shift})">
        <path d="M3.12 2.12H25.86L26.48 2.86V6.66L25.56 7.61H2.84L2.16 6.88V3.11Z" fill="{insert}" stroke="#584527" stroke-width=".42"/>
        <path d="M3.68 3.15H25.44L25.91 3.72V6.09L25.29 6.62H3.54L3.03 6.02V3.82Z" fill="url(#goldPocket)" stroke="#ffed9b" stroke-width=".34" stroke-opacity="{specular}"/>
        <path d="M3.43 5.74V4.02Q3.43 3.59 4.01 3.59H24.88" fill="none" stroke="#6c4d1e" stroke-width=".36" opacity=".68"/>
        <path d="M4.1 6.29H24.88Q25.43 6.29 25.43 5.77V4.15" fill="none" stroke="#fff2b1" stroke-width=".38" opacity="{specular}"/>
      </g>
    </g>
    """


def seven_seg_digit_svg(digit, x, y, draw_bg=False):
    out = []
    if draw_bg:
        out.append(f'<rect x="{x}" y="{y}" width="9" height="13" fill="#000000"/>')
        for gy in range(0, 13, 2):
            out.append(f'<line x1="{x}" y1="{y+gy+0.5}" x2="{x+9}" y2="{y+gy+0.5}" stroke="#181829" stroke-width="0.8" stroke-dasharray="1 1"/>')
    segs = {
        "0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd",
        "4": "fgbc", "5": "afgcd", "6": "afedcg", "7": "abc",
        "8": "abcdefg", "9": "abfgcd", " ": ""
    }.get(str(digit), "")
    coords = {"a": (1, 1, 6, 1), "b": (7, 2, 1, 4), "c": (7, 7, 1, 4),
              "d": (1, 11, 6, 1), "e": (0, 7, 1, 4), "f": (0, 2, 1, 4), "g": (1, 6, 6, 1)}
    for segment in segs:
        sx, sy, w, h = coords[segment]
        sx, sy = sx + x + .10, sy + y + .07
        w, h = w - .20, h - .14
        b = .24
        path = f"M{sx+b} {sy}H{sx+w-b}L{sx+w} {sy+b}V{sy+h-b}L{sx+w-b} {sy+h}H{sx+b}L{sx} {sy+h-b}V{sy+b}Z"
        out.append(f'<path d="{path}" fill="url(#phosphor)"/>')
    return "\n".join(out)


def phosphor_glyph(img, sx, sy, x, y):
    """Turn a 5×6 ink mask into continuous, rounded vector contours."""
    ink = set()
    for b in range(6):
        for a in range(5):
            red, green, *_ = img.getpixel((sx + a, sy + b))
            if green > 100 and red < 150:
                ink.add((a, b))
    edges = set()
    for a, b in ink:
        corners = [(a, b), (a+1, b), (a+1, b+1), (a, b+1)]
        for start, end in zip(corners, corners[1:] + corners[:1]):
            if (end, start) in edges:
                edges.remove((end, start))
            else:
                edges.add((start, end))
    paths = []
    while edges:
        first, point = min(edges)
        loop = [first]
        previous = first
        while True:
            edges.remove((previous, point))
            if point == first:
                break
            loop.append(point)
            dx, dy = point[0] - previous[0], point[1] - previous[1]
            turns = ((-dy, dx), (dx, dy), (dy, -dx))
            next_edge = next((point, (point[0]+u, point[1]+v)) for u, v in turns
                             if (point, (point[0]+u, point[1]+v)) in edges)
            previous, point = next_edge

        def toward(vertex, other):
            return f"{x + .94*(.82*vertex[0]+.18*other[0]) + .09:.3f} {y + .94*(.82*vertex[1]+.18*other[1]) + .10:.3f}"

        for i, vertex in enumerate(loop):
            before = toward(vertex, loop[i-1])
            after = toward(vertex, loop[(i+1) % len(loop)])
            paths.append(f"{'M' if i == 0 else 'L'}{before}Q{x+.94*vertex[0]+.09:.3f} {y+.94*vertex[1]+.10:.3f} {after}")
        paths.append("Z")
    if not paths:
        return ""
    return f'<path d="{" ".join(paths)}" fill="url(#phosphor)" fill-rule="evenodd"/>'


def vector_bmp_text_svg(text_str, x, y, text_img):
    rows = ("ABCDEFGHIJKLMNOPQRSTUVWXYZ\"@", "0123456789….:()-'!_+\\/[]^&%,=$#")
    glyphs = []
    for index, ch in enumerate(text_str.upper()):
        for row, letters in enumerate(rows):
            if ch in letters:
                glyphs.append(phosphor_glyph(text_img, letters.index(ch) * 5, row * 6, x + index * 5, y))
                break
    return "\n".join(glyphs)

# ---------------------------------------------------------------------------
# Sheet 1: MAIN.PNG (275x116)
# ---------------------------------------------------------------------------

def build_main_svg():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="275" height="116" viewBox="0 0 275 116">',
        build_defs(),
        window_chassis_frame_svg(275, 116),
        inset_box_svg(9.5, 21.5, 93.5, 44, "#000000"),
    ]
    for gy in range(24, 64, 2):
        for gx in range(11, 19, 2):
            parts.append(f'<rect x="{gx}" y="{gy - 0.4}" width="1" height="0.8" fill="#181829"/>')
        parts.append(f'<line x1="19" y1="{gy}" x2="102" y2="{gy}" stroke="#181829" stroke-width="0.8" stroke-dasharray="1 1"/>')
    parts.append('<rect x="72" y="30" width="3" height="1" fill="#00fc00"/>')
    parts.append('<rect x="72" y="34" width="3" height="1" fill="#00fc00"/>')
    for idx_y, vy in enumerate(range(44, 61, 2)):
        col = "#5e95ea" if idx_y % 2 == 0 else "#006ab2"
        parts.append(f'<rect x="22" y="{vy}" width="1" height="1" fill="{col}"/>')
    for vx in range(24, 101, 2):
        col = "#5e95ea" if (vx // 2) % 2 == 1 else "#006ab2"
        parts.append(f'<rect x="{vx}" y="60" width="1" height="1" fill="{col}"/>')

    parts.append(inset_box_svg(109, 24, 157, 12, "#000000"))
    parts.append(inset_box_svg(109, 41, 18, 10, "#000000"))
    parts.append(inset_box_svg(154, 41, 13, 10, "#000000"))
    parts.append('<text x="131" y="48.8" fill="#e8ecf6" font-family="Helvetica, Arial, sans-serif" font-size="6.8" font-weight="bold">kbps</text>')
    parts.append('<text x="171" y="48.8" fill="#e8ecf6" font-family="Helvetica, Arial, sans-serif" font-size="6.8" font-weight="bold">kHz</text>')
    parts.append(inset_box_svg(16, 72, 248, 10, "#232338"))
    parts.append('<rect x="17" y="73" width="246" height="8" fill="url(#bodyGrad)" opacity="0.85"/>')
    parts.append("""
    <g transform="translate(249, 89)">
      <polygon points="8.5,1.5 15.5,8.5 8.5,15.5 1.5,8.5" fill="#464a5e" stroke="#14141f" stroke-width="1"/>
      <polyline points="1.8,8.5 8.5,1.8 15.2,8.5" fill="none" stroke="#dce4ee" stroke-width="0.9"/>
      <polyline points="1.8,8.5 8.5,15.2 15.2,8.5" fill="none" stroke="#858e9c" stroke-width="0.9"/>
      <polygon points="8.5,4.2 12.8,8.5 8.5,12.8 4.2,8.5" fill="#232536"/>
      <polygon points="14.2,2.0 3.5,9.21 8.2,9.21 2.5,15.5 14.0,8.05 9.2,8.05" fill="url(#boltGrad)" stroke="#2b1604" stroke-width="0.55" stroke-linejoin="round"/>
      <polyline points="13.8,2.25 4.2,8.96 8.5,8.96" fill="none" stroke="#fff4b8" stroke-width="0.45"/>
    </g>
    """)
    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Sheet 2: TITLEBAR.PNG (344x87)
# ---------------------------------------------------------------------------

def titlebar_chrome_bg_svg(w=275, h=14, is_shade=False):
    bottom = h - (.9 if is_shade else .75)
    return f"""
      <rect width="{w}" height="{h}" fill="#090b15"/>
      <rect x="2.7" y="2.7" width="{w-5.4}" height="{bottom-2.7}" fill="url(#titleBgGrad)"/>
      {rim_strip_svg("north", .45, 2.7, .45, w-.45, (0, 2.25), (0, 2.25))}
      {rim_strip_svg("west", .45, 2.7, .45, h, (0, 2.25))}
      {rim_strip_svg("east", w-2.7, w-.45, .45, h, (2.25, 0))}
      <path d="M3 {bottom-.3}H{w-3}" fill="none" stroke="#141729" stroke-width=".48"/>
    """


TITLE_RAIL_Y = 4.85
TITLE_CAP_CENTER = 8.18


def window_title_label(text, x, size, active=True):
    return hardware_label(text, x, TITLE_CAP_CENTER + size * .357, size, title=True, active=active)


def gold_rail_svg(x, y, w, active=True, *, tile=False):
    edge = 0 if tile else .58
    radius = 0 if tile else .75
    fill = "goldBarGrad" if active else "dimBarGrad"
    inset = 0 if tile else .82
    return f"""
    <rect x="{x}" y="{y}" width="{w}" height="5.54" rx="{radius}" fill="#100e17"/>
    <rect x="{x+edge}" y="{y+.47}" width="{w-2*edge}" height="4.6" rx="{radius}" fill="url(#{fill})"/>
    <path d="M{x+edge} {y+2.84}H{x+w-edge}" fill="none" stroke="#493018" stroke-width=".62"/>
    <path d="M{x+inset} {y+1.54}H{x+w-inset}M{x+inset} {y+4.07}H{x+w-inset}" fill="none" stroke="#fff0a8" stroke-opacity="{.86 if active else .35}" stroke-width=".4"/>
    """


def main_shade_well_svg(x, y, width, *, seek=False):
    """Keep the shade wells inside the original seven-row footprint."""
    fill = "#2f3047" if seek else "url(#wellGlass)"
    return f"""
    <g transform="translate({x} {y})">
      <rect width="{width}" height="7" fill="{fill}"/>
      <path d="M.42 6.6V.42H{width-.41}" fill="none" stroke="#10121e" stroke-width=".84"/>
      <path d="M.5 6.64H{width-.35}V.55" fill="none" stroke="#677487" stroke-width=".68"/>
    </g>
    """


LLAMA_SPACING = 1.42  # spreads "IT REALLY WHIPS THE LLAMA'S ASS!" to the original's 181 px


def titlebar_strip_svg(x, y, title, active=True, is_shade=False):
    txt_col = "#e8eaf2" if active else "#8a8e9e"
    out = [
        f'<g transform="translate({x}, {y})">',
        titlebar_chrome_bg_svg(275, 14, is_shade=is_shade),
        titlebar_btn_svg("options", 6, 3, active=active),
        titlebar_btn_svg("minimize", 244, 3, active=active),
        titlebar_btn_svg("expand" if is_shade else "shade", 254, 3, active=active),
        titlebar_btn_svg("close", 264, 3, active=active),
    ]
    if is_shade:
        out.append(hardware_label("MACAMP", 20, 10.475, 7.65, title=True, active=active, anchor="start"))
        out.append(gold_rail_svg(64, TITLE_RAIL_Y, 13, active))
        out.append(main_shade_well_svg(79, 4, 38))
        out.append(gold_rail_svg(119, TITLE_RAIL_Y, 6, active))
        out.append(main_shade_well_svg(125, 4, 33))
        out.append('<rect x="144.5" y="5.5" width="1.2" height="1.2" fill="#00fc00"/>')
        out.append('<rect x="144.5" y="7.5" width="1.2" height="1.2" fill="#00fc00"/>')
        out.append(gold_rail_svg(159, TITLE_RAIL_Y, 5, active))
        out.append(mini_gold_transport_svg(169, 4, active=active))  # the original's x 196, row 33 of TITLEBAR
        out.append(main_shade_well_svg(226, 4, 17, seek=True))
    else:
        if len(title) > 12:
            # Easter egg llama bar
            out.append(gold_rail_svg(20, TITLE_RAIL_Y, 22, active))
            # As wide as the original's text (x 45..226 of the bar): spaced out, centred; the right rail at 229..240
            out.append(f'<text x="{135.5 - LLAMA_SPACING / 2}" y="11.1" text-anchor="middle" letter-spacing="{LLAMA_SPACING}" fill="{txt_col}" font-family="Arial Black, Helvetica, sans-serif" font-size="6.4" font-weight="900">{title}</text>')
            out.append(gold_rail_svg(229, TITLE_RAIL_Y, 11, active))
        else:
            out.append(gold_rail_svg(24, TITLE_RAIL_Y, 85, active))
            out.append(window_title_label(title, 137.5, 9.15, active))
            out.append(gold_rail_svg(166, TITLE_RAIL_Y, 73, active))
    out.append("</g>")
    return "\n".join(out)


def clutter_legend_svg(letter, x, y, h, *, highlighted=False):
    outlines = {
        "O": "M.95 0H2.85L3.8 .95V4.49L2.85 5.44H.95L0 4.49V.95Z M1.38 .96 1.02 1.32V4.12L1.38 4.48H2.42L2.78 4.12V1.32L2.42 .96Z",
        "A": "M.96 0H2.84L3.8 .96V5.44H2.78V3.79H1.02V5.44H0V.96Z M1.37 .96 1.02 1.31V2.86H2.78V1.31L2.43 .96Z",
        "I": "M.35 0H3.45V.94H2.41V4.5H3.45V5.44H.35V4.5H1.39V.94H.35Z",
        "D": "M0 0H2.81L3.8 .99V4.45L2.81 5.44H0Z M1.02 .96V4.48H2.37L2.78 4.07V1.37L2.37 .96Z",
        "V": "M0 0H1.02V3.55L1.59 4.42H2.21L2.78 3.55V0H3.8V3.93L2.72 5.44H1.08L0 3.93Z",
    }
    color = "#e8f1ff" if highlighted else "#8699b2"
    return f'<path transform="translate({x+2.1} {y+(h-5.44)/2})" d="{outlines[letter]}" fill="{color}" fill-rule="evenodd"/>'


def build_titlebar_svg():
    slots = [(304, 47, 8), (312, 55, 7), (320, 62, 7), (328, 69, 8), (336, 77, 7)]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="344" height="87" viewBox="0 0 344 87">',
        build_defs(),
        '<path d="M0 0H304V87H0V18H9V9H0Z" fill="#151520"/>',
        # Top-left 27x43 window button sprites (Normal row y=0, Pressed row y=9, Shade y=18/27, Shade seek y=36)
        titlebar_btn_svg("options", 0, 0, active=True, pressed=False),
        titlebar_btn_svg("minimize", 9, 0, active=True, pressed=False),
        titlebar_btn_svg("close", 18, 0, active=True, pressed=False),
        titlebar_btn_svg("options", 0, 9, active=True, pressed=True),
        titlebar_btn_svg("minimize", 9, 9, active=True, pressed=True),
        titlebar_btn_svg("close", 18, 9, active=True, pressed=True),
        titlebar_btn_svg("shade", 0, 18, active=True, pressed=False),
        titlebar_btn_svg("shade", 9, 18, active=True, pressed=True),
        titlebar_btn_svg("expand", 0, 27, active=True, pressed=False),
        titlebar_btn_svg("expand", 9, 27, active=True, pressed=True),
        # Main shade seek track (0,36,17,7) & thumbs (17,36 / 20,36 / 23,36, 3x7 each)
        main_shade_well_svg(0, 36, 17, seek=True),
        '<rect x="17" y="36.20" width="3" height="6.60" rx=".19" fill="url(#goldVertGrad)"/>',
        '<rect x="20" y="36.20" width="3" height="6.60" rx=".19" fill="url(#goldVertGrad)"/>',
        '<rect x="23" y="36.20" width="3" height="6.60" rx=".19" fill="url(#goldVertGrad)"/>',
        # 6 horizontal 275x14 bars at x=27
        titlebar_strip_svg(27, 0, "MACAMP", active=True, is_shade=False),
        titlebar_strip_svg(27, 15, "MACAMP", active=False, is_shade=False),
        titlebar_strip_svg(27, 29, "MACAMP", active=True, is_shade=True),
        titlebar_strip_svg(27, 42, "MACAMP", active=False, is_shade=True),
        titlebar_strip_svg(27, 57, "“IT REALLY WHIPS THE LLAMA’S ASS!”", active=True, is_shade=False),
        titlebar_strip_svg(27, 72, "“IT REALLY WHIPS THE LLAMA’S ASS!”", active=False, is_shade=False),
        "".join(clutter_legend_svg(ch, 304, y-44, h) for ch, (_, y, h) in zip("OAIDV", slots)),
        "".join(clutter_legend_svg(ch, x, y, h, highlighted=True) for ch, (x, y, h) in zip("OAIDV", slots)),
        "</svg>",
    ]
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Sheets 3-8: CBUTTONS, SHUFREP, POSBAR, MONOSTER, PLAYPAUS, NUMBERS, TEXT
# ---------------------------------------------------------------------------

def build_cbuttons_svg():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="136" height="36" viewBox="0 0 136 36">',
        build_defs(),
    ]
    specs = [("prev", 0, 23, 18), ("play", 23, 23, 18), ("pause", 46, 23, 18),
             ("stop", 69, 23, 18), ("next", 92, 22, 18), ("eject", 114, 22, 16)]
    for kind, x, w, h in specs:
        parts.append(transport_button_svg(kind, x, 0, w, h))
        parts.append(transport_button_svg(kind, x, 16 if kind == "eject" else 18, w, h, pressed=True))
    parts.append("</svg>")
    return "\n".join(parts)


def build_shufrep_svg():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="92" height="85" viewBox="0 0 92 85">',
        build_defs(),
    ]
    for ry, led_on, pressed in [(0, False, False), (15, False, True), (30, True, False), (45, True, True)]:
        parts.append(toggle_button_svg(0, ry, 28, 15, "", led_on=led_on, pressed=pressed, is_repeat=True))
        parts.append(toggle_button_svg(28, ry, 47, 15, "SHUFFLE", led_on=led_on, pressed=pressed, is_repeat=False))
    for col_x, pressed in [(0, False), (46, True)]:
        parts.append(toggle_button_svg(col_x, 61, 23, 12, "EQ", led_on=False, pressed=pressed))
        parts.append(toggle_button_svg(col_x + 23, 61, 23, 12, "PL", led_on=False, pressed=pressed))
        parts.append(toggle_button_svg(col_x, 73, 23, 12, "EQ", led_on=True, pressed=pressed))
        parts.append(toggle_button_svg(col_x + 23, 73, 23, 12, "PL", led_on=True, pressed=pressed))
    parts.append("</svg>")
    return "\n".join(parts)


def build_posbar_svg():
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="307" height="10" viewBox="0 0 307 10">',
        build_defs(),
        '<path d="M0 0H248V10H0Z" fill="url(#trackRecess)"/>',
        '<path d="M.45 .55H247.55V9.32H.45Z" fill="none" stroke="#79829c" stroke-width=".36"/>',
        '<path d="M1.35 1.23H246.65" fill="none" stroke="#040611" stroke-width=".55"/>',
        posbar_thumb_svg(248, 0, pressed=False),
        posbar_thumb_svg(278, 0, pressed=True),
        "</svg>",
    ])


def build_monoster_svg():
    """MONOSTER.BMP (58x24): stereo on/off (0,0/0,12, 29x12), mono on/off (29,0/29,12, 27x12)."""
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="58" height="24" viewBox="0 0 58 24">',
        # Active row (y=0..12) with soft green LED halo
        '<text x="14.5" y="8.6" text-anchor="middle" fill="#05f808" stroke="#08a010" stroke-width="1.8" opacity="0.38" font-family="Helvetica, Arial, sans-serif" font-size="7.2" font-weight="bold">stereo</text>',
        '<text x="14.5" y="8.6" text-anchor="middle" fill="#18ff1c" font-family="Helvetica, Arial, sans-serif" font-size="7.2" font-weight="bold">stereo</text>',
        '<text x="42.5" y="8.6" text-anchor="middle" fill="#05f808" stroke="#08a010" stroke-width="1.8" opacity="0.38" font-family="Helvetica, Arial, sans-serif" font-size="7.2" font-weight="bold">mono</text>',
        '<text x="42.5" y="8.6" text-anchor="middle" fill="#18ff1c" font-family="Helvetica, Arial, sans-serif" font-size="7.2" font-weight="bold">mono</text>',
        # Inactive row (y=12..24)
        '<text x="14.5" y="20.6" text-anchor="middle" fill="#6b7286" font-family="Helvetica, Arial, sans-serif" font-size="7.2" font-weight="bold">stereo</text>',
        '<text x="42.5" y="20.6" text-anchor="middle" fill="#6b7286" font-family="Helvetica, Arial, sans-serif" font-size="7.2" font-weight="bold">mono</text>',
        "</svg>",
    ])


def build_playpaus_svg():
    """PLAYPAUS.BMP (42x9): Play(0), Pause(9), Stop(18), Blank(27), WorkGreen(36), WorkRed(39)."""
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="42" height="9" viewBox="0 0 42 9">',
        '<rect width="42" height="9" fill="#000000"/>',
    ]
    for gy in range(0, 9, 2):
        parts.append(f'<line x1="0" y1="{gy+0.5}" x2="42" y2="{gy+0.5}" stroke="#181829" stroke-width="0.8" stroke-dasharray="1 1"/>')
    parts.extend([
        # The original's glyphs and places: play x 4..8 full height, pause bars 9..11 and 15..17, stop 20..24 (rows 2..6)
        '<polygon points="4,0.1 8.9,4.5 4,8.9" fill="#00fc00"/>',
        '<rect x="9" y="2" width="3" height="5" fill="#00fc00"/>',
        '<rect x="15" y="2" width="3" height="5" fill="#00fc00"/>',
        '<rect x="20" y="2" width="5" height="5" fill="#00fc00"/>',
        # Working LED active (36..39) & alt (39..42)
        '<rect x="36.5" y="0.5" width="2" height="2.2" fill="#00fc00"/>',
        '<rect x="36.5" y="6.0" width="2" height="2.2" fill="#4a1808"/>',
        '<rect x="39.5" y="0.5" width="2" height="2.2" fill="#103810"/>',
        '<rect x="39.5" y="6.0" width="2" height="2.2" fill="#ff2a18"/>',
        "</svg>",
    ])
    return "\n".join(parts)


def build_numbers_svg():
    """NUMBERS.BMP (99x13): 10 digits (0..9) + blank cell."""
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="99" height="13" viewBox="0 0 99 13">']
    parts.append(build_defs())
    for i, ch in enumerate("0123456789 "):
        parts.append(seven_seg_digit_svg(ch, i * 9, 0, draw_bg=True))
    parts.append("</svg>")
    return "\n".join(parts)


def build_text_svg(decoded):
    """TEXT.BMP (155x74): Full 4-block sheet vectorized from RLE-decoded TEXT_decoded.png."""
    text_img = Image.open(decoded / "TEXT_decoded.png").convert("RGBA")
    w, h = text_img.size
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        build_defs(),
        # Preserve exact background bands (y=0..18 black, y=18..36 blue #0000c6, y=36..37 white sep, y=37..55 black, y=55..74 blue)
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        '<rect x="0" y="0" width="155" height="18" fill="#000000"/>',
        '<rect x="0" y="18" width="155" height="18" fill="#0000c6"/>',
        '<rect x="0" y="37" width="155" height="18" fill="#000000"/>',
        '<rect x="0" y="55" width="155" height="19" fill="#0000c6"/>',
    ]
    for block in (0, 18, 37, 55):
        for row in (0, 6, 12):
            for x in range(0, w, 5):
                y = block + row
                parts.append(phosphor_glyph(text_img, x, y, x, y))
    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Sheet 14: GEN.PNG (194x109) — Generic Skinnable Window Frame + A..Z Letters
# ---------------------------------------------------------------------------

GEN_LETTER_RANGES = [
    (1, 6), (8, 14), (16, 22), (24, 29), (31, 36), (38, 43), (45, 51), (53, 58),
    (60, 63), (65, 70), (72, 78), (80, 84), (86, 93), (95, 100), (102, 107), (109, 114),
    (116, 122), (124, 130), (132, 137), (139, 143), (145, 150), (152, 157), (159, 166),
    (168, 174), (176, 181), (183, 192),
]


def build_gen_svg():
    """
    GEN.BMP (194x109): verified pixel-for-pixel against GenWindowFrameView.swift:
    - 6 title pieces at x=i*26 (25x20), active y=0, inactive y=21
    - Bottom bar left (0,42,125,14), right with resize grip (0,57,125,14), center fill (127,72,25,14)
    - Sides: left (127,42,11,29), right (139,42,8,29), left end (158,42,11,24), right end (170,42,8,24)
    - Close pressed (148,42,9,9)
    - Active A..Z at y=88..94 (7px) & Inactive A..Z at y=96..102 (7px) with opaque delimiters between transparent cells
    """
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="194" height="109" viewBox="0 0 194 109">',
        build_defs(),
        '<rect width="194" height="88" fill="#00c6ff"/>',
        '<rect y="95" width="194" height="1" fill="#00c6ff"/>',
        '<rect y="103" width="194" height="6" fill="#00c6ff"/>',
    ]

    # GEN uses six title tiles, with the same corner and rail sections as PLEDIT.
    for y, active in [(0, True), (21, False)]:
        for index in range(6):
            x = index * 26
            corner = "left" if index == 0 else "right" if index == 5 else None
            parts.append(pl_frame_piece_svg(x, y, 25, 20, corner=corner, edge="top"))
            if index in (0, 1, 3, 4, 5):
                rail_x, width = {0: (6, 19), 1: (0, 22), 3: (3, 22), 4: (0, 25), 5: (0, 12)}[index]
                parts.append(gold_rail_svg(x + rail_x, y + TITLE_RAIL_Y, width, active, tile=True))
            if index == 5:
                parts.append(titlebar_btn_svg("close", x + 14, y + 3, active=active))

    # Sides and bottom from the playlist's frame pieces: one bevel cross-section, so every join meets the title's
    # corners (their own lines left steps at the title, the bottom and the right edge)
    parts.extend([
        pl_frame_piece_svg(0, 42, 125, 14, corner="left", edge="bottom"),                 # bottom left
        pl_frame_piece_svg(0, 57, 125, 14, corner="right", edge="bottom"),                # bottom right, with the grip
        resize_grip_svg(117.8, 64.45, (7.1, 4.7, 2.3)),
        pl_frame_piece_svg(127, 72, 25, 14, edge="bottom"),                               # bottom fill
        pl_frame_piece_svg(127, 42, 11, 29, corner="left"), pl_frame_piece_svg(158, 42, 11, 24, corner="left"),
        pl_frame_piece_svg(139, 42, 8, 29, corner="right"), pl_frame_piece_svg(170, 42, 8, 24, corner="right"),
    ])
    # The rim round the content (inside x 11 .. width-8, y 20 .. height-14)
    for y in (0, 21):
        parts.append(content_edge_svg(11, 25, y + 19, None, "top"))
        parts.extend(content_edge_svg(i * 26, i * 26 + 25, y + 19, None, "top") for i in range(1, 5))
        parts.append(content_edge_svg(5 * 26, 5 * 26 + 17, y + 19, None, "top"))
    parts.extend([
        content_edge_svg(137, None, 42, 71, "left"), content_edge_svg(168, None, 42, 66, "left"),
        content_edge_svg(139, None, 42, 71, "right"), content_edge_svg(170, None, 42, 66, "right"),
        content_edge_svg(11, 125, 42, None, "bottom"), content_edge_svg(0, 117, 57, None, "bottom"),
        content_edge_svg(127, 152, 72, None, "bottom"),
    ])
    # Close Pressed (148, 42, 9x9)
    parts.append(titlebar_btn_svg("close", 148, 42, active=True, pressed=True))

    # Opaque gaps keep the alphabet measurable after the loader applies its cyan key.
    for row_y, color in [(88, "#eef2fa"), (96, "#8a8e9e")]:
        previous_end = 0
        for ch, (x0, x1) in zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", GEN_LETTER_RANGES):
            parts.append(f'<rect x="{previous_end}" y="{row_y}" width="{x0-previous_end}" height="7" fill="#526987"/>')
            previous_end = x1 + 1
            cx = (x0 + previous_end) / 2
            parts.append(f'<text x="{cx}" y="{row_y+6.1}" text-anchor="middle" fill="{color}" font-family="Arial Black, Helvetica, sans-serif" font-size="6.8" font-weight="900">{ch}</text>')
        parts.append(f'<rect x="{previous_end}" y="{row_y}" width="{194-previous_end}" height="7" fill="#526987"/>')

    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Sheet 15: GENEX.PNG (130x75) — General Window Buttons, Scrollbars & 22 Palette Swatches
# ---------------------------------------------------------------------------

GENEX_SWATCHES = [
    (0, "#000000"), (1, "#00ff00"), (2, "#383757"), (3, "#393942"), (4, "#ffffff"),
    (5, "#75748b"), (6, "#0000c6"), (7, "#484878"), (8, "#ffffff"), (9, "#6c6cb4"),
    (10, "#24243c"), (11, "#12121e"), (12, "#24243c"), (13, "#24243c"), (14, "#24243c"),
    (15, "#798296"), (16, "#4e586e"), (17, "#24243c"),
]


def genex_arrow_btn_svg(x, y, direction, pressed=False):
    out = [silver_button_svg(x, y, 14, 14, pressed=pressed)]
    off = 0.5 if pressed else 0.0
    cx, cy = x + 7 + off, y + 7 + off
    fill = "#181d24" if pressed else "#4c5868"
    hi = "#b0bcc8" if pressed else "#f2faff"
    if direction == "up":
        pts = f"{cx},{cy-3.0} {cx+3.8},{cy+2.2} {cx-3.8},{cy+2.2}"
        out.append(f'<polygon points="{pts}" fill="{fill}"/>')
        out.append(f'<line x1="{cx-3.6}" y1="{cy+2.6}" x2="{cx+3.6}" y2="{cy+2.6}" stroke="{hi}" stroke-width="0.7"/>')
    elif direction == "down":
        pts = f"{cx-3.8},{cy-2.2} {cx+3.8},{cy-2.2} {cx},{cy+3.0}"
        out.append(f'<polygon points="{pts}" fill="{fill}"/>')
        out.append(f'<line x1="{cx}" y1="{cy+3.2}" x2="{cx+3.8}" y2="{cy-2.0}" stroke="{hi}" stroke-width="0.7"/>')
    elif direction == "left":
        pts = f"{cx-2.8},{cy} {cx+2.4},{cy-3.8} {cx+2.4},{cy+3.8}"
        out.append(f'<polygon points="{pts}" fill="{fill}"/>')
        out.append(f'<line x1="{cx+2.7}" y1="{cy-3.6}" x2="{cx+2.7}" y2="{cy+3.6}" stroke="{hi}" stroke-width="0.7"/>')
    elif direction == "right":
        pts = f"{cx-2.4},{cy-3.8} {cx+2.8},{cy} {cx-2.4},{cy+3.8}"
        out.append(f'<polygon points="{pts}" fill="{fill}"/>')
        out.append(f'<line x1="{cx-2.4}" y1="{cy+3.8}" x2="{cx+2.8}" y2="{cy}" stroke="{hi}" stroke-width="0.7"/>')
    return "\n".join(out)


def build_genex_svg():
    """GENEX.BMP (130x75): pixel-exact against GenexTheme.swift and SkinnedListView.swift."""
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="130" height="75" viewBox="0 0 130 75">',
        build_defs(),
        '<rect width="130" height="75" fill="#00c6ff"/>',
        # 47x15 9-patch buttons (normal 0,0 & pressed 0,15)
        silver_button_svg(0, 0, 47, 15, pressed=False),
        silver_button_svg(0, 15, 47, 15, pressed=True),
    ]
    # Exact 18 palette swatch pixels at (48 + slot*2, 0) — 1x1 logical pixels (2x2 at 2x scale)
    for slot, hex_col in GENEX_SWATCHES:
        parts.append(f'<rect x="{48 + slot * 2}" y="0" width="1" height="1" fill="{hex_col}"/>')

    # Scrollbar arrows (14x14): Normal at x=0,14; Pressed at x=28,42; Row y=31 (Up/Down), y=45 (Left/Right)
    parts.append(genex_arrow_btn_svg(0, 31, "up", pressed=False))
    parts.append(genex_arrow_btn_svg(14, 31, "down", pressed=False))
    parts.append(genex_arrow_btn_svg(28, 31, "up", pressed=True))
    parts.append(genex_arrow_btn_svg(42, 31, "down", pressed=True))
    parts.append(genex_arrow_btn_svg(0, 45, "left", pressed=False))
    parts.append(genex_arrow_btn_svg(14, 45, "right", pressed=False))
    parts.append(genex_arrow_btn_svg(28, 45, "left", pressed=True))
    parts.append(genex_arrow_btn_svg(42, 45, "right", pressed=True))

    # Vertical scrollbar thumb (14x28): Normal (56,31) & Pressed (70,31) with 3 horizontal grooves (===)
    for tx, pr in [(56, False), (70, True)]:
        parts.append(silver_button_svg(tx, 31, 14, 28, pressed=pr))
        off = 0.5 if pr else 0.0
        for gy in [41.5, 44.5, 47.5]:
            parts.append(f'<line x1="{tx+4+off}" y1="{gy+off}" x2="{tx+10+off}" y2="{gy+off}" stroke="#192537" stroke-width="1"/>')
            parts.append(f'<line x1="{tx+4+off}" y1="{gy+0.7+off}" x2="{tx+10+off}" y2="{gy+0.7+off}" stroke="#f0f6fc" stroke-width="0.5"/>')

    # Horizontal scrollbar thumb (28x14): Normal (84,31) & Pressed (84,45) with 3 vertical grooves (|||)
    for ty, pr in [(31, False), (45, True)]:
        parts.append(silver_button_svg(84, ty, 28, 14, pressed=pr))
        off = 0.5 if pr else 0.0
        for gx in [95.0, 98.0, 101.0]:
            parts.append(f'<line x1="{gx+off}" y1="{ty+4+off}" x2="{gx+off}" y2="{ty+10+off}" stroke="#192537" stroke-width="1"/>')
            parts.append(f'<line x1="{gx+0.7+off}" y1="{ty+4+off}" x2="{gx+0.7+off}" y2="{ty+10+off}" stroke="#f0f6fc" stroke-width="0.5"/>')

    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Sheets 16 & 17: MB.PNG (234x119) & VIDEO.PNG (234x119)
# ---------------------------------------------------------------------------

def media_icons_row_svg(x, y, kind="MB", pressed=False):
    """Draws the 5 15x18 icons for MB (Back,Fwd,Stop,Reload,Menu) or VIDEO (Full,1x,2x,TV,Menu)."""
    off = 0.6 if pressed else 0.0
    col = "#fff2c2" if not pressed else "#d4b25f"
    sh = "#6b5420"
    out = [f'<g transform="translate({x}, {y})">']
    if kind == "MB":
        # 0: Back (0..15)
        out.append(f'<polygon points="{11+off},{4+off} {3+off},{9+off} {11+off},{14+off}" fill="url(#goldBarGrad)" stroke="{sh}" stroke-width="0.6"/>')
        # 1: Forward (15..30)
        out.append(f'<polygon points="{19+off},{4+off} {27+off},{9+off} {19+off},{14+off}" fill="url(#goldBarGrad)" stroke="{sh}" stroke-width="0.6"/>')
        # 2: Stop red octagon with white X (30..45)
        out.append(f'<polygon points="{35+off},{4+off} {40+off},{4+off} {43+off},{7+off} {43+off},{11+off} {40+off},{14+off} {35+off},{14+off} {32+off},{11+off} {32+off},{7+off}" fill="#e61c10" stroke="#7a0c06" stroke-width="0.6"/>')
        out.append(f'<line x1="{35+off}" y1="{6.5+off}" x2="{40+off}" y2="{11.5+off}" stroke="#ffffff" stroke-width="1.3" stroke-linecap="round"/>')
        out.append(f'<line x1="{40+off}" y1="{6.5+off}" x2="{35+off}" y2="{11.5+off}" stroke="#ffffff" stroke-width="1.3" stroke-linecap="round"/>')
        # The arrowhead meets the tangent of the gold refresh loop.
        out.append(f'<g transform="translate({52.5+off} {9+off})">')
        arc = "M3.43 -1.91A3.93 3.93 0 1 1 -.62 -3.88L.34 -3.89"
        out.append(f'<path d="{arc}" fill="none" stroke="#5b3e13" stroke-width="2.18" stroke-linecap="round"/>')
        out.append(f'<path d="{arc}" fill="none" stroke="{col}" stroke-width="1.42" stroke-linecap="round"/>')
        out.append(f'<path d="M-1.32 -5.53Q-1.49 -5.63 -1.49 -5.39V-2.36Q-1.49 -2.14 -1.28 -2.25L1.53 -3.69Q1.79 -3.85 1.54 -4.01Z" fill="{col}"/></g>')
        # 4: Dropdown triangle (60..75)
        out.append(f'<polygon points="{62.5+off},{6.5+off} {72.5+off},{6.5+off} {67.5+off},{12.0+off}" fill="url(#goldBarGrad)" stroke="{sh}" stroke-width="0.6"/>')
    else:
        # 0: Fullscreen 4-way arrows inside gold box (0..15)
        out.append(f'<rect x="{1.5+off}" y="{3.0+off}" width="12" height="12" fill="none" stroke="{col}" stroke-width="0.8"/>')
        out.append(f'<line x1="{7.5+off}" y1="{4.8+off}" x2="{7.5+off}" y2="{13.2+off}" stroke="{col}" stroke-width="0.9"/>')
        out.append(f'<line x1="{3.3+off}" y1="{9.0+off}" x2="{11.7+off}" y2="{9.0+off}" stroke="{col}" stroke-width="0.9"/>')
        out.append(f'<polygon points="{7.5+off},{3.8+off} {5.8+off},{6.0+off} {9.2+off},{6.0+off}" fill="{col}"/>')
        out.append(f'<polygon points="{7.5+off},{14.2+off} {5.8+off},{12.0+off} {9.2+off},{12.0+off}" fill="{col}"/>')
        out.append(f'<polygon points="{2.3+off},{9.0+off} {4.5+off},{7.3+off} {4.5+off},{10.7+off}" fill="{col}"/>')
        out.append(f'<polygon points="{12.7+off},{9.0+off} {10.5+off},{7.3+off} {10.5+off},{10.7+off}" fill="{col}"/>')
        # 1: 1x box (15..30)
        out.append(f'<rect x="{16.5+off}" y="{3.0+off}" width="12" height="12" fill="none" stroke="{col}" stroke-width="0.8"/>')
        out.append(f'<text x="{22.5+off}" y="{11.2+off}" text-anchor="middle" fill="#ffffff" font-family="Helvetica, Arial, sans-serif" font-size="6.4" font-weight="bold">1x</text>')
        # 2: 2x box (30..45)
        out.append(f'<rect x="{31.5+off}" y="{3.0+off}" width="12" height="12" fill="none" stroke="{col}" stroke-width="0.8"/>')
        out.append(f'<text x="{37.5+off}" y="{11.2+off}" text-anchor="middle" fill="#ffffff" font-family="Helvetica, Arial, sans-serif" font-size="6.4" font-weight="bold">2x</text>')
        # 3: Retro TV with rabbit ears (45..60)
        out.append(f'<line x1="{52.5+off}" y1="{5.5+off}" x2="{50.0+off}" y2="{2.5+off}" stroke="{col}" stroke-width="0.8"/>')
        out.append(f'<line x1="{52.5+off}" y1="{5.5+off}" x2="{55.0+off}" y2="{2.5+off}" stroke="{col}" stroke-width="0.8"/>')
        out.append(f'<rect x="{47.5+off}" y="{5.5+off}" width="10" height="8" rx="1.2" fill="none" stroke="{col}" stroke-width="0.9"/>')
        out.append(f'<rect x="{49.0+off}" y="{7.0+off}" width="5.2" height="5.0" rx="0.6" fill="url(#goldBarGrad)"/>')
        out.append(f'<circle cx="{55.8+off}" cy="{8.3+off}" r="0.7" fill="{col}"/>')
        out.append(f'<circle cx="{55.8+off}" cy="{10.6+off}" r="0.7" fill="{col}"/>')
        # 4: Dropdown triangle (60..75)
        out.append(f'<polygon points="{62.5+off},{6.5+off} {72.5+off},{6.5+off} {67.5+off},{12.0+off}" fill="url(#goldBarGrad)" stroke="{sh}" stroke-width="0.6"/>')
    out.append("</g>")
    return "\n".join(out)


def media_footer_well_svg(tile_x, tile_y, tile_width, left, right):
    clip = f"footer-well-{tile_x}-{tile_y}"
    return (
        f'<defs><clipPath id="{clip}"><rect x="{tile_x}" y="{tile_y}" width="{tile_width}" height="38"/></clipPath></defs>'
        f'<g clip-path="url(#{clip})">{inset_box_svg(left, tile_y+9, right-left, 18)}</g>'
    )


def build_media_window_svg(kind="MB"):
    """MB.BMP / VIDEO.BMP (234x119): verified pixel-for-pixel against MediaWindowFrameView.swift."""
    title = "MACAMP BROWSER" if kind == "MB" else "MACAMP VIDEO"
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="234" height="119" viewBox="0 0 234 119">',
        build_defs(),
        '<rect width="234" height="119" fill="#00c6ff"/>',
    ]
    for y, active in [(0, True), (21, False)]:
        parts.extend([
            pl_frame_piece_svg(0, y, 25, 20, corner="left", edge="top"),
            pl_frame_piece_svg(26, y, 100, 20, edge="top"),
            pl_frame_piece_svg(127, y, 25, 20, edge="top"),
            pl_frame_piece_svg(153, y, 25, 20, corner="right", edge="top"),
            gold_rail_svg(6, y + TITLE_RAIL_Y, 19, active, tile=True),
            f'<g transform="translate(0 {y})">{window_title_label(title, 76, 7.7, active)}</g>',
            gold_rail_svg(127, y + TITLE_RAIL_Y, 25, active, tile=True),
            gold_rail_svg(153, y + TITLE_RAIL_Y, 12, active, tile=True),
            titlebar_btn_svg("close", 167, y + 3, active=active),
            # The rim round the content (inside x 11 .. width-8, y 20 .. height-38)
            content_edge_svg(11, 25, y + 19, None, "top"), content_edge_svg(26, 126, y + 19, None, "top"),
            content_edge_svg(127, 152, y + 19, None, "top"), content_edge_svg(153, 170, y + 19, None, "top"),
        ])

    # Bottom-Left Bar (0, 42, 125x38) with recessed black tray (9..125, 51..69) & 5 icons
    # Frame from the playlist's pieces, as GEN: the joins meet the title's corners
    parts.extend([
        pl_frame_piece_svg(0, 42, 125, 38, corner="left", edge="bottom"),
        content_edge_svg(11, 125, 42, None, "bottom"),
        media_footer_well_svg(0, 42, 125, 9, 127),
        media_icons_row_svg(9, 51, kind=kind, pressed=False),
    ])

    # Side borders (127,42,11x29 & 139,42,8x29), Close pressed (148,42,9x9), Pressed icons (158,42,75x18)
    parts.extend([
        pl_frame_piece_svg(127, 42, 11, 29, corner="left"),
        pl_frame_piece_svg(139, 42, 8, 29, corner="right"),
        content_edge_svg(137, None, 42, 71, "left"), content_edge_svg(139, None, 42, 71, "right"),
        titlebar_btn_svg("close", 148, 42, active=True, pressed=True),
        '<rect x="158" y="42" width="75" height="18" fill="#000000"/>',
        media_icons_row_svg(158, 42, kind=kind, pressed=True),
    ])

    # Bottom-Right Bar (0, 81, 125x38) with status LCD + diagonal resize grip
    parts.extend([
        pl_frame_piece_svg(0, 81, 125, 38, corner="right", edge="bottom"),
        content_edge_svg(0, 117, 81, None, "bottom"),
        media_footer_well_svg(0, 81, 125, -2, 102),
        resize_grip_svg(118, 112, (12, 8, 4)),
    ])

    # Bottom Middle Filler (127, 81, 25x38)
    parts.extend([
        pl_frame_piece_svg(127, 81, 25, 38, edge="bottom"),
        content_edge_svg(127, 152, 81, None, "bottom"),
        media_footer_well_svg(127, 81, 25, 125, 154),
    ])

    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Sheets 9 & 10: VOLUME.PNG (68x433) and BALANCE.PNG (68x433)
# ---------------------------------------------------------------------------

def horizontal_meter_svg(x, y, w, color):
    return f"""
    <rect x="{x}" y="{y+3.35}" width="{w}" height="6.4" rx="1.65" fill="#110f1b"/>
    <rect x="{x+.45}" y="{y+3.8}" width="{w-.9}" height="5.40" rx="1.35" fill="#334131"/>
    <rect x="{x+.96}" y="{y+4.23}" width="{w-1.92}" height="4.44" rx=".92" fill="{color}"/>
    <rect x="{x+.96}" y="{y+4.23}" width="{w-1.92}" height="4.44" rx=".92" fill="url(#horizontalMeterLight)"/>
    """


def build_vol_or_bal_svg(is_balance=False):
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="68" height="433" viewBox="0 0 68 433">',
        build_defs(),
    ]
    for f, color in enumerate(VOLUME_28_COLORS):
        parts.append(horizontal_meter_svg(10 if is_balance else 2, f * 15, 36 if is_balance else 64, color))
    # Bottom thumbs at y=422: pressed at x=0, normal at x=15
    parts.append(slider_thumb_svg(0, 422, 14, 11, pressed=True))
    parts.append(slider_thumb_svg(15, 422, 14, 11, pressed=False))
    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Sheets 11 & 12: EQMAIN.PNG (275x315) and EQ_EX.PNG (275x82)
# ---------------------------------------------------------------------------

def eq_titlebar_svg(x, y, active=True):
    return f"""
    <g transform="translate({x}, {y})">
      {titlebar_chrome_bg_svg(275, 14, is_shade=False)}
      {gold_rail_svg(8, TITLE_RAIL_Y, 82, active)}
      {window_title_label("MACAMPEQUALIZER", 142, 8.15, active)}
      {gold_rail_svg(193, TITLE_RAIL_Y, 58, active)}
      {titlebar_btn_svg("shade", 254, 3, active=active)}
      {titlebar_btn_svg("close", 264, 3, active=active)}
    </g>
    """


def eq_bg_body_svg():
    """The 275x116 EQ window background panel."""
    out = [
        window_chassis_frame_svg(275, 116),
        # EQ graph area (86, 17, 113, 19): only its grid over the window's background
        eq_graph_grid_svg(86, 17),
    ]

    # Horizontal tick marks on rows 39 (+12 dB), 68 (0 dB) and 98 (-12 dB), as in the original
    tick_xs = [16, 35, 73, 91, 109, 127, 145, 163, 181, 199, 217, 235, 253]
    for ty in [39, 68, 98]:
        for tx in tick_xs:
            out.append(f'<line x1="{tx}" y1="{ty + .5}" x2="{tx+5}" y2="{ty + .5}" stroke="#c8ccd8" stroke-width="0.9"/>')

    # Golden dB labels as in the original: the sign drawn on its own on the tick's row (3 px wide, the plus 3 px tall),
    # the number and "db" centred on the same row, all ending at x 64
    gold = "#ffce3d"
    for ty, sign, sx, number in [(39, "+", 45, "12"), (68, "+", 46, "0"), (98, "-", 45, "12")]:
        out.append(f'<rect x="{sx}" y="{ty}" width="3" height="1" fill="{gold}"/>')
        if sign == "+":
            out.append(f'<rect x="{sx + 1}" y="{ty - 1}" width="1" height="3" fill="{gold}"/>')
        out.append(f'<text x="65" y="{ty + 2.65}" text-anchor="end" fill="{gold}" font-family="Helvetica, Arial, sans-serif" '
                   f'font-size="6.0" font-weight="bold">{number} db</text>')

    # Bottom white frequency labels
    out.append('<text x="28" y="107.2" text-anchor="middle" fill="#dfe4f0" font-family="Helvetica, Arial, sans-serif" font-size="5.8" font-weight="bold">PREAMP</text>')
    band_labels = ["60", "170", "310", "600", "1K", "3K", "6K", "12K", "14K", "16K"]
    for i, lbl in enumerate(band_labels):
        bx = 78 + i * 18 + 7
        out.append(f'<text x="{bx}" y="107.2" text-anchor="middle" fill="#dfe4f0" font-family="Helvetica, Arial, sans-serif" font-size="5.8" font-weight="bold">{lbl}</text>')
    return "\n".join(out)


def eq_track_svg(x, y, color):
    """Cast slot, coloured diffuser and a narrow highlight, shared by EQMAIN and the preview.
    Centred on x 6.5, as in the original: MacAmp draws the 11-wide thumb at x 1 of the 14-wide slider."""
    return f"""
    <g transform="translate({x} {y})">
      <rect x="2.65" y="1.65" width="7.7" height="59.7" rx="2.6" fill="#101421"/>
      <rect x="3.12" y="2.2" width="6.76" height="58.7" rx="2.25" fill="url(#meterSocket)"/>
      <rect x="3.62" y="2.7" width="5.76" height="57.7" rx="1.87" fill="#231825"/>
      <rect x="3.79" y="3.06" width="5.42" height="56.86" rx="1.59" fill="{color}"/>
      <rect x="3.79" y="3.06" width="5.42" height="56.86" rx="1.59" fill="url(#verticalMeterLight)"/>
      <path d="M4.6 55.2V58Q4.6 59.36 6 59.36H7.25" fill="none" stroke="#ffffd6" stroke-opacity=".5" stroke-width=".34"/>
    </g>
    """


def build_eqmain_svg():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="275" height="315" viewBox="0 0 275 315">',
        build_defs(),
        eq_bg_body_svg(),
        # Close buttons (0,116 normal & 0,125 pressed)
        titlebar_btn_svg("close", 0, 116, active=True, pressed=False),
        titlebar_btn_svg("close", 0, 125, active=True, pressed=True),
        # ON (26x12) & AUTO (32x12) buttons at y=119
        toggle_button_svg(10, 119, 26, 12, "ON", led_on=False, pressed=False),
        toggle_button_svg(36, 119, 32, 12, "AUTO", led_on=False, pressed=False),
        toggle_button_svg(69, 119, 26, 12, "ON", led_on=True, pressed=False),
        toggle_button_svg(95, 119, 32, 12, "AUTO", led_on=True, pressed=False),
        toggle_button_svg(128, 119, 26, 12, "ON", led_on=False, pressed=True),
        toggle_button_svg(154, 119, 32, 12, "AUTO", led_on=False, pressed=True),
        toggle_button_svg(187, 119, 26, 12, "ON", led_on=True, pressed=True),
        toggle_button_svg(213, 119, 32, 12, "AUTO", led_on=True, pressed=True),
        # Titlebars: Selected (0,134) & Normal (0,149)
        eq_titlebar_svg(0, 134, active=True),
        eq_titlebar_svg(0, 149, active=False),
        # EQ Slider Thumbs: Normal (0,164) & Pressed (0,176)
        eq_slider_thumb_svg(0, 164, pressed=False),
        eq_slider_thumb_svg(0, 176, pressed=True),
        # PRESETS button: Normal (224,164, 44x12) & Pressed (224,176, 44x12)
        silver_button_svg(224, 164, 44, 12, pressed=False),
        hardware_label("PRESETS", 246, 172.35, 6.05),
        silver_button_svg(224, 176, 44, 12, pressed=True),
        hardware_label("PRESETS", 246.5, 184.85, 6.05),
    ]
    # 28 EQ Slider Tracks (14x63 each, 14 per row at x=13+col*15, y=164+row*65)
    for f in range(28):
        col_idx = f % 14
        row_idx = f // 14
        sx = 13 + col_idx * 15
        sy = 164 + row_idx * 65
        parts.append(eq_track_svg(sx, sy, EQ_28_COLORS[f]))

    # Graph background (0, 294, 113, 19)
    # The window's own background under the graph (86, 17), so the sprite sits in it without a fill of its own
    parts.append('<defs><clipPath id="eqGraphSpot"><rect x="0" y="294" width="113" height="19"/></clipPath></defs>'
                 f'<g clip-path="url(#eqGraphSpot)"><g transform="translate(-86 277)">{eq_bg_body_svg()}</g></g>')
    # Graph color column (115, 294, 1, 19)
    for gy, c in enumerate(EQ_GRAPH_19_COLORS):
        parts.append(f'<rect x="115" y="{294+gy}" width="1" height="1" fill="{c}"/>')
    # Preamp 0 dB line (0, 314, 113, 1)
    parts.append(hline_svg(0, 314, 113, "#a5b2cc"))
    parts.append("</svg>")
    return "\n".join(parts)


def build_eq_ex_svg():
    """EQ_EX.BMP (275x82): EQ WindowShade active (0,0) & inactive (0,15) + mini thumbs & close/shade."""
    def shade_bar(y, active):
        bar = "url(#goldBarGrad)" if active else "url(#dimBarGrad)"
        return f"""
        <g transform="translate(0, {y})">
          {titlebar_chrome_bg_svg(275, 14, is_shade=True)}
          {gold_rail_svg(8, TITLE_RAIL_Y, 50, active)}
          {inset_box_svg(61, 4, 97, 6, "#232338")}
          {inset_box_svg(164, 4, 42, 6, "#232338")}
          {gold_rail_svg(210, TITLE_RAIL_Y, 40, active)}
          {titlebar_btn_svg("expand", 254, 3, active=active)}
          {titlebar_btn_svg("close", 264, 3, active=active)}
        </g>
        """
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="275" height="82" viewBox="0 0 275 82">',
        build_defs(),
        '<rect width="275" height="82" fill="#12131c"/>',
        shade_bar(0, True),
        shade_bar(15, False),
        # Shade volume/balance thumbs (y=30)
        '<rect x="1" y="30" width="3" height="7" fill="url(#goldVertGrad)" stroke="#241c08" stroke-width="0.4"/>',
        '<rect x="4" y="30" width="3" height="7" fill="url(#goldVertGrad)" stroke="#241c08" stroke-width="0.4"/>',
        '<rect x="7" y="30" width="3" height="7" fill="url(#goldVertGrad)" stroke="#241c08" stroke-width="0.4"/>',
        '<rect x="11" y="30" width="3" height="7" fill="url(#goldVertGrad)" stroke="#241c08" stroke-width="0.4"/>',
        '<rect x="14" y="30" width="3" height="7" fill="url(#goldVertGrad)" stroke="#241c08" stroke-width="0.4"/>',
        '<rect x="17" y="30" width="3" height="7" fill="url(#goldVertGrad)" stroke="#241c08" stroke-width="0.4"/>',
        # Shade buttons (y=38, y=47)
        titlebar_btn_svg("shade", 1, 38, active=True, pressed=True),
        titlebar_btn_svg("close", 11, 38, active=True, pressed=False),
        titlebar_btn_svg("expand", 1, 47, active=True, pressed=True),
        titlebar_btn_svg("close", 11, 47, active=True, pressed=True),
        "</svg>",
    ])


# ---------------------------------------------------------------------------
# Sheet 13: PLEDIT.PNG (280x186)
# ---------------------------------------------------------------------------

def playlist_page_arrows_svg(x, y):
    """The page-up / page-down arrows: `x` is their centre, the up arrow starts at `y`, the down one 6 below
    (the original's 261..268 × 74..77 and 80..83 in PLEDIT)."""
    up = f"""
      <path d="M0 .12L4.04 4.18H-4.04Z" fill="#141a29" stroke="#151a29" stroke-width=".45"/>
      <path d="M0 .28L3.91 4H-3.91Z" fill="url(#capRight)"/>
      <path d="M0 .28L.34 .98-2.77 3.49-3.91 4Z" fill="url(#capTop)"/>
      <path d="M.34 .98L2.9 3.52H-2.77Z" fill="url(#btnNormalGrad)"/>
      <path d="M-3.84 3.96L2.9 3.52H3.45L3.91 4Z" fill="url(#capBottom)"/>
      <path d="M-3.5 3.61L-.05 .36" fill="none" stroke="#ebf4ff" stroke-width=".23" stroke-linecap="round"/>"""
    down = f"""
      <path d="M-4.04 7.1H4.04L0 11.22Z" fill="#141a29" stroke="#151a29" stroke-width=".45"/>
      <path d="M-3.91 7.17H3.91L0 11.02Z" fill="url(#capRight)"/>
      <path d="M-3.91 7.17H3.91L2.68 7.72H-2.68Z" fill="url(#capTop)"/>
      <path d="M-2.68 7.72H2.68L0 10.38Z" fill="url(#btnNormalGrad)"/>
      <path d="M3.91 7.17L2.68 7.72 0 10.38V11.02Z" fill="url(#capBottom)"/>
      <path d="M-3.56 7.32H3.55" fill="none" stroke="#ebf4ff" stroke-width=".23" stroke-linecap="round"/>"""
    return f"""
    <g transform="translate({x} {y})" stroke-linejoin="round">{up}
      <g transform="translate(0 -1.1)">{down}
      </g>
    </g>
    """


def pl_menu_btn_svg(x, y, line1, line2=None, pressed=False):
    out = [silver_button_svg(x, y, 22, 18, pressed=pressed)]
    off = 0.5 if pressed else 0.0
    if line2:
        out.append(hardware_label(line1, x + 11 + off, y + 7.85 + off, 5.50))
        out.append(hardware_label(line2, x + 11 + off, y + 13.6 + off, 5.50))
    else:
        out.append(hardware_label(line1, x + 11 + off, y + 11.22 + off, 6.10))
    return "\n".join(out)


def pl_frame_piece_svg(x, y, w, h, *, corner=None, edge=None, rail=False):
    """Reuse one set of bevel cross-sections across the resizeable playlist pieces."""
    top = edge == "top"
    bottom = edge == "bottom"
    left = corner == "left"
    right = corner == "right"
    outer = (2.25, 0) if bottom else (0, 2.25)
    inner = (1.57, 0) if bottom else (0, 1.57)
    parts = [f'<g transform="translate({x} {y})">',
             f'<rect width="{w}" height="{h}" fill="#131528"/>',
             f'<rect x="{3.32 if left else 0}" width="{w - 3.32*(left or right)}" height="{h}" fill="#2f304c"/>']
    if top:
        parts.append(f'<rect x="{2.7 if left else 0}" y="2.7" width="{w-2.7*(left or right)}" height="11" fill="url(#titleBgGrad)"/>')
    if top or bottom:
        side = "north" if top else "south"
        a, b = (.45, 2.7) if top else (h-2.7, h-.45)
        c, d = (14.6, 16.15) if top else (h-6.37, h-4.82)
        parts.append(rim_strip_svg(side, a, b, .45 if left else 0, w-.45 if right else w,
                                   outer if left else (0, 0), outer if right else (0, 0)))
        parts.append(rim_strip_svg(side, c, d, 5.15 if left else 0, w-5.15 if right else w,
                                   inner if left else (0, 0), inner if right else (0, 0)))
    if left or right:
        side = "west" if left else "east"
        a, b = (.45, 2.7) if left else (w-2.7, w-.45)
        c, d = (5.15, 6.72) if left else (w-6.72, w-5.15)
        trim_outer = (0, 2.25) if left else (2.25, 0)
        trim_inner = (0, 1.55) if left else (1.55, 0)
        parts.append(rim_strip_svg(side, a, b, .45 if top else 0, h-.45 if bottom else h,
                                   trim_outer if top else (0, 0), trim_outer if bottom else (0, 0)))
        parts.append(rim_strip_svg(side, c, d, 14.6 if top else 0, h-4.82 if bottom else h,
                                   trim_inner if top else (0, 0), trim_inner if bottom else (0, 0)))
    if rail:
        parts.append('<rect width="1" height="29" fill="#0a0b13"/>')
        parts.append('<rect x="5" width="8" height="29" fill="#131424"/>')
        parts.append(vline_svg(5, 0, 29, "#080a13"))
        parts.append(vline_svg(13, 0, 29, "#48516b"))
    parts.append("</g>")
    return "".join(parts)


def pl_top_row_svg(y, active=True):
    return "".join([
        f'<g transform="translate(0 {y})">',
        pl_frame_piece_svg(0, 0, 25, 20, corner="left", edge="top"),
        pl_frame_piece_svg(26, 0, 100, 20, edge="top"),
        pl_frame_piece_svg(127, 0, 25, 20, edge="top"),
        pl_frame_piece_svg(153, 0, 25, 20, corner="right", edge="top"),
        gold_rail_svg(6, TITLE_RAIL_Y, 19, active, tile=True),
        window_title_label("MACAMPPLAYLIST", 76, 8.15, active),
        gold_rail_svg(127, TITLE_RAIL_Y, 25, active, tile=True),
        gold_rail_svg(153, TITLE_RAIL_Y, 3, active, tile=True),
        titlebar_btn_svg("shade", 157, 3, active=active),
        titlebar_btn_svg("close", 167, 3, active=active),
        '</g>',
    ])


def playlist_scroll_thumb_svg(x, pressed=False):
    face = "#93723d" if pressed else "url(#goldSlideFace)"
    gleam = .46 if pressed else .87
    return f"""
    <g transform="translate({x} 53)">
      <path d="M.95 .15H7.03L7.82 .94V17.06L7.03 17.85H.95L.18 17.06V.94Z" fill="#1f190f"/>
      <path d="M1.18 .65H6.84L7.38 1.23V16.77L6.84 17.34H1.18L.64 16.77V1.23Z" fill="{face}"/>
      <path d="M2.05 2.39H5.98L6.19 2.64V15.36L5.98 15.61H2.05L1.84 15.36V2.64Z" fill="#573d13" stroke="#b38d4b" stroke-width=".34"/>
      <path d="M2.38 2.93H5.58V15.08H2.38Z" fill="url(#goldPocket)"/>
      <path d="M2.22 14.91V2.78H5.52M5.78 3.16V15.23H2.78" fill="none" stroke="#ffecb3" stroke-width=".33" opacity="{gleam}"/>
    </g>
    """


def build_pledit_svg():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="280" height="186" viewBox="0 0 280 186">',
        build_defs(),
        '<rect width="280" height="111" fill="#12131c"/>',
        pl_top_row_svg(0, active=True),
        pl_top_row_svg(21, active=False),
        pl_frame_piece_svg(179, 0, 25, 38, edge="bottom"),
        pl_frame_piece_svg(205, 0, 75, 38, edge="bottom"),
        inset_box_svg(205, 7, 74, 23, "#000000"),
        "".join(
            f'<line x1="206" y1="{gy}" x2="278" y2="{gy}" stroke="#181829" stroke-width="0.8" stroke-dasharray="1 1"/>'
            for gy in range(8, 29, 2)
        ),
        "".join(
            f'<rect x="206" y="{vy}" width="1" height="1" fill="{"#5e95ea" if idx % 2 == 0 else "#006ab2"}"/>'
            for idx, vy in enumerate(range(9, 29, 2))
        ),
        "".join(
            f'<rect x="{vx}" y="28" width="1" height="1" fill="{"#5e95ea" if (vx // 2) % 2 == 1 else "#006ab2"}"/>'
            for vx in range(208, 279, 2)
        ),
        pl_frame_piece_svg(0, 42, 12, 29, corner="left"),
        pl_frame_piece_svg(31, 42, 20, 29, corner="right", rail=True),
        # Close/Shade/Expand pressed buttons (52,42 / 62,42 / 150,42)
        titlebar_btn_svg("close", 52, 42, active=True, pressed=True),
        titlebar_btn_svg("shade", 62, 42, active=True, pressed=True),
        titlebar_btn_svg("expand", 150, 42, active=True, pressed=True),
        # Scrollbar thumb normal (52,53,8,18) & selected (61,53,8,18)
        playlist_scroll_thumb_svg(52),
        playlist_scroll_thumb_svg(61, pressed=True),
        # WindowShade bars (72,42 / 72,57 / 99,42 / 99,57)
        '<rect x="72" y="42" width="25" height="14" fill="url(#titleBgGrad)"/>',
        '<rect x="74" y="45" width="23" height="8" fill="#000000"/>',
        '<rect x="72" y="57" width="25" height="14" fill="url(#titleBgGrad)"/>',
        '<rect x="72" y="60" width="25" height="8" fill="#000000"/>',
        '<rect x="99" y="42" width="50" height="14" fill="url(#titleBgGrad)"/>',
        '<rect x="99" y="45" width="22" height="8" fill="#000000"/>',
        titlebar_btn_svg("expand", 129, 45, active=True),
        titlebar_btn_svg("close", 139, 45, active=True),
        '<rect x="99" y="57" width="50" height="14" fill="url(#titleBgGrad)"/>',
        '<rect x="99" y="60" width="22" height="8" fill="#000000"/>',
        titlebar_btn_svg("expand", 129, 60, active=False),
        titlebar_btn_svg("close", 139, 60, active=False),
        pl_frame_piece_svg(0, 72, 125, 38, corner="left", edge="bottom"),
        pl_menu_btn_svg(14, 80, "ADD"),
        pl_vertical_tab_svg(11, 80, 18),
        pl_menu_btn_svg(43, 80, "REM"),
        pl_vertical_tab_svg(40, 80, 18),
        pl_menu_btn_svg(72, 80, "SEL"),
        pl_vertical_tab_svg(69, 80, 18),
        pl_menu_btn_svg(101, 80, "MISC"),
        pl_vertical_tab_svg(98, 80, 18),
        pl_frame_piece_svg(126, 72, 150, 38, corner="right", edge="bottom"),
        inset_box_svg(131, 80, 92, 10, "#000000"),
        mini_gold_transport_svg(132, 95, active=True),
        inset_box_svg(189, 94, 34, 8, "#000000"),
        '<rect x="209.5" y="96.5" width="1.2" height="1.2" fill="#00fc00"/>',
        '<rect x="209.5" y="99.0" width="1.2" height="1.2" fill="#00fc00"/>',
        pl_menu_btn_svg(232, 80, "LIST", "OPTS"),
        pl_vertical_tab_svg(229, 80, 18),
        # Tiny scroll arrows (x=261)
        playlist_page_arrows_svg(265, 73.88),
        # Diagonal resize grip lines at bottom-right (inside the inner frame)
        resize_grip_svg(269, 103, (13, 9, 5)),
    ]

    # Popup Menu Button Pairs (y=111, 130, 149, 168) + 3D Metallic Vertical Bars
    menu_cols = [
        (0, 23, 48, 54, [("ADD", "URL"), ("ADD", "DIR"), ("ADD", "FILE")]),
        (54, 77, 100, 72, [("REM", "ALL"), ("CROP", None), ("REM", "SEL"), ("REM", "MISC")]),
        (104, 127, 150, 54, [("INV", "SEL"), ("SEL", "ZERO"), ("SEL", "ALL")]),
        (154, 177, 200, 54, [("SORT", "LIST"), ("FILE", "INF"), ("MISC", "OPTS")]),
        (204, 227, 250, 54, [("NEW", "LIST"), ("SAVE", "LIST"), ("LOAD", "LIST")]),
    ]
    for nx, px, bx, bh, items in menu_cols:
        for idx, (l1, l2) in enumerate(items):
            by = 111 + idx * 19
            parts.append(pl_menu_btn_svg(nx, by, l1, l2, pressed=False))
            parts.append(pl_menu_btn_svg(px, by, l1, l2, pressed=True))
        parts.append(pl_vertical_tab_svg(bx, 111, bh, flush_right=False))

    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Stacked preview at 275 × 406, including a resized playlist
# ---------------------------------------------------------------------------

def build_full_stack_preview_svg(decoded):
    text_img = Image.open(decoded / "TEXT_decoded.png").convert("RGBA")

    # 1. Main Window (y=0..116)
    main_body = build_main_svg()
    main_inner = main_body[main_body.find("</defs>") + 7 : main_body.rfind("</svg>")]

    # 2. Equalizer Window (y=116..232)
    eq_band_vals = [21, 14, 6, 7, 9, 13, 18, 20, 21, 19]
    eq_sliders = []
    for sx, frame in zip([21] + [78 + i * 18 for i in range(10)], [13] + eq_band_vals):
        eq_sliders.append(eq_track_svg(sx, 38, EQ_28_COLORS[frame]))
        eq_sliders.append(eq_slider_thumb_svg(sx + 1, 39 + int((27 - frame) / 27 * 50)))  # where MacAmp draws it
    eq_curve = '<path d="M86 22.2C103 20.7 112 31.7 128 30.8S153 22.3 170 21.6 190 21.4 198.5 21.4" fill="none" stroke="url(#previewCurve)" stroke-width="1.06"/>'

    pl_tracks = [
        ("1. DJ Mike Llama - Llama Whippin’ Intro", "0:05"),
        ("2. MacAmp - It Really Whips the Llama", "3:42"),
        ("3. MacAmp - Ten Band Equalizer", "4:05"),
        ("4. MacAmp - Classic Skins", "3:18"),
        ("5. MacAmp - Internet Radio", "2:56"),
        ("6. MacAmp - Double Size", "3:33"),
        ("7. MacAmp - Shuffle and Repeat", "4:12"),
        ("8. MacAmp - Jump to File", "3:07"),
    ]
    pl_rows = []
    for idx, (title, dur) in enumerate(pl_tracks):
        ry = 23 + idx * 10.8
        if idx == 1:
            pl_rows.append(f'<rect x="12" y="{ry}" width="243" height="10.5" fill="#1724f3"/>')
            tc = "#ffffff"
        else:
            tc = "#40ff0e"
        pl_rows.append(f'<text x="15" y="{ry+9}" fill="{tc}" font-family="Helvetica, Arial, sans-serif" font-size="8.4" font-weight="600">{title}</text>')
        pl_rows.append(f'<text x="252" y="{ry+9}" text-anchor="end" fill="{tc}" font-family="Helvetica, Arial, sans-serif" font-size="8.4" font-weight="600">{dur}</text>')

    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="275" height="406" viewBox="0 0 275 406">',
        build_defs(),
        # ---- WINDOW 1: MAIN (y=0) ----
        '<g id="Main_Window">',
        main_inner,
        titlebar_strip_svg(0, 0, "MACAMP", active=True, is_shade=False),
        "".join(clutter_legend_svg(ch, 10, y, h) for ch, y, h in [
            ("O", 25, 8), ("A", 33, 7), ("I", 40, 7), ("D", 47, 8), ("V", 55, 7)]),
        '<rect x="24" y="28" width="2" height="2" fill="#00fc00"/>',
        '<rect x="24" y="33" width="2" height="2" fill="#4a1808"/>',
        '<polygon points="27,28 32,32.5 27,37" fill="#00fc00"/>',
        seven_seg_digit_svg("0", 48, 26),
        seven_seg_digit_svg("1", 60, 26),
        seven_seg_digit_svg("2", 78, 26),
        seven_seg_digit_svg("7", 90, 26),
        "".join(
            f'<rect x="{24+i*4}" y="{43+row}" width="3" height="0.92" fill="{SPEC_16_PALETTE[row]}"/>'
            for i, bh in enumerate([11, 14, 12, 9, 13, 15, 11, 8, 10, 12, 9, 6, 8, 11, 7, 5, 6, 4, 3])
            for row in range(16 - bh, 16)
        ),
        "".join(
            f'<rect x="{24+i*4}" y="{max(43, 59-bh-2)}" width="3" height="0.92" fill="#969696"/>'
            for i, bh in enumerate([11, 14, 12, 9, 13, 15, 11, 8, 10, 12, 9, 6, 8, 11, 7, 5, 6, 4, 3])
        ),
        vector_bmp_text_svg("MACAMP - IT REALLY WHIPS THE LL", 112, 27, text_img),
        vector_bmp_text_svg("167", 111, 43, text_img),
        vector_bmp_text_svg("44", 156, 43, text_img),
        '<text x="213" y="49" fill="#6b7286" font-family="Helvetica, Arial, sans-serif" font-size="7.2" font-weight="bold">mono</text>',
        '<text x="239.5" y="49" fill="#05f808" stroke="#08a010" stroke-width="1.8" opacity="0.35" font-family="Helvetica, Arial, sans-serif" font-size="7.2" font-weight="bold">stereo</text>',
        '<text x="239.5" y="49" fill="#18ff1c" font-family="Helvetica, Arial, sans-serif" font-size="7.2" font-weight="bold">stereo</text>',
        horizontal_meter_svg(108, 56.95, 65, VOLUME_28_COLORS[5]),
        slider_thumb_svg(125, 58, 14, 11, pressed=False),
        horizontal_meter_svg(178, 56.95, 36, VOLUME_28_COLORS[0]),
        slider_thumb_svg(189, 58, 14, 11, pressed=False),
        toggle_button_svg(219, 58, 23, 12, "EQ", led_on=True, pressed=False),
        toggle_button_svg(242, 58, 23, 12, "PL", led_on=True, pressed=False),
        posbar_thumb_svg(98, 72, pressed=False),
        "".join(
            transport_button_svg(kind, tx, ty, tw, th)
            for kind, tx, ty, tw, th in [
                ("prev", 16, 88, 23, 18), ("play", 39, 88, 23, 18), ("pause", 62, 88, 23, 18),
                ("stop", 85, 88, 23, 18), ("next", 108, 88, 22, 18), ("eject", 136, 89, 22, 16)
            ]
        ),
        toggle_button_svg(164, 89, 47, 15, "SHUFFLE", led_on=True, pressed=False),
        toggle_button_svg(210, 89, 28, 15, "", led_on=True, pressed=False, is_repeat=True),
        '</g>',
        # ---- WINDOW 2: EQUALIZER (y=116) ----
        '<g id="Equalizer_Window" transform="translate(0, 116)">',
        eq_bg_body_svg(),
        eq_titlebar_svg(0, 0, active=True),
        toggle_button_svg(14, 18, 26, 12, "ON", led_on=True, pressed=False),
        toggle_button_svg(40, 18, 32, 12, "AUTO", led_on=False, pressed=False),
        silver_button_svg(217, 18, 44, 12, pressed=False),
        hardware_label("PRESETS", 239, 26.35, 6.05),
        eq_curve,
        "".join(eq_sliders),
        '</g>',
        # ---- WINDOW 3: PLAYLIST (y=232) ----
        '<g id="Playlist_Window" transform="translate(0, 232)">',
        window_chassis_frame_svg(275, 174),
        # Top titlebar (275x14) with unbroken outer bezel
        titlebar_chrome_bg_svg(275, 14, is_shade=False),
        gold_rail_svg(8, TITLE_RAIL_Y, 76),
        window_title_label("MACAMPPLAYLIST", 137, 8.15),
        gold_rail_svg(190, TITLE_RAIL_Y, 60),
        titlebar_btn_svg("shade", 254, 3, active=True),
        titlebar_btn_svg("close", 264, 3, active=True),
        # Track list black viewport recessed inside x=12..255, y=20..78
        inset_box_svg(12, 20, 243, 116, "#000000"),
        inset_box_svg(259, 20, 7, 116, "#24263e"),
        # Playlist track rows
        "".join(pl_rows),
        '<g transform="translate(0 58)">',
        pl_menu_btn_svg(14, 86, "ADD"),
        pl_vertical_tab_svg(11, 86, 18),
        pl_menu_btn_svg(43, 86, "REM"),
        pl_vertical_tab_svg(40, 86, 18),
        pl_menu_btn_svg(72, 86, "SEL"),
        pl_vertical_tab_svg(69, 86, 18),
        pl_menu_btn_svg(101, 86, "MISC"),
        pl_vertical_tab_svg(98, 86, 18),
        inset_box_svg(131, 86, 92, 10, "#000000"),
        vector_bmp_text_svg("3:42/24:58", 135, 88, text_img),
        mini_gold_transport_svg(132, 101, active=True),
        inset_box_svg(189, 100, 34, 8, "#000000"),
        vector_bmp_text_svg("01:27", 196, 102, text_img),
        pl_menu_btn_svg(232, 86, "LIST", "OPTS"),
        pl_vertical_tab_svg(229, 86, 18),
        playlist_page_arrows_svg(265, 79.88),
        resize_grip_svg(269, 109, (13, 9, 5)),
        '</g>',
        '</g>',
        "</svg>",
    ])


# ---------------------------------------------------------------------------
# Main Pipeline: Clean FigCraft Canvas -> Import All 15 Frames -> Export 2x PNGs -> Pack .msz
# ---------------------------------------------------------------------------


def build_sheets(decoded):
    return [
        # Column 1 (x=0): Assembled Full 3-Window Stack Preview
        ("01. PREVIEW_FULL_STACK_HD (275x406)", None, build_full_stack_preview_svg(decoded), 0, 0),
        # Column 2 (x=320): Main Window Sheets
        ("02. MAIN (275x116)", 'MAIN', build_main_svg(), 320, 0),
        ("03. TITLEBAR (344x87)", 'TITLEBAR', build_titlebar_svg(), 320, 145),
        ("04. POSBAR (307x10)", 'POSBAR', build_posbar_svg(), 320, 260),
        ("05. CBUTTONS (136x36)", 'CBUTTONS', build_cbuttons_svg(), 320, 295),
        ("06. SHUFREP (92x85)", 'SHUFREP', build_shufrep_svg(), 480, 295),
        ("07. MONOSTER (58x24)", 'MONOSTER', build_monoster_svg(), 320, 355),
        ("08. PLAYPAUS (42x9)", 'PLAYPAUS', build_playpaus_svg(), 395, 355),
        ("09. NUMBERS (99x13)", 'NUMBERS', build_numbers_svg(), 320, 400),
        ("10. TEXT (155x74)", 'TEXT', build_text_svg(decoded), 320, 435),
        # Column 3 (x=700): Equalizer Sheets
        ("11. EQMAIN (275x315)", 'EQMAIN', build_eqmain_svg(), 700, 0),
        ("12. EQ_EX (275x82)", 'EQ_EX', build_eq_ex_svg(), 700, 345),
        # Column 4 (x=1015): Playlist & Generic / Media Windows
        ("13. PLEDIT (280x186)", 'PLEDIT', build_pledit_svg(), 1015, 0),
        ("14. GEN (194x109)", 'GEN', build_gen_svg(), 1015, 215),
        ("15. GENEX (130x75)", 'GENEX', build_genex_svg(), 1015, 355),
        # Column 5 (x=1335): Minibrowser & Video Windows
        ("16. MB (234x119)", 'MB', build_media_window_svg("MB"), 1335, 0),
        ("17. VIDEO (234x119)", 'VIDEO', build_media_window_svg("VIDEO"), 1335, 145),
        # Column 6 (x=1605): Tall Sliders (VOLUME & BALANCE)
        ("18. VOLUME (68x433)", 'VOLUME', build_vol_or_bal_svg(is_balance=False), 1605, 0),
        ("19. BALANCE (68x433)", 'BALANCE', build_vol_or_bal_svg(is_balance=True), 1700, 0),
    ]
