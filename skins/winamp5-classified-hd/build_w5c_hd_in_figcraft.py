#!/usr/bin/env python3
"""Editable 4× remaster artwork for Winamp 5 Classified."""
from math import ceil
from PIL import Image


GENEX_22_SWATCHES = [
    "#1c3d7d", "#ffffff", "#7f8795", "#000000", "#ffffff", "#ccd0d9",
    "#6788c9", "#ccd0d9", "#000000", "#f6f6f8", "#ccd0d9", "#000000",
    "#ccd0d9", "#000000", "#1c3d7d", "#000000", "#1c3d7d", "#1c3d7d",
    "#ffffff", "#6788c9", "#ffffff", "#6788c9",
]

EQ_GRAPH_19_COLORS = [
    "#000000", "#98a6bc", "#98a6bc", "#98a6bc",
    "#8697b7", "#8697b7", "#8697b7", "#8697b7", "#8697b7",
    "#8090ae", "#8090ae", "#8090ae", "#8090ae", "#8090ae",
    "#8090ae", "#8090ae", "#8090ae", "#8090ae", "#8090ae",
]

# GEN advances are whole points. Size the face first so a narrow source cell cannot squash a letter.
GEN_FACE_WIDTHS = {
    "A": 6, "B": 5.25, "C": 6, "D": 5.75, "E": 5.25, "F": 5.25, "G": 6,
    "H": 5.25, "I": 1.75, "J": 4.25, "K": 5.75, "L": 4.25, "M": 6.75,
    "N": 5.25, "O": 6, "P": 5.25, "Q": 6, "R": 5.25, "S": 5.25, "T": 5.25,
    "U": 5.75, "V": 6, "W": 8, "X": 6, "Y": 6, "Z": 5.25,
}


# ---------------------------------------------------------------------------
# SVG Geometry Helpers (Zero spurious ELLIPSE guarantee)
# ---------------------------------------------------------------------------

def hline(x, y, w, stroke, sw=1.0, opacity=1.0):
    op = f' opacity="{opacity}"' if opacity < 1.0 else ""
    return f'<line x1="{x:.2f}" y1="{y + sw/2:.2f}" x2="{x + w:.2f}" y2="{y + sw/2:.2f}" stroke="{stroke}" stroke-width="{sw}"{op}/>'


def vline(x, y, h, stroke, sw=1.0, opacity=1.0):
    op = f' opacity="{opacity}"' if opacity < 1.0 else ""
    return f'<line x1="{x + sw/2:.2f}" y1="{y:.2f}" x2="{x + sw/2:.2f}" y2="{y + h:.2f}" stroke="{stroke}" stroke-width="{sw}"{op}/>'


def rounded_top_path(x, y, w, h, r):
    return (
        f"M {x + r:.2f},{y:.2f} L {x + w - r:.2f},{y:.2f} "
        f"A {r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L {x + w:.2f},{y + h:.2f} L {x:.2f},{y + h:.2f} "
        f"L {x:.2f},{y + r:.2f} A {r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} Z"
    )


def rounded_bottom_path(x, y, w, h, r):
    return (
        f"M {x:.2f},{y:.2f} L {x + w:.2f},{y:.2f} "
        f"L {x + w:.2f},{y + h - r:.2f} A {r:.2f},{r:.2f} 0 0 1 {x + w - r:.2f},{y + h:.2f} "
        f"L {x + r:.2f},{y + h:.2f} A {r:.2f},{r:.2f} 0 0 1 {x:.2f},{y + h - r:.2f} Z"
    )


def draw_shell_top(x, y, w, h, radius, face, rim="shellRim"):
    outside = rounded_top_path(x, y, w, h, radius)
    inside = rounded_top_path(x+.6, y+.6, w-1.2, h-.6, radius-.6)
    return (f'<path d="{outside}" fill="url(#{rim})"/>'
            f'<path d="{inside}" fill="{face}"/>')


def draw_shell_bottom(y, h, radius, face, rim="shellRim"):
    outside = rounded_bottom_path(0, y, 275, h, radius)
    inside = rounded_bottom_path(.6, y, 273.8, h-.6, radius-.6)
    return (f'<path d="{outside}" fill="url(#{rim})"/>'
            f'<path d="{inside}" fill="{face}"/>')


def build_defs():
    return """
  <defs>
    <!-- Navy-steel metallic titlebar gradient (active) -->
    <linearGradient id="tbActive" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#e3e9f6"/>
      <stop offset="7%" stop-color="#aebbd0"/>
      <stop offset="17%" stop-color="#516682"/>
      <stop offset="39%" stop-color="#263c63"/>
      <stop offset="65%" stop-color="#14264c"/>
      <stop offset="92%" stop-color="#1f3866"/>
      <stop offset="100%" stop-color="#0b1833"/>
    </linearGradient>

    <!-- Navy-steel metallic titlebar gradient (inactive) -->
    <linearGradient id="tbInactive" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8c94a5"/>
      <stop offset="14%" stop-color="#a8afbe"/>
      <stop offset="30%" stop-color="#58637a"/>
      <stop offset="60%" stop-color="#35415c"/>
      <stop offset="100%" stop-color="#26324d"/>
    </linearGradient>

    <linearGradient id="titleChromeInk" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f5f6f9"/>
      <stop offset="32%" stop-color="#e7e8ec"/>
      <stop offset="57%" stop-color="#cbcfd7"/>
      <stop offset="81%" stop-color="#a2a9b8"/>
      <stop offset="100%" stop-color="#c6cad4"/>
    </linearGradient>
    <linearGradient id="titleChromeDim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9ba2b4"/>
      <stop offset="32%" stop-color="#8891a4"/>
      <stop offset="57%" stop-color="#727d94"/>
      <stop offset="81%" stop-color="#5c6883"/>
      <stop offset="100%" stop-color="#6d7890"/>
    </linearGradient>
    <linearGradient id="fullTitleActive" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#43506a"/>
      <stop offset="11%" stop-color="#b4bbcb"/>
      <stop offset="24%" stop-color="#66728a"/>
      <stop offset="46%" stop-color="#324060"/>
      <stop offset="76%" stop-color="#101f40"/>
      <stop offset="100%" stop-color="#203052"/>
    </linearGradient>
    <linearGradient id="fullTitleInactive" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#545d73"/>
      <stop offset="11%" stop-color="#acb4c5"/>
      <stop offset="24%" stop-color="#677289"/>
      <stop offset="46%" stop-color="#293756"/>
      <stop offset="76%" stop-color="#111f3f"/>
      <stop offset="100%" stop-color="#203052"/>
    </linearGradient>
    <linearGradient id="fullTitleFoot" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#203052"/>
      <stop offset="37%" stop-color="#304265"/>
      <stop offset="62%" stop-color="#2c3d5e"/>
      <stop offset="85%" stop-color="#152136"/>
      <stop offset="100%" stop-color="#0b1527"/>
    </linearGradient>

    <linearGradient id="outerRail" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#747d8e"/>
      <stop offset="16%" stop-color="#aeb6c4"/>
      <stop offset="34%" stop-color="#f0f0f6"/>
      <stop offset="63%" stop-color="#b6bcc8"/>
      <stop offset="88%" stop-color="#cdd1da"/>
      <stop offset="100%" stop-color="#a4abba"/>
    </linearGradient>
    <linearGradient id="lowerRail" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#505968"/>
      <stop offset="38%" stop-color="#727989"/>
      <stop offset="75%" stop-color="#c0c6d2"/>
      <stop offset="100%" stop-color="#969eae"/>
    </linearGradient>
    <linearGradient id="deckRailLight" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f4f6fe" stop-opacity=".33"/>
      <stop offset="65%" stop-color="#f4f6fe" stop-opacity=".33"/>
      <stop offset="100%" stop-color="#f4f6fe" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="lowerTrim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#727b8a"/>
      <stop offset="52%" stop-color="#5b6370"/>
      <stop offset="75%" stop-color="#737b89"/>
      <stop offset="100%" stop-color="#5e6675"/>
    </linearGradient>

    <!-- Titlebar horizontal silver pill bar (exact MAIN & PLEDIT y=7..9 stops: #f6f6f8 -> #9ca3b0 -> #c2c7d2) -->
    <linearGradient id="tbPill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="20%" stop-color="#fdfcfe"/>
      <stop offset="36%" stop-color="#cdcfd5"/>
      <stop offset="50%" stop-color="#7a8394"/>
      <stop offset="65%" stop-color="#9ca4b2"/>
      <stop offset="80%" stop-color="#bfc4cf"/>
      <stop offset="100%" stop-color="#dde1e9"/>
    </linearGradient>
    <linearGradient id="tbPillDim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a9b0bd"/>
      <stop offset="20%" stop-color="#989faf"/>
      <stop offset="36%" stop-color="#79849c"/>
      <stop offset="50%" stop-color="#515e73"/>
      <stop offset="65%" stop-color="#64738b"/>
      <stop offset="80%" stop-color="#717a91"/>
      <stop offset="100%" stop-color="#878fa5"/>
    </linearGradient>

    <!-- Main metallic aluminum chassis -->
    <linearGradient id="mainChassis" gradientUnits="userSpaceOnUse" x1="0" y1="14" x2="0" y2="115.4">
      <stop offset="0%" stop-color="#f8faff"/>
      <stop offset="10%" stop-color="#cbd1db"/>
      <stop offset="45%" stop-color="#e0e4eb"/>
      <stop offset="68%" stop-color="#a1a8b6"/>
      <stop offset="73%" stop-color="#adb4c0"/>
      <stop offset="81%" stop-color="#868e9d"/>
      <stop offset="92%" stop-color="#59616f"/>
      <stop offset="95%" stop-color="#5d6572"/>
      <stop offset="97%" stop-color="#717987"/>
      <stop offset="100%" stop-color="#454c5a"/>
    </linearGradient>

    <linearGradient id="mainLeftSheen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#eef1f6" stop-opacity=".46"/>
      <stop offset="58%" stop-color="#eef1f6" stop-opacity=".46"/>
      <stop offset="74%" stop-color="#eef1f6" stop-opacity=".36"/>
      <stop offset="86%" stop-color="#eef1f6" stop-opacity=".22"/>
      <stop offset="95%" stop-color="#eef1f6" stop-opacity=".08"/>
      <stop offset="100%" stop-color="#eef1f6" stop-opacity="0"/>
    </linearGradient>

    <!-- Lower-right pearl-white sweeping wing (exact 5-stop tubular brushed-chrome sheen y=86..114) -->
    <linearGradient id="whiteWing" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fbfcff"/>
      <stop offset="14%" stop-color="#e8eaf0"/>
      <stop offset="49%" stop-color="#c7ccd6"/>
      <stop offset="75%" stop-color="#a6adb9"/>
      <stop offset="93%" stop-color="#e1e5ec"/>
      <stop offset="100%" stop-color="#818a99"/>
    </linearGradient>
    <linearGradient id="wingJoin" gradientUnits="userSpaceOnUse" x1="150.55" y1="0" x2="156.5" y2="0">
      <stop offset="0%" stop-color="#384657"/>
      <stop offset="100%" stop-color="#384657" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="wingShadowFade" gradientUnits="userSpaceOnUse" x1="150.55" y1="0" x2="156.5" y2="0">
      <stop offset="0%" stop-color="#293b50" stop-opacity="0"/>
      <stop offset="100%" stop-color="#293b50"/>
    </linearGradient>
    <linearGradient id="wingEdgeFade" gradientUnits="userSpaceOnUse" x1="150.55" y1="0" x2="156.5" y2="0">
      <stop offset="0%" stop-color="#3f5067" stop-opacity="0"/>
      <stop offset="100%" stop-color="#3f5067"/>
    </linearGradient>
    <linearGradient id="wingHighlightFade" gradientUnits="userSpaceOnUse" x1="150.55" y1="0" x2="156.5" y2="0">
      <stop offset="0%" stop-color="#d2dfee" stop-opacity="0"/>
      <stop offset="100%" stop-color="#d2dfee"/>
    </linearGradient>

    <linearGradient id="switchRim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="23%" stop-color="#f3f4f9"/>
      <stop offset="48%" stop-color="#abb1c0"/>
      <stop offset="78%" stop-color="#868e9e"/>
      <stop offset="96%" stop-color="#757d8b"/>
      <stop offset="100%" stop-color="#9da4b0"/>
    </linearGradient>
    <linearGradient id="switchBevel" x1=".47" y1="0" x2=".53" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="18%" stop-color="#fafbff"/>
      <stop offset="50%" stop-color="#ced3de"/>
      <stop offset="79%" stop-color="#a8afbe"/>
      <stop offset="100%" stop-color="#c1c7d2"/>
    </linearGradient>
    <linearGradient id="switchPlate" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f3f5fa"/>
      <stop offset="18%" stop-color="#d1d6e0"/>
      <stop offset="48%" stop-color="#b3bac8"/>
      <stop offset="78%" stop-color="#e0e4ee"/>
      <stop offset="100%" stop-color="#fafbff"/>
    </linearGradient>
    <linearGradient id="switchSeat" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a9b0bf"/>
      <stop offset="20%" stop-color="#8e97a8"/>
      <stop offset="47%" stop-color="#a5adbd"/>
      <stop offset="86%" stop-color="#eceff6"/>
      <stop offset="100%" stop-color="#fafbff"/>
    </linearGradient>
    <!-- MAIN carries the fixed relief. SHUFREP only moves the caps and changes the light. -->
    <filter id="orderBlend" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation=".47"/></filter>
    <linearGradient id="orderRecess" x1=".4" y1="0" x2=".59" y2="1">
      <stop offset="0%" stop-color="#768399"/>
      <stop offset="20%" stop-color="#9ca7bb"/>
      <stop offset="42%" stop-color="#aeb8c9" stop-opacity=".88"/>
      <stop offset="74%" stop-color="#bdc5d1" stop-opacity=".42"/>
      <stop offset="100%" stop-color="#e6eaf1" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="orderShoulder" x1="0" y1=".2" x2="1" y2=".42">
      <stop offset="0%" stop-color="#475266"/>
      <stop offset="48%" stop-color="#748094"/>
      <stop offset="96%" stop-color="#adb7c8" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="orderDishWall" x1=".38" y1="0" x2=".62" y2="1">
      <stop offset="0%" stop-color="#788599"/>
      <stop offset="16%" stop-color="#66748a"/>
      <stop offset="40%" stop-color="#919daf"/>
      <stop offset="68%" stop-color="#c6cfdb"/>
      <stop offset="91%" stop-color="#f2f6fc"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="orderDishFloor" x1=".46" y1="0" x2=".54" y2="1">
      <stop offset="0%" stop-color="#364052"/>
      <stop offset="18%" stop-color="#5a6578"/>
      <stop offset="48%" stop-color="#818b9d"/>
      <stop offset="82%" stop-color="#acb7c6"/>
      <stop offset="100%" stop-color="#e3e8ef"/>
    </linearGradient>
    <linearGradient id="ledSeat" x1=".37" y1="0" x2=".63" y2="1">
      <stop offset="0%" stop-color="#343c4c"/>
      <stop offset="38%" stop-color="#4f5767"/>
      <stop offset="75%" stop-color="#c9cfdb"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
    <radialGradient id="orderLampGlow">
      <stop offset="0%" stop-color="#268fff" stop-opacity=".98"/>
      <stop offset="45%" stop-color="#1967ff" stop-opacity=".8"/>
      <stop offset="72%" stop-color="#0678ff" stop-opacity=".23"/>
      <stop offset="100%" stop-color="#1970ff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="orderCapBevel" x1=".44" y1="0" x2=".56" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="20%" stop-color="#d4dbe7"/>
      <stop offset="42%" stop-color="#838c9b"/>
      <stop offset="73%" stop-color="#707989"/>
      <stop offset="96%" stop-color="#eef1f6"/>
      <stop offset="100%" stop-color="#a0a9ba"/>
    </linearGradient>
    <radialGradient id="orderCapFace" cx="42%" cy="33%" r="70%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#fbfcff"/>
      <stop offset="64%" stop-color="#e0e4ec"/>
      <stop offset="83%" stop-color="#b6bece"/>
      <stop offset="100%" stop-color="#f1f5fa"/>
    </radialGradient>
    <linearGradient id="orderCapInset" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#788fa9"/>
      <stop offset="24%" stop-color="#a6b9cd"/>
      <stop offset="66%" stop-color="#d3e1ef"/>
      <stop offset="100%" stop-color="#e4eff9"/>
    </linearGradient>

    <linearGradient id="shelfSheen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f6faff" stop-opacity=".72"/>
      <stop offset="25%" stop-color="#f6faff" stop-opacity=".49"/>
      <stop offset="56%" stop-color="#f6faff" stop-opacity=".22"/>
      <stop offset="82%" stop-color="#f6faff" stop-opacity=".06"/>
      <stop offset="100%" stop-color="#f6faff" stop-opacity="0"/>
    </linearGradient>

    <!-- Sapphire LCD blue fill + subtle glass top sheen -->
    <linearGradient id="lcdSheen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#c4d9ed" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#253f68" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="mainLcd" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#102d65"/>
      <stop offset="9%" stop-color="#274987"/>
      <stop offset="82%" stop-color="#274987"/>
      <stop offset="100%" stop-color="#18376f"/>
    </linearGradient>
    <linearGradient id="displayRim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#c3e2ff" stop-opacity=".96"/>
      <stop offset="18%" stop-color="#528bd1" stop-opacity=".42"/>
      <stop offset="54%" stop-color="#4684ce" stop-opacity=".23"/>
      <stop offset="92%" stop-color="#75adee" stop-opacity=".63"/>
      <stop offset="100%" stop-color="#bee0ff" stop-opacity=".91"/>
    </linearGradient>
    <linearGradient id="glassDepth" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#040e28" stop-opacity=".53"/>
      <stop offset="4%" stop-color="#4e8bdd" stop-opacity=".36"/>
      <stop offset="8%" stop-color="#abd4ff" stop-opacity=".11"/>
      <stop offset="21%" stop-color="#7badf1" stop-opacity=".03"/>
      <stop offset="46%" stop-color="#7badf1" stop-opacity="0"/>
      <stop offset="80%" stop-color="#5084d0" stop-opacity="0"/>
      <stop offset="94%" stop-color="#99caff" stop-opacity=".14"/>
      <stop offset="100%" stop-color="#082351" stop-opacity=".31"/>
    </linearGradient>
    <linearGradient id="mainGlassEdge">
      <stop offset="0%" stop-color="#7387af" stop-opacity=".26"/>
      <stop offset=".56%" stop-color="#c2d8fa" stop-opacity=".51"/>
      <stop offset="1%" stop-color="#b3cef5" stop-opacity=".40"/>
      <stop offset="1.6%" stop-color="#a8c7f0" stop-opacity=".19"/>
      <stop offset="3.3%" stop-color="#97bcf4" stop-opacity="0"/>
      <stop offset="96.7%" stop-color="#97bcf4" stop-opacity="0"/>
      <stop offset="98.4%" stop-color="#a8c7f0" stop-opacity=".19"/>
      <stop offset="99%" stop-color="#b3cef5" stop-opacity=".40"/>
      <stop offset="99.44%" stop-color="#c2d8fa" stop-opacity=".51"/>
      <stop offset="100%" stop-color="#7387af" stop-opacity=".26"/>
    </linearGradient>
    <radialGradient id="mainGlassGlint" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f3f8ff" stop-opacity=".77"/>
      <stop offset="33%" stop-color="#e3edff" stop-opacity=".57"/>
      <stop offset="70%" stop-color="#d4e5ff" stop-opacity=".24"/>
      <stop offset="100%" stop-color="#c7dcff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="mainGlassCorner" cx="10%" cy="0%" r="86%">
      <stop offset="0%" stop-color="#081a40" stop-opacity=".87"/>
      <stop offset="55%" stop-color="#152d58" stop-opacity=".36"/>
      <stop offset="100%" stop-color="#203f74" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="mainGlassLight" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#859dc8" stop-opacity=".48"/>
      <stop offset="1.6%" stop-color="#b6cdf1" stop-opacity=".68"/>
      <stop offset="2.9%" stop-color="#cfe1fb" stop-opacity=".76"/>
      <stop offset="3.6%" stop-color="#c1d9f7" stop-opacity=".64"/>
      <stop offset="5%" stop-color="#95b7ec" stop-opacity=".21"/>
      <stop offset="6.4%" stop-color="#89b4f3" stop-opacity=".055"/>
      <stop offset="11%" stop-color="#86b6f2" stop-opacity="0"/>
      <stop offset="85%" stop-color="#86b6f2" stop-opacity="0"/>
      <stop offset="91%" stop-color="#95b2df" stop-opacity=".08"/>
      <stop offset="94%" stop-color="#a5badd" stop-opacity=".27"/>
      <stop offset="95.4%" stop-color="#c7d6ee" stop-opacity=".47"/>
      <stop offset="97.5%" stop-color="#38527f" stop-opacity=".31"/>
      <stop offset="100%" stop-color="#061435" stop-opacity=".52"/>
    </linearGradient>
    <linearGradient id="playlistGlassEdge">
      <stop offset="0%" stop-color="#b6d7ff" stop-opacity=".37"/>
      <stop offset="2.5%" stop-color="#a0c9ff" stop-opacity=".25"/>
      <stop offset="5.5%" stop-color="#86b6f2" stop-opacity=".11"/>
      <stop offset="10%" stop-color="#86b6f2" stop-opacity="0"/>
      <stop offset="90%" stop-color="#86b6f2" stop-opacity="0"/>
      <stop offset="94.5%" stop-color="#86b6f2" stop-opacity=".11"/>
      <stop offset="97.5%" stop-color="#a0c9ff" stop-opacity=".25"/>
      <stop offset="100%" stop-color="#b6d7ff" stop-opacity=".37"/>
    </linearGradient>
    <pattern id="mainLcdDots" x="0" y="0" width="2" height="2" patternUnits="userSpaceOnUse">
      <rect x="0" y="0" width="1" height="1" fill="#002263"/>
    </pattern>

    <pattern id="analyzerLcdDots" x="0" y="0" width="2" height="2" patternUnits="userSpaceOnUse">
      <rect x="1" y="0" width="1" height="1" fill="#002263"/>
    </pattern>

    <linearGradient id="shadeRim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1a1f29"/>
      <stop offset="35%" stop-color="#172237"/>
      <stop offset="100%" stop-color="#01040b"/>
    </linearGradient>
    <linearGradient id="shadeTurn" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#99b9ee" stop-opacity=".10"/>
      <stop offset="14%" stop-color="#afc9f2" stop-opacity=".57"/>
      <stop offset="32%" stop-color="#a9c0ed" stop-opacity=".31"/>
      <stop offset="55%" stop-color="#a2bdef" stop-opacity=".12"/>
      <stop offset="100%" stop-color="#719ce9" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="shadeDisplay" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9ab6e4" stop-opacity=".70"/>
      <stop offset="5.5%" stop-color="#bad1fe" stop-opacity=".72"/>
      <stop offset="10%" stop-color="#b3caeb" stop-opacity=".64"/>
      <stop offset="12%" stop-color="#85aff0" stop-opacity="0"/>
      <stop offset="76%" stop-color="#89b0ee" stop-opacity="0"/>
      <stop offset="84%" stop-color="#95b4ed" stop-opacity=".16"/>
      <stop offset="93%" stop-color="#c1d4ef" stop-opacity=".48"/>
      <stop offset="100%" stop-color="#a2bee5" stop-opacity=".50"/>
    </linearGradient>

    <!-- Glossy pearl-white button surface (transport / pills / thumbs) -->
    <linearGradient id="pearlBtn" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#edf1f6"/>
      <stop offset="16%" stop-color="#e5ebf1"/>
      <stop offset="42%" stop-color="#d3dce6"/>
      <stop offset="70%" stop-color="#b9c7d7"/>
      <stop offset="94%" stop-color="#899db4"/>
      <stop offset="100%" stop-color="#9eb0c3"/>
    </linearGradient>
    <linearGradient id="pearlBtnPressed" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#7b8ba1"/>
      <stop offset="25%" stop-color="#9dacc0"/>
      <stop offset="64%" stop-color="#c6d0dc"/>
      <stop offset="90%" stop-color="#e1e8ef"/>
      <stop offset="100%" stop-color="#c6d2df"/>
    </linearGradient>

    <linearGradient id="plThumbRim" x1="0" y1="0" x2="1" y2=".18">
      <stop offset="0%" stop-color="#808899"/>
      <stop offset="37%" stop-color="#fcfcff"/>
      <stop offset="62%" stop-color="#e4e5ed"/>
      <stop offset="100%" stop-color="#656d7d"/>
    </linearGradient>

    <!-- Recessed button socket ring -->
    <linearGradient id="steelSocket" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#657184"/>
      <stop offset="20%" stop-color="#4a5568"/>
      <stop offset="42%" stop-color="#778293"/>
      <stop offset="72%" stop-color="#98a2b1"/>
      <stop offset="100%" stop-color="#b8c0ce"/>
    </linearGradient>
    <linearGradient id="socketRing" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#667387"/>
      <stop offset="17%" stop-color="#485567"/>
      <stop offset="37%" stop-color="#7d8a9c"/>
      <stop offset="66%" stop-color="#a4b0c0"/>
      <stop offset="90%" stop-color="#dbe3ee"/>
      <stop offset="100%" stop-color="#f6f9ff"/>
    </linearGradient>

    <!-- Blue active toggle pill (EQ ON / AUTO) -->
    <linearGradient id="bluePill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#91b7eb"/>
      <stop offset="22%" stop-color="#608dc8"/>
      <stop offset="52%" stop-color="#3b64a2"/>
      <stop offset="85%" stop-color="#2b4d89"/>
      <stop offset="100%" stop-color="#4a72ae"/>
    </linearGradient>
    <linearGradient id="bluePillPressed" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#244478"/>
      <stop offset="32%" stop-color="#325a96"/>
      <stop offset="73%" stop-color="#588cd1"/>
      <stop offset="100%" stop-color="#8eb7ed"/>
    </linearGradient>

    <linearGradient id="seatInner" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#111923"/>
      <stop offset="35%" stop-color="#253247"/>
      <stop offset="79%" stop-color="#515f72"/>
      <stop offset="100%" stop-color="#788597"/>
    </linearGradient>
    <linearGradient id="lcdTopMetal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#edf2fa" stop-opacity=".9"/>
      <stop offset="22%" stop-color="#edf2fa" stop-opacity=".6"/>
      <stop offset="52%" stop-color="#9baac0" stop-opacity=".29"/>
      <stop offset="78%" stop-color="#8494ac" stop-opacity=".09"/>
      <stop offset="100%" stop-color="#8494ac" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="lcdBezel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#263648"/>
      <stop offset="25%" stop-color="#52657a"/>
      <stop offset="70%" stop-color="#9daec2"/>
      <stop offset="100%" stop-color="#d7e2ee"/>
    </linearGradient>
    <radialGradient id="pearlGlint" cx="40%" cy="20%" r="76%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity=".55"/>
      <stop offset="52%" stop-color="#f5faff" stop-opacity=".2"/>
      <stop offset="100%" stop-color="#edf6ff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="lcdInk" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="75%" stop-color="#dfedff"/>
      <stop offset="100%" stop-color="#abd0ff"/>
    </linearGradient>
    <!-- Cobalt LED orb ON -->
    <radialGradient id="ledBlueOn" cx="37%" cy="31%" r="68%">
      <stop offset="0%" stop-color="#eaffff"/>
      <stop offset="32%" stop-color="#5edbff"/>
      <stop offset="68%" stop-color="#126bff"/>
      <stop offset="100%" stop-color="#062596"/>
    </radialGradient>
    <radialGradient id="ledBlueGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#4e88ff" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="#4e88ff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="clutterGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#1866ff" stop-opacity=".7"/>
      <stop offset="100%" stop-color="#1866ff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="audioModeGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#4695ff" stop-opacity=".71"/>
      <stop offset="50%" stop-color="#2c7dff" stop-opacity=".52"/>
      <stop offset="78%" stop-color="#2268ed" stop-opacity=".23"/>
      <stop offset="100%" stop-color="#2268ed" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="audioModeOuterGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#387fff" stop-opacity=".33"/>
      <stop offset="61%" stop-color="#387fff" stop-opacity=".28"/>
      <stop offset="82%" stop-color="#2a72fb" stop-opacity=".16"/>
      <stop offset="100%" stop-color="#2a72fb" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="ledOff" cx="41%" cy="74%" r="72%">
      <stop offset="0%" stop-color="#e2e6ee"/>
      <stop offset="48%" stop-color="#acb5c4"/>
      <stop offset="100%" stop-color="#505a6c"/>
    </radialGradient>

    <linearGradient id="shellRim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4d5b72"/>
      <stop offset="14%" stop-color="#8191a8"/>
      <stop offset="56%" stop-color="#4b596f"/>
      <stop offset="100%" stop-color="#26334a"/>
    </linearGradient>
    <linearGradient id="menuMetal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#c6cbd5"/>
      <stop offset=".09" stop-color="#ececf0"/>
      <stop offset=".23" stop-color="#ececf0"/>
      <stop offset=".76" stop-color="#d9dce2"/>
      <stop offset=".91" stop-color="#dcdde3"/>
      <stop offset="1" stop-color="#a4adbc"/>
    </linearGradient>
    <linearGradient id="menuHover" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#0f2ca0"/>
      <stop offset=".3" stop-color="#102e9a"/>
      <stop offset=".6" stop-color="#0f2c8c"/>
      <stop offset="1" stop-color="#0b217e"/>
    </linearGradient>
    <linearGradient id="menuGlint" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#b6bece"/>
      <stop offset=".08" stop-color="#fff"/>
      <stop offset=".18" stop-color="#fff" stop-opacity=".86"/>
      <stop offset=".39" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="menuLip" x1="0" y1="0" x2="0" y2="1">
      <stop offset=".63" stop-color="#bbc3d1" stop-opacity="0"/>
      <stop offset=".85" stop-color="#afb7c6" stop-opacity=".72"/>
      <stop offset="1" stop-color="#f7f8fb"/>
    </linearGradient>

    <linearGradient id="menuRecess" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#a1a9b6"/>
      <stop offset=".38" stop-color="#798496"/>
      <stop offset=".66" stop-color="#6b7586"/>
      <stop offset="1" stop-color="#a0a9b8"/>
    </linearGradient>

    <linearGradient id="menuTurn" x1="0" y1="0" x2="0" y2="1">
      <stop offset=".54" stop-color="#818c9d" stop-opacity="0"/>
      <stop offset="1" stop-color="#818c9d"/>
    </linearGradient>
    <linearGradient id="deckFloor" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#364052"/>
      <stop offset=".18" stop-color="#5a6578"/>
      <stop offset=".52" stop-color="#818c9d"/>
      <stop offset=".82" stop-color="#acb7c6"/>
      <stop offset="1" stop-color="#e3e8ef"/>
    </linearGradient>

    <!-- Light falls across the long cut of the amber inlay. -->
    <linearGradient id="boltGrad" x1=".08" y1=".72" x2=".93" y2=".48">
      <stop offset="0" stop-color="#ff8b00"/>
      <stop offset=".33" stop-color="#fffc00"/>
      <stop offset=".38" stop-color="#ffff33"/>
      <stop offset=".61" stop-color="#ffb000"/>
      <stop offset="1" stop-color="#ff7700"/>
    </linearGradient>
    <linearGradient id="boltWall" gradientUnits="userSpaceOnUse" x1="3" y1="7" x2="6.25" y2="12.2">
      <stop offset="0" stop-color="#ffb900"/>
      <stop offset=".38" stop-color="#fb7300"/>
      <stop offset=".66" stop-color="#cc2100"/>
      <stop offset=".83" stop-color="#ffa000"/>
      <stop offset="1" stop-color="#fa5700"/>
    </linearGradient>
    <linearGradient id="boltSeat" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#9ea6b6"/>
      <stop offset=".36" stop-color="#acb5c2"/>
      <stop offset=".63" stop-color="#f8f9fd"/>
      <stop offset="1" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="boltRim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#890109"/>
      <stop offset=".29" stop-color="#b51f02"/>
      <stop offset=".58" stop-color="#861415"/>
      <stop offset="1" stop-color="#b40900"/>
    </linearGradient>

    <!-- EQ silver outer frame & light inner panel -->
    <linearGradient id="eqOuter" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f1f6fe"/>
      <stop offset="13%" stop-color="#dae3f0"/>
      <stop offset="65%" stop-color="#bbc7d9"/>
      <stop offset="98%" stop-color="#899bb5"/>
      <stop offset="100%" stop-color="#526780"/>
    </linearGradient>
    <linearGradient id="eqCabinetRim" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="116">
      <stop offset="0%" stop-color="#51647c"/>
      <stop offset="6%" stop-color="#8292a9"/>
      <stop offset="36%" stop-color="#6d829c"/>
      <stop offset="81%" stop-color="#51647e"/>
      <stop offset="100%" stop-color="#354961"/>
    </linearGradient>
    <linearGradient id="eqCabinet" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="116">
      <stop offset="0%" stop-color="#f4f4f7"/>
      <stop offset="2%" stop-color="#e6e7ed"/>
      <stop offset="8%" stop-color="#c1c6d1"/>
      <stop offset="15%" stop-color="#bdc2ce"/>
      <stop offset="34%" stop-color="#ced1da"/>
      <stop offset="92%" stop-color="#ced1da"/>
      <stop offset="97%" stop-color="#d4d7df"/>
      <stop offset="100%" stop-color="#828b9d"/>
    </linearGradient>
    <linearGradient id="eqInner" gradientUnits="userSpaceOnUse" x1="0" y1="14" x2="0" y2="113">
      <stop offset="0%" stop-color="#f2f2f5"/>
      <stop offset="6%" stop-color="#e9e9ee"/>
      <stop offset="24%" stop-color="#f3f3f5"/>
      <stop offset="34%" stop-color="#ebebf0"/>
      <stop offset="44%" stop-color="#dbdce3"/>
      <stop offset="55%" stop-color="#c9cdd7"/>
      <stop offset="65%" stop-color="#bfc4cf"/>
      <stop offset="72%" stop-color="#bbc1cc"/>
      <stop offset="80%" stop-color="#c8ccd6"/>
      <stop offset="90%" stop-color="#dcdde4"/>
      <stop offset="100%" stop-color="#e4e5eb"/>
    </linearGradient>
    <linearGradient id="eqPanelShadow" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="112">
      <stop offset="0%" stop-color="#1a2536" stop-opacity=".22"/>
      <stop offset="4%" stop-color="#1a2536" stop-opacity=".42"/>
      <stop offset="10%" stop-color="#1a2536" stop-opacity=".91"/>
      <stop offset="15%" stop-color="#1a2536"/>
      <stop offset="25%" stop-color="#1a2536" stop-opacity=".85"/>
      <stop offset="86%" stop-color="#1a2536" stop-opacity=".85"/>
      <stop offset="100%" stop-color="#1a2536"/>
    </linearGradient>
    <linearGradient id="eqPanelWall" gradientUnits="userSpaceOnUse" x1="0" y1="4" x2="0" y2="112">
      <stop offset="0%" stop-color="#323b4b"/>
      <stop offset="12%" stop-color="#101520"/>
      <stop offset="23%" stop-color="#293244"/>
      <stop offset="76%" stop-color="#252d3a"/>
      <stop offset="100%" stop-color="#151b26"/>
    </linearGradient>
    <linearGradient id="eqPanelLip" gradientUnits="userSpaceOnUse" x1="0" y1="4" x2="0" y2="112">
      <stop offset="0%" stop-color="#fbfcff"/>
      <stop offset="12.5%" stop-color="#ffffff"/>
      <stop offset="20%" stop-color="#c5cbd6"/>
      <stop offset="80%" stop-color="#b7bfcb"/>
      <stop offset="100%" stop-color="#9fa8b6"/>
    </linearGradient>
    <linearGradient id="eqTabSheen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f6f6f8"/>
      <stop offset="36%" stop-color="#e4e4ea"/>
      <stop offset="100%" stop-color="#f2f2f5"/>
    </linearGradient>
    <linearGradient id="eqTabDim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#dedfe5"/>
      <stop offset="36%" stop-color="#d7d9e1"/>
      <stop offset="100%" stop-color="#f2f2f5"/>
    </linearGradient>
    <linearGradient id="eqTitleInkDim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="10%" stop-color="#353941"/>
      <stop offset="30%" stop-color="#36383b"/>
      <stop offset="50%" stop-color="#2a2b2e"/>
      <stop offset="70%" stop-color="#12151a"/>
      <stop offset="90%" stop-color="#000000"/>
    </linearGradient>
    <linearGradient id="faderEdge" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#242b39"/>
      <stop offset="27%" stop-color="#101520"/>
      <stop offset="78%" stop-color="#080d17"/>
      <stop offset="100%" stop-color="#202634"/>
    </linearGradient>
    <linearGradient id="faderBevel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#778092"/>
      <stop offset="15%" stop-color="#d1d6e1"/>
      <stop offset="36%" stop-color="#f3f6fc"/>
      <stop offset="62%" stop-color="#aab0bc"/>
      <stop offset="92%" stop-color="#697181"/>
      <stop offset="100%" stop-color="#8c94a3"/>
    </linearGradient>
    <linearGradient id="faderFace" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#c0c5d0"/>
      <stop offset="18%" stop-color="#ffffff"/>
      <stop offset="31%" stop-color="#fafaff"/>
      <stop offset="48%" stop-color="#d1d4dd"/>
      <stop offset="64%" stop-color="#d8dbe4"/>
      <stop offset="83%" stop-color="#e9ebf1"/>
      <stop offset="100%" stop-color="#acb3c1"/>
    </linearGradient>
    <linearGradient id="faderEnds" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#444f61" stop-opacity=".74"/>
      <stop offset="7%" stop-color="#667186" stop-opacity=".38"/>
      <stop offset="17%" stop-color="#7f8796" stop-opacity="0"/>
      <stop offset="83%" stop-color="#7f8796" stop-opacity="0"/>
      <stop offset="93%" stop-color="#667186" stop-opacity=".38"/>
      <stop offset="100%" stop-color="#444f61" stop-opacity=".74"/>
    </linearGradient>
    <linearGradient id="levelEnds" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#444f61" stop-opacity=".93"/>
      <stop offset="7%" stop-color="#667186" stop-opacity=".62"/>
      <stop offset="17%" stop-color="#7f8796" stop-opacity="0"/>
      <stop offset="83%" stop-color="#7f8796" stop-opacity="0"/>
      <stop offset="93%" stop-color="#667186" stop-opacity=".62"/>
      <stop offset="100%" stop-color="#444f61" stop-opacity=".93"/>
    </linearGradient>
    <linearGradient id="eqFaderEnds" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4f5868" stop-opacity=".4"/>
      <stop offset="14%" stop-color="#ffffff" stop-opacity=".53"/>
      <stop offset="33%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="70%" stop-color="#939bab" stop-opacity="0"/>
      <stop offset="100%" stop-color="#414a5a" stop-opacity=".48"/>
    </linearGradient>
    <linearGradient id="faderVertical" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#cbd0dc"/>
      <stop offset="15%" stop-color="#ffffff"/>
      <stop offset="28%" stop-color="#f6f7fc"/>
      <stop offset="51%" stop-color="#d6d9e2"/>
      <stop offset="64%" stop-color="#cdd1dc"/>
      <stop offset="84%" stop-color="#e2e5ec"/>
      <stop offset="100%" stop-color="#abb2bf"/>
    </linearGradient>
    <linearGradient id="eqTrackRim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="10%" stop-color="#bdc3ce"/>
      <stop offset="48%" stop-color="#8e96a4"/>
      <stop offset="90%" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="eqTrackWall" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#707887"/>
      <stop offset="7%" stop-color="#181d27"/>
      <stop offset="45%" stop-color="#131922"/>
      <stop offset="55%" stop-color="#10151f"/>
      <stop offset="91%" stop-color="#2c323d"/>
      <stop offset="100%" stop-color="#828a98"/>
    </linearGradient>
    <linearGradient id="eqTrackDepth" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#151b28" stop-opacity=".16"/>
      <stop offset="20%" stop-color="#151b28" stop-opacity="0"/>
      <stop offset="49.99%" stop-color="#151b28" stop-opacity="0"/>
      <stop offset="50%" stop-color="#0d1320" stop-opacity=".46"/>
      <stop offset="51.5%" stop-color="#0d1320" stop-opacity=".46"/>
      <stop offset="51.51%" stop-color="#0d1320" stop-opacity=".30"/>
      <stop offset="100%" stop-color="#0d1320" stop-opacity=".30"/>
    </linearGradient>
    <linearGradient id="eqSlot" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#555d6a"/>
      <stop offset="9%" stop-color="#69717f"/>
      <stop offset="22%" stop-color="#7c8492"/>
      <stop offset="38%" stop-color="#6a7280"/>
      <stop offset="51%" stop-color="#9fa6b3"/>
      <stop offset="58%" stop-color="#f6f7f9"/>
      <stop offset="71%" stop-color="#f3f4f7"/>
      <stop offset="79%" stop-color="#d9dce3"/>
      <stop offset="100%" stop-color="#e8e9ef"/>
    </linearGradient>

    <!-- Playlist and media window decks -->
    <linearGradient id="mediaPanel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#afb5c1"/>
      <stop offset="16%" stop-color="#b2b8c4"/>
      <stop offset="62%" stop-color="#b1b7c3"/>
      <stop offset="74%" stop-color="#a8afbc"/>
      <stop offset="100%" stop-color="#788190"/>
    </linearGradient>
    <linearGradient id="genFace" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#b5bbc8"/>
      <stop offset="12%" stop-color="#ffffff"/>
      <stop offset="23%" stop-color="#f9f9fb"/>
      <stop offset="36%" stop-color="#e7e8ed"/>
      <stop offset="48%" stop-color="#c8ccd6"/>
      <stop offset="80%" stop-color="#c3c8d3"/>
      <stop offset="89%" stop-color="#efeff2"/>
      <stop offset="100%" stop-color="#bcc1cc"/>
    </linearGradient>
    <linearGradient id="genDown" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#c4c8d1"/>
      <stop offset="16%" stop-color="#f1f1f4"/>
      <stop offset="32%" stop-color="#e4e5ea"/>
      <stop offset="48%" stop-color="#bcc2cd"/>
      <stop offset="100%" stop-color="#bac0cc"/>
    </linearGradient>
    <linearGradient id="genGroove" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#b2b9c6"/>
      <stop offset="50%" stop-color="#545a67"/>
      <stop offset="100%" stop-color="#a4adbd"/>
    </linearGradient>
    <linearGradient id="genGrooveV" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#b2b9c6"/>
      <stop offset="50%" stop-color="#545a67"/>
      <stop offset="100%" stop-color="#a4adbd"/>
    </linearGradient>
    <linearGradient id="mediaRim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8c94a2"/>
      <stop offset="12%" stop-color="#424b59"/>
      <stop offset="53%" stop-color="#747e8f"/>
      <stop offset="86%" stop-color="#b4bbc7"/>
      <stop offset="94%" stop-color="#e1e5ed"/>
      <stop offset="100%" stop-color="#737b8a"/>
    </linearGradient>
    <linearGradient id="mediaFace" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#979fad"/>
      <stop offset="10%" stop-color="#ffffff"/>
      <stop offset="23%" stop-color="#fafaff"/>
      <stop offset="42%" stop-color="#c8cdd7"/>
      <stop offset="62%" stop-color="#c5c9d4"/>
      <stop offset="82%" stop-color="#e7e8ed"/>
      <stop offset="100%" stop-color="#808694"/>
    </linearGradient>
    <linearGradient id="mediaField" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9ea6b5"/>
      <stop offset="9%" stop-color="#c8cdd7"/>
      <stop offset="44%" stop-color="#c5c9d4"/>
      <stop offset="87%" stop-color="#d0d4dd"/>
      <stop offset="100%" stop-color="#939ba9"/>
    </linearGradient>

    <linearGradient id="seekChannel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#060b15"/>
      <stop offset="18%" stop-color="#1f2532"/>
      <stop offset="38%" stop-color="#69717f"/>
      <stop offset="80%" stop-color="#dde0e6"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>

    <!-- Volume blue trough fill -->
    <linearGradient id="volBlueFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#365d9c"/>
      <stop offset="27%" stop-color="#699cf0"/>
      <stop offset="48%" stop-color="#9bc9ff"/>
      <stop offset="75%" stop-color="#6ca7ef"/>
      <stop offset="100%" stop-color="#4279c6"/>
    </linearGradient>
    <linearGradient id="sliderSilver" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#bec9d7"/>
      <stop offset="20%" stop-color="#fafcff"/>
      <stop offset="48%" stop-color="#f2f4f8"/>
      <stop offset="76%" stop-color="#bec7d3"/>
      <stop offset="91%" stop-color="#8e9bad"/>
      <stop offset="100%" stop-color="#dee6ef"/>
    </linearGradient>
    <linearGradient id="sliderBevel" x1="0" y1="0" x2=".25" y2="1">
      <stop offset="0%" stop-color="#f1f5fa"/>
      <stop offset="35%" stop-color="#a3afbe"/>
      <stop offset="73%" stop-color="#3b4a5e"/>
      <stop offset="100%" stop-color="#9aa9bd"/>
    </linearGradient>

    <!-- Pressed cobalt transport icon -->
    <linearGradient id="iconBlue" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6c98ff"/>
      <stop offset="50%" stop-color="#2c56c4"/>
      <stop offset="100%" stop-color="#153288"/>
    </linearGradient>

    <!-- EQ slider channel surrounding background matched to eqInner y=38..101 -->
    <linearGradient id="eqSliderBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#eceef3"/>
      <stop offset="48%" stop-color="#cfd3dc"/>
      <stop offset="82%" stop-color="#c6cbd6"/>
      <stop offset="100%" stop-color="#d2d6e0"/>
    </linearGradient>

    <!-- Transport button surrounding aluminum deck -->
    <linearGradient id="cbtnDeckBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9ca3b1"/>
      <stop offset="100%" stop-color="#767e8c"/>
    </linearGradient>
  </defs>
"""


def svg_wrap(w, h, body, bg=None):
    bg_el = f'  <rect x="0" y="0" width="{w}" height="{h}" fill="{bg}"/>\n' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n{build_defs()}\n{bg_el}{body}\n</svg>\n'


# ---------------------------------------------------------------------------
# Reusable Winamp 5 Classified Components
# ---------------------------------------------------------------------------

def draw_triangle(x, y, fill, scale=1, *, down=False):
    arrow = "M-.34 -1.83Q0 -2.23 .34 -1.83L3.48 1.62Q3.83 2.08 3.30 2.08H-3.30Q-3.83 2.08 -3.48 1.62Z"
    rotation = " rotate(180)" if down else ""
    return f'<path d="{arrow}" transform="translate({x} {y}) scale({scale}){rotation}" fill="{fill}"/>'


def draw_titlebar_btn(x, y, kind, pressed=False, inactive=False):
    """9x9 glossy pearl rounded-square titlebar button (menu, min, shade, unshade, close)."""
    parts = []
    bg = "url(#pearlBtnPressed)" if pressed else ("#65748f" if inactive else "url(#pearlBtn)")
    border = "#091020" if not inactive else "#1e283c"
    parts.append(f'<rect x="{x + 0.5}" y="{y + 0.5}" width="8" height="8" rx="1.6" fill="{bg}" stroke="{border}" stroke-width="0.9"/>')
    if not pressed and not inactive:
        parts.append(hline(x + 1.5, y + 1.1, 6.0, "#ffffff", sw=0.6, opacity=0.85))
    dy = 0.6 if pressed else 0.0
    ic = "#2b364c" if inactive else "#0d121c"
    if kind == "menu":
        # Two opposed chamfered bends, separated by the light face of the cap.
        bend = "M4.17 1.99H4.80L4.98 2.17V3.51Q4.98 3.65 5.11 3.76L6.69 5.21 6.71 5.44 6.35 5.88 6.11 5.89 4.32 4.26Q4.01 3.98 4.01 3.57V2.15Z"
        edge_light = .48 if pressed else .34 if inactive else .66
        face = "#28394f" if inactive else "#14243a"
        drop = .32 if pressed else 0
        parts.append(f'<g transform="translate({x} {y+drop})">')
        for offset, fill, opacity in [(.22, "#f0f5fc", edge_light), (0, face, 1)]:
            parts.append(f'<g transform="translate(0 {offset})" fill="{fill}" opacity="{opacity}">'
                         f'<path d="{bend}"/><path d="{bend}" transform="rotate(180 4.5 4.55)"/>'
                         '</g>')
        parts.append('</g>')
    elif kind == "min":
        parts.append(f'<rect x="{x+3.0}" y="{y+5.0+dy}" width="3.0" height="2.0" rx="0.3" fill="{ic}"/>')
    elif kind in ("shade", "unshade"):
        top = 2.1 if kind == "shade" else 4.5
        parts.append(f'<rect x="{x+2.17}" y="{y+top+dy}" width="4.66" height="2.5" rx=".26" '
                     f'fill="none" stroke="{ic}" stroke-width=".92"/>')
    elif kind == "close":
        parts.append(f'<path d="M {x+2.5},{y+2.5+dy} L {x+6.5},{y+6.5+dy} M {x+6.5},{y+2.5+dy} L {x+2.5},{y+6.5+dy}" stroke="{ic}" stroke-width="1.25" stroke-linecap="round"/>')
    return "\n  ".join(parts)


# Eight-row metal capitals traced from the bright face, excluding the lower-right shadow.
TITLE_GLYPHS = {
    "A": (8, "M0 8L2.94 0H5.19L8 8H5.88L5.38 6.36H2.5L1.94 8ZM3 4.87H4.94L4 1.9Z"),
    "B": (7, "M0 0H4.27Q6.72 0 6.72 2.08Q6.72 3.23 5.49 3.74Q7 4.14 7 5.61Q7 8 4.27 8H0Z"
             "M2 1.49V3.15H4Q4.76 3.15 4.76 2.3Q4.76 1.49 3.93 1.49ZM2 4.58V6.5H4Q5 6.5 5 5.54Q5 4.58 3.93 4.58Z"),
    "C": (7, "M7 2.77H5Q4.86 1.54 3.58 1.54Q2 1.54 2 4Q2 6.46 3.58 6.46Q4.89 6.46 5 5.11H7"
             "Q6.69 8 3.55 8Q0 8 0 4Q0 0 3.58 0Q6.7 0 7 2.77Z"),
    "D": (7, "M0 0H3.46Q7 0 7 4Q7 8 3.46 8H0ZM2 1.54V6.46H3.25Q5 6.46 5 4Q5 1.54 3.25 1.54Z"),
    "E": (6.5, "M0 0H6.5V1.51H2V3.07H6.13V4.57H2V6.49H6.5V8H0Z"),
    "F": (6, "M0 0H6V1.55H2V3.3H5.66V4.84H2V8H0Z"),
    "G": (7.5, "M7.4 2.54H5.32Q5 1.5 3.8 1.5Q2 1.5 2 4Q2 6.5 3.86 6.5Q5.43 6.5 5.51 4.95H3.85V3.52H7.5V8H6.08L5.87 7.17"
               "Q5.11 8 3.52 8Q0 8 0 4Q0 0 3.85 0Q6.83 0 7.4 2.54Z"),
    "H": (7, "M0 0H2V3H5V0H7V8H5V4.6H2V8H0Z"),
    "I": (2, "M0 0H2V8H0Z"),
    "J": (5, "M3 0H5V5.28Q5 8 2.19 8Q.86 8 0 7.66V6.05Q.87 6.42 1.68 6.42Q3 6.42 3 5Z"),
    "K": (7.5, "M0 0H2V3.28L4.91 0H7.35L4.3 3.24L7.5 8H5.03L2.91 4.7L2 5.64V8H0Z"),
    "L": (5.5, "M0 0H2V6.41H5.5V8H0Z"),
    "M": (9, "M0 0H2.91L4.54 5.37L6.14 0H9V8H7.1V2.56L5.44 8H3.56L1.9 2.56V8H0Z"),
    "N": (7, "M0 0H2.11L5.14 5.12V0H7V8H4.89L1.86 2.88V8H0Z"),
    "O": (8, "M4 0C6.63 0 8 1.48 8 4S6.63 8 4 8 0 6.52 0 4 1.37 0 4 0Z"
             "M4 1.54Q2 1.54 2 4Q2 6.46 4 6.46Q6 6.46 6 4Q6 1.54 4 1.54Z"),
    "P": (7, "M0 0H4.29Q7 0 7 2.52Q7 5.06 4.29 5.06H2V8H0ZM2 1.52V3.54H3.85Q5 3.54 5 2.52Q5 1.52 3.85 1.52Z"),
    "Q": (8, "M4 0Q7.7 0 7.7 4Q7.7 5.57 6.79 6.6L8 8H5.89L5.58 7.65Q4.88 8 3.85 8Q0 8 0 4Q0 0 4 0Z"
             "M3.85 1.54Q2 1.54 2 4Q2 6.46 3.85 6.46H4.46L3.41 5.25H5.44Q5.71 4.89 5.71 4Q5.71 1.54 3.85 1.54Z"),
    "R": (7, "M0 0H4.27Q7 0 7 2.29Q7 3.85 5.31 4.3L7 8H4.88L3.53 4.75H2V8H0Z"
             "M2 1.51V3.26H3.96Q5 3.26 5 2.37Q5 1.51 3.96 1.51Z"),
    "S": (7, "M6.79 2.34H4.84Q4.72 1.43 3.33 1.43Q2.15 1.43 2.15 2.17C2.15 3.5 7 2.67 7 5.52"
             "Q7 8 3.53 8Q.24 8 0 5.43H2.03Q2.23 6.56 3.6 6.56Q5 6.56 5 5.73C5 4.28 .14 5.13 .14 2.37Q.14 0 3.39 0Q6.57 0 6.79 2.34Z"),
    "T": (7, "M0 0H7V1.59H4.5V8H2.5V1.59H0Z"),
    "U": (7, "M0 0H2V4.94Q2 6.41 3.5 6.41Q5 6.41 5 4.94V0H7V5Q7 8 3.5 8Q0 8 0 5Z"),
    "V": (8, "M0 0H2.21L4.06 5.97L5.93 0H8L5.12 8H2.91Z"),
    "W": (11, "M0 0H2.1L3.2 5.45L4.49 0H6.56L7.92 5.45L9 0H11L9 8H6.89L5.5 2.6L4.16 8H2Z"),
    "X": (7.5, "M0 0H2.4L3.81 2.55L5.22 0H7.5L5 3.86L7.5 8H5.12L3.65 5.34L2.17 8H0L2.5 3.95Z"),
    "Y": (7.5, "M0 0H2.26L3.78 2.93L5.37 0H7.5L4.75 4.65V8H2.75V4.65Z"),
    "Z": (6.5, "M0 0H6.5V1.35L2.46 6.45H6.5V8H0V6.62L4 1.55H0Z"),
}


def title_letter(ch, x, y, active, cell=None):
    width, path = TITLE_GLYPHS[ch]
    # GEN has a seven-point crop per letter. Leave room for the shadow inside each delimiter.
    if cell:
        w = GEN_FACE_WIDTHS[ch]
        x += (cell-w-.25)/2
        sx, sy, dx, dy = w/width, 6.75/8, .25, .25
    else:
        sx, sy, dx, dy = 1, 1, .75, 1
    face = "url(#titleChromeInk)" if active else "url(#titleChromeDim)"
    return "".join(f'<path d="{path}" fill="{ink}" fill-rule="evenodd" '
                   f'transform="translate({px} {py}) scale({sx} {sy})"/>'
                   for px, py, ink in [(x+dx, y+dy, "#040915"), (x, y, face)])


def draw_title_text(x, y, title, active):
    offsets = {
        "MACAMP":   (-26.5, -17, -8.5, -1.5, 7.5, 18.5),
        "PLAYLIST": (-28, -20, -14, -6.5, 2, 9, 13, 21),
        "BROWSER":  (-30, -21, -13, -4, 8, 16, 24),
        "VIDEO":    (-19, -10, -6, 3, 11),
    }[title]
    return "".join(title_letter(ch, x+dx, y+5, active) for ch, dx in zip(title, offsets, strict=True))


def draw_titlebar_strip(x, y, w=275, h=14, title="MACAMP", active=True, rounded_top=True,
                        has_menu=True, has_min=True, has_shade=True, has_close=True,
                        pill_l=None, pill_r=None, *, continued=False):
    """Navy-steel Winamp 5 Classified titlebar strip."""
    parts = []
    grad = ("fullTitleActive" if active else "fullTitleInactive") if continued else ("tbActive" if active else "tbInactive")
    pill_grad = "url(#tbPill)" if active else "url(#tbPillDim)"
    if rounded_top:
        parts.append(draw_shell_top(x, y, w, h, 5.5, f"url(#{grad})"))
    else:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{grad})"/>')
        parts.append(hline(x, y, w, "#060b16", sw=1.0))
        parts.append(hline(x + 1, y + 1.1, w - 2, "#c6ccd9" if active else "#9da4b3", sw=0.8, opacity=0.75))
        parts.append(vline(x, y, h, "#060b16", sw=1.0))
        parts.append(vline(x + w - 1, y, h, "#060b16", sw=1.0))
    if not continued:
        parts.append(hline(x + .8, y + h - .6, w - 1.6, "#13203a", sw=.6))

    if pill_l:
        px, pw = pill_l
        parts.append(draw_tile_pill(x + px, y, pw, pill_grad, round_l=True, round_r=True))
    if pill_r:
        px, pw = pill_r
        parts.append(draw_tile_pill(x + px, y, pw, pill_grad, round_l=True, round_r=True))

    if title:
        parts.append(draw_title_text(x + w / 2, y, title, active))

    if has_menu:
        parts.append(draw_titlebar_btn(x + 6, y + 3, "menu", inactive=not active))
    if has_min:
        parts.append(draw_titlebar_btn(x + w - 31, y + 3, "min", inactive=not active))
    if has_shade:
        parts.append(draw_titlebar_btn(x + w - 21, y + 3, "shade", inactive=not active))
    if has_close:
        parts.append(draw_titlebar_btn(x + w - 11, y + 3, "close", inactive=not active))

    return "\n  ".join(parts)


# Fitted to the silver faces in the assembled classic: atlas x, MAIN x, local centre, radii, lean.
TRANSPORT = {
    "prev":  (0,   16, 11.56, 7.51, 6.48, 6.72,  1.59),
    "play":  (23,  39, 10.71, 8.40, 7.72, 7.72,  0),
    "pause": (46,  62, 10.61, 8.40, 7.70, 7.70,  0),
    "stop":  (69,  85, 10.45, 8.40, 7.74, 7.74,  0),
    "next":  (92, 108,  9.85, 7.51, 6.62, 6.67, -1.57),
    "eject": (114,136,  9.87, 6.91, 6.64, 6.38, -1.51),
}


def draw_cbutton(kind, *, socket=False, pressed=False, preview=False):
    bx, mx, cx, cy, rx, ry, lean = TRANSPORT[kind]
    h = 16 if kind == "eject" else 18
    x, y = (mx, 97 - h/2) if socket or preview else (bx, h if pressed else 0)
    drop = .42 if pressed else 0

    # Shear the contour itself so the light and the icon stay vertical on tilted keys.
    def contour(pad, fill, dy=0):
        a, b = rx + pad, ry + pad
        if not lean:
            return f'<circle cx="{x+cx}" cy="{y+cy+dy}" r="{a}" fill="{fill}"/>'
        dx = lean * b / ry
        k = .552285
        def p(u, v):
            return f"{x+cx+a*u+dx*v:.3f} {y+cy+b*v+dy:.3f}"
        path = (f"M{p(0,-1)}C{p(k,-1)} {p(1,-k)} {p(1,0)}S{p(k,1)} {p(0,1)}"
                f"S{p(-1,k)} {p(-1,0)}S{p(-k,-1)} {p(0,-1)}Z")
        return f'<path d="{path}" fill="{fill}"/>'

    if socket:
        return (contour(2.48, "url(#steelSocket)", .08)
                + contour(1.76, "url(#orderDishFloor)")
                + contour(.84, "url(#seatInner)", -.06))

    lit = pressed and kind in ("play", "pause", "stop")
    face = "orderCapInset" if pressed else "orderCapFace"
    parts = [contour(.41, "#111722", drop), contour(0, "url(#orderCapBevel)", drop-.07),
             contour(-.68, f"url(#{face})", drop-.26)]
    if lit:
        parts.append(f'<ellipse cx="{x+cx}" cy="{y+cy}" rx="6" ry="5.8" fill="url(#ledBlueGlow)" opacity=".66"/>')
    icons = {
        "prev":  "M8.2 7.25L11.03 5V9.5ZM11.77 7.25L14.6 5V9.5Z",
        "play":  "M8 4.58L15.3 8.4L8 12.22Z",
        "pause": "M8.45 5H9.94V11H8.45ZM11.28 5H12.77V11H11.28Z",
        "stop":  "M7.67 5.22H13.23V10.78H7.67Z",
        "next":  "M6.8 5L9.63 7.25L6.8 9.5ZM10.37 5L13.2 7.25L10.37 9.5Z",
        "eject": "M9.87 4.1L12.38 6.92H7.36ZM7.36 7.84H12.38V9.15H7.36Z",
    }
    ink = "url(#iconBlue)" if lit else "#090c12"
    parts.append(f'<path d="{icons[kind]}" transform="translate({x} {y+drop})" fill="{ink}"/>')
    return "".join(parts)


ORDER_CAP_R = 7.0  # classic SHUFREP cap outline: rows 0..15, repeat columns 0..14, shuffle 34..53 in MAIN terms


# MAIN coordinates of the shuffle (sprite at 164,89) and repeat (210,89) reliefs: cap circle centres, lamp, cap centre y
ORDER_RELIEF = [(176.6, 182.0, 197.0, 95.15, 96.45), (217.2, 217.2, 231.7, 95.15, 96.45)]


def draw_order_relief(x0, x1, lamp, lamp_y, cy):
    """One tapered recess, with the lower lip catching the light only under the cap."""
    r = ORDER_CAP_R + 2.05
    top, bottom = cy - r, cy + r
    edge = f"M{x0} {top}H{x1}C{x1+7} {top} {lamp+5.8} {lamp_y-6.4} {lamp+5.8} {lamp_y+.6}"
    pocket = f"{edge}C{lamp+5.8} {lamp_y+6.2} {x1+9} {bottom} {x1} {bottom}H{x0}A{r} {r} 0 0 1 {x0} {top}Z"
    shoulder = f"{edge}C{lamp+5.8} {lamp_y-4} {x1+7} {top+1.5} {x1} {top+1.5}H{x0}Z"
    return (
        f'<path d="{pocket}" fill="url(#orderRecess)" filter="url(#orderBlend)"/>'
        f'<path d="{shoulder}" fill="url(#orderShoulder)"/>'
        f'<rect x="{x0-r}" y="{top}" width="{x1-x0+2*r}" height="{2*r}" rx="{r}" fill="url(#orderDishWall)"/>'
        f'<rect x="{x0-8.52}" y="{cy-8.45}" width="{x1-x0+16.84}" height="16.84" rx="8.42" fill="url(#orderDishFloor)"/>'
        f'<rect x="{x0-7.25}" y="{cy-7.13}" width="{x1-x0+14.5}" height="14.5" rx="7.25" fill="#4a5567"/>'
        f'<circle cx="{lamp}" cy="{lamp_y}" r="3.35" fill="url(#ledSeat)"/>'
        f'<circle cx="{lamp}" cy="{lamp_y}" r="2.69" fill="#293140"/>'
    )


def draw_led_orb(cx, cy, on, pressed):
    """Lamp lens; its seat is part of the MAIN relief."""
    fill = "ledBlueOn" if on else "ledOff"
    parts = []
    if on or pressed:
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="5.48" fill="url(#orderLampGlow)" opacity="{1 if on else .38}"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="2.31" fill="url(#{fill})"/>')
    parts.append(f'<ellipse cx="{cx-.55}" cy="{cy-.88}" rx="1.04" ry=".69" fill="#ffffff" opacity="{.98 if on else .8}"/>')
    parts.append(f'<path d="M{cx-1.35} {cy+1.25}q2.15 1.1 3.18-1.46q-.49 3.36-3.18 1.46Z" fill="#edffff" opacity="{1 if on else .65}"/>')
    return "".join(parts)


def draw_corner_grip(x, y):
    # Same cuts on the light MAIN wing and on the three darker window footers.
    parts = [f'<g transform="translate({x} {y})">']
    for i in (0, 4, 8):
        parts.append(f'<path d="M{i} 12V11.5L11.5 {i}H12V{i+.5}L{i+.5} 12Z" fill="#fff" opacity=".56"/>')
        parts.append(f'<path d="M{i+.5} 12L12 {i+.5}V{i+2.5}L{i+2.5} 12Z" fill="#000" opacity=".5"/>')
    parts.append('</g>')
    return "".join(parts)


def draw_lightning_bolt(x, y):
    # The upper lip shadows the inlay. Only the lower edge catches the light.
    cut = "M13.19 0H14V1.57L10.27 5.96H11.92V8.87L.38 16H0V13.29L3.88 9.38H2V7.1Z"
    return (
        f'<g transform="translate({x} {y})" stroke-linejoin="round">'
        f'<path d="{cut}" fill="url(#boltSeat)" stroke="url(#boltSeat)" stroke-width="1.74" opacity=".4" transform="translate(.32 .47)"/>'
        f'<path d="{cut}" fill="url(#boltSeat)" stroke="url(#boltSeat)" stroke-width=".93" opacity=".66" transform="translate(.2 .28)"/>'
        f'<path d="{cut}" fill="#657289" stroke="#657289" stroke-width="1.38" opacity=".33" transform="translate(-.39 -.5)"/>'
        f'<path d="{cut}" fill="#343c4c" stroke="#343c4c" stroke-width=".64" opacity=".62" transform="translate(-.21 -.26)"/>'
        f'<path d="{cut}" fill="url(#boltRim)"/>'
        '<path d="M13.25 .87V1.65L9.31 6.3H11.08V8.54L.86 14.97V13.52L5.07 8.8H2.88V7.44Z" fill="url(#boltWall)"/>'
        '<path d="M13.25 .87L7.36 6.33H11.08L.86 13.55L6.57 7.7H2.88V7.44Z" fill="url(#boltGrad)"/>'
        '<path d="M5.5 5.94L11.41 2.11L9.41 4.04Z" fill="#ffffd4" opacity=".88"/>'
        '<path d="M6.46 7.63L9.93 6.64L2.69 11.96Z" fill="#fff600" opacity=".25"/>'
        '</g>'
    )


# 7-segment bitmask: a=top, b=tr, c=br, d=bot, e=bl, f=tl, g=mid
SEG_MAP = {
    "0": "abcdef",
    "1": "bc",
    "2": "abged",
    "3": "abgcd",
    "4": "fgbc",
    "5": "afgcd",
    "6": "afgecd",
    "7": "abc",
    "8": "abcdefg",
    "9": "abfgcd",
    " ": "",
}


def draw_7seg_digit(x, y, ch):
    """Crisp Winamp 5 pure-white chamfered 7-segment digit inside 9x13 cell."""
    segs = SEG_MAP.get(ch, "")
    if not segs:
        return ""
    # The classic segments extend to all four sides of the 9 × 13 cell.
    paths = {
        "a": "M.65 0H8.35L6.48 1.96H2.52Z",
        "b": "M9 .55V6.3L7 4.85V2.54Z",
        "c": "M9 6.7V12.45L7 10.46V8.15Z",
        "d": "M.65 13H8.35L6.48 11.04H2.52Z",
        "e": "M0 6.7L2 8.15V10.46L0 12.45Z",
        "f": "M0 .55L2 2.54V4.85L0 6.3Z",
        "g": "M.7 6.5L2.53 5.15H6.47L8.3 6.5L6.55 7.15H2.45Z",
    }
    d = "".join(paths[segment] for segment in segs)
    return f'<path d="{d}" transform="translate({x} {y})" fill="#eef4ff"/>'


def draw_order_cap(x, y, width, pressed):
    h = 2 * ORDER_CAP_R
    inset = 1.32 if pressed else 1.13
    face = "orderCapInset" if pressed else "orderCapFace"
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{h}" rx="{h/2}" fill="#11151c"/>'
        f'<rect x="{x+.48}" y="{y+.4}" width="{width-.96}" height="{h-1.05}" rx="{h/2-.525}" fill="url(#orderCapBevel)"/>'
        f'<rect x="{x+inset}" y="{y+inset}" width="{width-2*inset}" height="{h-2*inset}" rx="{h/2-inset}" fill="url(#{face})"/>'
    )


def draw_slider_thumb(x, y, w, h):
    # Horizontal grips share the same facets in both states.
    level = w == 14

    def contour(d):
        r = 3.65 - .92*d if level else 3.8 - .68*d
        a, b, c = .68*r, .48*r, .18*r
        u, v = w-d, h-d
        return (f"M{d+r} {d}H{u-r}Q{u-a} {d} {u-b} {d+c}L{u-c} {d+b}Q{u} {d+a} {u} {d+r}"
                f"V{v-r}Q{u} {v-a} {u-c} {v-b}L{u-b} {v-c}Q{u-a} {v} {u-r} {v}"
                f"H{d+r}Q{d+a} {v} {d+b} {v-c}L{d+c} {v-b}Q{d} {v-a} {d} {v-r}"
                f"V{d+r}Q{d} {d+a} {d+c} {d+b}L{d+b} {d+c}Q{d+a} {d} {d+r} {d}Z")

    if level:
        edge, inset, face, ends = .7, 1.15, "genFace", "levelEnds"
    else:
        edge, inset, face, ends = .8, 1.38, "faderFace", "faderEnds"
    bevel = contour(edge)
    layers = [(contour(0), "faderEdge"), (bevel, "faderBevel"),
              (contour(inset), face), (bevel, ends)]
    body = "".join(f'<path d="{path}" fill="url(#{gradient})"/>' for path, gradient in layers)
    return f'<g transform="translate({x} {y})">{body}</g>'


# ---------------------------------------------------------------------------
# 1. MAIN.PNG (275x116) — TRUE Alpha-Transparent Rounded Corners (rx=5.5)
# ---------------------------------------------------------------------------

# MacAmp draws MAIN/EQMAIN at 100% on Retina by halving the 4x sheet; a transparent row right above the body
# (the titlebar's place) blends into body row 14 and lets the desktop show through it. These 2 pt bands under the
# titlebar repeat the body's top row so that blend stays opaque; the titlebar sprite covers them.
TITLE_UNDERLAY_MAIN = ('<rect x="0" y="12" width="275" height="2.05" fill="#213254"/>'
                       '<rect x="0" y="12" width=".75" height="2.05" fill="#26334a"/>'
                       '<rect x="274.25" y="12" width=".75" height="2.05" fill="#26334a"/>')
TITLE_UNDERLAY_EQ = ('<rect x="0" y="12" width="275" height="2.05" fill="#bfc4cf"/>'
                     '<rect x="0" y="12" width=".6" height="2.05" fill="#7e8fa6"/>'
                     '<rect x="274.4" y="12" width=".6" height="2.05" fill="#7e8fa6"/>')


WINDOW_SWITCH_CENTERS = (231.5, 250.5)


def build_main_svg():
    parts = [TITLE_UNDERLAY_MAIN]
    parts.append(draw_shell_bottom(14, 102, 5.5, "url(#mainChassis)"))
    parts.append('<rect x=".6" y="18" width="273.8" height="9" fill="url(#lcdTopMetal)"/>')
    parts.append('<path d="M1.2 15H1.84V110.5A3.66 3.66 0 0 0 2.912 113.088'
                 'L2.459 113.541A4.3 4.3 0 0 1 1.2 110.5Z" fill="url(#mainLeftSheen)"/>')
    parts.append(vline(273.25, 15.0, 94.0, "#57697e", sw=.52, opacity=.57))

    # Deep Sapphire LCD Well with Winamp 5 iconic right-side swoosh cutout!
    lcd_path = (
        "M 11.5,22 L 263.5,22 "
        "Q 270.0,22 270.0,29.0 "
        "L 270.0,63.5 Q 270.0,67.5 268.2,68.2 "
        "Q 266.8,56.0 257.5,55.5 "
        "L 114.5,55.5 Q 104.5,55.5 101.8,65.2 "
        "L 100.5,69.5 L 11.0,69.5 "
        "Q 5.0,69.5 5.0,63.5 L 5.0,29.0 Q 5.0,22 11.5,22 Z"
    )
    # Recessed silver bezel around LCD
    parts.append(f'<path d="{lcd_path}" fill="none" stroke="url(#lcdBezel)" stroke-width="2.8" transform="translate(0, 0.53)"/>')
    parts.append(f'<path d="{lcd_path}" fill="none" stroke="#445674" stroke-opacity=".57" stroke-width=".68" transform="translate(0, -.82)"/>')
    parts.append(f'<path d="{lcd_path}" fill="url(#mainLcd)" stroke="#071535" stroke-width="1.2"/>')
    parts.append(f'<path d="{lcd_path}" fill="url(#analyzerLcdDots)"/>')
    # The reflections fade across the dots and meet the bezel on the actual glass contour.
    parts.append(f'<path d="{lcd_path}" fill="url(#mainGlassEdge)"/>')
    parts.append(f'<path d="{lcd_path}" fill="url(#mainGlassLight)"/>')
    for cx in (6.5, 268.5):
        parts.append(f'<ellipse cx="{cx}" cy="45" rx="1.5" ry="20.5" fill="url(#mainGlassGlint)"/>')
    for x, direction in ((0, 1), (275, -1)):
        parts.append(f'<path d="M5 29 Q5 22 11.5 22 H21 V32 H5Z" transform="translate({x} 0) scale({direction} 1)" fill="url(#mainGlassCorner)"/>')
    # The volume shelf shades the last few points of the lower reflection.
    parts.append('<path d="M0 0H7V5H-1.3V4.3Z" transform="translate(100.5 69.5) scale(-1 -1)" fill="url(#mainGlassCorner)" opacity=".84"/>')
    # The normal TITLEBAR sprite covers only the first 14 rows.
    parts.append(draw_full_title_foot(0, 0, 275, left=True, right=True))

    for cy in (28.1, 34.8):
        parts.append(f'<rect x="72" y="{cy}" width="2.9" height="2.85" rx=".26" fill="url(#lcdInk)"/>')

    # Static LCD labels KBPS / ~KHZ (exact coordinates from MAIN_decoded.png)
    parts.append('<text x="131" y="49" font-family="Helvetica Neue, Arial, sans-serif" font-size="6.0" font-weight="700" letter-spacing="0.3" fill="#e6eeff">KBPS</text>')
    parts.append('<text x="169" y="49" font-family="Helvetica Neue, Arial, sans-serif" font-size="6.0" font-weight="700" letter-spacing="0.3" fill="#e6eeff">~KHZ</text>')

    # The chassis gradient is continuous beneath the shelf reflection.
    shelf_path = (
        "M 100.5,70.5 L 102.0,65.2 Q 105.0,56.2 114.8,56.2 L 257.2,56.2 "
        "Q 266.2,56.2 268.2,66.2 L 268.5,70.5 Z"
    )
    parts.append(f'<path d="{shelf_path}" fill="url(#mainChassis)"/>')
    parts.append(f'<path d="{shelf_path}" fill="url(#shelfSheen)"/>')
    parts.append('<path d="M 102.5,64.8 Q 105.5,56.8 115.0,56.8 L 257.0,56.8 Q 264.8,56.8 267.0,63.8" fill="none" stroke="#f0f4fa" stroke-width=".64" opacity=".65"/>')
    # The raised plate and the lower edges of both seats extend past SHUFREP's 12 pt cells.
    parts.append('<rect x="219" y="57.05" width="45" height="15.56" rx="7.78" fill="url(#switchRim)"/>')
    parts.append('<rect x="219.8" y="57.25" width="43.4" height="14.61" rx="7.3" fill="url(#switchBevel)"/>')
    parts.append('<rect x="220.98" y="58.16" width="41.04" height="12.96" rx="6.48" fill="url(#switchPlate)"/>')
    parts.append('<rect x="222" y="58.85" width="38" height="12.35" rx="6.17" fill="url(#switchSeat)"/>')
    for cx in WINDOW_SWITCH_CENTERS:
        parts.append(f'<rect x="{cx-8.16}" y="59.84" width="16.32" height="10.84" rx="5.42" fill="#202533"/>')

    # The foot is tangent to the lower rim, with the face and bevel fading into the chassis.
    wing_curve = ("M148.55 115.5C148.95 115.5 149.32 115.3688 149.65 115.18"
                  "C156.43 111.3 161.15 106.77 161.15 100.8"
                  "C161.15 91.95 168.02 85 180 85H274.5")
    wing_path = f"{wing_curve} V110.5 A5 5 0 0 1 269.5 115.5 Z"
    parts.append(f'<path d="{wing_curve}" fill="none" stroke="url(#wingShadowFade)" stroke-width="2.28" opacity=".19"/>')
    parts.append(f'<path d="{wing_curve}" fill="none" stroke="url(#wingEdgeFade)" stroke-width="1.66" opacity=".96"/>')
    parts.append(f'<path d="{wing_path}" fill="url(#whiteWing)"/>')
    parts.append(f'<path d="{wing_path}" fill="url(#wingJoin)"/>')
    parts.append(f'<path d="{wing_curve}" fill="none" stroke="url(#wingHighlightFade)" stroke-width=".68" opacity=".96"/>')

    parts.extend(draw_cbutton(kind, socket=True) for kind in TRANSPORT)
    for relief in ORDER_RELIEF:
        parts.append(draw_order_relief(*relief))

    parts.append(draw_lightning_bolt(246, 93))
    parts.append(draw_corner_grip(259, 100))

    return svg_wrap(275, 116, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 2. TITLEBAR.PNG (344x87) — Rounded top corners alpha=0 + Clutterbar
# ---------------------------------------------------------------------------

def shade_display(x, y, w, left, right):
    rim = open_pill_path(x-left, y+2, w+left+right, 11, 5.5, left, right)
    glass = open_pill_path(x, y+3, w, 9, 4.5, left, right)
    # Three rows between the reflections. Fit twelve periods to the playlist's 25 pt repeat.
    pitch = 2 if left and right else 25/12
    columns, dots = [], []
    for i in range(ceil(w/pitch)):
        dx = i*pitch - int(left)
        if (left and dx < 4) or (right and dx+1 > w-3):
            continue
        columns.append(f"M{x+dx:.3f} {y+4}h1v6h-1Z")
        for dy in (4, 6, 8):
            dots.append(f"M{x+dx:.3f} {y+dy}h1v1h-1Z")
    parts = [f'<path d="{rim}" fill="url(#shadeRim)"/>',
             f'<path d="{glass}" fill="#244584"/>',
             f'<path d="{"".join(columns)}" fill="#002263" opacity=".12"/>',
             f'<path d="{"".join(dots)}" fill="#002263" opacity=".30"/>']
    for dy in (4, 6, 8):
        parts.append(hline(x+4*left, y+dy, w-4*left-3*right, "#002263", opacity=.085))
    parts.append(f'<path d="{glass}" fill="url(#shadeDisplay)"/>')
    # Only the two ends reflect side light. Keep every straight cut identical.
    for rounded, edge, direction in ((left, x, 1), (right, x+w, -1)):
        if rounded:
            parts.append(f'<g transform="translate({edge} {y}) scale({direction} 1)">'
                         '<path d="M5 3C2.2 3 0 4.9 0 7.5Q0 9.2 1.5 10.8L2 8'
                         'C2.45 6.1 3 4.35 5 4Z" fill="url(#shadeTurn)"/>'
                         '<ellipse cx="3.2" cy="4.6" rx="1.45" ry="1.1" fill="url(#mainGlassGlint)" opacity=".34"/>'
                         '<ellipse cx="1.55" cy="6.7" rx="1.15" ry="3" fill="url(#mainGlassGlint)" opacity=".64"/>'
                         '<path d="M0 4.5C0 2 2 0 4.5 0H10V2H2Z" fill="url(#mainGlassCorner)" '
                         'transform="translate(0 12) scale(1 -1)" opacity=".48"/></g>')
    return "".join(parts)


def draw_clutter(x, y, lit_idx=-1, hidden=False):
    # TITLEBAR maps to (10, 22) on MAIN. Leave the LCD grid visible through the dark surround.
    parts = []
    ink = "#6981ad" if hidden else "#ffffff"
    for i in range(5):
        ty = y + 5 + i * 8
        parts.append(f'<rect x="{x+2}" y="{ty-1}" width="5" height="3" fill="#000000" opacity=".15"/>')
        parts.append(f'<rect x="{x+3}" y="{ty-1}" width="3" height="3" fill="#000000" opacity=".2"/>')
        if i == lit_idx:
            parts.append(f'<circle cx="{x+4.5}" cy="{ty+.5}" r="3.5" fill="url(#clutterGlow)"/>')
        parts.append(f'<rect x="{x+3}" y="{ty}" width="3" height="1" fill="{ink}"/>')
    return "".join(parts)


def build_titlebar_svg():
    parts = []
    # Top-left 9x9 button sprites (x=0..27, y=0..36)
    parts.append(draw_titlebar_btn(0, 0, "menu", pressed=False))
    parts.append(draw_titlebar_btn(0, 9, "menu", pressed=True))
    parts.append(draw_titlebar_btn(9, 0, "min", pressed=False))
    parts.append(draw_titlebar_btn(9, 9, "min", pressed=True))
    parts.append(draw_titlebar_btn(18, 0, "close", pressed=False))
    parts.append(draw_titlebar_btn(18, 9, "close", pressed=True))
    parts.append(draw_titlebar_btn(0, 18, "shade", pressed=False))
    parts.append(draw_titlebar_btn(9, 18, "shade", pressed=True))
    parts.append(draw_titlebar_btn(0, 27, "unshade", pressed=False))
    parts.append(draw_titlebar_btn(9, 27, "unshade", pressed=True))

    # Shade seekbar track (0,36,17,7) & 3 thumbs (17..26,36,3,7)
    # The 17x7 slider overlaps the bezel. Only its light marks belong in this slice.
    for i in range(7):
        for row in (0, 1):
            parts.append(f'<rect x="{2*i}" y="{38+2*row}" width="1" height="1" fill="#86a0d1"/>')
    for tx in (17, 20, 23):
        parts.append(f'<rect x="{tx}" y="36" width="3" height="7" fill="#1e3c7a"/>')
        parts.append(f'<rect x="{tx + 0.4}" y="37.0" width="2.2" height="5.0" rx="0.8" fill="#ffffff" stroke="#0c2050" stroke-width="0.4"/>')

    # 6 titlebar strips at x=27..302 (rounded top corners r=5.5, alpha=0 outside!)
    # 1) Active Main (27, 0, 275, 14)
    parts.append(draw_titlebar_strip(27, 0, 275, 14, title="MACAMP", active=True, pill_l=(19, 88), pill_r=(169, 70), continued=True))
    # 2) Inactive Main (27, 15, 275, 14)
    parts.append(draw_titlebar_strip(27, 15, 275, 14, title="MACAMP", active=False, pill_l=(19, 88), pill_r=(169, 70), continued=True))

    # Active and inactive share the one dark row at y=42.
    for sy, act in [(29, True), (42, False)]:
        parts.append(draw_titlebar_strip(27, sy, 275, 14, title="", active=act, rounded_top=False,
                                         has_menu=True, has_min=True, has_shade=False, has_close=True))
        parts.append(draw_titlebar_btn(27 + 254, sy + 3, "unshade", inactive=not act))
        parts.append(shade_display(45, sy, 224, True, True))
        parts.append(f'<path transform="translate(0 {sy+6})" fill="#ffffff" d="'
                     'M195 0H196V3H195Z M198 0V3L196.25 1.5Z '
                     'M206 0L208.5 1.5 206 3Z M214 0H215V3H214Z M217 0H218V3H217Z '
                     'M224 0H227V3H224Z M233 0L234.75 1.5 233 3Z M236 0H237V3H236Z '
                     'M242 2L243.5 0 245 2Z M242 2.45H245V3.2H242Z"/>')

    # 5) Easter egg Active (27, 57, 275, 14) & 6) Inactive (27, 72, 275, 14)
    parts.append(draw_titlebar_strip(27, 57, 275, 14, title="MACAMP", active=True, rounded_top=True, pill_l=(19, 88), pill_r=(169, 70)))
    parts.append(draw_titlebar_strip(27, 72, 275, 14, title="MACAMP", active=False, rounded_top=True, pill_l=(19, 88), pill_r=(169, 70)))

    parts.append(draw_clutter(304, 0))
    parts.append(draw_clutter(312, 0, hidden=True))
    for i in range(5):
        parts.append(draw_clutter(304 + i * 8, 44, lit_idx=i))

    return svg_wrap(344, 87, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 3. CBUTTONS.PNG (136x36)
# ---------------------------------------------------------------------------

def build_cbuttons_svg():
    parts = []
    for kind in TRANSPORT:
        parts.append(draw_cbutton(kind))
        parts.append(draw_cbutton(kind, pressed=True))
    return svg_wrap(136, 36, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 4. SHUFREP.PNG (92x85)
# ---------------------------------------------------------------------------

def draw_order_toggle(x, y, kind, on=False, pressed=False):
    repeat = kind == "repeat"
    # Cap outline, lamp centre and relief follow the classic SHUFREP cells (relief: ORDER_RELIEF in MAIN).
    width = 2 * ORDER_CAP_R if repeat else 19.4
    center = 7.2 if repeat else 15.3
    led_x, led_y = (21.7, 6.15) if repeat else (33.0, 6.15)
    dy = .4 if pressed else 0
    ink = "#255ac4" if pressed else "#101620"
    parts = [f'<g transform="translate({x} {y})">',
             draw_order_cap(center - width / 2, .45 + dy, width, pressed)]
    if repeat:
        stroke = "M4.87 8.75A3 3 0 0 1 7.76 4.35"
        tip = "M7.09 2.94 9.37 4.45 7 5.84 7.32 4.32Z"
    else:
        stroke = ("M13.15 4.6Q13.4 3.95 14.4 3.95H19.8"
                  "M11.9 6.88 13.42 6.18V10.22"
                  "M15.03 8.27C15.19 7.15 17.52 7.04 17.61 8.31C17.68 9.41 15.79 9.66 15.04 10.98H17.83"
                  "M19.34 6.52C20.04 5.85 21.98 5.95 21.97 7.02C21.96 7.7 21.3 7.95 20.42 7.95"
                  "C21.4 7.95 22.09 8.25 22.09 9.04C22.09 10.31 20.12 10.53 19.29 9.72")
        tip = "M19.25 2.92 21.16 3.95 19.23 5.24Z"
    glyph_center = 7.5 if repeat else 16.5  # centre the glyph paths were drawn around
    for offset, color, opacity in [(.28, "#f6fbff", .64), (0, ink, 1)]:
        glyph = (f'<path d="{stroke}" fill="none" stroke="{color}" stroke-width="{1.21 if repeat else 1.04}" '
                 f'stroke-linecap="round" stroke-linejoin="round"/><path d="{tip}" fill="{color}"/>')
        if repeat:
            glyph += f'<g transform="rotate(180 7.5 7.34)">{glyph}</g>'
        parts.append(f'<g transform="translate({center} {7.34+dy+offset}) translate({-glyph_center} -7.34)" opacity="{opacity}">{glyph}</g>')
    parts.append(draw_led_orb(led_x, led_y, on, pressed))
    parts.append('</g>')
    return "".join(parts)


# Five-row Classified lettering. PRESETS uses four-unit capitals to clear the rounded ends.
BUTTON_GLYPHS = {
    "A": "M.75 0H4.25V.75H5V5H4V3H1V5H0V.75H.75ZM1 1V2H4V1Z",
    "E": "M0 0H4V1H1V2H3V3H1V4H4V5H0Z",
    "L": "M0 0H1V4H3V5H0Z",
    "N": "M0 0H1V1H2.25V1.75H3.25V2.75H4V0H5V5H4V4H2.75V3.25H1.75V2.25H1V5H0Z",
    "O": "M.75 0H4.25V.75H5V4.25H4.25V5H.75V4.25H0V.75H.75ZM1 1V4H4V1Z",
    "P": "M0 0H3.25V.75H4V2.25H3.25V3H1V5H0ZM1 1V2H3V1Z",
    "Q": "M.5 0H3.5V.5H4V6H3V5H.5V4.5H0V.5H.5ZM1 1V4H3V1Z",
    "R": "M0 0H3.25V.75H4V2.25H3.25V3H3V3.75H4V5H3V4.25H2V3H1V5H0ZM1 1V2H3V1Z",
    "S": "M.75 0H4V1H1V2H3.25V2.75H4V4.25H3.25V5H0V4H3V3H.75V2.25H0V.75H.75Z",
    "T": "M0 0H5V1H3V5H2V1H0Z",
    "U": "M0 0H1V4H4V0H5V4.25H4.25V5H.75V4.25H0Z",
    "e": "M0 0H3V1H1V2H3V3H1V4H3V5H0Z",
    "p": "M0 0H3.5V.5H4V2.5H3.5V3H1V5H0ZM1 1V2H3V1Z",
    "t": "M0 0H4V1H2.5V5H1.5V1H0Z",
}


def draw_button_label(cx, cy, label, ink):
    letters, width, offsets = {
        "ON": ("ON", 11, (0, 6)),
        "AUTO": ("AUTO", 23, (0, 6, 12, 18)),
        "PRESETS": ("PRESEtS", 34, range(0, 35, 5)),
        "EQ": ("eQ", 8, (0, 4)),
        "PL": ("pL", 8, (0, 5)),
    }[label]
    # Snap the ink to the 4x grid. The Q descender hangs below the common five-row body.
    x, y = round(cx*4)/4 - width/2, round(cy*4)/4 - 2.5
    return "".join(f'<path d="{BUTTON_GLYPHS[ch]}" transform="translate({x+dx} {y})" '
                   f'fill="{ink}" fill-rule="evenodd"/>' for ch, dx in zip(letters, offsets, strict=True))


def draw_window_toggle(x, y, label, on=False, pressed=False):
    cx = x + (WINDOW_SWITCH_CENTERS[0]-219 if label == "EQ" else WINDOW_SWITCH_CENTERS[1]-242)
    dy = .34 if pressed else 0
    face = "orderCapInset" if pressed else "orderCapFace"
    ink = "#3864bc" if on else "#10141c"
    return (
        f'<rect x="{cx-7.48}" y="{y+2.54+dy}" width="14.96" height="{9.36-dy}" rx="4.68" fill="url(#orderCapBevel)"/>'
        f'<rect x="{cx-6.96}" y="{y+2.97+dy}" width="13.92" height="{8.36-dy}" rx="4.18" fill="url(#{face})"/>'
        + draw_button_label(cx, y+7+dy/2, label, ink)
    )


def build_shufrep_svg():
    parts = []
    for y, on, pressed in [(0, False, False), (15, False, True), (30, True, False), (45, True, True)]:
        parts.append(draw_order_toggle(0, y, "repeat", on, pressed))
        parts.append(draw_order_toggle(28, y, "shuffle", on, pressed))

    # Bottom EQ (23x12) & PL (23x12) pills: y=61 (OFF), y=73 (ON); x=0..46 normal, x=46..92 pressed
    for row_idx, active in [(0, False), (1, True)]:
        by = 61 + row_idx * 12
        for col_idx, pressed in [(0, False), (1, True)]:
            bx0 = col_idx * 46
            for k, label in [(0, "EQ"), (1, "PL")]:
                parts.append(draw_window_toggle(bx0 + k * 23, by, label, on=active, pressed=pressed))

    return svg_wrap(92, 85, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 5. POSBAR.PNG (307x10)
# ---------------------------------------------------------------------------

def open_pill_path(x, y, w, h, r, round_l=True, round_r=True):
    """Horizontal capsule path that can stay OPEN & FLAT on left or right for seamless window tiling."""
    rl = r if round_l else 0.0
    rr = r if round_r else 0.0
    return (
        f"M {x + rl:.2f},{y:.2f} L {x + w - rr:.2f},{y:.2f} "
        + (f"A {r:.2f},{r:.2f} 0 0 1 {x + w - rr:.2f},{y + h:.2f} " if round_r else f"L {x + w:.2f},{y + h:.2f} ")
        + f"L {x + rl:.2f},{y + h:.2f} "
        + (f"A {r:.2f},{r:.2f} 0 0 1 {x + rl:.2f},{y:.2f} Z" if round_l else "Z")
    )


def draw_seek_track(x, y):
    return "".join([
        f'<g transform="translate({x} {y})">',
        '<rect x=".1" y="1.04" width="247.8" height="8.16" rx="4.08" fill="url(#orderDishWall)"/>',
        '<rect x=".85" y="1.89" width="246.3" height="6.5" rx="3.25" fill="url(#orderDishFloor)"/>',
        '<rect x="1.44" y="2.86" width="245.12" height="5.04" rx="2.52" fill="url(#seekChannel)"/>',
        '</g>',
    ])


def build_posbar_svg():
    parts = [
        draw_seek_track(0, 0),
        draw_slider_thumb(248, 1, 29, 9),
        draw_slider_thumb(278, 1, 29, 9),
    ]
    return svg_wrap(307, 10, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 6. VOLUME.PNG (68x433) & 7. BALANCE.PNG (68x433)
# ---------------------------------------------------------------------------

def draw_shelf_track(x, y, w, fill=0):
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="5.65" rx="2.8" fill="url(#socketRing)"/>',
        f'<rect x="{x+.55}" y="{y+.52}" width="{w-1.1}" height="4.3" rx="2.15" fill="url(#seatInner)"/>',
        f'<rect x="{x+1.14}" y="{y+1.42}" width="{w-2.28}" height="2.91" rx="1.45" fill="url(#sliderSilver)"/>',
    ]
    if fill:
        width = max(2.91, (w-2.28)*fill)
        parts.append(f'<rect x="{x+1.14}" y="{y+1.42}" width="{width:.2f}" height="2.91" rx="1.45" fill="url(#volBlueFill)"/>')
    return "".join(parts)


def build_volume_svg():
    parts = [draw_shelf_track(1.5, i*15+4.19, 62, (i+1)/28) for i in range(28)]
    parts.append(draw_slider_thumb(0, 423.75, 14, 8))
    parts.append(draw_slider_thumb(15, 423.75, 14, 8))
    return svg_wrap(68, 433, "".join(parts))


def build_balance_svg():
    parts = [draw_shelf_track(10, i*15+4.19, 36) for i in range(28)]
    parts.append(draw_slider_thumb(0, 423.75, 14, 8))
    parts.append(draw_slider_thumb(15, 423.75, 14, 8))
    return svg_wrap(68, 433, "".join(parts))


# ---------------------------------------------------------------------------
# 8. MONOSTER.PNG (58x24) & 9. PLAYPAUS.PNG (42x9)
# ---------------------------------------------------------------------------

def draw_audio_mode_label(x, y, label, lit):
    glyphs = {
        "M": "M.5 4.5V.5L1.5 1.5 2.5 .5V4.5",
        "O": "M.5 .5H2.5V4.5H.5Z",
        "N": "M.5 4.5V.5H2.5V4.5",
        "S": "M2.5 .5H.5V2.5H2.5V4.5H.5",
        "T": "M.5 .5H2.5M1.5 .5V4.5",
        "E": "M2.5 .5H.5V4.5H2.5M.5 2.5H2.3",
        "R": "M.5 4.5V.5H2.5V2.5H.5M1.45 2.5L2.55 4.5",
    }
    parts = []
    if lit:
        width = 4 * len(label) - 1
        parts.append(f'<ellipse cx="{x+width/2}" cy="{y+2.5}" rx="{width/2+1.9}" ry="5.4" fill="url(#audioModeOuterGlow)"/>')
        for index in range(len(label)):
            parts.append(f'<ellipse cx="{x+1.5+4*index}" cy="{y+2.5}" rx="3.48" ry="5" fill="url(#audioModeGlow)"/>')
    for index, letter in enumerate(label):
        d = glyphs[letter]
        gx = x + 4 * index
        if lit:
            parts.append(f'<path d="{d}" transform="translate({gx} {y})" fill="none" stroke="#82b6ff" stroke-width="1.48" stroke-linejoin="round" stroke-linecap="round" opacity=".28"/>')
        parts.append(f'<path d="{d}" transform="translate({gx} {y+.18})" fill="none" stroke="#102f63" stroke-width="1.04" stroke-linejoin="round" stroke-linecap="round" opacity=".46"/>')
        ink = "#edf6ff" if lit else "#8ca4cc"
        parts.append(f'<path d="{d}" transform="translate({gx} {y})" fill="none" stroke="{ink}" stroke-width=".94" stroke-linejoin="round" stroke-linecap="round"/>')
    return "".join(parts)


def build_monoster_svg():
    parts = [
        draw_audio_mode_label(x, y, label, lit)
        for y, lit in [(4, True), (16, False)]
        for x, label in [(2, "STEREO"), (34, "MONO")]
    ]
    return svg_wrap(58, 24, "".join(parts))


def build_playpaus_svg():
    parts = [
        # Play (0,0,9,9)
        '<path d="M 3.2,1.5 L 7.6,4.5 L 3.2,7.5 Z" fill="#ffffff"/>',
        # Pause (9,0,9,9)
        '<rect x="10.3" y="1.6" width="2.2" height="5.8" rx="0.4" fill="#ffffff"/>',
        '<rect x="14.5" y="1.6" width="2.2" height="5.8" rx="0.4" fill="#ffffff"/>',
        # Stop (18,0,9,9)
        '<rect x="19.6" y="1.6" width="5.8" height="5.8" rx="0.4" fill="#ffffff"/>',
        # Working indicator ON (36,0,3,9) — white dot top; OFF (39,0,3,9) — red dot bottom
        '<rect x="36.2" y="0.6" width="2.6" height="3.2" rx="0.5" fill="#ffffff"/>',
        '<rect x="39.2" y="5.2" width="2.6" height="3.2" rx="0.5" fill="#ff2a2a"/>',
    ]
    return svg_wrap(42, 9, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 10. NUMBERS.PNG (99x13) & 11. NUMS_EX.PNG (108x13)
# ---------------------------------------------------------------------------

def build_numbers_svg(extended=False):
    chars = "0123456789 -" if extended else "0123456789 "
    w = len(chars) * 9
    parts = []
    for i, ch in enumerate(chars):
        if ch == "-":
            parts.append(f'<rect x="{i*9+1}" y="5.4" width="7" height="1.8" fill="url(#lcdInk)"/>')
        else:
            parts.append(draw_7seg_digit(i * 9, 0, ch))
    return svg_wrap(w, 13, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 12. TEXT.PNG (155x18) — Crisp Vectorized Micro-Cells from TEXT_decoded.png
# ---------------------------------------------------------------------------

def build_text_svg(decoded):
    im = Image.open(decoded / "TEXT_decoded.png").convert("RGB")
    w, h = im.size
    paths = {"#f1f8ff": [], "#adc9f0": []}
    for y in range(h):
        for cell in range(0, w, 5):
            last = None
            for x in range(cell, cell + 6):
                color = None
                if x < min(w, cell + 5):
                    r, g, b = im.getpixel((x, y))
                    level = .299*r + .587*g + .114*b
                    color = "#f1f8ff" if level > 155 else "#adc9f0" if level > 105 else None
                if color != last:
                    if last:
                        paths[last].append(f'M{left} {y}H{x}v1H{left}Z')
                    left, last = x, color
    parts = [f'<path d="{" ".join(path)}" fill="{color}"/>' for color, path in paths.items()]
    return svg_wrap(w, h, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 13. EQMAIN.PNG (275x315) — Rounded corners rx=6 (alpha=0 outside!)
# ---------------------------------------------------------------------------

# Both halves of the panel share the same shadow falloff across the 14 pt title cut.
EQ_PANEL_LAYERS = (
    *((i/4, "url(#eqPanelShadow)", (18-i)*.004) for i in range(16, 0, -1)),
    (0, "url(#eqPanelWall)", 1),
    (-1, "url(#eqPanelLip)", 1),
)


def eq_folder_tab_path(spread):
    rise = spread * .5 if spread > 0 else spread
    return (
        f"M{21-spread} 14C{22.5-spread} 11 {23.35-spread} {8.35-rise} {25-spread} {6-rise}"
        f"Q{26.6-spread} {4-rise} 29 {4-rise}H85"
        f"Q{87.4+spread} {4-rise} {89+spread} {6-rise}"
        f"C{90.65+spread} {8.35-rise} {91.5+spread} 11 {93+spread} 14Z"
    )


def eq_folder_body_path(spread):
    """Extend each slope 2 pt under the title so downsampling preserves the join."""
    rail = 17 - .75*spread
    bend = (rail-14)/3
    left = 8 - (.28*spread if spread > 0 else spread)
    right = 265 + spread
    bottom = 112 + .75*spread
    x1, x2 = 21-spread, 93+spread
    return (
        f"M{x1+1} 12L{x1} 14C{x1-.5*bend} {14+bend} {x1-bend} {rail} {x1-2.5*bend} {rail}"
        f"H14Q{left} {rail} {left} 23V106Q{left} {bottom} 14 {bottom}"
        f"H259Q{right} {bottom} {right} 106V23Q{right} {rail} 259 {rail}"
        f"H{x2+2.5*bend}C{x2+bend} {rail} {x2+.5*bend} {14+bend} {x2} 14L{x2-1} 12Z"
    )


def draw_eq_shade(cx, cy, color):
    return f'<rect x="{cx-1.98}" y="{cy-1.05}" width="3.96" height="2.1" fill="none" stroke="{color}" stroke-width=".87"/>'


# EQMAIN uses wider letters than the button caps. The Q tail stays inside the fifth row.
EQ_TITLE_GLYPHS = {
    "E": "M0 0H5V1H1V2H5V3H1V4H5V5H0Z",
    "Q": "M.75 0H4.25V1H5V5H.75V4H0V1H.75ZM1.5 1V1.5H1V3.5H1.5V4H3V3H4V1.5H3.5V1Z",
    "U": "M0 0H1V3.5H1.5V4H3.5V3.5H4V0H5V4H4.25V5H.75V4H0Z",
    "A": "M.75 0H4.25V1H5V5H4V3H1V5H0V1H.75ZM1 1V2H4V1Z",
    "L": "M0 0H1V4H5V5H0Z",
    "I": "M1 0H4V1H3V4H4V5H1V4H2V1H1Z",
    "Z": "M0 0H5V1H4V2H3V1H0ZM2 2H3V3H2ZM1 3H2V4H5V5H0V4H1Z",
    "R": "M0 0H4.5V1H5V2H4.5V3H4V4H5V5H3.75V4H3V3H1V5H0ZM1 1V2H4V1Z",
}


def draw_eq_titlebar(y, active=True):
    """275×14 slice of the raised panel and its surrounding cabinet."""
    parts = [f'<g transform="translate(0 {y})">',
             draw_shell_top(0, 0, 275, 14, 6, "url(#eqCabinet)", rim="eqCabinetRim")]
    for spread, fill, opacity in EQ_PANEL_LAYERS:
        parts.append(f'<path d="{eq_folder_tab_path(spread)}" fill="{fill}" opacity="{opacity}"/>')

    face = "eqTabSheen" if active else "eqTabDim"
    parts.append(f'<path d="{eq_folder_tab_path(-1.5)}" fill="url(#{face})"/>')
    ink = "#000000" if active else "url(#eqTitleInkDim)"
    for i, ch in enumerate("EQUALIZER"):
        parts.append(f'<path d="{EQ_TITLE_GLYPHS[ch]}" transform="translate({30+6*i} 9)" '
                     f'fill="{ink}" fill-rule="evenodd"/>')

    ic = "#565e6d" if active else "#8a92a2"
    parts.append(draw_eq_shade(257.4, 6.2, ic))
    parts.append(f'<path d="M265.2 4.6L269.6 9M269.6 4.6L265.2 9" stroke="{ic}" stroke-width="1.15" stroke-linecap="round"/>')
    parts.append("</g>")
    return "".join(parts)


def draw_eq_pill(x, y, w, h, label, on=False, pressed=False):
    if on:
        fill = "url(#bluePillPressed)" if pressed else "url(#bluePill)"
        tcol = "#ffffff"
    else:
        fill = "url(#pearlBtnPressed)" if pressed else "url(#orderCapFace)"
        tcol = "#2456b3" if pressed and label != "PRESETS" else "#101520"
    dy = 0.5 if pressed else 0.0
    parts = [
        f'<rect x="{x+.38}" y="{y+.38}" width="{w-.76}" height="{h-.76}" rx="{h/2-.38}" fill="#182331"/>',
        f'<rect x="{x+.86}" y="{y+.86}" width="{w-1.72}" height="{h-1.72}" rx="{h/2-.86}" fill="url(#sliderBevel)"/>',
        f'<rect x="{x+1.38}" y="{y+1.38}" width="{w-2.76}" height="{h-2.76}" rx="{h/2-1.38}" fill="{fill}"/>',
        f'<rect x="{x+2.1}" y="{y+1.72+dy*.3}" width="{w-4.2}" height="{(h-3.44)*.59}" rx="{(h-3.44)*.29}" fill="url(#pearlGlint)" opacity="{.24 if pressed else .57}"/>',
    ]
    if pressed and label != "PRESETS":
        parts.append(f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w*.36}" ry="4.8" fill="url(#ledBlueGlow)" opacity=".65"/>')
    parts.append(draw_button_label(x+w/2, y+h/2+dy*.3, label, tcol))
    return "\n  ".join(parts)


def draw_eq_slider_track(x, y, h=63):
    # The cabinet carries both lips. Only the 1 pt slit overlays it in all 28 cells.
    return f'<path d="M{x+6.5} {y+5.5}V{y+h-6.5}" stroke="#03060b" stroke-width="1" stroke-linecap="round"/>'


def draw_eq_knob(x, y):
    # The last column of the 11 pt cell belongs to the panel.
    layers = [(0, "faderEdge"), (1, "faderBevel"), (1.25, "faderVertical"), (1, "eqFaderEnds")]
    body = "".join(f'<rect x="{d}" y="{d}" width="{10-2*d}" height="{11-2*d}" '
                   f'rx="{5-d}" fill="url(#{fill})"/>' for d, fill in layers)
    return f'<g transform="translate({x} {y})">{body}</g>'


def eq_graph_grid_svg(x, y):
    # Classified has a fixed 0 dB row in the grid as well as the movable PREAMP sprite.
    pieces = [hline(0, 9, 113, "#9cb5ce")]
    # The HD panel is darker below zero. Preserve the original contrast against that gradient.
    for gy, ink in ((3, "#d8d8de"), (5, "#d4d4d9"), (7, "#d1d1d6"),
                    (11, "#d7d7da"), (13, "#dedee1"), (15, "#e5e5e9")):
        dashes = " ".join(f"M{gx} {gy}h3v1h-3Z" for gx in range(3, 111, 4))
        pieces.append(f'<path d="{dashes}" fill="{ink}"/>')
    # The ten columns darken at each dash and fade towards the frame and slider caps.
    columns = (
        "d3d6de", "bfc4cf", "cccfd8", "b6bcc8", "c6cad4", "aeb5c1", "c2c5cd",
        None,
        "bdc1cd", "aab0be", "c7cad4", "b7bcc9", "d3d4dc", "c6cad2", "dedfe5",
    )
    for gy, ink in enumerate(columns, 2):
        if ink:
            marks = " ".join(f"M{gx} {gy}h1v1h-1Z" for gx in range(2, 111, 12))
            pieces.append(f'<path d="{marks}" fill="#{ink}"/>')
    return f'<g transform="translate({x} {y})">{"".join(pieces)}</g>'


# Narrow five-row lettering from the Classified EQ ruler and frequency strip.
EQ_GLYPHS = {
    "+": "M1 1H2V2H3V3H2V4H1V3H0V2H1Z",
    "-": "M0 2H3V3H0Z",
    "0": "M0 0H3V5H0ZM1 1V4H2V1Z",
    "1": "M0 0H2V5H1V1H0Z",
    "2": "M0 0H3V3H1V4H3V5H0V2H2V1H0Z",
    "3": "M0 0H3V5H0V4H2V3H0V2H2V1H0Z",
    "4": "M0 0H1V3H2V0H3V5H2V4H0Z",
    "6": "M0 0H1V1H3V5H0ZM1 2V4H2V2Z",
    "7": "M0 0H3V3H2V1H0ZM1 3H2V4H1ZM0 4H1V5H0Z",
    "d": "M2 0H3V5H0V2H2ZM1 3V4H2V3Z",
    "b": "M0 0H1V2H3V5H0ZM1 3V4H2V3Z",
    "P": "M0 0H3V4H1V5H0ZM1 1V3H2V1Z",
    "R": "M0 0H3V3H2V4H1V5H0ZM1 1V3H2V1ZM2 4H3V5H2Z",
    "E": BUTTON_GLYPHS["e"],
    "A": "M0 0H3V5H2V4H1V5H0ZM1 1V3H2V1Z",
    "M": "M0 0H1V1H2V0H3V5H2V2H1V5H0Z",
    "K": "M0 0H1V2H2V3H1V5H0ZM2 0H3V2H2ZM2 3H3V5H2Z",
}


def draw_eq_label(cx, top, label, ink):
    advances = [1 if ch == " " else 3 if ch == "1" else 4 for ch in label]
    x = cx - (sum(advances) - 1) / 2
    paths = []
    for ch, step in zip(label, advances):
        if ch != " ":
            paths.append(f'<path d="{EQ_GLYPHS[ch]}" transform="translate({x} {top})" '
                         f'fill="{ink}" fill-rule="evenodd"/>')
        x += step
    return "".join(paths)


def build_eqmain_body_parts(knob_ys=None):
    """Build ONLY the 275x116 Equalizer window body (true alpha=0 rx=6 corners, no clipPath needed)."""
    parts = [TITLE_UNDERLAY_EQ]
    # 1. Main EQ body (0,0,275,116) with TRUE alpha=0 rounded corners (rx=6.0)
    parts.append(draw_shell_bottom(14, 102, 6, "url(#eqCabinet)", rim="eqCabinetRim"))

    for spread, fill, opacity in EQ_PANEL_LAYERS:
        parts.append(f'<path d="{eq_folder_body_path(spread)}" fill="{fill}" opacity="{opacity}"/>')

    parts.append(f'<path d="{eq_folder_body_path(-1.5)}" fill="url(#eqInner)"/>')

    sxs = [21, 78, 96, 114, 132, 150, 168, 186, 204, 222, 240]
    for sx in sxs:
        # Keep the outer reflections clear of the change in depth at the zero mark.
        parts.append(f'<rect x="{sx+1}" y="34" width="10" height="68" rx="5" fill="url(#eqTrackRim)"/>')
        parts.append(f'<rect x="{sx+2}" y="34" width="8" height="67" rx="4" fill="url(#eqTrackWall)"/>')
        for fill in ("eqSlot", "eqTrackDepth"):
            parts.append(f'<rect x="{sx+3}" y="35" width="7" height="66" rx="3.5" fill="url(#{fill})"/>')

    # Paired rulers in the original use short horizontal dashes at 2 pt intervals.
    levels = {39: "+12 db", 67: "+ 0 db", 97: "-12 db"}
    for ty in range(39, 98, 2):
        tw = 7 if ty in levels else 4 if ty in (55, 81) else 2
        left = 38 if tw == 2 else 37
        for tx in (left, 111-left-tw):
            parts.append(hline(tx+tw, ty, 1, "#fff", opacity=.57))
            if tw > 2:
                parts.append(hline(tx, ty+1, tw, "#fff", opacity=.69))
            parts.append(hline(tx, ty, tw, "#3b4352"))
        if ty in levels:
            # The engraved letters catch light on the lower and right faces.
            for dx, dy in ((1, 1), (1, 0), (0, 1)):
                highlight = draw_eq_label(55.5+dx, ty-2+dy, levels[ty], "#fff")
                parts.append(f'<g opacity=".60">{highlight}</g>')
            parts.append(draw_eq_label(55.5, ty-2, levels[ty], "#3b4352"))

    # Vertical dotted dividers + crisp +0dB horizontal tick dashes between every pair of band sliders
    for sx in sxs[2:]:
        dx = sx - 2.5
        parts.append(f'<line x1="{dx:.1f}" y1="37" x2="{dx:.1f}" y2="65.5" stroke="#4f5768" stroke-width="1" stroke-dasharray="1,1"/>')
        parts.append(f'<line x1="{dx:.1f}" y1="69" x2="{dx:.1f}" y2="98" stroke="#4f5768" stroke-width="1" stroke-dasharray="1,1"/>')
        parts.append(hline(dx - 1.5, 68, 3, "#fff", opacity=.69))
        parts.append(hline(dx - 1.5, 67.0, 3.0, "#3b4352", sw=1.0))

    # Dark slate footer strip with crisp white frequency labels (y=103..110)
    parts.append('<rect x="12" y="103" width="245" height="7" rx=".44" fill="#808997"/>')
    dividers = [42, 75, 92, 110, 128, 146, 164, 182, 200, 218, 236]
    labels = ["PREAMP", "", "60", "170", "310", "600", "1K", "3K", "6K", "12K", "14K", "16K"]
    for left, right, label in zip([11, *dividers], [*dividers, 257], labels, strict=True):
        if label:
            parts.append(draw_eq_label((left+1+right)/2, 104, label, "#ffffff"))
    for dx in dividers:
        parts.append(vline(dx, 103, 7, "#eef1f7", sw=0.7, opacity=0.7))

    # Separate recessed metallic halos for ON, AUTO, and PRESETS (clean light gap between ON & AUTO!)
    parts.append('<rect x="14.65" y="18.5" width="24.95" height="12.8" rx="6.4" fill="url(#orderDishFloor)" stroke="url(#orderDishWall)" stroke-width="0.72"/>')
    parts.append('<rect x="40.1" y="18.5" width="32.55" height="12.8" rx="6.4" fill="url(#orderDishFloor)" stroke="url(#orderDishWall)" stroke-width="0.72"/>')
    parts.append('<rect x="216.0" y="18.5" width="46.0" height="13.25" rx="6.625" fill="url(#orderDishFloor)" stroke="url(#orderDishWall)" stroke-width="0.72"/>')
    if knob_ys is not None:
        parts.append(draw_eq_pill(15.5, 18, 23.2, 12, "ON", on=True))
        parts.append(draw_eq_pill(40.8, 18, 31.2, 12, "AUTO"))
        parts.append(draw_eq_pill(217, 18, 44, 12, "PRESETS"))
        for sx, ky in zip(sxs, knob_ys):
            parts.append(draw_eq_slider_track(sx, 38))
            parts.append(draw_eq_knob(sx + 1, ky))
    return parts


def build_eqmain_svg():
    parts = build_eqmain_body_parts()

    # 2. Close button normal (0,116,9,9) & pressed (0,125,9,9)
    parts.append('<rect x="0" y="116" width="9" height="9" fill="#d5d8e0"/>')
    parts.append('<path d="M 2.3,118.3 L 6.7,122.7 M 6.7,118.3 L 2.3,122.7" stroke="#565e6d" stroke-width="1.2" stroke-linecap="round"/>')
    parts.append('<rect x="0" y="125" width="9" height="9" fill="#c2c7d2"/>')
    parts.append('<path d="M 2.3,127.3 L 6.7,131.7 M 6.7,127.3 L 2.3,131.7" stroke="#0d121c" stroke-width="1.3" stroke-linecap="round"/>')

    # 3. ON / AUTO toggle sprites (y=119, h=12)
    # Each 26 px ON cell is followed by a 32 px AUTO cell.
    for bx, on, pr in [(10, False, False), (69, True, False), (128, False, True), (187, True, True)]:
        parts.append(draw_eq_pill(bx + 1.5, 119.0, 23.2, 12.0, "ON", on=on, pressed=pr))
        parts.append(draw_eq_pill(bx + 26.8, 119.0, 31.2, 12.0, "AUTO", on=on, pressed=pr))

    # 4. Active & Inactive EQ titlebars (y=134..148, y=149..163) with TRUE alpha=0 rounded corners
    parts.append(draw_eq_titlebar(134, active=True))
    parts.append(draw_eq_titlebar(149, active=False))

    # 5. Slider thumbs: normal (0,164,11,11) & pressed (0,176,11,11)
    parts.append(draw_eq_knob(0, 164))
    parts.append(draw_eq_knob(0, 176))

    # 6. 28 vertical slider background frames (14 cols x 2 rows at x=13+c*15, y=164 and y=229)
    for row in range(2):
        for col in range(14):
            sx = 13 + col * 15
            sy = 164 + row * 65
            parts.append(draw_eq_slider_track(sx, sy))

    # 7. PRESETS button normal (224,164,44,12) & pressed (224,176,44,12)
    parts.append(draw_eq_pill(224, 164, 44, 12, "PRESETS", on=False, pressed=False))
    parts.append(draw_eq_pill(224, 176, 44, 12, "PRESETS", on=False, pressed=True))

    # 8. EQ Graph background (0,294,113,19), 19-color ramp (115,294,1,19), moving preamp (0,314,113,1)
    parts.append(eq_graph_grid_svg(0, 294))
    for i, col in enumerate(EQ_GRAPH_19_COLORS):
        parts.append(f'<rect x="115" y="{294 + i}" width="1" height="1" fill="{col}"/>')
    parts.append(hline(0, 314, 113, "#9cb5ce", sw=1.0))

    return svg_wrap(275, 315, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 14. EQ_EX.PNG (275x82)
# ---------------------------------------------------------------------------

def build_eq_ex_svg():
    parts = []
    # Active (0,0,275,14) & Inactive (0,15,275,14) EQ shade bars
    for y, act in [(0, True), (15, False)]:
        parts.append(f'<rect x="0" y="{y}" width="275" height="14" fill="url(#eqOuter)"/>')
        parts.append(hline(0, y, 275, "#0c1018", sw=1.0))
        parts.append(hline(0, y + 13, 275, "#0c1018", sw=1.0))
        parts.append(vline(0, y, 14, "#0c1018", sw=1.0))
        parts.append(vline(274, y, 14, "#0c1018", sw=1.0))
        parts.append(hline(1, y + 1.2, 273, "#ffffff", sw=0.7, opacity=0.85))
        for x, w in [(58.5, 101), (162.5, 45)]:
            parts.append(f'<rect x="{x}" y="{y+3.8}" width="{w}" height="6.4" rx="3.2" fill="url(#orderDishWall)"/>')
            parts.append(f'<rect x="{x+.75}" y="{y+4.55}" width="{w-1.5}" height="4.9" rx="2.45" fill="url(#seekChannel)"/>')
        ic = "#565e6d" if act else "#8a92a2"
        parts.append(draw_eq_shade(257.4, y+6.2, ic))
        parts.append(f'<path d="M 265.2,{y+4.6} L 269.6,{y+9.0} M 269.6,{y+4.6} L 265.2,{y+9.0}" stroke="{ic}" stroke-width="1.15" stroke-linecap="round"/>')

    # Mini slider thumbs (0..19, 30, 3x7) + shade/close buttons (1..19, 38..56)
    for tx in [1, 4, 7, 11, 14, 17]:
        parts.append(f'<rect x="{tx}" y="31.25" width="3" height="3.75" rx=".55" fill="#0d121c"/>')
        parts.append(f'<rect x="{tx+1}" y="32" width="1" height="1.25" fill="#e6ebf4"/>')
        parts.append(vline(tx+1, 34.75, 1.65, "#0d121c"))
    for bx, by, kind, pr in [(1, 38, "unshade", False), (1, 47, "unshade", True),
                             (11, 38, "close", False), (11, 47, "close", True)]:
        bg = "#c8cdd8" if pr else "#e4e6ed"
        parts.append(f'<rect x="{bx}" y="{by}" width="9" height="9" fill="{bg}"/>')
        ic = "#0d121c" if pr else "#565e6d"
        if kind == "unshade":
            parts.append(draw_eq_shade(bx+4.5, by+4.2+(.25 if pr else 0), ic))
        else:
            parts.append(f'<path d="M {bx+2.3},{by+2.3} L {bx+6.7},{by+6.7} M {bx+6.7},{by+2.3} L {bx+2.3},{by+6.7}" stroke="{ic}" stroke-width="1.2" stroke-linecap="round"/>')
    return svg_wrap(275, 82, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 15. PLEDIT.PNG (280x186)
# ---------------------------------------------------------------------------

# The popup alphabet has a five-row body, three-row ascenders and a two-row descender.
MENU_GLYPHS = {
    "a": (4, "M.75 3H3.25V3.75H4V8H.75V7.25H0V5.75H.75V5H3V4H.75ZM1 6V7H3V6Z"),
    "c": (4, "M.75 3H4V4H1V7H4V8H.75V7.25H0V3.75H.75Z"),
    "d": (4, "M3 0H4V8H.75V7.25H0V3.75H.75V3H3ZM1 4V7H3V4Z"),
    "e": (5, "M.75 3H4.25V3.75H5V6H1V7H5V8H.75V7.25H0V3.75H.75ZM1 4V5H4V4Z"),
    "f": (3, "M3 0V1H2V3H3V4H2V8H1V4H0V3H1V.75H1.75V0Z"),
    "fi": (5, "M4 0V1H2V3H5V8H4V4H2V8H1V4H0V3H1V1H2V0ZM4 1H5V2H4Z"),
    "i": (1, "M0 1H1V2H0ZM0 3H1V8H0Z"),
    "l": (1, "M0 0H1V8H0Z"),
    "m": (7, "M0 3H3.25V3.75H4V3H6.25V3.75H7V8H6V4H4V8H3V4H1V8H0Z"),
    "n": (4, "M0 3H3.25V3.75H4V8H3V4H1V8H0Z"),
    "o": (4, "M.75 3H3.25V3.75H4V7.25H3.25V8H.75V7.25H0V3.75H.75ZM1 4V7H3V4Z"),
    "p": (4, "M0 3H3.25V3.75H4V7.25H3.25V8H1V10H0ZM1 4V7H3V4Z"),
    "r": (3, "M0 3H1V4H2V3H3V4H2V5H1V8H0Z"),
    "s": (4, "M.75 3H4V4H1V5H3.25V5.75H4V7.25H3.25V8H0V7H3V6H.75V5.25H0V3.75H.75Z"),
    "t": (4, "M1 2H2V3H4V4H2V7H4V8H1.75V7.25H1V4H0V3H1Z"),
    "u": (4, "M0 3H1V7H3V3H4V8H.75V7.25H0Z"),
    "v": (4, "M0 3H1V6H3V3H4V6H3V8H1V6H0Z"),
    "w": (5, "M0 3H1V6H2V5H3V6H4V3H5V6H4V8H3V6.75H2V8H1V6H0Z"),
    "z": (3, "M0 3H3V5H2V6H1V7H3V8H0V6H1V5H2V4H0Z"),
}


def menu_label(label, cx, cy, ink):
    letters = ("fi", "l", "e") if label == "file" else label
    width = sum(MENU_GLYPHS[ch][0]+1 for ch in letters)-1
    # Leave a clear shoulder on either side of the longest words.
    sx = min(1, 16/width)
    top = 0 if any(ch in label for ch in "ldf") else 1 if "i" in label else 2 if "t" in label else 3
    bottom = 10 if "p" in label else 8
    parts = [f'<g transform="translate({cx-width*sx/2} {cy-(top+bottom)/2}) scale({sx} 1)" fill="{ink}">']
    x = 0
    for ch in letters:
        w, d = MENU_GLYPHS[ch]
        parts.append(f'<path d="{d}" transform="translate({x} 0)" fill-rule="evenodd"/>')
        x += w+1
    return "".join(parts) + "</g>"


def menu_row_outline(cx, half, radius, top, bottom, bar, height=18):
    # MacAmp joins a fixed 3 pt strip to each 22 pt item. Split the same arc at that join.
    left, right = max(-3, cx-half), min(22, cx+half)
    if bar and left >= 0:
        return ""
    r, cy = radius, 9.5
    x = max(left, 0)
    dy = (r*r - (x-left-r)**2)**.5
    y0, y1 = (cy-dy if top else 0), (cy+dy if bottom else height)
    arc = f"A{r} {r} 0 0 1 "
    if bar:
        start = f"M{left} {cy}{arc}0 {y0}" if top else f"M{left} 0H0"
        end = f"V{y1}{arc}{left} {cy}" if bottom else f"V{height}H{left}"
    else:
        start = (f"M{x} {y0}{arc}{left+r} {cy-r}H{right-r}{arc}{right} {cy}"
                 if top else f"M{x} 0H{right}")
        end = (f"V{cy}{arc}{right-r} {cy+r}H{left+r}{arc}{x} {y1}"
               if bottom else f"V{height}H{x}")
    return start + end + "Z"


def draw_pl_menu_col(x, strip, labels, order):
    # MacAmp puts the 3 pt strip to the left of the row. Keep the socket inside that 25 pt span.
    half = 12 if x == 204 else 12.5
    cx = 22-half
    parts = []
    for i, row in enumerate(order):
        top, bottom = i == 0, i == len(order)-1
        for bar, selected, tx, ty in [(True, False, strip+3, 111+i*18),
                                      (False, False, x, 111+row*19),
                                      (False, True, x+23, 111+row*19)]:
            parts.append(f'<g transform="translate({tx} {ty})">')
            # Keep the blue halo above the two horizontal rules separating the list and metal.
            if not bottom:
                h = 10 if i == len(order)-2 else 18
                bg = tile_panel_path(-3 if bar else 0, 0, 3 if bar else 22, h,
                                     tl=3 if bar and top else 0, tr=3 if not bar and top else 0)
                parts.append(f'<path d="{bg}" fill="#1c3d7d"/>')
                for inset, opacity in [(0, .14), (.5, .12), (1, .22)]:
                    d = menu_row_outline(cx, half-inset, 9.5-inset, top, False, bar, h)
                    parts.append(f'<path d="{d}" fill="#040d20" opacity="{opacity}"/>')
            # Opaque straight walls hide the upper half of the button down to its tangent.
            if i >= len(order)-2:
                y, height = (0, 9.5) if bottom else (12, 6)
                edge, direction = (cx-half, 1) if bar else (22, -1)
                parts.append(f'<g transform="translate({edge} {y}) scale({direction} 1)">')
                parts.append(f'<rect width="{half-10.75}" height="{height}" fill="url(#menuRecess)"/>')
                if bottom:
                    parts.append(f'<rect width="{half-10.75}" height="{height}" fill="url(#menuTurn)"/>')
                parts.append('</g>')
            for width, r, fill in [(10.75, 7, "#11151c"), (10, 6.43, "#686f7f")]:
                d = menu_row_outline(cx, width, r, top, bottom, bar)
                if d:
                    parts.append(f'<path d="{d}" fill="{fill}"/>')
            if not bar:
                face = menu_row_outline(cx, 9.5, 5.85, top, bottom, False)
                fill = "menuHover" if selected else "menuMetal"
                parts.append(f'<path d="{face}" fill="url(#{fill})"/>')
                if not selected and (top or bottom):
                    sheen = "menuGlint" if top else "menuLip"
                    parts.append(f'<path d="{face}" fill="url(#{sheen})"/>')
                parts.append(menu_label(labels[row], cx, 10 if top else 8 if bottom else 9,
                                        "#ffffff" if selected else "#060810"))
            parts.append('</g>')
    return "".join(parts)


def draw_tile_pill(x, y, w, pgrad, round_l=False, round_r=False):
    # The classic puts silver on rows 7–9 of the title, with the rim outside it on 6 and 10.
    left, right = (.5 if round_l else 0), (.5 if round_r else 0)
    rim = open_pill_path(x-left, y+6, w+left+right, 5, 2.5, round_l, round_r)
    face = open_pill_path(x+left, y+7, w-left-right, 3, 1.5, round_l, round_r)
    return f'<path d="{rim}" fill="#081022"/><path d="{face}" fill="{pgrad}"/>'


def tile_panel_path(x, y, w, h, *, tl=0, tr=0, bl=0, br=0):
    right, bottom = x+w, y+h
    return (f'M{x+tl} {y}H{right-tr}Q{right} {y} {right} {y+tr}'
            f'V{bottom-br}Q{right} {bottom} {right-br} {bottom}H{x+bl}'
            f'Q{x} {bottom} {x} {bottom-bl}V{y+tl}Q{x} {y} {x+tl} {y}Z')


def title_rail_caps(x, y, w, left, right):
    # Carry the side highlight through the last two rows of the title at both ends.
    parts = [hline(x, y+17.5, w, "#060b16", .5),
             hline(x, y+18, w, "#ffffff"), hline(x, y+19, w, "#ccd0d9")]
    for end, edge, direction in [(left, x, 1), (right, x+w, -1)]:
        if end:
            parts.append(f'<g transform="translate({edge} {y}) scale({direction} 1)">'
                         '<path d="M0 14H1.1Q2.1 15 2.1 16.65Q2.1 17.5 3.55 17.5H1V20H0Z" fill="#060b16"/>'
                         '<rect x="1" y="18" width="4" height="2" fill="url(#outerRail)"/>'
                         '<path d="M2 18H5V19H3.8Q2.5 19 2 18Z" fill="#fff"/>'
                         '</g>')
    return "".join(parts)


def draw_20px_tb_strip(x, y, w, active=True, border_l=False, border_r=False):
    grad = "fullTitleActive" if active else "fullTitleInactive"
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="14" fill="url(#{grad})"/>',
        hline(x, y, w, "#060b16"),
        draw_full_title_foot(x, y, w),
        title_rail_caps(x, y, w, border_l, border_r),
    ]
    if border_l:
        parts.append(vline(x, y, 20, "#060b16", sw=1.0))
    if border_r:
        parts.append(vline(x + w - 1, y, 20, "#060b16", sw=1.0))
    return "\n  ".join(parts)


def draw_full_title_foot(x, y, w, *, left=False, right=False):
    l, r = (.6 if left else 0), (.6 if right else 0)
    return (f'<rect x="{x}" y="{y+14}" width="{w}" height="4" fill="#26334a"/>'
            f'<rect x="{x+l}" y="{y+14}" width="{w-l-r}" height="4" fill="url(#fullTitleFoot)"/>')


def draw_playlist_title_chrome(x, y, w, active, *, left=False, right=False):
    l, r = (.6 if left else 0), (.6 if right else 0)
    outer = tile_panel_path(x, y, w, 14, tl=3.4 if left else 0, tr=3.4 if right else 0)
    face = tile_panel_path(x+l, y+.6, w-l-r, 13.4, tl=2.8 if left else 0, tr=2.8 if right else 0)
    grad = "fullTitleActive" if active else "fullTitleInactive"
    return (f'<path d="{outer}" fill="url(#shellRim)"/>'
            f'<path d="{face}" fill="url(#{grad})"/>'
            f'{draw_full_title_foot(x, y, w, left=left, right=right)}'
            + title_rail_caps(x, y, w, left, right))


def draw_playlist_side(x, y, height, *, right=False):
    if not right:
        return frame_side(x, y, height) + vline(x+7, y, height, "#1c3d7d", 5)
    return (vline(x, y, height, "#1c3d7d", 3) + vline(x+3, y, height, GEN_BAND)
            + vline(x+4, y, height, "#ccd0d9", 8) + vline(x+5, y, height, "#060b16", 6)
            + frame_side(x+12, y, height, right=True))


def draw_playlist_scroll_thumb(x, y, *, pressed=False):
    # Six of the eight columns move. Leave the two fixed track columns visible.
    d = int(pressed)
    parts = [hline(x, y, 6, "#545c69"), hline(x, y+17, 6, "#a8b0bf"),
             hline(x, y+1, 6, "#070b12", 16),
             hline(x+1, y+2, 4, "#363c47", 14),
             f'<rect x="{x+1+d}" y="{y+2+d}" width="{4-d}" height="{14-d}" fill="url(#plThumbRim)"/>',
             hline(x+1+d, y+2+d, 4-d, "#4a5260", .85, opacity=.45)]
    for gy in (5, 8, 11):
        parts.append(hline(x+1+d, y+gy+d, 4-d, "#515765", .93, opacity=.88))
        parts.append(hline(x+1+d, y+gy+d+1, 4-d, "#fafbff", .8, opacity=.64))
    return "".join(parts)


def draw_playlist_lcd(x, y):
    return (
        f'<g transform="translate({x} {y})">'
        '<rect width="96.5" height="28.5" rx="6.8" fill="url(#mainLcd)" stroke="#071535" stroke-width="1"/>'
        '<rect x=".5" y=".5" width="95.5" height="27.5" rx="6.3" fill="url(#playlistGlassEdge)"/>'
        '<rect x="1" y="1" width="94.5" height="26.5" rx="6" fill="url(#mainLcdDots)"/>'
        '<rect x=".65" y=".65" width="95.2" height="27.2" rx="6.15" fill="url(#glassDepth)"/>'
        '<rect x="1.23" y="1.23" width="94.04" height="26.04" rx="5.65" fill="none" stroke="url(#displayRim)" stroke-width=".44"/>'
        '</g>'
    )


def draw_deck_button(cx, kind):
    parts = []
    cy = 89.5
    half = 12 if kind == "folder" else 12.5
    parts.append(f'<rect x="{cx-half}" y="80" width="{2*half}" height="18.9" rx="9.45" fill="url(#steelSocket)"/>')
    parts.append(f'<rect x="{cx-half+.65}" y="80.82" width="{2*half-1.3}" height="16.96" rx="8.48" fill="url(#deckFloor)"/>')
    parts.append(draw_order_cap(cx-10.75, cy-7, 21.5, False))
    parts.append(f'<g transform="translate({cx} {cy})">')
    if kind in ("add", "rem"):
        parts.append('<rect x="-3.55" y="-3.55" width="7.1" height="7.1" rx="1.62" fill="#0d121c"/>')
        parts.append(hline(-2.35, -.56, 4.7, "#fff", sw=1.12))
        if kind == "add":
            parts.append(vline(-.56, -2.35, 4.7, "#fff", sw=1.12))
    elif kind == "sel":
        for ly in (-3, -1, 1, 3):
            parts.append(f'<circle cx="-2.55" cy="{ly}" r=".57" fill="#0d121c"/>')
            parts.append(hline(-1, ly-.55, 4.1, "#0d121c", sw=1.1))
    elif kind == "misc":
        parts.append('<circle r=".9" fill="#0d121c"/>')
        for angle in range(0, 360, 45):
            parts.append(f'<path d="M0 -3.38V-2.34" stroke="#0d121c" stroke-width="1.02" stroke-linecap="round" transform="rotate({angle})"/>')
    else:
        parts.append('<path d="M-3.5 -2.8H-.6L.56 -1.65H3.5V3H-3.5Z" fill="none" stroke="#0d121c" stroke-width="1.12" stroke-linejoin="round"/>')
    parts.append('</g>')
    return "".join(parts)


def deck_panel(x, y, w, *, left=False, right=False):
    parts = [hline(x, y, w, "#0f151e"), hline(x, y+1, w, "#d2d5dd"),
             f'<rect x="{x}" y="{y+2}" width="{w}" height="27" fill="url(#mediaPanel)"/>',
             lower_trim(x, y+29, w, left=left, right=right, rail_top=y+1)]
    if left or right:
        edge = x+w if right else x
        parts.append(f'<g transform="translate({edge} {y}) scale({-1 if right else 1} 1)">'
                     '<rect width="6" height="1" fill="#060b16"/>'
                     '<rect x="1" y="1" width="2" height="28" fill="url(#deckRailLight)"/>'
                     '<path d="M3 1L5.25 2H3Z" fill="#7f8795" opacity=".65"/></g>')
    if right:
        parts.append(draw_corner_grip(x+w-16, y+22))
    return "".join(parts)


def draw_playlist_deck(preview=False):
    parts = [deck_panel(0, 72, 125, left=True)]
    for i, kind in enumerate(("add", "rem", "sel", "misc")):
        parts.append(draw_deck_button(23.5 + 29*i, kind))

    # The sheet has a 1 pt gutter before the right cap.
    if preview:
        parts.append('<g transform="translate(-1 0)">')
    parts.append(deck_panel(126, 72, 150, right=True))
    parts.append(draw_deck_button(242, "folder"))

    # Sapphire LCD status pill (128..228, y=75..107)
    parts.append('<rect x="126.3" y="73.2" width="102.7" height="35.22" rx="10" fill="url(#steelSocket)"/>')
    parts.append('<rect x="127.4" y="74.35" width="100.7" height="32.82" rx="8.65" fill="url(#orderDishFloor)"/>')
    parts.append(draw_playlist_lcd(129.5, 76.5))
    # Match the five-row glyphs in the LCD, including the one-row gap under Eject.
    parts.append('<path fill="#fff" d="M133 96H134V101H133Z M137 96V101L134 98.5Z '
                 'M142 96L145.5 98.5 142 101Z M151 96H152V101H151Z M154 96H155V101H154Z '
                 'M161 96H165V100H161Z M170 96L173 98.5 170 101Z M173 96H174V101H173Z '
                 'M181.5 96L184 99H179Z M179 100H184V101H179Z M209 96H211V97H209Z M209 99H211V100H209Z"/>')
    parts.append('<path d="M263.4 74H264.6L268 77.5V78H260V77.5Z M260 80H268V80.5L264.6 84H263.4L260 80.5Z" fill="#012363"/>')
    parts.append('<path d="M263.55 75H264.45L266.45 77H261.55Z" fill="url(#tbPill)"/>'
                 '<path d="M261.55 81H266.45L264.45 83H263.55Z" fill="url(#tbPill)"/>')

    if preview:
        parts.append('</g>')
    return "".join(parts)


def build_pledit_svg():
    parts = []
    # Active (y=0..20) & Inactive (y=21..41) Playlist Titlebars:
    # Left cap (0,y,25,20), Title center (26,y,100,20), Tile (127,y,25,20), Right cap (153,y,25,20)
    for y, act in [(0, True), (21, False)]:
        pgrad = "url(#tbPill)" if act else "url(#tbPillDim)"
        # Left cap (0..25)
        parts.append(draw_playlist_title_chrome(0, y, 25, act, left=True))
        parts.append(draw_tile_pill(5, y, 20, pgrad, round_l=True, round_r=False))

        # Title center (26..126, w=100)
        parts.append(draw_playlist_title_chrome(26, y, 100, act))
        parts.append(draw_tile_pill(26, y, 18, pgrad, round_l=False, round_r=True))
        parts.append(draw_tile_pill(108, y, 18, pgrad, round_l=True, round_r=False))
        parts.append(draw_title_text(76, y, "PLAYLIST", act))

        # Top fill tile (127..152, w=25)
        parts.append(draw_playlist_title_chrome(127, y, 25, act))
        parts.append(draw_tile_pill(127, y, 25, pgrad, round_l=False, round_r=False))

        # Top right cap (153..178, w=25)
        parts.append(draw_playlist_title_chrome(153, y, 25, act, right=True))
        parts.append(draw_tile_pill(153, y, 3, pgrad, round_l=False, round_r=True))
        parts.append(draw_titlebar_btn(157, y + 3, "shade", inactive=not act))
        parts.append(draw_titlebar_btn(167, y + 3, "close", inactive=not act))

    # Bottom repeating tile (179,0,25,38) & wide-playlist vis box (205,0,75,38)
    parts.append(deck_panel(179, 0, 25))
    parts.append(deck_panel(205, 0, 75))

    # Side borders (y=42..71): Left border (0,42,12,29), Right border+track (31,42,20,29)
    parts.append(draw_playlist_side(0, 42, 29))
    parts.append(draw_playlist_side(31, 42, 29, right=True))

    # Pressed close (52,42,9,9), pressed shade (62,42,9,9), pressed unshade (150,42,9,9)
    parts.append(draw_titlebar_btn(52, 42, "close", pressed=True))
    parts.append(draw_titlebar_btn(62, 42, "shade", pressed=True))
    parts.append(draw_titlebar_btn(150, 42, "unshade", pressed=True))

    # Vertical scrollbar thumb normal (52,53,8,18) & pressed (61,53,8,18)
    parts.append(draw_playlist_scroll_thumb(52, 53))
    parts.append(draw_playlist_scroll_thumb(61, 53, pressed=True))

    # Only the two right caps have states. 72,57 is the repeating middle of the LCD.
    for sx, sy, width in [(72, 42, 25), (72, 57, 25), (99, 42, 50), (99, 57, 50)]:
        parts.append(f'<rect x="{sx}" y="{sy}" width="{width}" height="14" fill="url(#tbActive)"/>')
        parts.append(hline(sx, sy, width, "#060b16"))
        parts.append(hline(sx, sy+1, width, "#9ba3b5"))
        parts.append(hline(sx, sy+13, width, "#060b16"))
    parts.append(shade_display(73, 42, 24, True, False))
    parts.append(shade_display(72, 57, 25, False, False))
    parts.append(vline(72, 42, 14, "#060b16"))
    for sy, act in [(42, True), (57, False)]:
        parts.append(shade_display(99, sy, 27, False, True))
        parts.append(vline(148, sy, 14, "#060b16"))
        parts.append(draw_titlebar_btn(128, sy + 2.5, "unshade", inactive=not act))
        parts.append(draw_titlebar_btn(138, sy + 2.5, "close", inactive=not act))

    parts.append(draw_playlist_deck())

    for x, strip, labels, order in [
        (0, 48, ("url", "dir", "file"), (0, 1, 2)),
        (54, 100, ("all", "crop", "sel", "misc"), (3, 0, 1, 2)),
        (104, 150, ("inv", "zero", "all"), (0, 1, 2)),
        (154, 200, ("sort", "info", "opts"), (0, 1, 2)),
        (204, 250, ("new", "save", "load"), (0, 1, 2)),
    ]:
        parts.append(draw_pl_menu_col(x, strip, labels, order))

    return svg_wrap(280, 186, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 16. GEN.PNG (194x109) — Exact 26 A..Z Letter Ranges
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Generic frames share a 6 pt rail and a 9 pt lower bevel.
GEN_BAND = "#7f8795"


def frame_side(x, y, h, *, right=False, inner=GEN_BAND, browser=False):
    w = 8 if right else 11
    edge = x+w if right else x
    lip = vline(x+8, y, h, "#adb1b8", 3) if browser and not right else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{inner}"/>{lip}'
            f'<g transform="translate({edge} {y}) scale({-1 if right else 1} 1)">'
            + vline(0, 0, h, "#060b16")
            + f'<rect x="1" y="0" width="4" height="{h}" fill="url(#outerRail)"/>'
            + vline(5, 0, h, "#0f151e") + '</g>')


def lower_trim(x, y, w, *, left, right, rail_top):
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="9" fill="url(#lowerTrim)"/>',
             hline(x, y+8, w, "#060b13")]
    parts.append(hline(x+int(left), y+6, w-int(left or right), "#89919f", .9))
    if left or right:
        parts.append(f'<g transform="translate({x+w if right else x} {rail_top}) scale({-1 if right else 1} 1)">')
        parts.append(vline(0, 0, y+9-rail_top, "#060b16"))
        parts.append(f'<path d="M1 0H3V{y+6-rail_top}L1 {y+7-rail_top}Z" fill="url(#lowerRail)"/>')
        parts.append('</g>')
    return "".join(parts)


def gen_bottom(x, y, w, *, left=False, right=False):
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="5" fill="{GEN_BAND}"/>',
             lower_trim(x, y+5, w, left=left, right=right, rail_top=y+1),
             hline(x+5*left, y+4, w-5*(left+right), "#0f151e"),
             hline(x+3*left, y+5, w-3*(left+right), "#9da4b1")]
    if left or right:
        # The two-tone lower rail continues up to the joint below the side tile.
        parts.append(f'<g transform="translate({x+w if right else x} {y}) scale({-1 if right else 1} 1)">'
                     '<rect width="6" height="1" fill="#060b16"/>'
                     '<path d="M3 1H5V4.5L4 6H3Z" fill="url(#lowerTrim)"/>'
                     '<path d="M4 1H5V4Q5 5 6 5V6H4Z" fill="#a8afbc"/>'
                     '<path d="M5 1H6V4H7V5H6Q5 5 5 4Z" fill="#0f151e"/></g>')
    return "".join(parts)


def build_gen_svg():
    # Leave the pressed close cell transparent so its antialiased edge never picks up the cyan key.
    parts = [hline(0, y, 194, "#00c6ff", height) for y, height in [(0, 42), (51, 37), (95, 1), (103, 6)]]
    parts.extend([hline(0, 42, 148, "#00c6ff", 9), hline(157, 42, 37, "#00c6ff", 9)])
    # Active (y=0..20) & Inactive (y=21..41) Generic Titlebar tiles:
    # Left(0,25), LeftFill(26,25), Center(52,25), RightFill(78,25), Spacer(104,25), Right(130,25)
    for y, act in [(0, True), (21, False)]:
        pgrad = "url(#tbPill)" if act else "url(#tbPillDim)"
        for tx in [0, 26, 52, 78, 104, 130]:
            parts.append(draw_20px_tb_strip(tx, y, 25, active=act, border_l=(tx == 0), border_r=(tx == 130)))
        parts.append(draw_tile_pill(6, y, 19, pgrad, round_l=True))
        parts.append(draw_tile_pill(26, y, 25, pgrad, round_l=False, round_r=False))
        parts.append(draw_tile_pill(78, y, 25, pgrad, round_l=False, round_r=False))
        for edge, glint in [(50, 49.5), (78, 79)]:
            parts.append(vline(edge, y+6, 5, "#081022"))
            parts.append(vline(glint, y+7, 3, "#dfe5ee" if act else "#7d8ca8", .5, opacity=.65))
        parts.append(draw_tile_pill(104, y, 25, pgrad, round_l=False, round_r=False))
        parts.append(draw_tile_pill(130, y, 11, pgrad, round_l=False, round_r=True))
        parts.append(draw_titlebar_btn(144, y + 3, "close", inactive=not act))

    # Bottom bars: left (0,42,125,14), right (0,57,125,14), fill (127,72,25,14); spare grip cell (118,72,7,7)
    parts.append(gen_bottom(0, 42, 125, left=True))
    parts.append(gen_bottom(0, 57, 125, right=True))
    parts.append(gen_bottom(127, 72, 25))
    parts.append(f'<rect x="118" y="72" width="7" height="7" fill="{GEN_BAND}"/>')
    # Sides: left (127,42,11,29), right (139,42,8,29), left end (158,42,11,24), right end (170,42,8,24)
    parts.append(frame_side(127, 42, 29))
    parts.append(frame_side(139, 42, 29, right=True))
    parts.append(frame_side(158, 42, 24))
    parts.append(frame_side(170, 42, 24, right=True))
    # Pressed close (148, 42, 9, 9)
    parts.append(draw_titlebar_btn(148, 42, "close", pressed=True))

    # Use opaque blue separators so MacAmp's cyan keying leaves them distinct from transparent cells.
    delimiter = "#526987"
    for row_y, act in [(88, True), (96, False)]:
        x = 0
        for ch, width in GEN_FACE_WIDTHS.items():
            cell = ceil(width + .75)  # Quarter-point shadow and at least half a point between letters.
            parts.append(vline(x, row_y, 7, delimiter))
            parts.append(title_letter(ch, x+1, row_y, act, cell))
            x += cell + 1
        assert x == 193
        parts.append(vline(x, row_y, 7, delimiter))

    return svg_wrap(194, 109, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 17. GENEX.PNG (130x75) — Exact 22 Palette Swatches at (48 + i*2, 0)
# ---------------------------------------------------------------------------

def dialog_cap(x, y, w, h, pressed, *, vertical=False):
    # GENEX stretches the centre of a button and two short bands on either side of a thumb.
    d = int(pressed)
    left, top = x+1+d, y+1+d
    width, height = w-2-d, h-2-d
    face = "genDown" if pressed else "genFace"
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#090b10"/>']
    if pressed:
        parts.append(f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" fill="#363c47"/>')
    if vertical:
        parts.append(f'<rect x="{left}" y="{top}" width="{width}" height="{height}" fill="{"#bac0cc" if pressed else "#c5cad4"}"/>')
        parts.append(hline(left, top, width, "#e4e5ea" if pressed else "#eef0f5", .82))
    else:
        parts.append(f'<rect x="{left}" y="{top}" width="{width}" height="{height}" fill="url(#{face})"/>')
    parts.append(vline(left, top, height, "#414958", .94, opacity=.42))
    parts.append(vline(left+.94, top+.75, height-1.5, "#ffffff", .64, opacity=.45))
    parts.append(vline(x+w-2.72, top, height, "#3a404e", .78, opacity=.16))
    parts.append(vline(x+w-1.94, top, height, "#222c3b", .94, opacity=.44 if pressed else .51))
    return "".join(parts)


def build_genex_svg():
    parts = [dialog_cap(0, 0, 47, 15, False), dialog_cap(0, 15, 47, 15, True)]
    for i, col in enumerate(GENEX_22_SWATCHES):
        parts.append(f'<rect x="{48 + i * 2}" y="0" width="2" height="2" fill="{col}"/>')
    parts.append('<rect x="111" y="0" width="2" height="2" fill="#00c6ff"/>')

    def socket(x, y, w, h, pressed, vertical=False):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#a8b0bf"/>')
        parts.append(hline(x, y, w-1, "#555d6b"))
        parts.append(vline(x, y, h-1, "#555d6b"))
        parts.append(dialog_cap(x+1, y+1, w-2, h-2, pressed, vertical=vertical))

    arrows = ["M6.5 5L10 9H3Z", "M6.5 9L3 5H10Z", "M5 6.5L9 3V10Z", "M9 6.5L5 10V3Z"]
    for d in [0, 1]:
        for i, path in enumerate(arrows):
            x, y = 28*d + 14*(i%2), 31 + 14*(i//2)
            socket(x, y, 14, 14, d)
            parts.append(f'<path d="{path}" transform="translate({x+d} {y+d})" fill="#06080e"/>')
        x, y = 56+14*d, 31+14*d
        socket(x, 31, 14, 28, d, vertical=True)
        socket(84, y, 28, 14, d)
        for i in (10, 13, 16):
            for offset, color in [(1, "#f5f6fa"), (0, "url(#genGroove)")]:
                parts.append(f'<rect x="{x+4+d}" y="{31+i+d+offset}" width="6" height="1" fill="{color}"/>')
            parts.append(vline(84+i+d-1, y+4+d, 6, "#f5f6fa"))
            parts.append(f'<rect x="{84+i+d}" y="{y+4+d}" width="1" height="6" fill="url(#genGrooveV)"/>')
    return svg_wrap(130, 75, "\n  ".join(parts), bg="#00c6ff")


# ---------------------------------------------------------------------------
# 18. MB.PNG (234x119) & 19. VIDEO.PNG (234x119)
# ---------------------------------------------------------------------------

def media_bar(x, y, w, *, left=False, right=False):
    parts = [deck_panel(x, y, w, left=left, right=right)]
    # The three slices share a cross-section, with curved ends only on the outer two.
    for inset, color in [(0, "url(#mediaRim)"), (1.85, "#171d29"), (2.75, "url(#mediaField)")]:
        a = x + (82+inset if left else 0)
        b = x+w - (16+inset if right else 0)
        d = open_pill_path(a, y+7+inset, b-a, 21-2*inset, 10.5-inset, left, right)
        parts.append(f'<path d="{d}" fill="{color}"/>')
    if left or right:
        cx, cy = (x+88.4 if left else x+w-22.4), y+14.3
        parts.append(f'<ellipse cx="{cx}" cy="{cy}" rx="2.55" ry="4.55" fill="url(#mainGlassGlint)" '
                     f'transform="rotate({28 if left else -28} {cx} {cy})" opacity=".85"/>')
    return "".join(parts)


def media_icons(x, y, video, pressed=False):
    # Local origin is the first 15x18 hit target in both strips.
    ink = "#36599e" if pressed else "#10131b"
    parts = [f'<g transform="translate({x} {y})">']
    parts.append(f'<g fill="{ink}">')
    if video:
        parts.append('<path d="M8.5 3L10 5H7Z M8.5 14L7 12H10Z M3 8.5L5 7V10Z M14 8.5L12 10V7Z '
                     'M8 6H9V7H8Z M8 8H9V9H8Z M8 10H9V11H8Z M6 8H7V9H6Z M10 8H11V9H10Z"/>')
        # The two scale labels share a five-row pixel x and a seven-row numeral.
        parts.append('<path d="M19 5H20V12H19V7H18V6H19Z M32 5H34V6H32Z M31 6H32V7H31Z '
                     'M34 6H35V8H34V9H33V10H32V11H35V12H31V10H32V9H33V8H34Z"/>')
        for dx in (22, 36):
            parts.append(f'<path transform="translate({dx} 7)" d="M0 0H1V1H0Z M4 0H5V1H4Z '
                         'M1 1H2V2H1Z M3 1H4V2H3Z M2 2H3V3H2Z M1 3H2V4H1Z M3 3H4V4H3Z '
                         'M0 4H1V5H0Z M4 4H5V5H4Z"/>')
        parts.append(f'<path d="M49.25 3.25L50.5 4.5 51.75 3.25" stroke="{ink}" fill="none" stroke-width="1"/>')
        parts.append('<path fill-rule="evenodd" d="M46 5H55L56 6V12L55 13H46L45 12V6Z M46 6H55V12H46Z '
                     'M47 7H53V11H47Z M48 8V10H49V9H50V8Z M54 7H55V8H54Z M54 9H55V10H54Z"/>')
    else:
        parts.append('<path d="M3 8.5L6 6V11Z M8 8.5L11 6V11Z M20 5L24 8.5 20 12Z M33 6H38V11H33Z"/>')
        # The arc joins the centre of the head, leaving a 1.3 pt shoulder on either side.
        parts.append('<path d="M47.38 10.17A3.5 3.5 0 1 1 53.03 10.57L54.03 11.41 50.59 12.68 51.27 9.09 '
                     'L52.27 9.93A2.5 2.5 0 1 0 48.23 9.64A0.5 0.5 0 0 1 47.38 10.17Z"/>')
    parts.append('</g>')
    parts.append(draw_triangle(68.5, 9, ink, down=video))
    parts.append('</g>')
    return "".join(parts)


def build_media_window_svg(title="BROWSER", is_video=False):
    parts = []
    for y, act in [(0, True), (21, False)]:
        pgrad = "url(#tbPill)" if act else "url(#tbPillDim)"
        for tx, tw in [(0, 25), (26, 100), (127, 25), (153, 25)]:
            parts.append(draw_20px_tb_strip(tx, y, tw, active=act, border_l=(tx == 0), border_r=(tx == 153)))
        parts.append(draw_tile_pill(6, y, 19, pgrad, round_l=True))
        parts.append(draw_tile_pill(26, y, 26 if is_video else 18, pgrad, round_r=True))
        end = 100 if is_video else 108
        parts.append(draw_tile_pill(end, y, 126-end, pgrad, round_l=True))
        parts.append(draw_tile_pill(127, y, 25, pgrad))
        parts.append(draw_tile_pill(153, y, 11, pgrad, round_r=True))
        parts.append(draw_title_text(76, y, title, act))
        parts.append(draw_titlebar_btn(167, y + 3, "close", inactive=not act))

    inner = "#000000" if is_video else GEN_BAND
    parts.append(frame_side(127, 42, 29, inner=inner, browser=not is_video))
    parts.append(frame_side(139, 42, 29, right=True, inner=inner))
    parts.append(draw_titlebar_btn(148, 42, "close", pressed=True))

    parts.append(media_bar(0, 42, 125, left=True))
    parts.append(media_bar(0, 81, 125, right=True))
    parts.append(media_bar(127, 81, 25))
    for inset, color in [(0, "url(#mediaRim)"), (1.85, "#171d29"), (2.75, "url(#mediaFace)")]:
        parts.append(f'<rect x="{5+inset}" y="{49+inset}" width="{68-2*inset}" height="{21-2*inset}" '
                     f'rx="{10.5-inset}" fill="{color}"/>')
    parts.append(f'<g transform="translate(77.5 60) scale(1 {-1 if is_video else 1})">'
                 '<path d="M-5-1Q0-6.1 5-1V2Q5 4.5 0 4.5Q-5 4.5-5 2Z" fill="#616a78" opacity=".32"/>'
                 '<path d="M-4.6 1.15L-1.3-2.45Q0-3.9 1.3-2.45L4.6 1.15Q5 3.6 0 3.84Q-5 3.6-4.6 1.15Z" fill="#4e5665" opacity=".48"/>'
                 '<path d="M-4.25 1.65L-.45-2.5Q0-3 .45-2.5L4.25 1.65Q4.7 2.8 3 2.8H-3Q-4.7 2.8-4.25 1.65Z" fill="#afb5c1"/></g>')
    parts.append(media_icons(9, 51, is_video))
    parts.append(media_icons(158, 42, is_video, pressed=True))

    return svg_wrap(234, 119, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 20. Full 3-Window Stacked Preview (275x348)
# ---------------------------------------------------------------------------

def build_preview_stack_svg():
    # Complete live 3-window stacked preview (MAIN + EQMAIN + PLEDIT) with true alpha=0 rounded corners!
    parts = []
    # --- 1. Main Window (y=0..116) ---
    main_inner = build_main_svg()
    main_body = main_inner.split("</defs>")[1].rsplit("</svg>", 1)[0]
    parts.append(f'<g transform="translate(0, 0)">{main_body}')
    parts.append(draw_titlebar_strip(0, 0, pill_l=(19, 88), pill_r=(169, 70), continued=True))

    # Live Clutterbar ticks + Play indicator + Time 03:21 + White Spectrum Analyzer
    parts.append(draw_clutter(10, 22))
    parts.append('<rect x="24.2" y="28.6" width="2.4" height="2.8" rx="0.4" fill="#ffffff"/>')
    parts.append('<path d="M 29.2,29.5 L 33.6,32.5 L 29.2,35.5 Z" fill="#ffffff"/>')
    for dx, dch in [(48, "0"), (60, "3"), (78, "2"), (90, "1")]:
        parts.append(draw_7seg_digit(dx, 26, dch))
    heights = [11, 10, 8, 13, 12, 13, 13, 9, 5, 3, 5, 4, 2, 3, 2, 4, 3, 2, 1]
    for i, bh in enumerate(heights):
        bx = 24 + i * 4
        for by in range(0, bh, 2):
            parts.append(f'<rect x="{bx}" y="{58 - by}" width="3" height="1.2" fill="#ffffff"/>')
    parts.append('<text x="111" y="34" font-family="Helvetica Neue, Arial, sans-serif" font-size="6.5" font-weight="700" fill="#ffffff">4. Eagles - Lyin\' Eyes (6:22)</text>')
    parts.append('<text x="112" y="49" font-family="Helvetica Neue, Arial, sans-serif" font-size="6.4" font-weight="700" fill="#ffffff">169</text>')
    parts.append('<text x="156" y="49" font-family="Helvetica Neue, Arial, sans-serif" font-size="6.4" font-weight="700" fill="#ffffff">44</text>')
    parts.append(draw_audio_mode_label(217, 45, "MONO", False))
    parts.append(draw_audio_mode_label(241, 45, "STEREO", True))

    # Volume blue fill + Volume & Balance thumbs + Active blue EQ/PL pills + Seekbar thumb
    parts.append(draw_shelf_track(108.5, 61.19, 62, .62))
    parts.append(draw_shelf_track(178, 61.19, 36))
    parts.append(draw_slider_thumb(145, 59.75, 14, 8))
    parts.append(draw_slider_thumb(189, 59.75, 14, 8))
    parts.append(draw_window_toggle(219, 58, "EQ", on=True))
    parts.append(draw_window_toggle(242, 58, "PL", on=True))
    parts.append(draw_seek_track(16, 72))
    parts.append(draw_slider_thumb(131, 73, 29, 9))

    parts.extend(draw_cbutton(kind, preview=True) for kind in TRANSPORT)
    parts.append(draw_order_toggle(164, 89, "shuffle", on=True))
    parts.append(draw_order_toggle(210, 89, "repeat", on=True))
    parts.append('</g>')

    # --- 2. Equalizer Window (y=116..232) — ONLY the 275x116 body, ZERO clipPath! ---
    eq_body_str = "\n  ".join(build_eqmain_body_parts([64, 59, 51, 58, 70, 68, 63, 59, 54, 49, 47]))
    parts.append(f'<g transform="translate(0, 116)">{eq_body_str}{eq_graph_grid_svg(86, 17)}{draw_eq_titlebar(0)}</g>')

    # --- 3. Playlist Window (y=232..348, 275x116) ---
    parts.append('<g transform="translate(0, 232)">')
    parts.append(draw_playlist_title_chrome(0, 0, 275, True, left=True, right=True))
    parts.append(draw_tile_pill(5, 0, 101, "url(#tbPill)", round_l=True, round_r=True))
    parts.append(draw_tile_pill(170, 0, 83, "url(#tbPill)", round_l=True, round_r=True))
    parts.append(draw_title_text(138, 0, "PLAYLIST", True))
    parts.append(draw_titlebar_btn(254, 3, "shade"))
    parts.append(draw_titlebar_btn(264, 3, "close"))
    parts.append('<rect x="12" y="20" width="243" height="58" fill="#1c3d7d"/>')
    parts.append(draw_playlist_side(0, 20, 58))
    parts.append(draw_playlist_side(255, 20, 58, right=True))
    parts.append(draw_playlist_scroll_thumb(260, 26))
    tracks = [
        ("1. Eagles - Hotel California", "6:30", False, False),
        ("2. Eagles - New Kid in Town", "5:04", False, False),
        ("3. Eagles - Life in the Fast Lane", "4:46", True, False),
        ("4. Eagles - Lyin' Eyes", "6:22", False, True),
        ("5. Eagles - Take It Easy", "3:31", False, False),
    ]
    for idx, (name, dur, sel, cur) in enumerate(tracks):
        ty = 23 + idx * 10.5
        if sel:
            parts.append(f'<rect x="12" y="{ty - 1}" width="243" height="10" fill="#6788c9"/>')
        col = "#bbd2ff" if cur else "#ffffff"
        parts.append(f'<text x="15" y="{ty + 7}" font-family="Helvetica Neue, Arial, sans-serif" font-size="6.8" fill="{col}">{name}</text>')
        parts.append(f'<text x="254" y="{ty + 7}" text-anchor="end" font-family="Helvetica Neue, Arial, sans-serif" font-size="6.8" fill="{col}">{dur}</text>')

    parts.append('<g transform="translate(0 6)">' + draw_playlist_deck(preview=True) + '</g>')
    parts.append('<text x="177.5" y="94.0" text-anchor="middle" font-family="Helvetica Neue, Arial, sans-serif" font-size="6.4" font-weight="700" fill="#ffffff">03:21 / 26:13</text>')
    parts.append('</g>')

    return svg_wrap(275, 348, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# Main FigCraft Pipeline
# ---------------------------------------------------------------------------

def build_sheets(decoded):
    return [
        # Col 1: Full Preview
        ("01. PREVIEW_FULL_STACK_HD (275x348)", None, build_preview_stack_svg(), 0, 0),
        # Col 2: Main window sheets
        ("MAIN", "MAIN", build_main_svg(), 320, 0),
        ("TITLEBAR", "TITLEBAR", build_titlebar_svg(), 320, 145),
        ("POSBAR", "POSBAR", build_posbar_svg(), 320, 260),
        ("CBUTTONS", "CBUTTONS", build_cbuttons_svg(), 320, 295),
        ("SHUFREP", "SHUFREP", build_shufrep_svg(), 480, 295),
        ("MONOSTER", "MONOSTER", build_monoster_svg(), 320, 355),
        ("PLAYPAUS", "PLAYPAUS", build_playpaus_svg(), 395, 355),
        ("NUMBERS", "NUMBERS", build_numbers_svg(False), 320, 405),
        ("NUMS_EX", "NUMS_EX", build_numbers_svg(True), 440, 405),
        ("TEXT", "TEXT", build_text_svg(decoded), 320, 445),
        # Col 3: Equalizer
        ("EQMAIN", "EQMAIN", build_eqmain_svg(), 700, 0),
        ("EQ_EX", "EQ_EX", build_eq_ex_svg(), 700, 345),
        # Col 4: Playlist & Generic
        ("PLEDIT", "PLEDIT", build_pledit_svg(), 1015, 0),
        ("GEN", "GEN", build_gen_svg(), 1015, 215),
        ("GENEX", "GENEX", build_genex_svg(), 1015, 355),
        # Col 5: Browser & Video
        ("MB", "MB", build_media_window_svg("BROWSER", is_video=False), 1335, 0),
        ("VIDEO", "VIDEO", build_media_window_svg("VIDEO", is_video=True), 1335, 150),
        # Col 6: Sliders
        ("VOLUME", "VOLUME", build_volume_svg(), 1605, 0),
        ("BALANCE", "BALANCE", build_balance_svg(), 1700, 0),
    ]
