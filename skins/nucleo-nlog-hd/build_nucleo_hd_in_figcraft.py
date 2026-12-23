#!/usr/bin/env python3
"""Editable Remaster HD artwork for Nucleo NLog."""
import math
import random

from PIL import Image

FONT_COND = "DIN Condensed, Arial Narrow, Helvetica Neue, sans-serif"
FONT_WIDE = "Avenir Next, Helvetica Neue, Arial, sans-serif"


EQ_SLOT_CENTER = 5.5
EQ_GRAPH_19_COLORS = ["#af9462", "#a98e5d"] + ["#a28757"] * 10 + [
    "#ac9161", "#bb9f70", "#cdb382", "#e4c999", "#d5ba8a", "#f5daaa", "#765b2b",
]


def hline(x, y, w, stroke, sw=1.0, opacity=1.0):
    op = f' opacity="{opacity}"' if opacity < 1.0 else ""
    return f'<line x1="{x:.2f}" y1="{y + sw/2:.2f}" x2="{x + w:.2f}" y2="{y + sw/2:.2f}" stroke="{stroke}" stroke-width="{sw}"{op}/>'


def vline(x, y, h, stroke, sw=1.0, opacity=1.0):
    op = f' opacity="{opacity}"' if opacity < 1.0 else ""
    return f'<line x1="{x + sw/2:.2f}" y1="{y:.2f}" x2="{x + sw/2:.2f}" y2="{y + h:.2f}" stroke="{stroke}" stroke-width="{sw}"{op}/>'


def build_defs():
    return """
  <defs>
    <!-- Warm champagne titanium-aluminum brushed chassis -->
    <linearGradient id="metalDeck" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#c6c0b6"/>
      <stop offset="12%" stop-color="#bfb9af"/>
      <stop offset="48%" stop-color="#b9b3a8"/>
      <stop offset="82%" stop-color="#a69f94"/>
      <stop offset="94%" stop-color="#8b8479"/>
      <stop offset="100%" stop-color="#6e675d"/>
    </linearGradient>

    <!-- EQ face meets the same lower lip as the player. -->
    <linearGradient id="brushedDeckMetal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#bfb9ae"/>
      <stop offset="48%" stop-color="#bbb5aa"/>
      <stop offset="76%" stop-color="#b4aea3"/>
      <stop offset="88%" stop-color="#9c958a"/>
      <stop offset="96%" stop-color="#7f786d"/>
      <stop offset="99.65%" stop-color="#544c43"/>
      <stop offset="100%" stop-color="#494238"/>
    </linearGradient>
    <linearGradient id="eqSlotMetal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#bbb5aa"/>
      <stop offset="72%" stop-color="#bab4a9"/>
      <stop offset="100%" stop-color="#aba499"/>
    </linearGradient>

    <linearGradient id="eqDeckLipLight">
      <stop offset="0%" stop-color="#fff8ea" stop-opacity="0"/>
      <stop offset="5%" stop-color="#fff8ea" stop-opacity=".6"/>
      <stop offset="16%" stop-color="#fff8ea"/>
      <stop offset="89%" stop-color="#fff8ea" stop-opacity=".8"/>
      <stop offset="100%" stop-color="#fff8ea" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="boostPocketShade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#70695c" stop-opacity=".36"/>
      <stop offset="35%" stop-color="#a69e90" stop-opacity=".56"/>
      <stop offset="100%" stop-color="#eae5dc" stop-opacity=".88"/>
    </linearGradient>
    <linearGradient id="dampPocketGlow" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4b453a" stop-opacity=".72"/>
      <stop offset="50%" stop-color="#736c60" stop-opacity=".30"/>
      <stop offset="100%" stop-color="#bab2a3" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="foldLight" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#e7dfce"/>
      <stop offset="24%" stop-color="#d5cec1"/>
      <stop offset="49%" stop-color="#fcfaf5"/>
      <stop offset="70%" stop-color="#fffef9"/>
      <stop offset="100%" stop-color="#e5dccb"/>
    </linearGradient>
    <linearGradient id="foldShade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#756d62"/>
      <stop offset="24%" stop-color="#423a30"/>
      <stop offset="51%" stop-color="#50493e"/>
      <stop offset="76%" stop-color="#544d42"/>
      <stop offset="100%" stop-color="#665f56"/>
    </linearGradient>

    <!-- Soft sculpted aluminum plate (transport bay / BOOST-DAMP / MB plate) -->
    <linearGradient id="plateGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#d2ccc2"/>
      <stop offset="35%" stop-color="#c4beb4"/>
      <stop offset="80%" stop-color="#b7b1a6"/>
      <stop offset="100%" stop-color="#a49d92"/>
    </linearGradient>

    <!-- Warm amber vintage analog glass display -->
    <linearGradient id="amberGlass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#7c5b22"/>
      <stop offset="6%" stop-color="#cca75c"/>
      <stop offset="18%" stop-color="#f5dba8"/>
      <stop offset="88%" stop-color="#f3d7a3"/>
      <stop offset="100%" stop-color="#e5c58b"/>
    </linearGradient>

    <!-- Deep 3D recessed shadow box walls for amber glass (top, left, right, bottom subtle bevel) -->
    <linearGradient id="tbShadow" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#5d4115" stop-opacity="0.90"/>
      <stop offset="28%" stop-color="#9e7834" stop-opacity="0.62"/>
      <stop offset="64%" stop-color="#dfb96d" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#f3d7a3" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glassWallL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#684a1b" stop-opacity="0.72"/>
      <stop offset="40%" stop-color="#a58040" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#f3d7a3" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glassWallR" x1="1" y1="0" x2="0" y2="0">
      <stop offset="0%" stop-color="#7a5924" stop-opacity="0.58"/>
      <stop offset="45%" stop-color="#b69150" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#f3d7a3" stop-opacity="0"/>
    </linearGradient>

    <!-- Rich warm incandescent bulb wash spilling gently down into the amber glass -->
    <radialGradient id="bulbGlow" cx="50%" cy="42%" r="50%">
      <stop offset="0%" stop-color="#fffff8" stop-opacity="0.98"/>
      <stop offset="24%" stop-color="#fff496" stop-opacity="0.86"/>
      <stop offset="52%" stop-color="#fae06e" stop-opacity="0.46"/>
      <stop offset="78%" stop-color="#f4d78e" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#f3d7a3" stop-opacity="0"/>
    </radialGradient>

    <!-- Softer warm bulb glow for inactive titlebars & VU meter interior -->
    <linearGradient id="modeNeedle" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="38%" stop-color="#fffdf1"/>
      <stop offset="74%" stop-color="#c7a57c"/>
      <stop offset="100%" stop-color="#6b4b27"/>
    </linearGradient>
    <radialGradient id="bulbGlowSoft" cx="50%" cy="45%" r="50%">
      <stop offset="0%" stop-color="#fffff2" stop-opacity="0.82"/>
      <stop offset="32%" stop-color="#ffef9c" stop-opacity="0.54"/>
      <stop offset="68%" stop-color="#f3d7a3" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#f3d7a3" stop-opacity="0"/>
    </radialGradient>

    <!-- Satin brushed-champagne spherical dome (broad natural metallic sheen — NO cartoon white dot!) -->
    <radialGradient id="sphereUp" cx="36%" cy="32%" r="68%">
      <stop offset="0%" stop-color="#fbf9f4"/>
      <stop offset="28%" stop-color="#ebe6dd"/>
      <stop offset="62%" stop-color="#c2bbb0"/>
      <stop offset="88%" stop-color="#867f73"/>
      <stop offset="100%" stop-color="#524c43"/>
    </radialGradient>

    <!-- Satin metallic spherical dome (active / slightly depressed — still luminous satin metal!) -->
    <radialGradient id="sphereDown" cx="38%" cy="34%" r="68%">
      <stop offset="0%" stop-color="#f2ede4"/>
      <stop offset="32%" stop-color="#dad4c9"/>
      <stop offset="68%" stop-color="#ada69a"/>
      <stop offset="92%" stop-color="#726b60"/>
      <stop offset="100%" stop-color="#464037"/>
    </radialGradient>

    <radialGradient id="recessedSteel" cx="47%" cy="60%" r="64%">
      <stop offset="0%" stop-color="#d2cbbd"/>
      <stop offset="40%" stop-color="#afa89d"/>
      <stop offset="68%" stop-color="#847c70"/>
      <stop offset="95%" stop-color="#494239"/>
      <stop offset="100%" stop-color="#342e26"/>
    </radialGradient>

    <!-- True machined concave crater bowl: outer rim matches plate (#c0bab0) so ZERO hard circular cutout edge! -->
    <linearGradient id="bowlBevelDiag" x1="0.06" y1="0.06" x2="0.94" y2="0.94">
      <stop offset="0%" stop-color="#beb8ad"/>
      <stop offset="14%" stop-color="#6e675c"/>
      <stop offset="28%" stop-color="#524b41"/>
      <stop offset="48%" stop-color="#a8a296"/>
      <stop offset="72%" stop-color="#e5e0d6"/>
      <stop offset="86%" stop-color="#faf7f0"/>
      <stop offset="100%" stop-color="#c2bcb1"/>
    </linearGradient>
    <radialGradient id="bowlCenterFloor" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#bab4a9" stop-opacity="0.95"/>
      <stop offset="55%" stop-color="#b8b2a7" stop-opacity="0.65"/>
      <stop offset="85%" stop-color="#b8b2a7" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#b8b2a7" stop-opacity="0"/>
    </radialGradient>

    <!-- Single machined metallic micro-screw head (bright top-left highlight, zero dark porthole ring!) -->
    <radialGradient id="rivetHead" cx="28%" cy="26%" r="74%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="38%" stop-color="#ebe7df"/>
      <stop offset="75%" stop-color="#a8a196"/>
      <stop offset="100%" stop-color="#686156"/>
    </radialGradient>

    <!-- Flush speaker medallion: smooth curved pearl highlight fading gently into warm brushed olive-taupe -->
    <linearGradient id="boostPlateBevel" x1="0" y1="0" x2=".32" y2="1">
      <stop offset="0%" stop-color="#fff8e8"/>
      <stop offset="20%" stop-color="#e8ded0"/>
      <stop offset="48%" stop-color="#bdb09d"/>
      <stop offset="74%" stop-color="#847869"/>
      <stop offset="100%" stop-color="#574c3e"/>
    </linearGradient>
    <linearGradient id="boostPlateFace" x1="0" y1="0" x2=".15" y2="1">
      <stop offset="0%" stop-color="#d5cbbb"/>
      <stop offset="19%" stop-color="#c2b8a8"/>
      <stop offset="63%" stop-color="#b9b09f"/>
      <stop offset="100%" stop-color="#aaa08e"/>
    </linearGradient>
    <radialGradient id="ejectWellShade">
      <stop offset="0%" stop-color="#332b21" stop-opacity=".72"/>
      <stop offset="52%" stop-color="#4a4032" stop-opacity=".46"/>
      <stop offset="79%" stop-color="#615549" stop-opacity=".17"/>
      <stop offset="100%" stop-color="#615549" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="ejectWellLight">
      <stop offset="0%" stop-color="#fff8e8" stop-opacity=".88"/>
      <stop offset="53%" stop-color="#fff8e8" stop-opacity=".52"/>
      <stop offset="79%" stop-color="#f8eeda" stop-opacity=".20"/>
      <stop offset="100%" stop-color="#f8eeda" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ejectRecessEdge" x1="0" y1="0" x2=".18" y2="1">
      <stop offset="0%" stop-color="#332a20" stop-opacity=".88"/>
      <stop offset="29%" stop-color="#524637" stop-opacity=".52"/>
      <stop offset="55%" stop-color="#80725f" stop-opacity=".14"/>
      <stop offset="77%" stop-color="#ded3c0" stop-opacity=".5"/>
      <stop offset="100%" stop-color="#fff7e8" stop-opacity=".92"/>
    </linearGradient>
    <radialGradient id="speakerCastShadow">
      <stop offset="69%" stop-color="#382e22" stop-opacity=".48"/>
      <stop offset="91%" stop-color="#382e22" stop-opacity=".24"/>
      <stop offset="100%" stop-color="#382e22" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="speakerOuterBevel" x1="0" y1="0" x2=".13" y2="1">
      <stop offset="0%" stop-color="#f8efe0"/>
      <stop offset="37%" stop-color="#e1d3bc"/>
      <stop offset="72%" stop-color="#857662"/>
      <stop offset="100%" stop-color="#514637"/>
    </linearGradient>
    <linearGradient id="speakerCutBevel" x1="0" y1="0" x2=".2" y2="1">
      <stop offset="0%" stop-color="#655848"/>
      <stop offset="28%" stop-color="#988a75"/>
      <stop offset="56%" stop-color="#ebe1ce"/>
      <stop offset="100%" stop-color="#fcf0d9"/>
    </linearGradient>
    <linearGradient id="speakerDisc" x1="0" y1="0" x2=".24" y2="1">
      <stop offset="0%" stop-color="#aba396"/>
      <stop offset="22%" stop-color="#d7d1c6"/>
      <stop offset="41%" stop-color="#f4efe4"/>
      <stop offset="58%" stop-color="#c3baab"/>
      <stop offset="77%" stop-color="#8f8576"/>
      <stop offset="91%" stop-color="#a29786"/>
      <stop offset="100%" stop-color="#655c4f"/>
    </linearGradient>
    <radialGradient id="speakerMeshShade">
      <stop offset="48%" stop-color="#120f0d" stop-opacity="0"/>
      <stop offset="78%" stop-color="#120f0d" stop-opacity=".12"/>
      <stop offset="100%" stop-color="#120f0d" stop-opacity=".83"/>
    </radialGradient>
    <linearGradient id="speakerRimSteel" x1="0" y1="0" x2=".12" y2="1">
      <stop offset="0%" stop-color="#77736d"/>
      <stop offset="15%" stop-color="#b6b3ae"/>
      <stop offset="23%" stop-color="#fdfcf9"/>
      <stop offset="29%" stop-color="#cfceca"/>
      <stop offset="47%" stop-color="#ffffff"/>
      <stop offset="53%" stop-color="#f5f4ef"/>
      <stop offset="60%" stop-color="#656361"/>
      <stop offset="70%" stop-color="#918e89"/>
      <stop offset="84%" stop-color="#dedcd6"/>
      <stop offset="91%" stop-color="#99958f"/>
      <stop offset="100%" stop-color="#696661"/>
    </linearGradient>
    <linearGradient id="speakerBridgeSteel" x1="0" y1="0" x2=".22" y2="1">
      <stop offset="0%" stop-color="#95918b"/>
      <stop offset="21%" stop-color="#efedea"/>
      <stop offset="31%" stop-color="#c0bfba"/>
      <stop offset="46%" stop-color="#ffffff"/>
      <stop offset="53%" stop-color="#faf9f4"/>
      <stop offset="61%" stop-color="#807d79"/>
      <stop offset="81%" stop-color="#c9c7c0"/>
      <stop offset="100%" stop-color="#706e67"/>
    </linearGradient>
    <linearGradient id="speakerRimEdge" x1="0" y1="0" x2=".25" y2="1">
      <stop offset="0%" stop-color="#fffdfa"/>
      <stop offset="49%" stop-color="#cfcac4"/>
      <stop offset="100%" stop-color="#655f56"/>
    </linearGradient>
    <radialGradient id="speakerCavity" cx="43%" cy="65%" r="68%">
      <stop offset="0%" stop-color="#61584c"/>
      <stop offset="45%" stop-color="#403930"/>
      <stop offset="83%" stop-color="#221d17"/>
      <stop offset="100%" stop-color="#0f0c09"/>
    </radialGradient>

    <!-- Recessed mechanical toggle switch cavity (deep left/top black void + subtly lit inner floor) -->
    <linearGradient id="switchCavity" x1="0" y1="0" x2="1" y2="0.4">
      <stop offset="0%" stop-color="#050403"/>
      <stop offset="45%" stop-color="#221e19"/>
      <stop offset="85%" stop-color="#3a342b"/>
      <stop offset="100%" stop-color="#2b261f"/>
    </linearGradient>

    <!-- Soft feathered outer bevel halo for flush speaker medallion -->
    <radialGradient id="speakerHalo" cx="50%" cy="50%" r="50%">
      <stop offset="68%" stop-color="#8b8476" stop-opacity="0"/>
      <stop offset="88%" stop-color="#5a5348" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#9e978c" stop-opacity="0"/>
    </radialGradient>

    <!-- Rotary 3D Hi-Fi knob (VOLUME / BALANCE) -->
    <linearGradient id="rotaryConsoleMetal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f1eee6"/>
      <stop offset="14%" stop-color="#cfc9be"/>
      <stop offset="56%" stop-color="#bcb6ac"/>
      <stop offset="84%" stop-color="#b5afa4"/>
      <stop offset="100%" stop-color="#bfb9ae"/>
    </linearGradient>
    <linearGradient id="mainGlassMetalLip" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f9f5ec"/>
      <stop offset="48%" stop-color="#d1c9bc"/>
      <stop offset="83%" stop-color="#eee8dc"/>
      <stop offset="100%" stop-color="#fffaf1"/>
    </linearGradient>
    <linearGradient id="transportEngraving" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#110f0d"/>
      <stop offset="38%" stop-color="#211c17"/>
      <stop offset="100%" stop-color="#50483b"/>
    </linearGradient>
    <linearGradient id="transportPlateSteel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#d7d2c8"/>
      <stop offset="23%" stop-color="#c9c4b9"/>
      <stop offset="62%" stop-color="#bbb5aa"/>
      <stop offset="100%" stop-color="#a59d90"/>
    </linearGradient>
    <linearGradient id="transportPlateEdge" x1="0" y1="0" x2=".22" y2="1">
      <stop offset="0%" stop-color="#fffdf8"/>
      <stop offset="38%" stop-color="#dfd9ce"/>
      <stop offset="73%" stop-color="#938b7f"/>
      <stop offset="100%" stop-color="#665e51"/>
    </linearGradient>
    <radialGradient id="buttonSteel" cx="29%" cy="24%" r="82%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="27%" stop-color="#f8f7f4"/>
      <stop offset="58%" stop-color="#cac5bc"/>
      <stop offset="81%" stop-color="#918a7e"/>
      <stop offset="100%" stop-color="#4b443a"/>
    </radialGradient>
    <radialGradient id="rotarySteelFace" cx="32%" cy="25%" r="84%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="24%" stop-color="#f3f1ed"/>
      <stop offset="60%" stop-color="#c2bfb9"/>
      <stop offset="88%" stop-color="#928f88"/>
      <stop offset="100%" stop-color="#a6a29a"/>
    </radialGradient>
    <linearGradient id="knobBody" x1="0.16" y1="0.12" x2="0.86" y2="0.88">
      <stop offset="0%" stop-color="#faf8f4"/>
      <stop offset="38%" stop-color="#dcd7ce"/>
      <stop offset="76%" stop-color="#a8a196"/>
      <stop offset="100%" stop-color="#736c61"/>
    </linearGradient>

    <!-- Recessed dark mechanical slide-switch cavity (SHUFFLE / REPEAT) -->
    <linearGradient id="switchSlot" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#14110e"/>
      <stop offset="65%" stop-color="#29241f"/>
      <stop offset="100%" stop-color="#4b443b"/>
    </linearGradient>

    <linearGradient id="pillWell" x1="0" y1="0" x2=".14" y2="1">
      <stop offset="0%" stop-color="#514c46"/>
      <stop offset="19%" stop-color="#756d63"/>
      <stop offset="55%" stop-color="#afa799"/>
      <stop offset="83%" stop-color="#e0dbd3"/>
      <stop offset="100%" stop-color="#fcfaf6"/>
    </linearGradient>
    <linearGradient id="pillRim" x1=".16" y1="0" x2=".65" y2="1">
      <stop offset="0%" stop-color="#fffffb"/>
      <stop offset="19%" stop-color="#f6f3eb"/>
      <stop offset="43%" stop-color="#d0cbc2"/>
      <stop offset="70%" stop-color="#898279"/>
      <stop offset="100%" stop-color="#504a44"/>
    </linearGradient>
    <linearGradient id="pillTrackGrad" x1="0" y1=".06" x2=".95" y2=".5">
      <stop offset="0%" stop-color="#d6d0c7"/>
      <stop offset="55%" stop-color="#bfb9af"/>
      <stop offset="100%" stop-color="#b6afa5"/>
    </linearGradient>
    <linearGradient id="menuRod">
      <stop offset="0%" stop-color="#efece3"/>
      <stop offset="33%" stop-color="#dcd6c9"/>
      <stop offset="54%" stop-color="#aca496"/>
      <stop offset="100%" stop-color="#685e50"/>
    </linearGradient>
    <linearGradient id="menuHinge" x1="0" y1="0" x2=".18" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="21%" stop-color="#fdfbf3"/>
      <stop offset="43%" stop-color="#e5dfd2"/>
      <stop offset="73%" stop-color="#aba293"/>
      <stop offset="100%" stop-color="#53493d"/>
    </linearGradient>
    <linearGradient id="frameLight" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fffefa"/>
      <stop offset="25%" stop-color="#fffefa" stop-opacity=".93"/>
      <stop offset="50%" stop-color="#fffefa" stop-opacity=".74"/>
      <stop offset="100%" stop-color="#fffefa" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="frameLeft" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f2efe9"/>
      <stop offset="13%" stop-color="#d8d3cb"/>
      <stop offset="55%" stop-color="#d3d0c7"/>
      <stop offset="94%" stop-color="#c5bfb6"/>
      <stop offset="100%" stop-color="#bbb5aa"/>
    </linearGradient>
    <linearGradient id="frameRight" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#bbb5aa"/>
      <stop offset="10%" stop-color="#b4aea3"/>
      <stop offset="55%" stop-color="#989185"/>
      <stop offset="88%" stop-color="#888176"/>
      <stop offset="100%" stop-color="#675f54"/>
    </linearGradient>
    <linearGradient id="frameShade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#140f0a" stop-opacity="0"/>
      <stop offset="25%" stop-color="#140f0a" stop-opacity=".035"/>
      <stop offset="55%" stop-color="#140f0a" stop-opacity=".14"/>
      <stop offset="79%" stop-color="#140f0a" stop-opacity=".32"/>
      <stop offset="87%" stop-color="#140f0a" stop-opacity=".37"/>
      <stop offset="92%" stop-color="#30291f" stop-opacity=".59"/>
      <stop offset="99%" stop-color="#544c43"/>
      <stop offset="100%" stop-color="#494238"/>
    </linearGradient>
    <linearGradient id="headerRim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9c958a"/>
      <stop offset="15%" stop-color="#746e65"/>
      <stop offset="42%" stop-color="#948d83"/>
      <stop offset="64%" stop-color="#c6c0b5"/>
      <stop offset="94%" stop-color="#e1ded6"/>
      <stop offset="100%" stop-color="#dfdbd4"/>
    </linearGradient>
    <linearGradient id="headerWest">
      <stop offset="0%" stop-color="#423931" stop-opacity=".43"/>
      <stop offset="100%" stop-color="#423931" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="headerEast">
      <stop offset="0%" stop-color="#fffefa" stop-opacity="0"/>
      <stop offset="100%" stop-color="#fffefa" stop-opacity=".54"/>
    </linearGradient>
    <linearGradient id="headerFloor" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a39c91"/>
      <stop offset="18%" stop-color="#b8b2a7"/>
      <stop offset="50%" stop-color="#bbb5aa"/>
      <stop offset="85%" stop-color="#bdb7ac"/>
      <stop offset="100%" stop-color="#c6c0b6"/>
    </linearGradient>
    <linearGradient id="pillWellVert" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#908a80"/>
      <stop offset="15%" stop-color="#756e66"/>
      <stop offset="29%" stop-color="#b7b1a6"/>
      <stop offset="36%" stop-color="#bbb5aa"/>
      <stop offset="68%" stop-color="#bbb5aa"/>
      <stop offset="88%" stop-color="#d3cfc8"/>
      <stop offset="100%" stop-color="#f0ede6"/>
    </linearGradient>
    <linearGradient id="genexPressedFace" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#968f84"/>
      <stop offset="45%" stop-color="#aba499"/>
      <stop offset="100%" stop-color="#bab4a9"/>
    </linearGradient>

    <!-- Open-bottom soft-fading EQ Graph interior -->
    <linearGradient id="presetBars" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#c3a55d"/>
      <stop offset="100%" stop-color="#725326"/>
    </linearGradient>
    <linearGradient id="eqGraphFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#eccd96"/>
      <stop offset="50%" stop-color="#e6c992"/>
      <stop offset="100%" stop-color="#f3d7a3"/>
    </linearGradient>

    <linearGradient id="eqGraphTopShade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#382811" stop-opacity=".80"/>
      <stop offset="18%" stop-color="#614621" stop-opacity=".65"/>
      <stop offset="58%" stop-color="#8f6834" stop-opacity=".27"/>
      <stop offset="100%" stop-color="#9d7842" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="eqGraphSideShade">
      <stop offset="0%" stop-color="#3c2b15" stop-opacity=".82"/>
      <stop offset="32%" stop-color="#6e5028" stop-opacity=".53"/>
      <stop offset="100%" stop-color="#9d7842" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="eqGraphLowerLip" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fff1cd" stop-opacity="0"/>
      <stop offset="62%" stop-color="#fff5d8" stop-opacity=".78"/>
      <stop offset="100%" stop-color="#fff5d8" stop-opacity=".16"/>
    </linearGradient>
    <linearGradient id="eqGraphRightLip">
      <stop offset="0%" stop-color="#fff0c9" stop-opacity="0"/>
      <stop offset="64%" stop-color="#fff4d5" stop-opacity=".83"/>
      <stop offset="100%" stop-color="#fff4d5" stop-opacity=".20"/>
    </linearGradient>

    <!-- Continuous soft-feathered upward incandescent EQ comet beam (ZERO hard dots!) -->
    <linearGradient id="eqCometUp" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#000000" stop-opacity="0"/>
      <stop offset="18%" stop-color="#5e471a" stop-opacity="0.62"/>
      <stop offset="46%" stop-color="#a9832f" stop-opacity="0.88"/>
      <stop offset="70%" stop-color="#ebd55e" stop-opacity="0.98"/>
      <stop offset="82%" stop-color="#fef9bb" stop-opacity="1.0"/>
      <stop offset="91%" stop-color="#a48430" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </linearGradient>

    <!-- Continuous soft-feathered downward incandescent EQ comet beam (ZERO hard dots!) -->
    <linearGradient id="eqCometDown" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#000000" stop-opacity="0"/>
      <stop offset="9%" stop-color="#a48430" stop-opacity="0.72"/>
      <stop offset="18%" stop-color="#fef9bb" stop-opacity="1.0"/>
      <stop offset="30%" stop-color="#ebd55e" stop-opacity="0.98"/>
      <stop offset="54%" stop-color="#a9832f" stop-opacity="0.88"/>
      <stop offset="82%" stop-color="#5e471a" stop-opacity="0.62"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </linearGradient>

    <!-- Soft horizontal edge falloff inside 3px EQ black slot (warm amber sides -> bright core) -->
    <linearGradient id="eqGoldRim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fff7dc"/>
      <stop offset="9%" stop-color="#eeb952"/>
      <stop offset="20%" stop-color="#93601d"/>
      <stop offset="65%" stop-color="#b9802e"/>
      <stop offset="94%" stop-color="#ffe89c"/>
      <stop offset="100%" stop-color="#985d18"/>
    </linearGradient>
    <radialGradient id="eqLampCore" cx="38%" cy="32%" r="66%">
      <stop offset="0%" stop-color="#ffffdf"/>
      <stop offset="26%" stop-color="#fff15e"/>
      <stop offset="62%" stop-color="#e2a113"/>
      <stop offset="100%" stop-color="#79500e"/>
    </radialGradient>
    <radialGradient id="eqLampGlow">
      <stop offset="0%" stop-color="#fff8a6" stop-opacity=".86"/>
      <stop offset="55%" stop-color="#ffc832" stop-opacity=".46"/>
      <stop offset="100%" stop-color="#ffdf48" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="eqPocketBevel" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#5c5245" stop-opacity="0"/>
      <stop offset="11%" stop-color="#655b4d" stop-opacity=".66"/>
      <stop offset="35%" stop-color="#8d8171" stop-opacity=".30"/>
      <stop offset="62%" stop-color="#d7ccbb" stop-opacity=".37"/>
      <stop offset="86%" stop-color="#faf0dc" stop-opacity=".66"/>
      <stop offset="100%" stop-color="#faf0dc" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="eqPocketFloor" x1="0" y1="0" x2=".12" y2="1">
      <stop offset="0%" stop-color="#635b4f" stop-opacity=".20"/>
      <stop offset="59%" stop-color="#9c907d" stop-opacity=".13"/>
      <stop offset="89%" stop-color="#d6cbbb" stop-opacity=".28"/>
      <stop offset="100%" stop-color="#faf0de" stop-opacity=".50"/>
    </linearGradient>
    <linearGradient id="eqSlotShade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#000000" stop-opacity="0.52"/>
      <stop offset="35%" stop-color="#000000" stop-opacity="0.06"/>
      <stop offset="50%" stop-color="#000000" stop-opacity="0"/>
      <stop offset="65%" stop-color="#000000" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0.52"/>
    </linearGradient>

    <!-- Sculpted U-channel shading for continuous rounded EQ slider pockets -->
    <linearGradient id="eqChannelU" x1="0" y1="0" x2="1" y2="0.25">
      <stop offset="0%" stop-color="#867f74" stop-opacity="0.72"/>
      <stop offset="22%" stop-color="#aba59a" stop-opacity="0.20"/>
      <stop offset="72%" stop-color="#dcd7ce" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.86"/>
    </linearGradient>

    <!-- Soft sculpted horizontal metallic tab (above BOOST & below DAMP) -->
    <linearGradient id="softTabGrad" x1="0" y1="0" x2="0.4" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="32%" stop-color="#dcd7ce"/>
      <stop offset="72%" stop-color="#8e877c"/>
      <stop offset="100%" stop-color="#453f36"/>
    </linearGradient>

    <!-- EQ left +/- vertical scale line fading gently across 0dB -->
    <linearGradient id="eqAxisFade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3a342c" stop-opacity="0.92"/>
      <stop offset="28%" stop-color="#5c554b" stop-opacity="0.65"/>
      <stop offset="44%" stop-color="#bbb5aa" stop-opacity="0"/>
      <stop offset="56%" stop-color="#bbb5aa" stop-opacity="0"/>
      <stop offset="72%" stop-color="#5c554b" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#3a342c" stop-opacity="0.92"/>
    </linearGradient>

    <!-- Preview EQ spline gradient (orange boost -> golden 0dB -> lime cut) -->
    <!-- Smooth diagonal 3x3 recessed golden-gem window pip gradient -->
    <linearGradient id="pipGem" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#4e360f"/>
      <stop offset="32%" stop-color="#866b3b"/>
      <stop offset="68%" stop-color="#d2b888"/>
      <stop offset="100%" stop-color="#fff8e6"/>
    </linearGradient>
    <linearGradient id="pipGemCap" x1="0.1" y1="0.1" x2="0.9" y2="0.9">
      <stop offset="0%" stop-color="#8e7242"/>
      <stop offset="48%" stop-color="#c4a979"/>
      <stop offset="85%" stop-color="#f2e2c4"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="pipGemLit" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#6b4e1b"/>
      <stop offset="45%" stop-color="#dec393"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>

    <!-- Continuous HD metallic & glass frame gradients for PLEDIT (eliminates 1x discrete pixel banding!) -->
    <linearGradient id="pleditTopMetal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fcfaf7"/>
      <stop offset="30%" stop-color="#eeebe6"/>
      <stop offset="68%" stop-color="#d0cbc2"/>
      <stop offset="100%" stop-color="#bbb5aa"/>
    </linearGradient>
    <linearGradient id="pleditLeftMetal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#dcd7cf"/>
      <stop offset="34%" stop-color="#d1cec5"/>
      <stop offset="70%" stop-color="#c6c0b7"/>
      <stop offset="100%" stop-color="#bbb5aa"/>
    </linearGradient>
    <linearGradient id="pleditRightMetal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#c8c3b9"/>
      <stop offset="36%" stop-color="#b8b3aa"/>
      <stop offset="72%" stop-color="#9c968b"/>
      <stop offset="100%" stop-color="#857e73"/>
    </linearGradient>
    <linearGradient id="pleditGlassRightLip" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ac9161" stop-opacity="0"/>
      <stop offset="45%" stop-color="#ac9161" stop-opacity=".29"/>
      <stop offset="82%" stop-color="#ac9161" stop-opacity=".67"/>
      <stop offset="100%" stop-color="#fbe0b0"/>
    </linearGradient>
    <linearGradient id="pleditGlassBotLip" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f4d9a9"/>
      <stop offset="62%" stop-color="#c4a979"/>
      <stop offset="100%" stop-color="#fbe0b0"/>
    </linearGradient>
    <linearGradient id="playlistDeckJoin" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8d8477" stop-opacity=".25"/>
      <stop offset="35%" stop-color="#eee9df" stop-opacity=".20"/>
      <stop offset="100%" stop-color="#eee9df" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="pleditDeckTopBevel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f5f3f0"/>
      <stop offset="48%" stop-color="#dad6cf"/>
      <stop offset="100%" stop-color="#bbb5aa"/>
    </linearGradient>
    <linearGradient id="pleditTrackGroove" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#5e4418"/>
      <stop offset="46%" stop-color="#846634"/>
      <stop offset="54%" stop-color="#f7e4bc"/>
      <stop offset="100%" stop-color="#f3dcb1"/>
    </linearGradient>
    <linearGradient id="thumbFaceGrad" x1="0.1" y1="0.08" x2="0.9" y2="0.92">
      <stop offset="0%" stop-color="#dedbd5"/>
      <stop offset="35%" stop-color="#cac6bf"/>
      <stop offset="78%" stop-color="#bdb9b2"/>
      <stop offset="100%" stop-color="#aba69f"/>
    </linearGradient>
    <linearGradient id="thumbRightWall" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#b4afa8"/>
      <stop offset="45%" stop-color="#7d7770"/>
      <stop offset="100%" stop-color="#4e4842"/>
    </linearGradient>
    <linearGradient id="miniTransFace" x1="0.15" y1="0.12" x2="0.88" y2="0.90">
      <stop offset="0%" stop-color="#c8ab76"/>
      <stop offset="48%" stop-color="#a88b58"/>
      <stop offset="100%" stop-color="#826636"/>
    </linearGradient>
    <linearGradient id="lcdInnerBevel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="55%" stop-color="#fff6e0"/>
      <stop offset="100%" stop-color="#f6dca8"/>
    </linearGradient>

    <!-- Subtle horizontal divider gradient between Clutterbar O/A/I/D/V -->
    <linearGradient id="clutterDiv" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f3d8a7" stop-opacity="0"/>
      <stop offset="100%" stop-color="#b89862" stop-opacity="0.72"/>
    </linearGradient>

    <!-- Recessed CD-slot seekbar trough -->
    <linearGradient id="seekSlot" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#14110e"/>
      <stop offset="44%" stop-color="#322c25"/>
      <stop offset="76%" stop-color="#ece8e0"/>
      <stop offset="100%" stop-color="#c2bbb0"/>
    </linearGradient>
  </defs>
"""


def svg_wrap(w, h, body, bg=None):
    bg_el = f'  <rect x="0" y="0" width="{w}" height="{h}" fill="{bg}"/>\n' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n{build_defs()}\n{bg_el}{body}\n</svg>\n'


# ---------------------------------------------------------------------------
# Reusable Nucleo N-Log Primitives
# ---------------------------------------------------------------------------

def draw_rivet(cx, cy, r=1.25):
    """
    Precision 3D Phillips cross-head (+) micro-screw (matching bf7e807d.jpg):
    - Crisp bottom-right drop shadow + bright top-left specular dome head
    - Delicate Phillips '+' cross-slot with 4 bright quadrant specular glints!
    """
    c = r * 0.50
    g = r * 0.30
    return "\n  ".join([
        f'<circle cx="{cx + 0.36:.2f}" cy="{cy + 0.42:.2f}" r="{r + 0.14:.2f}" fill="#2e2820" opacity="0.72"/>',
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="url(#rivetHead)" stroke="#5c554a" stroke-width="0.24"/>',
        # 4 tiny quadrant specular glints around the Phillips cross
        f'<circle cx="{cx - g:.2f}" cy="{cy - g:.2f}" r="{r*0.24:.2f}" fill="#ffffff" opacity="0.95"/>',
        f'<circle cx="{cx + g:.2f}" cy="{cy - g:.2f}" r="{r*0.18:.2f}" fill="#ffffff" opacity="0.70"/>',
        f'<circle cx="{cx - g:.2f}" cy="{cy + g:.2f}" r="{r*0.18:.2f}" fill="#ffffff" opacity="0.70"/>',
        # Delicate Phillips '+' cross slot
        f'<line x1="{cx - c:.2f}" y1="{cy:.2f}" x2="{cx + c:.2f}" y2="{cy:.2f}" stroke="#3a332b" stroke-width="{max(0.28, r*0.24):.2f}" stroke-linecap="round"/>',
        f'<line x1="{cx:.2f}" y1="{cy - c:.2f}" x2="{cx:.2f}" y2="{cy + c:.2f}" stroke="#3a332b" stroke-width="{max(0.28, r*0.24):.2f}" stroke-linecap="round"/>',
    ])


def draw_milled_groove(gx, gy, gh):
    """Delicate, slim rounded-end milled vertical divider slot between transport buttons (matching 8d03bf59.jpg)."""
    return "\n  ".join([
        f'<rect x="{gx - 0.25:.2f}" y="{gy:.2f}" width="1.45" height="{gh:.2f}" rx="0.65" fill="#9c9589" opacity="0.45"/>',
        f'<rect x="{gx + 0.38:.2f}" y="{gy + 0.15:.2f}" width="0.82" height="{gh:.2f}" rx="0.4" fill="#ffffff" opacity="0.90"/>',
        f'<rect x="{gx:.2f}" y="{gy:.2f}" width="0.76" height="{gh:.2f}" rx="0.38" fill="#2c261f"/>',
    ])


def draw_brushed_grain(x, y, w, h, edge_inset=lambda _: 0):
    rng = random.Random(47)
    paths = [[], [], [], []]
    yy = .22
    while yy < h - .16:
        inset = edge_inset(y + yy)
        xx = inset + rng.uniform(0, 2)
        while xx < w - inset:
            length = min(rng.uniform(2, 19), w - inset - xx)
            paths[rng.randrange(len(paths))].append(f"M{x+xx:.2f} {y+yy:.2f}h{length:.2f}")
            xx += length + rng.uniform(.45, 3.3)
        yy += rng.uniform(.21, .57)
    return "".join(
        f'<path d="{"".join(path)}" fill="none" stroke="{color}" stroke-width=".17" stroke-opacity="{opacity}"/>'
        for path, color, opacity in zip(paths, ("#fffafa", "#fffafa", "#51483d", "#51483d"), (.09, .16, .08, .13))
        if path
    )


def strip_grain(x, y, w, h):
    # Each row continues across the next cut, even when MacAmp clips a partial repeat.
    rng = random.Random(47)
    rows = [[], []]
    dy = .25
    while dy < h - .2:
        rows[rng.randrange(2)].append(f"M{x} {y+dy:.2f}h{w}")
        dy += rng.uniform(.3, .78)
    return "".join(f'<path d="{"".join(row)}" stroke="{col}" stroke-width=".17" opacity=".078"/>'
                   for row, col in zip(rows, ("#fffafa", "#51483d")) if row)


def draw_soft_well(cx, cy):
    return (
        f'<ellipse cx="{cx-1.55}" cy="{cy-1.25}" rx="9.25" ry="8.7" fill="url(#ejectWellShade)"/>'
        f'<ellipse cx="{cx+1.4}" cy="{cy+1.9}" rx="8.05" ry="7.48" fill="url(#ejectWellLight)"/>'
    )


def draw_sphere_btn(cx, cy, r=4.4, pressed=False, deep_shadow=False, bezel=False, eq_knob=False):
    """Machined collar around a satin dome, with an engraved grip on EQ sliders."""
    fill = "url(#recessedSteel)" if pressed else "url(#sphereUp)"
    sdx = .18 if pressed else (.75 if deep_shadow else .42)
    sdy = .24 if pressed else (.95 if deep_shadow else .58)
    sop = ("0.34" if pressed else "0.52") if deep_shadow else ("0.28" if pressed else "0.40")
    parts = []
    if bezel:
        # Outer machined countersunk lip on metal plate
        parts.append(f'<circle cx="{cx + 0.35:.2f}" cy="{cy + 0.42:.2f}" r="{r + 0.95:.2f}" fill="#ffffff" opacity="0.52"/>')
        parts.append(f'<circle cx="{cx - 0.15:.2f}" cy="{cy - 0.15:.2f}" r="{r + 0.88:.2f}" fill="#4a443b" opacity="0.55"/>')

    if eq_knob:
        # Keep the contact shadow within the slot so the grip stays centred when released.
        parts.append(f'<circle cx="{cx:.2f}" cy="{cy + sdy:.2f}" r="{r + .4:.2f}" fill="url(#speakerCastShadow)"/>')
        parts.append(f'<rect x="{cx-1.75:.2f}" y="{cy+2.8:.2f}" width="3.5" height="3.33" rx=".56" fill="#14110e"/>')
    else:
        parts.append(f'<circle cx="{cx + sdx:.2f}" cy="{cy + sdy:.2f}" r="{r + 0.42:.2f}" fill="{'url(#ejectWellShade)' if deep_shadow and r == 3.4 else '#221c15'}" opacity="{sop}"/>')
    # SOLID deep dark outer machined collar ring (#171410)
    parts.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r + 0.28:.2f}" fill="#171410"/>')

    # Smooth satin brushed-champagne inner spherical dome
    r_dome = r * (.815 if pressed else .86)
    parts.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r_dome:.2f}" fill="{fill}"/>')

    # Subtle, fine 28-notch pearl-beaded milled chamfer right along the outer rim of the satin dome!
    n_teeth = 28 if r >= 3.8 else 22
    r_t_in = r_dome * 0.82
    r_t_out = r_dome * 1.02
    for k in range(n_teeth):
        ang = math.radians(k * (360.0 / n_teeth))
        x1 = cx + math.cos(ang) * r_t_in
        y1 = cy + math.sin(ang) * r_t_in
        x2 = cx + math.cos(ang) * r_t_out
        y2 = cy + math.sin(ang) * r_t_out
        t_col = "#f5f1e8" if (k % 2 == 0) else "#464037"
        t_op = 0.52 if (k % 2 == 0) else 0.55
        parts.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{t_col}" stroke-width="0.30" opacity="{t_op}"/>')

    # Inner satin dome cap covering the center of the micro-chamfer (ZERO white C-arc strokes!)
    r_cap = r_dome * 0.82
    parts.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r_cap:.2f}" fill="{fill}"/>')
    if eq_knob:
        for dy, width in ((-1, 2.8), (0, 3.9), (1, 2.8)):
            parts.append(hline(cx-width/2, cy+dy-.26, width, "#4a4137", sw=.28, opacity=.68))
            parts.append(hline(cx-width/2, cy+dy+.02, width, "#fffefa", sw=.28, opacity=.86))
    return "\n  ".join(parts)


def draw_transport_button(cx, cy, radius, pressed=False):
    travel = .32 if pressed else 0
    cy += travel
    r = radius
    return f'''<g transform="translate({cx} {cy})">
      <ellipse cx=".53" cy=".66" rx="{r+.74}" ry="{r+.72}" fill="url(#speakerCastShadow)" opacity="{.68 if pressed else 1}"/>
      <ellipse cx=".82" cy="1.04" rx="{r+.46}" ry="{r+.48}" fill="#241d13" opacity="{.22 if pressed else .34}"/>
      <circle r="{r+.37}" fill="#100f0d" stroke="#3b352d" stroke-width=".18"/>
      <circle r="{r-.06}" fill="none" stroke="url(#transportPlateEdge)" stroke-opacity=".5" stroke-width=".21"/>
      <circle r="{r-.48}" fill="#25211d"/>
      <circle r="{r-.72}" fill="url(#{'sphereDown' if pressed else 'buttonSteel'})" stroke="url(#transportPlateEdge)" stroke-width=".21"/>
    </g>'''


def draw_knob_knurling(cx, cy, r_in, r_out, count=48):
    """Fine radial milled knurling ticks ('мелкие засечки') around rotary Hi-Fi knob perimeter!"""
    ticks = []
    for k in range(count):
        ang = math.radians(k * (360.0 / count))
        x1 = cx + math.cos(ang) * r_in
        y1 = cy + math.sin(ang) * r_in
        x2 = cx + math.cos(ang) * r_out
        y2 = cy + math.sin(ang) * r_out
        col = "#ffffff" if k % 2 == 0 else "#4a4339"
        op = 0.66 if k % 2 == 0 else 0.64
        ticks.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{col}" stroke-width=".29" opacity="{op}"/>')
    return "\n  ".join(ticks)


def draw_rotary_knob(cx, cy, r=5.4, angle_deg=-135.0):
    """3D tactile Hi-Fi rotary knob (VOLUME) with fine radial milled knurling & beveled orange-red groove."""
    rad = math.radians(angle_deg)
    nx1 = cx + math.cos(rad) * (r * 0.24)
    ny1 = cy + math.sin(rad) * (r * 0.24)
    nx2 = cx + math.cos(rad) * (r * 0.84)
    ny2 = cy + math.sin(rad) * (r * 0.84)
    parts = [
        f'<circle cx="{cx + 0.55:.2f}" cy="{cy + 0.63:.2f}" r="{r + 0.85:.2f}" fill="url(#speakerCastShadow)"/>',
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="url(#knobBody)" stroke="#5c554b" stroke-width="0.45"/>',
        # Fine radial milled knurling ticks around outer chamfered bezel
        draw_knob_knurling(cx, cy, r * 0.87, r * 0.98, count=48),
        # Recessed brushed top face inside knurled collar
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.87:.2f}" fill="url(#rotarySteelFace)" stroke="#a7a299" stroke-width="0.16"/>',
        # Beveled orange-red pointer notch
        f'<line x1="{nx1 + 0.25:.2f}" y1="{ny1 + 0.25:.2f}" x2="{nx2 + 0.25:.2f}" y2="{ny2 + 0.25:.2f}" stroke="#4e2316" stroke-width="1.35" stroke-linecap="round" opacity="0.45"/>',
        f'<line x1="{nx1:.2f}" y1="{ny1:.2f}" x2="{nx2:.2f}" y2="{ny2:.2f}" stroke="#c82f24" stroke-width="1.25" stroke-linecap="round"/>',
    ]
    return "\n  ".join(parts)


def draw_balance_knob(cx, cy, spread=0):
    # BALANCE uses the magnitude for both channels. The two concentric indices counter-rotate.
    parts = [
        f'<circle cx="{cx+.55:.2f}" cy="{cy+.63:.2f}" r="6.15" fill="url(#speakerCastShadow)"/>',
        f'<circle cx="{cx}" cy="{cy}" r="5.3" fill="url(#knobBody)" stroke="#5c554b" stroke-width=".45"/>',
        draw_knob_knurling(cx, cy, 4.57, 5.2),
        f'<circle cx="{cx}" cy="{cy}" r="4.57" fill="url(#rotarySteelFace)" stroke="#a7a299" stroke-width=".16"/>',
        f'<circle cx="{cx}" cy="{cy+.16}" r="3.05" fill="#fff9ec"/>',
        f'<circle cx="{cx}" cy="{cy}" r="2.94" fill="url(#rotarySteelFace)" stroke="#52493e" stroke-width=".48"/>',
    ]
    for angle, start, end in ((-spread, 3.37, 4.91), (spread, .36, 2.24)):
        parts.append(f'<g transform="translate({cx} {cy}) rotate({angle})" stroke-linecap="round">'
                     f'<path d="M.16 {-.02-start}V{-end}" stroke="#62291b" stroke-width="1.26" opacity=".64"/>'
                     f'<path d="M0 {-start}V{-end}" stroke="#cb402b" stroke-width="1.06"/>'
                     f'<path d="M-.32 {-start}V{-end}" stroke="#ffb88c" stroke-width=".22"/></g>')
    return "\n  ".join(parts)


def draw_tiny_pip(cx, cy, pressed=False):
    """
    Authentic Nucleo 3.0x3.0 3D machined recessed window control micro-button (strictly within cx-1.5 .. cx+1.5):
    - Outer 3.0x3.0 rounded recessed socket (rx=0.42, diagonal gradient #4e360f -> #fff8e6)
    - Inner 2.15x2.15 sculpted golden-champagne cap (url(#pipGemLit) / url(#pipGemCap))
    - Delicate bottom-right catch light inside the 3.0x3.0 socket!
    """
    x0 = cx - 1.5
    y0 = cy - 1.5
    cap_fill = "url(#pipGemLit)" if pressed else "url(#pipGemCap)"
    return "\n  ".join([
        f'<rect x="{x0:.2f}" y="{y0:.2f}" width="3.0" height="3.0" rx="0.42" fill="url(#pipGem)"/>',
        f'<rect x="{x0 + 0.42:.2f}" y="{y0 + 0.42:.2f}" width="2.16" height="2.16" rx="0.28" fill="{cap_fill}"/>',
        f'<path d="M {x0+0.75:.2f},{y0+2.76:.2f} L {x0+2.76:.2f},{y0+2.76:.2f} L {x0+2.76:.2f},{y0+0.75:.2f}" '
        f'fill="none" stroke="#ffffff" stroke-width="0.38" stroke-linecap="round" stroke-linejoin="round" opacity="0.88"/>',
    ])


def draw_3_bulbs(ox, oy, w=265, ry=10.5, soft=False):
    """Three wide, tall, seamlessly feathered incandescent amber bulbs washing gently down the display."""
    grad = "url(#bulbGlowSoft)" if soft else "url(#bulbGlow)"
    xs = [ox + w * 0.19, ox + w * 0.50, ox + w * 0.81]
    return "\n  ".join(
        f'<ellipse cx="{bx:.1f}" cy="{oy:.1f}" rx="48" ry="{ry:.1f}" fill="{grad}"/>'
        for bx in xs
    )


def draw_chiseled_mini_transport(x0, iy):
    """
    Precision 3D chiseled / embossed glass-relief mini-transport icons (|◀ ▶ || ■ ▶| ⏏):
    Every single bar and triangle is a COMPLETE, CLOSED, SYMMETRIC 3-layer chiseled relief shape
    (ZERO mismatched white/brown sticks, ZERO broken corners, ZERO half-stroked edges!):
    - Layer 1: Complete closed top-left chiseled highlight silhouette shifted by (-0.42, -0.42) in #fffcf2
    - Layer 2: Complete closed bottom-right chiseled shadow silhouette shifted by (+0.40, +0.40) in #6e5222
    - Layer 3: Main closed geometric face at (0, 0) filled with smooth diagonal gradient url(#miniTransFace)
      and a delicate 0.25px #6a4e20 contour!
    """
    hi_col = "#fffdf6"
    sh_col = "#6e5122"
    face_fill = "url(#miniTransFace)"

    def chiseled_rect(rx, ry, rw, rh, rad=0.22):
        return "\n  ".join([
            f'<rect x="{rx - 0.42:.2f}" y="{ry - 0.42:.2f}" width="{rw:.2f}" height="{rh:.2f}" rx="{rad:.2f}" fill="{hi_col}" opacity="0.95"/>',
            f'<rect x="{rx + 0.38:.2f}" y="{ry + 0.38:.2f}" width="{rw:.2f}" height="{rh:.2f}" rx="{rad:.2f}" fill="{sh_col}" opacity="0.92"/>',
            f'<rect x="{rx:.2f}" y="{ry:.2f}" width="{rw:.2f}" height="{rh:.2f}" rx="{rad:.2f}" fill="{face_fill}" stroke="#6c5022" stroke-width="0.24"/>',
        ])

    def chiseled_poly(pts):
        p_hi = " ".join(f"{px - 0.44:.2f},{py - 0.42:.2f}" for px, py in pts)
        p_sh = " ".join(f"{px + 0.38:.2f},{py + 0.40:.2f}" for px, py in pts)
        p_mn = " ".join(f"{px:.2f},{py:.2f}" for px, py in pts)
        return "\n  ".join([
            f'<polygon points="{p_hi}" fill="{hi_col}" stroke="{hi_col}" stroke-width="0.22" stroke-linejoin="round" opacity="0.95"/>',
            f'<polygon points="{p_sh}" fill="{sh_col}" stroke="{sh_col}" stroke-width="0.22" stroke-linejoin="round" opacity="0.92"/>',
            f'<polygon points="{p_mn}" fill="{face_fill}" stroke="#6c5022" stroke-width="0.24" stroke-linejoin="round"/>',
        ])

    parts = [
        # 1. Prev |◀ (vertical bar + left-pointing triangle with clean 0.45px separation gap!)
        chiseled_rect(x0 + 0.10, iy - 2.75, 1.15, 5.50),
        chiseled_poly([(x0 + 1.85, iy), (x0 + 5.35, iy - 2.75), (x0 + 5.35, iy + 2.75)]),

        # 2. Play ▶ (symmetric right-pointing triangle)
        chiseled_poly([(x0 + 8.35, iy - 2.80), (x0 + 14.35, iy), (x0 + 8.35, iy + 2.80)]),

        # 3. Pause || (two identical symmetric vertical bars)
        chiseled_rect(x0 + 18.90, iy - 2.45, 1.75, 4.90),
        chiseled_rect(x0 + 22.75, iy - 2.45, 1.75, 4.90),

        # 4. Stop ■ (symmetric 4.9x4.9 square with subtle recessed inner bevel detail)
        chiseled_rect(x0 + 28.85, iy - 2.45, 4.90, 4.90, rad=0.26),
        f'<rect x="{x0 + 30.05:.2f}" y="{iy - 1.25:.2f}" width="2.50" height="2.50" rx="0.18" fill="#d8bc88" opacity="0.36"/>',

        # 5. Next ▶| (right-pointing triangle + vertical bar with clean 0.45px separation gap!)
        chiseled_poly([(x0 + 38.00, iy - 2.75), (x0 + 41.50, iy), (x0 + 38.00, iy + 2.75)]),
        chiseled_rect(x0 + 42.10, iy - 2.75, 1.15, 5.50),

        # 6. Eject ⏏ (upward-pointing triangle + horizontal base bar with clean separation gap!)
        chiseled_poly([(x0 + 51.05, iy - 2.70), (x0 + 54.25, iy + 0.35), (x0 + 47.85, iy + 0.35)]),
        chiseled_rect(x0 + 47.85, iy + 1.45, 6.40, 1.20),
    ]
    return "\n  ".join(parts)


def draw_eq_plunger_icon(x, y, pushed_in=True, lit=False):
    """
    Authentic Nucleo stepped mechanical push-button legend beside ON/OFF & AT ON/AT OFF (matching a788b539.jpg):
    - Crisp wider lower base flange + tiny separation lip + stepped upper plunger cap
    - Warm golden-olive glow when lit=True, rich dark bronze when unlit!
    """
    top_col = "#b5963e" if lit else "#664d22"
    base_col = "#93762c" if lit else "#59421c"
    if pushed_in:
        # Depressed push-button profile (ON / AT ON)
        return "\n  ".join([
            f'<rect x="{x + 1.0:.2f}" y="{y + 0.1:.2f}" width="3.0" height="0.95" rx="0.2" fill="{top_col}"/>',
            f'<rect x="{x + 0.1:.2f}" y="{y + 1.15:.2f}" width="4.8" height="0.9" rx="0.2" fill="{base_col}"/>',
            hline(x + 1.1, y + 0.1, 2.8, "#fff4b8" if lit else "#8f713e", sw=0.35, opacity=0.65),
        ])
    else:
        # Popped-out tall push-button profile (OFF / AT OFF)
        return "\n  ".join([
            f'<rect x="{x + 1.05:.2f}" y="{y - 0.1:.2f}" width="2.9" height="2.0" rx="0.22" fill="{top_col}"/>',
            f'<rect x="{x + 0.1:.2f}" y="{y + 2.05:.2f}" width="4.8" height="0.9" rx="0.2" fill="{base_col}"/>',
            hline(x + 1.15, y - 0.1, 2.7, "#8f713e", sw=0.35, opacity=0.55),
        ])


def draw_full_title_pips(x, y, active, *, main=False):
    positions = (10.5, 251.5, 258.5, 265.5) if main else (258.5, 265.5)
    pips = "".join(draw_tiny_pip(x+pos, y+9.5) for pos in positions)
    return f'<g opacity="{1 if active else .62}">{pips}</g>'


def draw_amber_titlebar(x, y, w=275, h=14, active=True, shade=False, show_left_pip=True, right_pips=3):
    """Top 14px brushed-metal bezel + deeply recessed backlit amber glass top with 3 warm bulbs."""
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#metalDeck)"/>',
        hline(x, y, w, "#ece7e0", sw=1.0),
        hline(x, y + 1.0, w, "#a49d92", sw=0.8),
        vline(x, y, h, "#e5e0d8", sw=1.0),
        vline(x + w - 1, y, h, "#665f55", sw=1.0),
        hline(x + 3.0, y + 3.0, w - 6.0, "#ffffff", sw=0.85, opacity=0.88),
        vline(x + 3.0, y + 3.0, h - 3.0, "#ffffff", sw=0.85, opacity=0.88),
        f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 4}" fill="#f3d7a3"/>',
        f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 4}" fill="url(#tbShadow)"/>',
        f'<rect x="{x + 4}" y="{y + 4}" width="6" height="{h - 4}" fill="url(#glassWallL)"/>',
        f'<rect x="{x + w - 10}" y="{y + 4}" width="6" height="{h - 4}" fill="url(#glassWallR)"/>',
        draw_3_bulbs(x + 5, y + 11.2, w - 10, ry=7.0, soft=(not active)),
        hline(x + 4, y + 4, w - 8, "#5e4216", sw=0.95),
        vline(x + 4, y + 4, h - 4, "#5e4216", sw=0.95),
        vline(x + w - 5, y + 4, h - 4, "#fff6d8", sw=0.85),
    ]

    if shade:
        parts.append(f'<g transform="translate({x} {y})">'
                     '<path d="M74 4.5L78 2H223L227 4.5V12H74Z" fill="#725626"/>'
                     '<path d="M74 5.5L78 3H223L227 5.5V12H74Z" fill="#f4d9a9"/>'
                     '<path d="M74 6L78 3.5H223L227 6" fill="none" stroke="#fff4dc"/>'
                     '<path d="M145 5h1v1h-1ZM145 8h1v1h-1Z" fill="#826539"/></g>')
        parts.append(hline(x+4, y+12, w-8, "#ad8b54"))
        parts.append(draw_chiseled_mini_transport(x + 168.5, y + 7.1))

    if show_left_pip:
        parts.append(draw_tiny_pip(x + 10.5, y + 9.5))
    if right_pips == 3:
        parts.append(draw_tiny_pip(x + w - 23.5, y + 9.5))
        parts.append(draw_tiny_pip(x + w - 16.5, y + 9.5))
        parts.append(draw_tiny_pip(x + w - 9.5, y + 9.5))
    elif right_pips == 2:
        parts.append(draw_tiny_pip(x + w - 16.5, y + 9.5))
        parts.append(draw_tiny_pip(x + w - 9.5, y + 9.5))
    return "\n  ".join(parts)


def draw_toggle_lever(sx, sy, on=False, pressed=False):
    kx = 10.35 if on else 0.85
    ky = 1.12 if pressed else .91
    return f'''<g transform="translate({sx} {sy})">
      <rect x="-.36" y="-.34" width="17.22" height="7.58" rx="1.18" fill="url(#speakerCutBevel)"/>
      <rect width="16.5" height="6.8" rx=".82" fill="#3b342a"/>
      <rect x=".33" y=".29" width="15.84" height="6.14" rx=".59" fill="url(#switchCavity)"/>
      <g transform="translate({kx} {ky})" opacity="{.86 if pressed else 1}">
        <rect x=".22" y=".37" width="5.38" height="5.3" rx=".65" fill="#0e0c09"/>
        <path d="M.2 0H4.83L5.28 .43V4.87L4.83 5.3H.2L0 5.06V.23Z" fill="url(#speakerOuterBevel)"/>
        <path d="M.41 .39H4.72L3.4 1.74H1.75Z" fill="#fbf8f0"/>
        <path d="M.41 .39L1.75 1.74V3.49L.41 4.85Z" fill="#c9c1b3"/>
        <path d="M4.72 .39V4.85L3.4 3.49V1.74Z" fill="#867e70"/>
        <path d="M.41 4.85L1.75 3.49H3.4L4.72 4.85Z" fill="#51493e"/>
        <rect x="1.75" y="1.74" width="1.65" height="1.75" fill="url(#speakerDisc)"/>
        <path d="M2 1.91v1.41m.75-1.41v1.41" stroke="#504941" stroke-width=".24"/>
        <path d="M2.25 1.91v1.41m.75-1.41v1.41" stroke="#fff7e5" stroke-width=".24"/>
      </g>
    </g>'''


# N-Log uses five-row metal stamps and six-row amber legends. Keep a full open counter at 150%.
STAMP = {
    "A": "M.42 5V1.6Q.42 .42 1.5 .42T2.58 1.6V5M.42 2.88H2.58",
    "B": "M.42 .42H1.52Q2.52 .42 2.52 1.43T1.52 2.4H.42M.42 2.4H1.53Q2.58 2.4 2.58 3.49T1.53 4.58H.42ZM.42 0V5",
    "C": "M2.58 1.82V1.54Q2.58 .42 1.5 .42T.42 1.54V3.46Q.42 4.58 1.5 4.58T2.58 3.46V3.18",
    "D": "M.42 .42H1.4Q2.58 .42 2.58 1.65V3.35Q2.58 4.58 1.4 4.58H.42Z",
    "E": "M2.4 .42H.42V4.58H2.4M.42 2.42H2.18",
    "F": "M2.4 .42H.42V5M.42 2.42H2.18",
    "G": "M2.58 1.7V1.5Q2.58 .42 1.5 .42T.42 1.54V3.46Q.42 4.58 1.5 4.58T2.58 3.46V2.62H1.4",
    "H": "M.42 0V5M2.58 0V5M.42 2.42H2.58",
    "I": "M.42 0V5",
    "J": "M2.58 0V3.46Q2.58 4.58 1.5 4.58T.42 3.46V3.08",
    "K": "M.42 0V5M.42 2.94L2.62 .2M1.44 1.72L2.7 4.84",
    "L": "M.42 0V4.58H2.4",
    "M": "M.42 5V.42L1.88 3.36L3.34 .42V5",
    "N": "M.42 5V.42L2.58 4.58V0",
    "O": "M.42 1.54Q.42 .42 1.5 .42T2.58 1.54V3.46Q2.58 4.58 1.5 4.58T.42 3.46Z",
    "P": "M.42 5V.42H1.52Q2.58 .42 2.58 1.6T1.52 2.78H.42",
    "Q": "M.42 1.54Q.42 .42 1.5 .42T2.58 1.54V3.46Q2.58 4.58 1.5 4.58T.42 3.46ZM1.62 3.44L3 4.84",
    "R": "M.42 5V.42H1.52Q2.58 .42 2.58 1.52T1.52 2.62H.42M1.58 2.62L2.64 4.83",
    "S": "M2.56 1.62V1.45Q2.56 .42 1.5 .42T.44 1.46Q.44 2.08 1.5 2.5T2.56 3.54Q2.56 4.58 1.5 4.58T.44 3.55V3.38",
    "T": "M0 .42H3M1.5 .42V5",
    "U": "M.42 0V3.46Q.42 4.58 1.5 4.58T2.58 3.46V0",
    "V": "M.41 .06L1.5 4.58L2.59 .06",
    "W": "M.42 0V4.58L1.88 1.64L3.34 4.58V0",
    "X": "M.38 .17L2.62 4.83M2.62 .17L.38 4.83",
    "Y": "M.38 .17L1.5 2.74L2.62 .17M1.5 2.74V5",
    "Z": "M0 .42H2.58L.42 4.58H3",
    "1": "M.21 1.54L1.58 .42V5",
    "2": "M.42 1.68V1.5Q.42 .42 1.5 .42T2.58 1.5C2.58 2.57 .42 3.18 .42 4.58H3",
    "3": "M.06 .42H2.16L.83 2.36H1.21Q2.18 2.36 2.18 3.4T1.16 4.58H0",
    "4": "M2.37 5V.42L.42 3.37H3.16",
    "6": "M2.16 .2Q.42 2.36 .42 3.5Q.42 4.58 1.5 4.58T2.58 3.46Q2.58 2.36 1.5 2.36Q.86 2.36 .47 2.93",
    "7": "M0 .42H2.58L.96 4.86",
    "-": "M0 2.5H2",
    "/": "M.35 4.87L2.65 .13",
    "m": "M.42 5V.42H3.36Q4.42 .42 4.42 1.54V5M1.36 .42Q2.42 .42 2.42 1.54V5",
    "s": "M3.46 .42H1.5Q.42 .42 .42 1.46T1.5 2.5H2.1Q3.18 2.5 3.18 3.54T2.1 4.58H.06",
    "d": "M2.58 0V4.58H1.38Q.42 4.58 .42 3.6V2.75Q.42 1.8 1.38 1.8H2.58",
    "b": "M.42 0V4.58H1.62Q2.58 4.58 2.58 3.6V2.75Q2.58 1.8 1.62 1.8H.42",
}
STAMP["0"] = STAMP["O"]
STAMP_WIDTH = {"I": .84, "1": 2, "3": 2.6, "4": 3.16, "E": 2.4, "F": 2.4, "L": 2.4,
               "M": 3.76, "W": 3.76, "-": 2, "m": 4.84, "s": 3.6}


def legend(word, cx, cy, width, height=5, color="#28231e"):
    widths = [STAMP_WIDTH.get(c, 3) for c in word]
    gap = (width - sum(widths)) / max(1, len(word)-1)
    x = cx - width/2
    ink = []
    for ch, w in zip(word, widths):
        ink.append(f'<path transform="translate({x:.3f} {cy-height/2:.3f}) scale(1 {height/5:.3f})" '
                   f'd="{STAMP[ch]}" fill="none" stroke="{color}" stroke-width=".84" stroke-linejoin="round"/>')
        x += w + gap
    return "".join(ink)


def draw_switch(cx, label, width):
    return (legend(label, cx, 90.5, width)
            + legend("OFF", cx-13.9, 98.75, 8.3)
            + legend("ON", cx+13.15, 98.75, 6.8))


# ---------------------------------------------------------------------------
# 1. MAIN.PNG (275x116)
# ---------------------------------------------------------------------------

def draw_speaker_medallion(cx=256.5, cy=97.5):
    parts = []
    for sx, sy in [(245.0, 86.2), (268.0, 86.2), (245.0, 108.5), (268.0, 108.5)]:
        parts.append(draw_rivet(sx, sy, 1.15))

    parts.append(f'<ellipse cx="{cx+.46}" cy="{cy+1.02}" rx="11.35" ry="10.88" fill="url(#speakerCastShadow)"/>')

    parts.append(f'<circle cx="{cx}" cy="{cy}" r="9.1" fill="url(#speakerCavity)"/>')
    step = .74
    for iy in range(-16, 17):
        for ix in range(-13, 14):
            px = (ix + .5 * (iy % 2)) * step
            py = iy * step * .77
            if px * px + py * py <= 8.55**2:
                x, y = cx + px, cy + py
                rise = .22 if (ix + iy) % 2 else -.22
                parts.append(f'<path d="M{x-.15:.2f} {y-rise/2:.2f}l.30 {rise}" stroke="#c4c0b7" stroke-width=".24" stroke-linecap="round" opacity=".78"/>')
                parts.append(f'<circle cx="{x+.19:.2f}" cy="{y+.16:.2f}" r=".18" fill="#100f0e"/>')

    parts.append(f'<circle cx="{cx}" cy="{cy}" r="8.55" fill="url(#speakerMeshShade)"/>')
    face = "M-9 0A9 9 0 1 1 9 0A9 9 0 1 1 -9 0Z"
    vents = " M-1.47 -2.7H1.47Q2.7 -2.7 2.7 -1.47V1.47Q2.7 2.7 1.47 2.7H-1.47Q-2.7 2.7 -2.7 1.47V-1.47Q-2.7 -2.7 -1.47 -2.7Z"
    for turn in range(4):
        def point(x, y):
            return " ".join(f"{v:g}" for v in ((x,y),(-y,x),(-x,-y),(y,-x))[turn])

        vents += (f" M{point(-5.04,-6.82)}A8.48 8.48 0 0 1 {point(5.04,-6.82)}"
                  f"L{point(3.22,-4.12)}Q{point(0,-5.57)} {point(-3.22,-4.12)}Z")
    ring = "M-10.38 0A10.38 10.38 0 1 1 10.38 0A10.38 10.38 0 1 1 -10.38 0Z M-8.43 0A8.43 8.43 0 1 1 8.43 0A8.43 8.43 0 1 1 -8.43 0Z"
    parts.append(f'<g transform="translate({cx} {cy})">'
                 '<circle cy=".53" r="10.07" fill="none" stroke="#45423c" stroke-width="1.03"/>'
                 f'<path d="{vents}" fill="none" stroke="#171410" stroke-opacity=".72" stroke-width=".72" transform="translate(0 .18)" stroke-linejoin="round"/>'
                 f'<path d="{face}{vents}" fill="url(#speakerBridgeSteel)" fill-rule="evenodd"/>'
                 f'<path d="{vents}" fill="none" stroke="url(#speakerRimEdge)" stroke-width=".22" stroke-opacity=".78" stroke-linejoin="round"/>'
                 f'<path d="{ring}" fill="url(#speakerRimSteel)" fill-rule="evenodd"/>'
                 '<path d="M-9.8 -2.2A10.05 10.05 0 0 1 -3.1 -9.56 M9.89 1.8A10.05 10.05 0 0 1 6.03 8.04" stroke="#fffefa" fill="none" stroke-width=".27"/>'
                 '<circle r="8.40" fill="none" stroke="#40382e" stroke-opacity=".43" stroke-width=".24"/>'
                 '<circle r="10.22" fill="none" stroke="url(#speakerRimEdge)" stroke-width=".33"/>'
                 '</g>')
    return "\n  ".join(parts)


def draw_vu_gauge(x=223.0, y=42.0, w=42.0, h=11.0, needle_mode="center"):
    """
    Authentic Nucleo MODE [ M ◠ S ] analog VU gauge:
    - Warm incandescent top bulb glow inside the recessed amber well
    - Delicate red scale line with V-shaped checkmark dips at BOTH M and S ends
    - Tall condensed M & S silkscreen letters
    - Diagonal VU needle with soft warm shadow
    """
    parts = [
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="0.5" fill="#dcbe87"/>',
        f'<ellipse cx="{x + w*0.50:.1f}" cy="{y + 4.4:.1f}" rx="18.0" ry="4.3" fill="url(#bulbGlowSoft)"/>',
        hline(x, y, w, "#5a3f15", sw=0.95),
        vline(x, y, h, "#5a3f15", sw=0.95),
        hline(x, y + h - 1, w, "#fff7db", sw=1),
        vline(x + w - 0.5, y, h, "#fff7db", sw=0.95),
        (
            f'<path d="M {x+8.4:.1f},{y+5.2:.1f} L {x+10.2:.1f},{y+7.2:.1f} '
            f'Q {x+21.0:.1f},{y+2.6:.1f} {x+31.8:.1f},{y+7.2:.1f} L {x+33.6:.1f},{y+5.2:.1f}" '
            f'fill="none" stroke="#d45e36" stroke-width="0.78" stroke-linejoin="round" stroke-linecap="round"/>'
        ),
        legend("m", x+4.5, y+4.5, 4.84, 5, "#76572b"),
        legend("s", x+w-3.4, y+4.5, 3.6, 5, "#76572b"),
    ]
    if needle_mode:
        parts.append(draw_mode_needle(x, y, needle_mode))
    return "\n  ".join(parts)


def draw_mode_needle(x, y, mode):
    start, end = {"center": (21, 21), "stereo": (27.2, 32.3), "mono": (14.8, 9.7)}[mode]
    return (
        f'<g transform="translate({x} {y})">'
        f'<path d="M{start-1} 9.95L{end} 2.1L{start+1.75} 9.95Z" fill="#67471f" opacity=".48"/>'
        f'<path d="M{start-.72} 9.95L{end-.46} 1.75H{end+.46}L{start+.72} 9.95Z" fill="url(#modeNeedle)"/>'
        '</g>'
    )


def player_metal(x, w):
    parts = frame_metal(x, 0, w, 116, x == 0, x+w == 275, top=True)
    parts.append(f'<rect x="{x}" y="76" width="{w}" height="40" fill="url(#frameShade)"/>')
    return parts


def build_main_svg(include_live=False):
    parts = player_metal(0, 275)

    # Set the steel behind the glass so the bezel owns the complete silhouette.
    parts.append('<path d="M127.8 70V64C127.8 56 134.5 50.2 142.6 50.2H195.5C203.7 50.2 210.2 56 210.2 64V70Z" fill="url(#rotaryConsoleMetal)"/>')
    # Concentric bevel surfaces around the whole amber window and the VOL/BAL cutout.
    for inset, fill in [
        (0, "url(#mainGlassMetalLip)"), (.49, "#51391b"),
        (.93, "url(#eqGoldRim)"), (1.40, "#ffe4a2"),
        (1.66, "#a36c26"), (2.03, "url(#amberGlass)"),
    ]:
        left, right = 2.75 + inset, 272.25 - inset
        top, bottom = 2.85 + inset, 69.85 - inset
        radius = 3.18 - inset
        shoulder_l, shoulder_r = 130.51 - inset, 207.49 + inset
        crest = 52.60 - inset
        glass_path = (
            f"M{left+radius} {top}H{right-radius}Q{right} {top} {right} {top+radius}"
            f"V{bottom-radius}Q{right} {bottom} {right-radius} {bottom}"
            f"H{shoulder_r+.4}Q{shoulder_r} {bottom} {shoulder_r} {bottom-.4}V64"
            f"C{shoulder_r} {crest+5.95} 202.45 {crest} 195.5 {crest}"
            f"H142.6C135.65 {crest} {shoulder_l} {crest+5.95} {shoulder_l} 64"
            f"V{bottom-.4}Q{shoulder_l} {bottom} {shoulder_l-.4} {bottom}"
            f"H{left+radius}Q{left} {bottom} {left} {bottom-radius}"
            f"V{top+radius}Q{left} {top} {left+radius} {top}Z"
        )
        parts.append(f'<path d="{glass_path}" fill="{fill}"/>')
    # 3D recessed shadow walls along top, left, and right inside amber glass!
    parts.append('<rect x="5" y="5" width="265" height="14" fill="url(#tbShadow)"/>')
    parts.append('<rect x="5" y="5" width="7" height="62.5" fill="url(#glassWallL)"/>')
    parts.append('<rect x="263" y="5" width="7" height="62.5" fill="url(#glassWallR)"/>')
    parts.append(draw_3_bulbs(5, 11.5, 265, ry=9.5))


    if include_live:
        parts.append(draw_full_title_pips(0, 0, True, main=True))

    # Tall condensed N-LOG + delicate golden italic "Reference Audio Player"
    parts.append(legend("N-LOG", 30.5, 17, 17, 6, "#9c7e49"))
    parts.append('<text x="169.5" y="19.95" text-anchor="middle" font-family="Snell Roundhand, Georgia, serif" font-style="italic" font-size="7.0" fill="#9a793c">Reference Audio Player</text>')

    # Recessed Time Display Well (22, 24, 78, 16) — clean mitered bevel + subtle 1px inner depth shadow!
    parts.append('<rect x="22.0" y="24.0" width="78.0" height="16.0" fill="#e5c792"/>')
    parts.append('<rect x="23.0" y="25.0" width="76.0" height="1.2" fill="#cfa96f" opacity="0.65"/>')
    parts.append('<rect x="23.0" y="25.0" width="1.2" height="14.0" fill="#cfa96f" opacity="0.65"/>')
    parts.append(hline(22.0, 24.0, 78.0, "#7c5e2e", sw=1.0))
    parts.append(vline(22.0, 24.0, 16.0, "#7c5e2e", sw=1.0))
    parts.append(hline(22.5, 39.0, 77.5, "#fff6db", sw=1.0))
    parts.append(vline(99.0, 24.5, 15.5, "#fff6db", sw=1.0))
    parts.append('<rect x="73.2" y="29.4" width="1.5" height="1.5" fill="#826538"/><rect x="73.2" y="34.0" width="1.5" height="1.5" fill="#826538"/>')

    # Oscilloscope / Spectrum Graphic Well (22, 42, 78, 18) with authentic 1px chamfered open corners!
    parts.append('<rect x="23.0" y="43.0" width="76.0" height="16.5" fill="#f4d9a9"/>')
    parts.append(hline(23.0, 42.0, 76.0, "#947642", sw=0.95))
    parts.append(hline(23.0, 59.5, 76.0, "#947642", sw=0.95))
    parts.append(vline(22.0, 43.0, 16.5, "#947642", sw=0.95))
    parts.append(vline(99.0, 43.0, 16.5, "#947642", sw=0.95))
    if not include_live:
        parts.append(hline(23.5, 51.0, 75.0, "#b89b66", sw=0.55))
        parts.append('<path d="M 23.5,44 Q 36,43 45,51 Q 59,41 75,51 Q 87,44 98.5,44" fill="none" stroke="#c0a36f" stroke-width="0.6"/>')
        parts.append('<path d="M 23.5,58 Q 36,59 45,51 Q 59,61 75,51 Q 87,58 98.5,58" fill="none" stroke="#c0a36f" stroke-width="0.6"/>')
        pts = []
        for xi in range(24, 99):
            t = (xi - 24) / 74.0
            env = 0.8 + 3.4 * abs(math.sin(t * math.pi * 2.5 - 0.35))
            wy = 51.0 + math.sin(xi * 1.45) * env
            pts.append(f"{xi:.1f},{wy:.2f}")
        parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#947642" stroke-width="0.65"/>')
    # Pixel-exact vis bottom tick ruler: long 3px ticks hanging DIRECTLY from y=60 every 8px + 1px dots on y=62.5!
    for tx in range(23, 100, 2):
        if (tx - 25) % 8 == 0:
            parts.append(vline(tx, 60.0, 3.5, "#947642", sw=0.9))
        else:
            parts.append(f'<rect x="{tx:.1f}" y="62.5" width="1.0" height="1.0" fill="#947642"/>')

    # Pixel-exact analog marquee tick ruler (x=109..265, baseline y=40, 1px gap, tall 3px ticks every 10px + 1px dots!)
    parts.append(hline(109.0, 39.8, 156.0, "#8d6f3d", sw=0.9))
    for tx in range(112, 265, 2):
        if (tx - 112) % 10 == 0:
            parts.append(vline(tx, 35.8, 3.0, "#8d6f3d", sw=0.85))
        else:
            parts.append(f'<rect x="{tx:.1f}" y="37.8" width="1.0" height="1.0" fill="#8d6f3d"/>')

    # Tall condensed KB/S, KHZ, MODE labels + authentic backlit VU needle box
    for label, cx, width in [("KB/S", 137.5, 15), ("KHZ", 175.5, 11), ("MODE", 213, 14.5)]:
        parts.append(legend(label, cx, 46, width, 6, "#8f7240"))
    parts.append(draw_vu_gauge(223.0, 42.0, 42.0, 11.0, needle_mode=("stereo" if include_live else "center")))

    parts.append(draw_brushed_grain(130.7, 53.05, 76.6, 16.95, edge_inset=lambda y:
        .8 + 11 * (1 - math.sqrt(1 - (max(0, 64-y)/11)**2))))
    parts.extend([
        '<rect x="168.78" y="58.28" width="1.50" height="10.53" rx=".70" fill="url(#speakerCutBevel)"/>',
        '<rect x="169.02" y="58.49" width=".81" height="9.96" rx=".40" fill="#211e1a"/>',
        '<rect x="169.41" y="58.94" width=".20" height="9.06" rx=".10" fill="#6a645a" opacity=".55"/>',
    ])
    for x, label in [(157, "VOL"), (182, "BAL")]:
        parts.append(legend(label, x+.15, 64.24, 10, 6, "#e7dfd3"))
        parts.append(legend(label, x, 64, 10, 6, "#211d18"))

    parts.append(legend("EQ", 226, 61, 6.4, 6, "#8f7240"))
    parts.append(legend("PL", 262, 61, 6, 6, "#8f7240"))
    # Full-width horizontal CD-slot seekbar trough — smoothly molded 3D metallic lip & deep rounded channel!
    parts.append('<rect x="4.5" y="73.2" width="266.0" height="6.8" rx="3.2" fill="#888176" opacity="0.55"/>')
    parts.append('<rect x="5.2" y="73.8" width="264.6" height="5.6" rx="2.6" fill="url(#seekSlot)"/>')
    parts.append('<rect x="7.5" y="74.6" width="260.0" height="2.2" rx="1.1" fill="#110e0b"/>')
    parts.append(hline(8.0, 77.5, 259.0, "#dcd7ce", sw=0.85, opacity=0.85))
    parts.append(hline(8.0, 78.4, 259.0, "#faf8f3", sw=0.85, opacity=0.92))

    # Layered stamped plate with a bevel that follows the screw reliefs.
    parts.extend([
        '<rect x="11.56" y="83.12" width="122.05" height="28.88" rx="2.75" fill="#423b31" opacity=".25" stroke="#423b31" stroke-opacity=".13" stroke-width=".72"/>',
        '<rect x="11" y="82.4" width="122" height="28.6" rx="2.65" fill="url(#transportPlateEdge)" stroke="#72695d" stroke-width=".27"/>',
        '<rect x="11.78" y="83.16" width="120.44" height="27.08" rx="2.12" fill="url(#transportPlateSteel)"/>',
    ])
    tp_inner = (
        "M20.1 85.65H123.9C125.55 85.65 126.08 87.7 128.55 89.12 "
        "Q129.9 89.9 129.9 90.77V102.83Q129.9 103.7 128.55 104.48 "
        "C126.08 105.9 125.55 107.95 123.9 107.95H20.1 "
        "C18.45 107.95 17.92 105.9 15.45 104.48Q14.1 103.7 14.1 102.83 "
        "V90.77Q14.1 89.9 15.45 89.12C17.92 87.7 18.45 85.65 20.1 85.65Z"
    )
    parts.extend([
        f'<path d="{tp_inner}" transform="translate(.22 .49)" fill="#5f574b" stroke="#5f574b" stroke-opacity=".21" stroke-width="1.18" opacity=".49"/>',
        f'<path d="{tp_inner}" fill="url(#transportPlateSteel)" stroke="url(#transportPlateEdge)" stroke-width="1.05"/>',
        f'<path d="{tp_inner}" transform="translate(.25 .22)" fill="none" stroke="#f2ede3" stroke-width=".27" opacity=".42"/>',
    ])
    parts.append(draw_brushed_grain(15.8, 89, 112.4, 16))
    for sx, sy in [(14.6, 85.8), (129.4, 85.8), (14.6, 107.6), (129.4, 107.6)]:
        parts.append(draw_rivet(sx, sy, 1.2))
    for gx in [38.4, 61.4, 84.4, 107.4]:
        parts.append(draw_milled_groove(gx, 88.5, 17.0))
    for symbol in (
        "M25.1 87.25h.8v4.65h-.8Z M26.5 89.58l3.6-2.33v4.65Z",
        "M48 87.2l5.2 2.4-5.2 2.4Z",
        "M70.8 87.4h1.8v4.4h-1.8Z M73.8 87.4h1.8v4.4h-1.8Z",
        "M93.8 87.4h4.6V92h-4.6Z",
        "M116.05 87.25l3.6 2.33-3.6 2.32Z M120.05 87.25h.8v4.65h-.8Z",
    ):
        parts.append(f'<path d="{symbol}" transform="translate(.18 .24)" fill="#f5f0e6" stroke="#f5f0e6" stroke-width=".36" stroke-linejoin="round" opacity=".79"/>')
        parts.append(f'<path d="{symbol}" fill="url(#transportEngraving)" stroke="#211c17" stroke-width=".23" stroke-linejoin="round"/>')

    # True machined hemispherical Eject crater (cx=147, cy=97)
    parts.append('<ellipse cx="146.5" cy="96.15" rx="8.15" ry="8.05" fill="url(#ejectWellShade)" opacity=".50"/>')
    for layer in range(14, 0, -1):
        u = layer / 14
        previous = (layer - 1) / 14
        opacity = (1 - previous**2)**2 - (1 - u**2)**2
        parts.append(f'<ellipse cx="147" cy="97.12" rx="7.5" ry="7.35" fill="none" '
                     f'stroke="url(#ejectRecessEdge)" stroke-width="{4.1*u:.3f}" opacity="{opacity:.4f}"/>')


    # SHUFFLE & REPEAT mechanical slide switches
    parts.append(draw_switch(179.75, "SHUFFLE", 23))
    parts.append(draw_switch(221.75, "REPEAT", 21))

    if include_live:
        parts.append(draw_toggle_lever(171.5, 95.5, on=True))
        parts.append(draw_toggle_lever(213.5, 95.5, on=True))

    # Raised speaker grille
    parts.append(draw_speaker_medallion(256.5, 97.5))

    return svg_wrap(275, 116, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 2. TITLEBAR.PNG (344x87)
# ---------------------------------------------------------------------------

def draw_clutter(x, y, active=-1):
    parts = []
    for i, ch in enumerate("OAIDV"):
        cy = y + 6 + 8*i
        parts.append(legend(ch, x+1.75, cy, STAMP_WIDTH.get(ch, 3), 4, "#7a5e32"))
        size = 2 if i == active else 1.5
        color = "#fa4a19" if i == active else "#c8542e"
        parts.append(f'<rect x="{x+6-size/2}" y="{cy-size/2}" width="{size}" height="{size}" fill="{color}" stroke="#943813" stroke-width=".22"/>')
        parts.append(hline(x+6-size/2+.25, cy-size/2+.15, size-.5, "#ffe0b3", sw=.33, opacity=.9 if i == active else .55))
        if i < 4:
            parts.append(f'<rect x="{x+.5}" y="{cy+3.25}" width="6.5" height="1.5" fill="url(#clutterDiv)"/>')
    return "".join(parts)


def build_titlebar_svg():
    parts = []
    btns = [(0, 0, False), (0, 9, True), (9, 0, False), (9, 9, True), (18, 0, False), (18, 9, True),
            (0, 18, False), (9, 18, True), (0, 27, False), (9, 27, True)]
    for bx, by, pr in btns:
        offset = {(9, 0): 7.5, (9, 9): 7.5, (18, 0): 1.5, (18, 9): 1.5}.get((bx, by), 4.5)
        parts.append(draw_tiny_pip(bx + offset, by + 6.5, pressed=pr))

    parts.append(hline(0, 39.5, 17, "#513914", sw=1.1))
    parts.append(hline(0, 40.6, 17, "#ffedbc", sw=.65))
    for tx in [17, 20, 23]:
        parts.append(f'<rect x="{tx}" y="36" width="3" height="7" fill="url(#plateGrad)"/>')
        parts.append(hline(tx, 36.4, 2.5, "#ffffff", sw=0.75))
        parts.append(vline(tx, 36, 6.5, "#ffffff", sw=0.75))
        parts.append(vline(tx + 2.2, 36.5, 6.5, "#4c463d", sw=0.75))
        parts.append(hline(tx + 0.5, 42.2, 2.5, "#4c463d", sw=0.75))

    parts.append(draw_full_title_pips(27, 0, True, main=True))
    parts.append(draw_full_title_pips(27, 15, False, main=True))
    parts.append(draw_amber_titlebar(27, 29, 275, 14, active=True, shade=True))
    parts.append(draw_amber_titlebar(27, 42, 275, 14, active=False, shade=True))

    parts.append(draw_clutter(304, 0))
    # x=312..319 is the empty strip when the column is hidden.
    for i in range(5):
        parts.append(draw_clutter(304 + i * 8, 44, i))

    return svg_wrap(344, 87, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 3. CBUTTONS.PNG (136x36)
# ---------------------------------------------------------------------------

def build_cbuttons_svg():
    parts = []
    for x, w, h, radius in [(0,23,18,3.4),(23,23,18,4.4),(46,23,18,4.4),
                            (69,23,18,4.4),(92,22,18,3.4),(114,22,16,3.4)]:
        eject = h == 16
        for row in range(2):
            parts.append(draw_transport_button(x+w/2, row*h+(8 if eject else 11.4), radius, pressed=bool(row)))
    return svg_wrap(136, 36, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 4. SHUFREP.PNG (92x85)
# ---------------------------------------------------------------------------

def build_shufrep_svg():
    parts = []
    for ry, on in [(0,False),(15,False),(30,True),(45,True)]:
        pressed = ry in (15, 45)
        for x in (3.5, 35.5):
            parts.append(draw_toggle_lever(x, ry + 6.5, on=on, pressed=pressed))

    for on in (False, True):
        for pressed in (False, True):
            x = 46 if pressed else 0
            y = 73 if on else 61
            for cx in (15, 34.5):
                parts.append(draw_sphere_btn(x + cx, y + 3.65, r=2.9, pressed=on or pressed))

    return svg_wrap(92, 85, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 5. POSBAR.PNG (307x10)
# ---------------------------------------------------------------------------

def draw_posbar_thumb(cx, y0=0.0, pressed=False):
    """
    Precision 3D Nucleo turret seekbar thumb (matching 8d03bf59.jpg):
    - Rounded rectangular 3D brushed-metal base block with deep drop shadow
    - Bright satin-white top-left chamfer & dark bottom-right 3D thickness
    - Delicate stepped/knurled top pointer turret with two micro side shoulders (• ▲ •)
    - Slim recessed orange-red vertical center groove!
    """
    dy = 0.35 if pressed else 0.0
    body_fill = "url(#sphereDown)" if pressed else "url(#plateGrad)"
    return "\n  ".join([
        # Soft cast drop shadow underneath the base block
        f'<rect x="{cx - 5.4:.2f}" y="{y0 + 3.8 + dy:.2f}" width="11.6" height="4.4" rx="1.1" fill="#2b261f" opacity="0.62"/>',
        # Rounded rectangular 3D base block
        f'<rect x="{cx - 5.6:.2f}" y="{y0 + 3.4 + dy:.2f}" width="11.2" height="3.9" rx="0.9" fill="{body_fill}" stroke="#3e3830" stroke-width="0.45"/>',
        # Bright satin-white top & left chamfer on base block
        hline(cx - 5.2, y0 + 3.6 + dy, 10.2, "#ffffff", sw=0.8, opacity=0.92),
        vline(cx - 5.3, y0 + 3.7 + dy, 3.2, "#ffffff", sw=0.75, opacity=0.88),
        hline(cx - 5.2, y0 + 6.9 + dy, 10.4, "#464037", sw=0.75, opacity=0.85),
        # Stepped top pointer turret (center pointed turret + two tiny dark side shoulder notches • ▲ •)
        f'<circle cx="{cx - 2.0:.2f}" cy="{y0 + 3.1 + dy:.2f}" r="0.62" fill="#2e2820"/>',
        f'<circle cx="{cx + 2.0:.2f}" cy="{y0 + 3.1 + dy:.2f}" r="0.62" fill="#2e2820"/>',
        f'<path d="M {cx-1.7:.2f},{y0+3.8+dy:.2f} L {cx-0.8:.2f},{y0+1.1+dy:.2f} L {cx+0.8:.2f},{y0+1.1+dy:.2f} L {cx+1.7:.2f},{y0+3.8+dy:.2f} Z" fill="{body_fill}" stroke="#3e3830" stroke-width="0.4"/>',
        f'<circle cx="{cx:.2f}" cy="{y0 + 2.1 + dy:.2f}" r="0.42" fill="#3a342c"/>',
        "".join(vline(cx+d, y0+4.62+dy, 1.86, "#574c3e", sw=.32, opacity=.84) +
                vline(cx+d+.32, y0+4.62+dy, 1.86, "#fffaf1", sw=.24, opacity=.9)
                for d in (-4.25, -3.2, -2.15, 1.6, 2.65, 3.7)),
        # Slim recessed vertical orange-red indicator groove
        f'<rect x="{cx - 0.52:.2f}" y="{y0 + 3.3 + dy:.2f}" width="1.04" height="3.4" rx="0.3" fill="#cf4524"/>',
        vline(cx + 0.55, y0 + 3.4 + dy, 3.2, "#ffffff", sw=0.32, opacity=0.55),
    ])


def draw_pledit_scroll_thumb(tx, ty, pressed=False):
    """
    Precision HD 3D pointed Playlist scrollbar thumb (pointing LEFT ◁, 8x18 cell: tx..tx+8, ty..ty+18):
    - Multi-layered soft feathered cast drop shadow onto the amber glass (ZERO 1px blocky shadow rectangles!)
    - Smooth diagonal satin-aluminum front face gradient (url(#thumbFaceGrad))
    - Vertically shaded metallic right bevel (url(#thumbRightWall)) and dark charcoal bottom bevel
    - Crisp pure white (#ffffff) top bevel, upper-left vertical wall, and upper-left nose slope
    - Dark charcoal lower-left nose slope + light silver lower-left vertical catch
    - 3D recessed horizontal orange-red indicator groove (#d84a28) at center (dy=8.0)!
    """
    dx = 0.18 if pressed else 0.0
    x0 = tx + dx
    w_path = (
        f"M {x0+2.05:.2f},{ty+2.05:.2f} L {x0+6.00:.2f},{ty+2.05:.2f} "
        f"L {x0+6.00:.2f},{ty+14.95:.2f} L {x0+2.05:.2f},{ty+14.95:.2f} "
        f"L {x0+2.05:.2f},{ty+10.50:.2f} L {x0+0.20:.2f},{ty+8.50:.2f} "
        f"L {x0+2.05:.2f},{ty+6.50:.2f} Z"
    )
    return "\n  ".join([
        # 1. Smooth 3-step feathered cast drop shadow onto the amber glass (no 1x blocky pixel stairs!)
        f'<path d="{w_path}" fill="#7c633b" transform="translate(1.45, 1.55)" opacity="0.22"/>',
        f'<path d="{w_path}" fill="#6e5630" transform="translate(1.00, 1.10)" opacity="0.28"/>',
        f'<path d="{w_path}" fill="#5c4624" transform="translate(0.55, 0.65)" opacity="0.34"/>',
        # 2. Main satin brushed-aluminum pointed thumb body
        f'<path d="{w_path}" fill="url(#thumbFaceGrad)"/>',
        # 3. Vertically shaded right metallic wall (dx=5.15..6.0) & bottom charcoal bevel
        f'<rect x="{x0+5.12:.2f}" y="{ty+2.20:.2f}" width="0.88" height="12.70" fill="url(#thumbRightWall)"/>',
        f'<rect x="{x0+2.45:.2f}" y="{ty+14.12:.2f}" width="3.55" height="0.83" fill="#58524b"/>',
        # 4. Light silver lower-left vertical catch light (dx=2.05..2.85, dy=10.5..14.5)
        f'<rect x="{x0+2.05:.2f}" y="{ty+10.50:.2f}" width="0.82" height="4.05" fill="#e2dfd9"/>',
        # 5. Pure white top bevel, upper-left vertical wall, and upper-left triangular nose facet
        f'<path d="M {x0+5.65:.2f},{ty+2.45:.2f} L {x0+2.45:.2f},{ty+2.45:.2f} L {x0+2.45:.2f},{ty+6.60:.2f} L {x0+0.62:.2f},{ty+8.45:.2f}" '
        f'fill="none" stroke="#ffffff" stroke-width="0.88" stroke-linecap="round" stroke-linejoin="round"/>',
        # 6. Dark charcoal lower-left triangular nose facet
        f'<path d="M {x0+0.65:.2f},{ty+8.72:.2f} L {x0+2.48:.2f},{ty+10.52:.2f}" '
        f'fill="none" stroke="#565049" stroke-width="0.88" stroke-linecap="round"/>',
        # 7. Recessed horizontal orange-red center indicator groove with subtle bottom light catch
        f'<rect x="{x0 + 2.90:.2f}" y="{ty + 8.32:.2f}" width="2.15" height="0.55" rx="0.2" fill="#ffffff" opacity="0.55"/>',
        f'<rect x="{x0 + 2.88:.2f}" y="{ty + 7.92:.2f}" width="2.15" height="1.12" rx="0.25" fill="#da4e2c"/>',
        "".join(hline(x0+2.68, ty+d, 2.6, "#564e42", sw=.32, opacity=.84) +
                hline(x0+2.68, ty+d+.32, 2.6, "#fff9e9", sw=.28)
                for d in (4.25, 5.45, 11, 12.2)),
    ])


def build_posbar_svg():
    # MAIN owns the full-width trough; the slider supplies only its moving thumb.
    parts = [draw_posbar_thumb(x + 14.5, pressed=pressed) for x, pressed in [(248, False), (278, True)]]
    return svg_wrap(307, 10, "\n  ".join(parts))



# ---------------------------------------------------------------------------
# 6. VOLUME.PNG (68x418) & 7. BALANCE.PNG (68x418)
# ---------------------------------------------------------------------------

def build_volume_svg():
    parts = []
    for i in range(28):
        fy = i * 15
        offset = i - 13 if i <= 13 else i - 14
        angle = -90 + offset * 135 / 13
        parts.append(draw_rotary_knob(35.0, fy + 6.5, r=5.4, angle_deg=angle))
    return svg_wrap(68, 418, "\n  ".join(parts))


def build_balance_svg():
    parts = []
    for i in range(28):
        fy = i * 15
        parts.append(draw_balance_knob(29, fy + 6.5, spread=i * 90 / 27))
    return svg_wrap(68, 418, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 8. MONOSTER.PNG (58x24)
# ---------------------------------------------------------------------------

def build_monoster_svg():
    # Without metadata MAIN shows the resting needle. Either stereo slice must cover it.
    return svg_wrap(58, 24, (
        draw_vu_gauge(-16, 1, needle_mode="stereo")
        + draw_vu_gauge(-16, 13, needle_mode=None)
        + draw_mode_needle(40, 1, "mono")
    ))


# ---------------------------------------------------------------------------
# 9. PLAYPAUS.PNG (42x9) & 10. NUMBERS.PNG (99x13) & 11. TEXT.PNG (155x13)
# ---------------------------------------------------------------------------


def build_playpaus_svg():
    parts = [
        '<rect x="0" y="0" width="42" height="9" fill="#e5c792"/>',
        '<path d="M 2.2,1.3 L 7.8,4.5 L 2.2,7.7 Z" fill="#7c6036"/>',
        '<rect x="10.8" y="1.8" width="2.0" height="5.4" fill="#7c6036"/>',
        '<rect x="14.2" y="1.8" width="2.0" height="5.4" fill="#7c6036"/>',
        '<path d="M20.45 2.45l4.1 4.1m0-4.1l-4.1 4.1" stroke="#7c6036" stroke-width="1.08" stroke-linecap="square"/>',
        '<rect x="36.2" y="0.6" width="2.6" height="3.2" fill="#7c6036"/>',
        '<rect x="39.2" y="5.2" width="2.6" height="3.2" fill="#7c6036"/>',
    ]
    return svg_wrap(42, 9, "\n  ".join(parts))


def draw_nucleo_digit(ox, oy, ch, col="#755930"):
    """
    Custom 1:1 high-contrast vector digit paths traced directly from Nucleo NUMBERS.BMP (9x13 grid):
    Matches the exact open-top '4' (thin high diagonal, lower thick vertical stem, thin crossbar, flat foot serif),
    high-contrast '2' (vertical top-left serif, thick upper-right curve, thin diagonal, thick flat foot with end serif),
    thick-top '7', thick-top '5', high-contrast '0', '1', '3', '6', '8', '9' with ZERO system-font fallback!
    """
    x = float(ox)
    y = float(oy)
    if ch == "0":
        # High-contrast oval: thick left/right vertical stems (1.55px), hairline top/bottom arches (0.75px)
        outer = (
            f"M {x+4.4:.2f},{y+1.1:.2f} C {x+6.6:.2f},{y+1.1:.2f} {x+7.6:.2f},{y+3.0:.2f} {x+7.6:.2f},{y+6.4:.2f} "
            f"C {x+7.6:.2f},{y+9.8:.2f} {x+6.6:.2f},{y+11.7:.2f} {x+4.4:.2f},{y+11.7:.2f} "
            f"C {x+2.2:.2f},{y+11.7:.2f} {x+1.2:.2f},{y+9.8:.2f} {x+1.2:.2f},{y+6.4:.2f} "
            f"C {x+1.2:.2f},{y+3.0:.2f} {x+2.2:.2f},{y+1.1:.2f} {x+4.4:.2f},{y+1.1:.2f} Z "
            f"M {x+4.4:.2f},{y+1.9:.2f} C {x+3.1:.2f},{y+1.9:.2f} {x+2.75:.2f},{y+3.4:.2f} {x+2.75:.2f},{y+6.4:.2f} "
            f"C {x+2.75:.2f},{y+9.4:.2f} {x+3.1:.2f},{y+10.9:.2f} {x+4.4:.2f},{y+10.9:.2f} "
            f"C {x+5.7:.2f},{y+10.9:.2f} {x+6.05:.2f},{y+9.4:.2f} {x+6.05:.2f},{y+6.4:.2f} "
            f"C {x+6.05:.2f},{y+3.4:.2f} {x+5.7:.2f},{y+1.9:.2f} {x+4.4:.2f},{y+1.9:.2f} Z"
        )
        return f'<path d="{outer}" fill="{col}" fill-rule="evenodd"/>'

    if ch == "1":
        # Flat top-left flag serif + thick vertical stem + wide flat horizontal bottom foot serif
        return "\n  ".join([
            f'<rect x="{x + 4.0:.2f}" y="{y + 1.3:.2f}" width="1.65" height="9.8" fill="{col}"/>',
            f'<path d="M {x+2.6:.2f},{y+2.0:.2f} L {x+5.65:.2f},{y+1.3:.2f} L {x+5.65:.2f},{y+2.55:.2f} L {x+2.6:.2f},{y+2.55:.2f} Z" fill="{col}"/>',
            f'<rect x="{x + 2.3:.2f}" y="{y + 10.85:.2f}" width="4.6" height="0.85" fill="{col}"/>',
        ])

    if ch == "2":
        # Vertical top-left serif, thin top arch, thick upper-right bowl, thin diagonal, thick flat base + right serif
        return "\n  ".join([
            # Top-left vertical hanging serif
            f'<rect x="{x + 1.5:.2f}" y="{y + 2.0:.2f}" width="0.85" height="2.0" fill="{col}"/>',
            # Thin top arch into thick upper-right bowl and tapering diagonal down to bottom-left
            f'<path d="M {x+1.6:.2f},{y+2.2:.2f} C {x+2.2:.2f},{y+1.1:.2f} {x+6.9:.2f},{y+0.9:.2f} {x+6.9:.2f},{y+4.1:.2f} '
            f'C {x+6.9:.2f},{y+6.0:.2f} {x+4.8:.2f},{y+7.6:.2f} {x+2.1:.2f},{y+10.7:.2f} '
            f'L {x+1.2:.2f},{y+10.7:.2f} C {x+3.6:.2f},{y+7.5:.2f} {x+5.25:.2f},{y+5.8:.2f} {x+5.25:.2f},{y+4.0:.2f} '
            f'C {x+5.25:.2f},{y+2.2:.2f} {x+3.8:.2f},{y+1.9:.2f} {x+2.2:.2f},{y+2.3:.2f} Z" fill="{col}"/>',
            # Thick flat horizontal bottom bar + right upturned end serif
            f'<rect x="{x + 1.15:.2f}" y="{y + 10.45:.2f}" width="6.0" height="1.25" fill="{col}"/>',
            f'<rect x="{x + 6.35:.2f}" y="{y + 9.2:.2f}" width="0.8" height="2.5" fill="{col}"/>',
        ])

    if ch == "3":
        # Vertical top-left serif, thin top arch, thick upper-right curve, crisp waist, thick lower-right bowl
        return "\n  ".join([
            f'<rect x="{x + 1.5:.2f}" y="{y + 1.9:.2f}" width="0.8" height="1.6" fill="{col}"/>',
            f'<path d="M {x+1.6:.2f},{y+2.0:.2f} C {x+2.4:.2f},{y+1.0:.2f} {x+6.6:.2f},{y+1.0:.2f} {x+6.6:.2f},{y+3.5:.2f} '
            f'C {x+6.6:.2f},{y+5.0:.2f} {x+5.3:.2f},{y+5.8:.2f} {x+3.8:.2f},{y+6.0:.2f} '
            f'L {x+3.8:.2f},{y+5.3:.2f} C {x+4.7:.2f},{y+5.1:.2f} {x+5.1:.2f},{y+4.4:.2f} {x+5.1:.2f},{y+3.5:.2f} '
            f'C {x+5.1:.2f},{y+2.2:.2f} {x+3.9:.2f},{y+1.9:.2f} {x+2.1:.2f},{y+2.2:.2f} Z" fill="{col}"/>',
            f'<rect x="{x + 2.8:.2f}" y="{y + 5.65:.2f}" width="2.8" height="0.9" fill="{col}"/>',
            f'<path d="M {x+4.2:.2f},{y+5.7:.2f} C {x+6.2:.2f},{y+5.7:.2f} {x+7.2:.2f},{y+6.8:.2f} {x+7.2:.2f},{y+8.7:.2f} '
            f'C {x+7.2:.2f},{y+10.8:.2f} {x+5.5:.2f},{y+11.7:.2f} {x+3.4:.2f},{y+11.7:.2f} '
            f'C {x+2.1:.2f},{y+11.7:.2f} {x+1.2:.2f},{y+11.3:.2f} {x+1.1:.2f},{y+10.5:.2f} '
            f'L {x+2.0:.2f},{y+10.3:.2f} C {x+2.3:.2f},{y+10.8:.2f} {x+3.1:.2f},{y+10.95:.2f} {x+4.0:.2f},{y+10.9:.2f} '
            f'C {x+5.1:.2f},{y+10.8:.2f} {x+5.55:.2f},{y+9.9:.2f} {x+5.55:.2f},{y+8.6:.2f} '
            f'C {x+5.55:.2f},{y+7.1:.2f} {x+4.9:.2f},{y+6.4:.2f} {x+3.6:.2f},{y+6.4:.2f} Z" fill="{col}"/>',
        ])

    if ch == "4":
        # Open-top high-contrast Nucleo '4':
        # 1. Slender diagonal from top (5.6, 1.2) down-left to (0.9, 8.2)
        # 2. Slender horizontal crossbar at y=7.8..8.6 from x=0.8..7.8
        # 3. Thick vertical right stem (x=5.0..6.65) starting LOWER at y=3.3 down to y=11.3
        # 4. Wide flat horizontal bottom foot serif (x=3.5..7.8, y=10.85..11.7)
        return "\n  ".join([
            f'<path d="M {x+5.2:.2f},{y+1.2:.2f} L {x+5.95:.2f},{y+1.2:.2f} L {x+1.75:.2f},{y+8.2:.2f} L {x+0.85:.2f},{y+8.2:.2f} Z" fill="{col}"/>',
            f'<rect x="{x + 0.85:.2f}" y="{y + 7.75:.2f}" width="6.95" height="0.88" fill="{col}"/>',
            f'<rect x="{x + 5.0:.2f}" y="{y + 3.3:.2f}" width="1.65" height="8.1" fill="{col}"/>',
            f'<rect x="{x + 3.55:.2f}" y="{y + 10.85:.2f}" width="4.25" height="0.85" fill="{col}"/>',
        ])

    if ch == "5":
        # Thick top bar (x=2.3..6.8), thin left vertical drop, thick waist arch, thick lower-right bowl
        return "\n  ".join([
            f'<rect x="{x + 2.3:.2f}" y="{y + 1.2:.2f}" width="4.6" height="1.15" fill="{col}"/>',
            f'<rect x="{x + 2.0:.2f}" y="{y + 1.2:.2f}" width="0.85" height="4.4" fill="{col}"/>',
            f'<path d="M {x+2.0:.2f},{y+4.7:.2f} C {x+3.4:.2f},{y+4.2:.2f} {x+7.1:.2f},{y+4.5:.2f} {x+7.1:.2f},{y+8.1:.2f} '
            f'C {x+7.1:.2f},{y+10.6:.2f} {x+5.4:.2f},{y+11.7:.2f} {x+3.2:.2f},{y+11.7:.2f} '
            f'C {x+2.0:.2f},{y+11.7:.2f} {x+1.1:.2f},{y+11.3:.2f} {x+1.0:.2f},{y+10.5:.2f} '
            f'L {x+1.9:.2f},{y+10.3:.2f} C {x+2.2:.2f},{y+10.8:.2f} {x+3.0:.2f},{y+10.95:.2f} {x+3.8:.2f},{y+10.9:.2f} '
            f'C {x+5.0:.2f},{y+10.8:.2f} {x+5.45:.2f},{y+9.7:.2f} {x+5.45:.2f},{y+8.2:.2f} '
            f'C {x+5.45:.2f},{y+6.3:.2f} {x+4.4:.2f},{y+5.6:.2f} {x+2.0:.2f},{y+5.8:.2f} Z" fill="{col}"/>',
        ])

    if ch == "6":
        # Flat top terminal curving down into thick left arc + thin waist arch + thick right lower bowl
        p6 = (
            f"M {x+6.4:.2f},{y+1.3:.2f} L {x+6.4:.2f},{y+2.1:.2f} "
            f"C {x+4.2:.2f},{y+2.1:.2f} {x+2.85:.2f},{y+3.5:.2f} {x+2.8:.2f},{y+5.6:.2f} "
            f"C {x+3.5:.2f},{y+5.0:.2f} {x+4.3:.2f},{y+4.8:.2f} {x+5.1:.2f},{y+4.8:.2f} "
            f"C {x+6.6:.2f},{y+4.8:.2f} {x+7.4:.2f},{y+6.1:.2f} {x+7.4:.2f},{y+8.3:.2f} "
            f"C {x+7.4:.2f},{y+10.5:.2f} {x+6.2:.2f},{y+11.7:.2f} {x+4.4:.2f},{y+11.7:.2f} "
            f"C {x+2.3:.2f},{y+11.7:.2f} {x+1.2:.2f},{y+10.1:.2f} {x+1.2:.2f},{y+7.1:.2f} "
            f"C {x+1.2:.2f},{y+3.3:.2f} {x+3.1:.2f},{y+1.3:.2f} {x+6.4:.2f},{y+1.3:.2f} Z "
            f"M {x+4.4:.2f},{y+5.6:.2f} C {x+3.5:.2f},{y+5.6:.2f} {x+2.8:.2f},{y+6.1:.2f} {x+2.8:.2f},{y+8.2:.2f} "
            f"C {x+2.8:.2f},{y+10.1:.2f} {x+3.4:.2f},{y+10.95:.2f} {x+4.4:.2f},{y+10.95:.2f} "
            f"C {x+5.4:.2f},{y+10.95:.2f} {x+5.8:.2f},{y+10.0:.2f} {x+5.8:.2f},{y+8.3:.2f} "
            f"C {x+5.8:.2f},{y+6.5:.2f} {x+5.3:.2f},{y+5.6:.2f} {x+4.4:.2f},{y+5.6:.2f} Z"
        )
        return f'<path d="{p6}" fill="{col}" fill-rule="evenodd"/>'

    if ch == "7":
        # Short vertical left hanging serif + thick horizontal top bar + slender curved diagonal stem
        return "\n  ".join([
            f'<rect x="{x + 1.3:.2f}" y="{y + 1.3:.2f}" width="0.8" height="2.1" fill="{col}"/>',
            f'<rect x="{x + 1.3:.2f}" y="{y + 1.3:.2f}" width="6.2" height="1.35" fill="{col}"/>',
            f'<path d="M {x+6.6:.2f},{y+2.4:.2f} L {x+7.5:.2f},{y+2.4:.2f} L {x+4.2:.2f},{y+11.7:.2f} L {x+3.05:.2f},{y+11.7:.2f} Z" fill="{col}"/>',
        ])

    if ch == "8":
        # High-contrast figure-eight with thick diagonal waist band
        p8 = (
            f"M {x+4.5:.2f},{y+1.1:.2f} C {x+6.3:.2f},{y+1.1:.2f} {x+7.2:.2f},{y+2.1:.2f} {x+7.2:.2f},{y+3.5:.2f} "
            f"C {x+7.2:.2f},{y+4.6:.2f} {x+6.4:.2f},{y+5.4:.2f} {x+5.5:.2f},{y+5.8:.2f} "
            f"C {x+6.8:.2f},{y+6.4:.2f} {x+7.5:.2f},{y+7.3:.2f} {x+7.5:.2f},{y+8.8:.2f} "
            f"C {x+7.5:.2f},{y+10.6:.2f} {x+6.2:.2f},{y+11.7:.2f} {x+4.4:.2f},{y+11.7:.2f} "
            f"C {x+2.5:.2f},{y+11.7:.2f} {x+1.3:.2f},{y+10.6:.2f} {x+1.3:.2f},{y+8.9:.2f} "
            f"C {x+1.3:.2f},{y+7.5:.2f} {x+2.1:.2f},{y+6.6:.2f} {x+3.4:.2f},{y+6.0:.2f} "
            f"C {x+2.2:.2f},{y+5.4:.2f} {x+1.6:.2f},{y+4.6:.2f} {x+1.6:.2f},{y+3.5:.2f} "
            f"C {x+1.6:.2f},{y+2.0:.2f} {x+2.7:.2f},{y+1.1:.2f} {x+4.5:.2f},{y+1.1:.2f} Z "
            f"M {x+4.5:.2f},{y+1.85:.2f} C {x+3.4:.2f},{y+1.85:.2f} {x+2.95:.2f},{y+2.5:.2f} {x+2.95:.2f},{y+3.4:.2f} "
            f"C {x+2.95:.2f},{y+4.4:.2f} {x+3.7:.2f},{y+4.9:.2f} {x+4.8:.2f},{y+5.4:.2f} "
            f"C {x+5.6:.2f},{y+5.0:.2f} {x+5.95:.2f},{y+4.3:.2f} {x+5.95:.2f},{y+3.4:.2f} "
            f"C {x+5.95:.2f},{y+2.4:.2f} {x+5.4:.2f},{y+1.85:.2f} {x+4.5:.2f},{y+1.85:.2f} Z "
            f"M {x+4.1:.2f},{y+6.4:.2f} C {x+3.1:.2f},{y+6.9:.2f} {x+2.75:.2f},{y+7.7:.2f} {x+2.75:.2f},{y+8.9:.2f} "
            f"C {x+2.75:.2f},{y+10.2:.2f} {x+3.4:.2f},{y+10.95:.2f} {x+4.4:.2f},{y+10.95:.2f} "
            f"C {x+5.4:.2f},{y+10.95:.2f} {x+6.0:.2f},{y+10.2:.2f} {x+6.0:.2f},{y+8.9:.2f} "
            f"C {x+6.0:.2f},{y+7.6:.2f} {x+5.2:.2f},{y+6.9:.2f} {x+4.1:.2f},{y+6.4:.2f} Z"
        )
        return f'<path d="{p8}" fill="{col}" fill-rule="evenodd"/>'

    if ch == "9":
        # 180-deg rotational mirror of '6': thick upper bowls, thin inner waist, thick right stem into flat bottom-left tail
        p9 = (
            f"M {x+4.4:.2f},{y+1.1:.2f} C {x+6.5:.2f},{y+1.1:.2f} {x+7.6:.2f},{y+2.7:.2f} {x+7.6:.2f},{y+5.7:.2f} "
            f"C {x+7.6:.2f},{y+9.5:.2f} {x+5.7:.2f},{y+11.5:.2f} {x+2.4:.2f},{y+11.5:.2f} "
            f"L {x+2.4:.2f},{y+10.7:.2f} C {x+4.6:.2f},{y+10.7:.2f} {x+5.95:.2f},{y+9.3:.2f} {x+6.0:.2f},{y+7.2:.2f} "
            f"C {x+5.3:.2f},{y+7.8:.2f} {x+4.5:.2f},{y+8.0:.2f} {x+3.7:.2f},{y+8.0:.2f} "
            f"C {x+2.2:.2f},{y+8.0:.2f} {x+1.4:.2f},{y+6.7:.2f} {x+1.4:.2f},{y+4.5:.2f} "
            f"C {x+1.4:.2f},{y+2.3:.2f} {x+2.6:.2f},{y+1.1:.2f} {x+4.4:.2f},{y+1.1:.2f} Z "
            f"M {x+4.4:.2f},{y+1.85:.2f} C {x+3.4:.2f},{y+1.85:.2f} {x+3.0:.2f},{y+2.8:.2f} {x+3.0:.2f},{y+4.5:.2f} "
            f"C {x+3.0:.2f},{y+6.3:.2f} {x+3.5:.2f},{y+7.2:.2f} {x+4.4:.2f},{y+7.2:.2f} "
            f"C {x+5.3:.2f},{y+7.2:.2f} {x+6.0:.2f},{y+6.7:.2f} {x+6.0:.2f},{y+4.6:.2f} "
            f"C {x+6.0:.2f},{y+2.7:.2f} {x+5.4:.2f},{y+1.85:.2f} {x+4.4:.2f},{y+1.85:.2f} Z"
        )
        return f'<path d="{p9}" fill="{col}" fill-rule="evenodd"/>'

    return ""


def build_numbers_svg():
    # Custom 1:1 vector digit paths traced directly from Nucleo NUMBERS.BMP (zero font fallback!)
    parts = ['<rect x="0" y="0" width="99" height="13" fill="#e5c792"/>']
    for i, ch in enumerate("0123456789"):
        parts.append(draw_nucleo_digit(i * 9, 0, ch, col="#755930"))
    return svg_wrap(99, 13, "\n  ".join(parts))


def build_text_svg(decoded):
    im = Image.open(decoded / "TEXT_decoded.png").convert("RGB")
    w, h = im.size
    parts = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="#f4d9a9"/>']
    for y in range(h):
        for x in range(w):
            r, g, b = im.getpixel((x, y))
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum < 155:
                parts.append(f'<rect x="{x + 0.03:.2f}" y="{y + 0.03:.2f}" width="0.94" height="0.94" rx="0.14" fill="#826539"/>')
            elif lum < 192:
                parts.append(f'<rect x="{x + 0.06:.2f}" y="{y + 0.06:.2f}" width="0.88" height="0.88" rx="0.14" fill="#b39562"/>')
    return svg_wrap(w, h, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 12. EQMAIN.PNG (275x315)
# ---------------------------------------------------------------------------

def draw_eq_slot(x, y, w=14, h=63, frame_idx=None, include_u_pocket=False):
    parts = []
    center = x + EQ_SLOT_CENTER
    if include_u_pocket:
        for inset, fill in [(0, "eqPocketBevel"), (.68, "eqPocketFloor")]:
            radius = 5.12 - inset
            left, right = center - radius, center + radius
            top, end = y + .35 + inset*.36, y + h + 2.25 - inset
            shoulder = end - radius
            path = (f"M{left+.82} {top}H{right-.82}Q{right} {top} {right} {top+.86}"
                    f"V{shoulder}A{radius} {radius} 0 0 1 {left} {shoulder}"
                    f"V{top+.86}Q{left} {top} {left+.82} {top}Z")
            parts.append(f'<path d="{path}" fill="url(#{fill})"/>')
        if frame_idx is None:
            return "".join(parts)

    # Rounded-end 3D recessed bevel around the vertical black slot:
    # Dark top-left outer crease + crisp white catch ONLY on the right vertical wall and bottom edge!
    parts.extend([
        f'<rect x="{x + 3.39:.2f}" y="{y + 0.45:.2f}" width="4.09" height="59.8" rx="1.05" fill="#4e473d" opacity="0.78"/>',
        f'<path d="M {x+7.22:.2f},{y+1.1:.2f} L {x+7.22:.2f},{y+59.7:.2f} Q {x+7.22:.2f},{y+60.25:.2f} {x+6.6:.2f},{y+60.25:.2f} L {x+4.2:.2f},{y+60.25:.2f}" '
        f'fill="none" stroke="#f7f4ed" stroke-width="0.54" stroke-linecap="round" opacity="0.72"/>',
        f'<rect x="{center - 1.75:.2f}" y="{y + 0.80:.2f}" width="3.5" height="59.15" rx="0.82" fill="#070605"/>',
    ])

    # Slender 0.96px central incandescent filament needle inside the jet-black slot (walls stay deep black!)
    if frame_idx is not None:
        slot_top = y + 1.4
        slot_bot = y + 59.4
        # 1. Upper upward-shining filament needle: peak @ y + (48 - 2*f)
        u_peak = y + (48.0 - 2.0 * frame_idx)
        cy0 = max(slot_top, u_peak - 13.0)
        cy1 = min(slot_bot, u_peak + 3.2)
        if cy1 - cy0 > 0.8:
            parts.append(f'<rect x="{center - 1.18:.2f}" y="{cy0:.2f}" width="2.36" height="{cy1 - cy0:.2f}" rx="0.6" fill="url(#eqCometUp)" opacity="0.78"/>')
            parts.append(f'<rect x="{center - 0.48:.2f}" y="{cy0:.2f}" width="0.96" height="{cy1 - cy0:.2f}" rx="0.45" fill="url(#eqCometUp)"/>')
            if slot_top + 1.0 <= u_peak <= slot_bot - 1.0:
                parts.append(f'<ellipse cx="{center:.2f}" cy="{u_peak:.2f}" rx=".78" ry="1.44" fill="#fffbd5" opacity=".94"/>')

        # 2. Lower downward-shining filament needle: peak @ y + (68 - 2*f)
        l_peak = y + (68.0 - 2.0 * frame_idx)
        ly0 = max(slot_top, l_peak - 3.2)
        ly1 = min(slot_bot, l_peak + 13.0)
        if ly1 - ly0 > 0.8:
            parts.append(f'<rect x="{center - 1.18:.2f}" y="{ly0:.2f}" width="2.36" height="{ly1 - ly0:.2f}" rx="0.6" fill="url(#eqCometDown)" opacity="0.78"/>')
            parts.append(f'<rect x="{center - 0.48:.2f}" y="{ly0:.2f}" width="0.96" height="{ly1 - ly0:.2f}" rx="0.45" fill="url(#eqCometDown)"/>')
            if slot_top + 1.0 <= l_peak <= slot_bot - 1.0:
                parts.append(f'<ellipse cx="{center:.2f}" cy="{l_peak:.2f}" rx=".78" ry="1.44" fill="#fffbd5" opacity=".94"/>')

    return "\n  ".join(parts)


def draw_eq_shared_ticks(tx, y0=38.0):
    """
    Authentic Nucleo 21-mark alternating (DASH, DOT, DASH, DOT...) graduated tick column between EQ sliders
    (matching 5fe7b777.png & 9ec47107.png: crisp dark ticks without distracting white underlines!):
    - Even steps (0, 2, 4, 6, 8, 12, 14, 16, 18, 20): 3.0px wide major horizontal dash (rx=0.44)
    - Odd steps (1, 3, 5, 7, 9, 11, 13, 15, 17, 19): SINGLE circular drilled minor dot (<circle r="0.58"/>)
    - Step 10 (y = y0 + 30.0 = 68.0): 4.2px wide orange-red 0 dB center dash!
    """
    parts = []
    cx = tx + 0.55
    for step in range(21):
        ty = y0 + step * 3.0
        if step == 10:
            parts.append(f'<rect x="{cx - 2.15:.2f}" y="{ty + 0.30:.2f}" width="4.3" height="1.15" rx="0.45" fill="#e8e2d8" opacity="0.38"/>')
            parts.append(f'<rect x="{cx - 2.15:.2f}" y="{ty - 0.05:.2f}" width="4.3" height="1.05" rx="0.45" fill="#b83416"/>')
        elif step % 2 == 0:
            parts.append(f'<rect x="{cx - 1.48:.2f}" y="{ty - 0.04:.2f}" width="2.96" height="0.98" rx="0.44" fill="#1e1a15"/>')
        else:
            parts.append(f'<circle cx="{cx:.2f}" cy="{ty + 0.45:.2f}" r="0.58" fill="#1e1a15"/>')
    return "\n  ".join(parts)


def draw_boost_damp_section():
    # All faces taper to the same tangent at either shoulder of the stamped panel.
    def facet(edge, upper, lower, fill, opacity=1):
        a, b, u = upper
        c, d, v = lower
        path = (f"M37 {edge}C{a} {edge} {b} {u} 54.5 {u}S{109-a} {edge} 72 {edge}"
                f"C{109-c} {edge} {109-d} {v} 54.5 {v}S{c} {edge} 37 {edge}Z")
        return f'<path d="{path}" fill="url(#{fill})" opacity="{opacity}"/>'

    def tab(y):
        return [
            f'<rect x="49.5" y="{y+.1}" width="10" height="2.7" rx=".5" fill="#231e18" opacity=".45"/>',
            f'<rect x="49.6" y="{y}" width="9.8" height="2.5" rx=".42" fill="#231e18" opacity=".82"/>',
            f'<rect x="49.8" y="{y+.1}" width="9.2" height="2.15" rx=".3" fill="url(#softTabGrad)"/>',
            f'<rect x="57.7" y="{y+.1}" width="1.3" height="2.15" rx=".2" fill="#322c24" opacity=".58"/>',
            hline(49.9, y+.15, 8.7, "#ffffff", sw=.48, opacity=.90),
            hline(49.9, y+2.15, 9.1, "#2a251e", sw=.55, opacity=.88),
            *[vline(50.35+k*.62, y+.35, 1.6, "#4e483e" if k%2 == 0 else "#e6e1d8", sw=.25, opacity=.22) for k in range(13)],
        ]

    parts = [
        facet(37.65, (44, 48, 37.65), (46.8, 48.3, 43.2), "boostPocketShade"),
        facet(37.65, (49, 49, 40.76), (47.6, 48.6, 42.76), "foldShade", .23),
        facet(37.65, (48.75, 48.8, 41.64), (47.8, 48.6, 42.82), "foldShade", .32),
        facet(37.65, (48, 48.5, 42.37), (43.8, 47.4, 43.99), "foldLight", .45),
        facet(37.65, (47.2, 48.5, 42.91), (45.35, 47.9, 43.46), "foldLight", .83),
    ]
    # Preserve the straight highlight under the display through the bend.
    deck = "M2 37.65H37C46.8 37.65 48.3 43.2 54.5 43.2S62.2 37.65 72 37.65H273"
    for index in range(14, 0, -1):
        radius, inner = index / 14, (index-1) / 14
        opacity = .92 * ((1-inner**2)**2 - (1-radius**2)**2)
        parts.append(f'<path d="{deck}" fill="none" stroke="url(#eqDeckLipLight)" stroke-width="{1.75*radius:.3f}" '
                     f'stroke-linecap="round" opacity="{opacity:.4f}"/>')
    parts.extend([
        *tab(37.72),

        legend("BOOST", 54.75, 47.5, 18),

        '<rect x="42" y="56.08" width="25.9" height="26.3" rx="2.75" fill="#4b4032" opacity=".32"/>',
        '<rect x="41.5" y="55.5" width="25.8" height="26.2" rx="2.55" fill="url(#boostPlateBevel)"/>',
        '<rect x="42.05" y="56.04" width="24.7" height="25.05" rx="2.02" fill="url(#boostPlateFace)"/>',

        # True machined hemispherical concave crater inside BOOST/DAMP plate
        draw_soft_well(54.5, 68.6),

        # 4 precision 3D Phillips cross-head micro-screws in corners
        draw_rivet(44.4, 58.4, 1.32),
        draw_rivet(64.4, 58.4, 1.32),
        draw_rivet(44.4, 78.8, 1.32),
        draw_rivet(64.4, 78.8, 1.32),

        # Delicate recessed red-orange 0db dashes left & right inside plate
        hline(43.2, 68.2, 2.6, "#b83416", sw=0.95),
        hline(63.0, 68.2, 2.6, "#b83416", sw=0.95),

        # Center satin dome button with dark outer ring & deep crater shadow
        draw_sphere_btn(54.5, 68.6, r=3.1, pressed=False, deep_shadow=True),

        legend("DAMP", 54.9, 88.5, 15),

        facet(99.96, (45.8, 48.1, 93.45), (44, 48, 99.96), "dampPocketGlow"),
        facet(99.96, (40.15, 46.9, 92.01), (46.8, 48.3, 93.78), "foldShade", .19),
        facet(99.96, (41.25, 47.4, 92.53), (47, 48.7, 93.98), "foldShade", .34),
        facet(99.96, (43.32, 47.92, 93.08), (46.85, 48.64, 94.05), "foldShade", .84),
        facet(99.96, (46.85, 48.64, 94.05), (48.6, 49.5, 95.22), "foldLight", .28),
        facet(99.96, (46.85, 48.64, 94.05), (47.5, 49.04, 94.39), "foldLight", .52),
        *tab(97.48),
    ])
    return "\n  ".join(parts)


def draw_eq_status(cx, cy, *, on=False, pressed=False):
    # The collar adds .28 pt. Fit its 6 pt silhouette exactly within the first six rows.
    button = draw_sphere_btn(cx, cy, r=2.72, pressed=pressed)
    if on:
        y = cy + (.18 if pressed else 0)
        button += (f'<circle cx="{cx}" cy="{y}" r="3" fill="url(#eqLampGlow)"/>'
                   f'<circle cx="{cx}" cy="{y}" r="1.92" fill="url(#eqLampCore)"/>'
                   f'<circle cx="{cx-.55}" cy="{y-.62}" r=".42" fill="#fffde8" opacity=".86"/>')
    return button


def build_eqmain_body_parts(knob_frames=None):
    parts = [
        '<rect x="0" y="0" width="275" height="116" fill="url(#brushedDeckMetal)"/>',
        draw_brushed_grain(0, 0, 275, 116),
        '<rect width="275" height="3.25" fill="url(#frameLight)"/>',
        hline(0, 0, 275, "#fffefa", sw=.5),
        # Keep the EQ face intact between the two full-height MAIN bevels.
        *player_metal(0, 3),
        *player_metal(272, 3),

        '<rect x="3.05" y="3.05" width="268.9" height="34.2" rx="2.75" fill="#54452f"/>',
        '<rect x="3.61" y="3.61" width="267.78" height="33.08" rx="2.25" fill="url(#eqGoldRim)"/>',
        '<rect x="4.48" y="4.48" width="266.04" height="31.34" rx="1.63" fill="#70460f"/>',
        '<rect x="5.11" y="5.14" width="264.78" height="30.07" rx="1.12" fill="url(#amberGlass)"/>',
        '<rect x="5.3" y="5.24" width="264.4" height="13.8" rx="1.02" fill="url(#tbShadow)"/>',
        '<rect x="5.3" y="5.24" width="7.5" height="29.65" rx="1" fill="url(#glassWallL)"/>',
        '<rect x="262.2" y="5.24" width="7.5" height="29.65" rx="1" fill="url(#glassWallR)"/>',
        draw_3_bulbs(5, 8.8, 265, ry=11),
        '<rect x="3.88" y="3.88" width="267.24" height="32.54" rx="2.03" fill="none" stroke="#fff0b3" stroke-opacity=".66" stroke-width=".31"/>',

        '<rect x="84" y="15" width="117" height="19.4" rx=".46" fill="url(#eqGraphFill)"/>',
    ]
    # EQMAIN supplies only vertical ticks. The moving PREAMP line comes from row 314.
    for gx in range(88, 197, 12):
        parts.append(vline(gx + .1, 17, 15, "#b39560", sw=.8, opacity=.81))
        parts.append(vline(gx + .9, 17, 15, "#ffefc3", sw=.27, opacity=.66))
    parts.extend([
        '<path d="M84 15H201L199 17.8H86Z" fill="url(#eqGraphTopShade)"/>',
        '<path d="M84 15L86 17.8V32L84 34Z" fill="url(#eqGraphSideShade)"/>',
        '<path d="M84 34L86 32H199L201 34.4H84Z" fill="url(#eqGraphLowerLip)" opacity=".62"/>',
        '<path d="M199 17.8L201 15V34.4L199 32Z" fill="url(#eqGraphRightLip)"/>',
        '<ellipse cx="137" cy="15.6" rx="28" ry="5.8" fill="url(#bulbGlowSoft)"/>',
    ])

    for x in (23, 49):
        parts.append(draw_eq_plunger_icon(x, 16, pushed_in=True))
        parts.append(draw_eq_plunger_icon(x, 23, pushed_in=False))
    for cy, label, w in [(17, "ON", 7), (24, "OFF", 9)]:
        for left in (29, 64):
            parts.append(legend(label, left+w/2, cy, w, 6, "#634b20"))
        parts.append(legend("AT", 59, cy, 6.35, 6, "#634b20"))

    # The preset button and its shadow occupy x=225..231. Leave three clear columns on each side.
    parts.append('<path d="M213 24v-6h1v6Z M215 24v-4h1v4Z M217 24v-2h1v2Z M219 24v-5h1v5Z M221 24v-4h1v4Z" fill="url(#presetBars)"/>')
    parts.append(legend("PRESETS", 247.5, 21, 25, 6, "#6e5326"))

    # The first and last dots and the red zero tick set the three label centres.
    high, zero, low = 41.5, 68.5, 95.5
    for x in (7.8, 258.8):
        for cy in (high, low):
            parts.append(f'<rect x="{x}" y="{cy-.44:.2f}" width="3.3" height="0.88" fill="#1e1a15"/>')
        parts.append(f'<rect x="{x+1.21:.2f}" y="{high-1.65:.2f}" width="0.88" height="3.3" fill="#1e1a15"/>')
    parts.append('<rect x="9.01" y="45.8" width="0.88" height="45.8" fill="url(#eqAxisFade)"/>')
    parts.append('<rect x="7.8" y="47.5" width="3.3" height="0.88" fill="#1e1a15"/>')
    parts.append('<rect x="7.8" y="88.8" width="3.3" height="0.88" fill="#1e1a15"/>')

    # Sculpted BOOST / DAMP section
    parts.append(draw_boost_damp_section())

    for cy in (high, low):
        parts.append(legend("20", 265.85, cy, 6.5))
    parts.append(legend("0db", 263.5, zero, 11))

    # The same eleven slot axes locate the knobs and their engraved legends.
    sxs = [21] + list(range(78, 241, 18))
    labels = [("PREAMP", 22), ("60", 7), ("170", 10), ("310", 9), ("600", 11), ("1K", 6),
              ("3K", 6.5), ("6K", 7), ("12K", 10), ("14K", 10), ("16K", 10)]
    for sx, (label, width) in zip(sxs, labels, strict=True):
        parts.append(legend(label, sx + EQ_SLOT_CENTER, 109.5, width))

    for idx, sx in enumerate(sxs):
        f_idx = knob_frames[idx] if knob_frames is not None else None
        parts.append(draw_eq_slot(sx, 38, 14, 63, frame_idx=f_idx, include_u_pocket=True))

    # Shared graduated tick columns
    tick_xs = [16.5, 35.5, 73.5, 92.5, 110.5, 128.5, 146.5, 164.5, 182.5, 200.5, 218.5, 236.5, 254.5]
    for tx in tick_xs:
        parts.append(draw_eq_shared_ticks(tx, 38.0))

    # Optional live spherical 11x11 knobs (for PREVIEW) with knurled outer collar & dark slider stem!
    if knob_frames is not None:
        for sx, f_idx in zip(sxs, knob_frames):
            ky_center = 38 + math.floor((27 - f_idx) * 51 / 27) + 4.65
            parts.append(draw_sphere_btn(sx + EQ_SLOT_CENTER, ky_center, r=4.1, pressed=False, deep_shadow=True, eq_knob=True))

    return parts


def build_eqmain_svg():
    parts = build_eqmain_body_parts(knob_frames=None)

    for by, pr in [(116, False), (125, True)]:
        parts.append(draw_tiny_pip(1.5, by + 6.5, pressed=pr))
    for bx, on, pressed in [(10,False,False),(69,True,False),(128,False,True),(187,True,True)]:
        for dx in (4, 30):
            parts.append(draw_eq_status(bx+dx, 122, on=on, pressed=pressed))

    parts.append(draw_full_title_pips(0, 134, True))
    parts.append(draw_full_title_pips(0, 149, False))

    # MacAmp places the 11 pt sprite one point inside each 14 pt slot.
    parts.append(draw_sphere_btn(EQ_SLOT_CENTER - 1, 168.65, r=4.1, pressed=False, deep_shadow=True, eq_knob=True))
    parts.append(draw_sphere_btn(EQ_SLOT_CENTER - 1, 180.65, r=4.1, pressed=True, deep_shadow=True, eq_knob=True))

    for idx in range(28):
        row, col = idx // 14, idx % 14
        sx = 13 + col * 15
        sy = 164 + row * 65
        parts.append(draw_eq_slot(sx, sy, 14, 63, frame_idx=idx, include_u_pocket=False))

    for py, pressed in [(164, False), (176, True)]:
        parts.append(draw_eq_status(235, py+3, pressed=pressed))

    # The plot grid is baked into the window; the atlas retains the live curve palette and zero line.
    for i, col in enumerate(EQ_GRAPH_19_COLORS):
        parts.append(f'<rect x="115" y="{294 + i}" width="1" height="1" fill="{col}"/>')
    parts.append(hline(2, 314, 109, "#ccae78"))

    return svg_wrap(275, 315, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 13. EQ_EX.PNG (275x82)
# ---------------------------------------------------------------------------

def build_eq_ex_svg():
    parts = []
    for y, act in [(0, True), (15, False)]:
        parts.append(draw_amber_titlebar(0, y, 275, 14, active=act, shade=False, show_left_pip=False, right_pips=2))
        parts.append(hline(4, y + 13, 267, "#fff6d8", sw=1.0))
        parts.append(hline(61, y + 8.5, 96, "#3a280d", sw=1.4))
        parts.append(hline(61, y + 10.0, 96, "#fff7d6", sw=0.9))
        parts.append(hline(164, y + 8.5, 42, "#3a280d", sw=1.4))
        parts.append(hline(164, y + 10.0, 42, "#fff7d6", sw=0.9))
    for tx in [1, 4, 7, 11, 14, 17]:
        parts.append(f'<rect x="{tx}" y="30" width="3" height="7" fill="url(#plateGrad)"/>')
        parts.append(hline(tx, 30, 2.5, "#ffffff", sw=0.75))
        parts.append(vline(tx, 30, 6.5, "#ffffff", sw=0.75))
        parts.append(vline(tx + 2.2, 30.5, 6.5, "#4c463d", sw=0.75))
        parts.append(hline(tx + 0.5, 36.2, 2.5, "#4c463d", sw=0.75))
    for bx, by, pr in [(1, 38, False), (1, 47, True), (11, 38, False), (11, 47, True)]:
        parts.append(draw_tiny_pip(bx + (1.5 if bx == 11 else 4.5), by + 6.5, pressed=pr))
    return svg_wrap(275, 82, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 14. PLEDIT.PNG (280x186)
# ---------------------------------------------------------------------------

def draw_pledit_popup_glyph(rx, ry, kind):
    """All 16 authentic crisp Nucleo PLEDIT popup menu mini-icons!"""
    c = "#464037"
    if kind == "url":
        return (
            f'<circle cx="{rx - 1.2:.1f}" cy="{ry - 1.2:.1f}" r="1.4" fill="none" stroke="{c}" stroke-width="0.85"/>'
            f'<circle cx="{rx + 1.0:.1f}" cy="{ry + 1.2:.1f}" r="1.55" fill="none" stroke="{c}" stroke-width="0.85"/>'
        )
    if kind == "dir":
        return (
            f'<path d="M {rx-2.5:.1f},{ry-1.8:.1f} L {rx-0.4:.1f},{ry-1.8:.1f} L {rx+0.3:.1f},{ry-0.9:.1f} '
            f'L {rx+2.6:.1f},{ry-0.9:.1f} L {rx+2.6:.1f},{ry+2.1:.1f} L {rx-2.5:.1f},{ry+2.1:.1f} Z" '
            f'fill="none" stroke="{c}" stroke-width="0.85" stroke-linejoin="round"/>'
        )
    if kind == "file":
        return "\n  ".join(
            f'<rect x="{rx-2.5:.1f}" y="{ry-2.2+i*1.8:.1f}" width="1.0" height="0.9" fill="{c}"/>'
            f'<rect x="{rx-0.6:.1f}" y="{ry-2.2+i*1.8:.1f}" width="3.1" height="0.9" fill="{c}"/>'
            for i in range(3)
        )
    if kind == "lines3":
        return (
            f'<rect x="{rx-2.4:.1f}" y="{ry-2.2:.1f}" width="4.4" height="0.9" fill="{c}"/>'
            f'<rect x="{rx-2.4:.1f}" y="{ry-0.4:.1f}" width="3.5" height="0.9" fill="{c}"/>'
            f'<rect x="{rx-2.4:.1f}" y="{ry+1.4:.1f}" width="4.8" height="0.9" fill="{c}"/>'
        )
    if kind == "crop":
        return (
            f'<path d="M {rx-2.2:.1f},{ry-2.2:.1f} L {rx-2.2:.1f},{ry-0.9:.1f} L {rx+2.2:.1f},{ry-0.9:.1f} L {rx+2.2:.1f},{ry-2.2:.1f}" fill="none" stroke="{c}" stroke-width="0.85"/>'
            f'<path d="M {rx-2.2:.1f},{ry+2.2:.1f} L {rx-2.2:.1f},{ry+0.9:.1f} L {rx+2.2:.1f},{ry+0.9:.1f} L {rx+2.2:.1f},{ry+2.2:.1f}" fill="none" stroke="{c}" stroke-width="0.85"/>'
        )
    if kind == "check":
        return f'<path d="M {rx-2.2:.1f},{ry+0.2:.1f} L {rx-0.5:.1f},{ry+2.0:.1f} L {rx+2.5:.1f},{ry-2.0:.1f}" fill="none" stroke="{c}" stroke-width="1.0" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "question":
        return f'<text x="{rx:.1f}" y="{ry + 2.5:.1f}" text-anchor="middle" font-family="{FONT_COND}" font-size="7.4" font-weight="700" fill="{c}">?</text>'
    if kind == "inv":
        return (
            f'<rect x="{rx-2.2:.1f}" y="{ry-2.2:.1f}" width="4.4" height="4.4" fill="none" stroke="{c}" stroke-width="0.8"/>'
            f'<path d="M {rx-2.2:.1f},{ry-2.2:.1f} L {rx+2.2:.1f},{ry-2.2:.1f} L {rx-2.2:.1f},{ry+2.2:.1f} Z" fill="{c}"/>'
        )
    if kind == "zero":
        return f'<path d="M {rx-2.0:.1f},{ry-2.0:.1f} L {rx+2.0:.1f},{ry+2.0:.1f} M {rx+2.0:.1f},{ry-2.0:.1f} L {rx-2.0:.1f},{ry+2.0:.1f}" stroke="{c}" stroke-width="1.05" stroke-linecap="round"/>'
    if kind == "sort":
        dots = []
        for gy in (-1.8, 0.0, 1.8):
            for gx in (-1.8, 0.0, 1.8):
                dots.append(f'<rect x="{rx+gx-0.45:.2f}" y="{ry+gy-0.45:.2f}" width="0.9" height="0.9" fill="{c}"/>')
        return "\n  ".join(dots)
    if kind == "info":
        return (
            f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="2.3" fill="none" stroke="{c}" stroke-width="0.85"/>'
            f'<rect x="{rx-0.45:.2f}" y="{ry-1.2:.2f}" width="0.9" height="2.4" fill="{c}"/>'
        )
    if kind == "opt":
        return (
            f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="2.3" fill="none" stroke="{c}" stroke-width="0.8"/>'
            f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="0.85" fill="{c}"/>'
        )
    if kind == "new":
        dots = []
        for a in range(0, 360, 45):
            rad = math.radians(a)
            dots.append(f'<rect x="{rx + math.cos(rad)*2.0 - 0.45:.2f}" y="{ry + math.sin(rad)*2.0 - 0.45:.2f}" width="0.9" height="0.9" fill="{c}"/>')
        return "\n  ".join(dots)
    if kind == "save":
        return (
            f'<rect x="{rx-2.2:.1f}" y="{ry-2.2:.1f}" width="4.4" height="4.4" fill="none" stroke="{c}" stroke-width="0.85"/>'
            f'<rect x="{rx-0.8:.1f}" y="{ry-0.8:.1f}" width="1.6" height="1.6" fill="{c}"/>'
        )
    if kind == "load":
        return (
            f'<rect x="{rx-1.2:.1f}" y="{ry-1.8:.1f}" width="3.6" height="3.6" fill="none" stroke="{c}" stroke-width="0.85"/>'
            f'<path d="M {rx-2.8:.1f},{ry:.1f} L {rx+0.6:.1f},{ry:.1f} M {rx-0.4:.1f},{ry-1.0:.1f} L {rx+0.7:.1f},{ry:.1f} L {rx-0.4:.1f},{ry+1.0:.1f}" fill="none" stroke="{c}" stroke-width="0.85" stroke-linecap="round"/>'
        )
    return ""


def draw_menu_rail(x, rows):
    # Bar and buttons are separate sprites. Link the pivot centres on the 18 pt display pitch.
    length = (rows - 1) * 18
    parts = [
        f'<rect x="{x}" y="111" width="3" height="{length-8}" fill="#f4d9a9"/>',
        f'<rect x="{x+1}" y="119.6" width="2" height="{length}" fill="url(#menuRod)"/>',
    ]
    for i in range(rows):
        parts.append(f'<g transform="translate({x} {119.6+i*18})">'
                     '<path d="M3-1.78H.73Q0-1.78 0-1V1.18Q0 2.12 .88 2.12H3Z" fill="#665d50"/>'
                     '<path d="M3-1.98H.73Q0-1.98 0-1.23V1Q0 1.79 .8 1.79H3Z" fill="url(#menuHinge)"/>'
                     '<path d="M.48-1.72V1.32" stroke="#fffdf7" stroke-width=".32" opacity=".68"/>'
                     '<path d="M2.48-1.74V1.74" stroke="#4c4337" stroke-width=".35" opacity=".6"/></g>')
    return "".join(parts)


def draw_nucleo_pill_btn(x, y, label="", icon="corner", right_icon=None, pressed=False):
    """Origin is the 22x18 runtime slice, including the air above and below the plate."""
    cx, cy = x + 6.46, y + 8.6
    parts = []
    # Keep the milled socket in the deck. It stays visible under the transparent last popup row.
    if label:
        parts.extend([
            f'<rect x="{x-1.28}" y="{y-.54}" width="24.56" height="18.9" rx="9.45" fill="url(#pillWell)" opacity=".5"/>',
            f'<rect x="{x-.62}" y="{y+.04}" width="23.24" height="17.8" rx="8.9" fill="url(#pillWell)"/>',
        ])
    parts.extend([
        f'<rect x="{x}" y="{y+1.04}" width="22" height="15.12" rx="7.56" fill="url(#pillRim)"/>',
        f'<rect x="{x+.85}" y="{y+1.91}" width="20.3" height="13.38" rx="6.69" fill="url(#pillTrackGrad)"/>',
        f'<circle cx="{cx+.7}" cy="{cy+.67}" r="4.65" fill="#423c34" opacity="{.2 if pressed else .43}"/>',
        f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="url(#pillWell)"/>',
        f'<circle cx="{cx}" cy="{cy}" r="4.16" fill="#362e28"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{3.44 if pressed else 3.83}" fill="{"url(#recessedSteel)" if pressed else "url(#buttonSteel)"}"/>',
    ])
    if icon == "plus":
        parts.append(f'<rect x="{cx - 2.15:.2f}" y="{cy - 0.46:.2f}" width="4.3" height="0.92" fill="#0d0b09"/>')
        parts.append(f'<rect x="{cx - 0.46:.2f}" y="{cy - 2.15:.2f}" width="0.92" height="4.3" fill="#0d0b09"/>')
    elif icon == "minus":
        parts.append(f'<rect x="{cx - 2.15:.2f}" y="{cy - 0.46:.2f}" width="4.3" height="0.92" fill="#0d0b09"/>')
    elif icon in ("sel", "list"):
        parts.append(f'<g transform="translate({cx} {cy})" fill="#181410">')
        if icon == "list":
            parts.append('<rect x="-2.85" y="-2.55" width="5.7" height="5.1" rx=".6" fill="none" stroke="#302920" stroke-width=".42"/>')
        for row in (-1.5, 0, 1.5):
            parts.append(f'<circle cx="-1.8" cy="{row}" r=".42"/>')
            parts.append(f'<rect x="-.87" y="{row-.28}" width="2.95" height=".56" rx=".19"/>')
        parts.append('</g>')
    elif icon == "gear":
        teeth = []
        for k in range(32):
            a = math.tau * (k - 1.5) / 32
            r = 2.62 if k % 4 in (1, 2) else 2.03
            teeth.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
        parts.append(f'<polygon points="{" ".join(teeth)}" fill="#211b15"/>')
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="1.25" fill="url(#rotarySteelFace)"/>')
        parts.append(f'<circle cx="{cx}" cy="{cy}" r=".73" fill="#211b15"/>')
    if right_icon:
        parts.append(draw_pledit_popup_glyph(x + 16, cy, right_icon))
    if label:
        width = {"ADD": 11, "REM": 10.75, "SEL": 9.5, "MISC": 13, "LIST": 12}[label]
        parts.append(legend(label, x+11, y+22.5, width))
    return "\n  ".join(parts)


def draw_pledit_lcd_box(x=128.0, y=78.0, w=98.0, h=26.5, time_text=None):
    """
    Smoothly machined double-beveled recessed amber Playlist LCD box + 3-layer chiseled 3D mini-transport:
    - Outer recessed bronze channel (#6c5024)
    - Smooth diagonal inner highlight bevel (url(#lcdInnerBevel): pure white top-left -> warm gold bottom-right)
    - Subtle inner recessed shadow frame + 3D engraved horizontal divider groove!
    """
    parts = [
        f'<rect x="{x - 0.35:.2f}" y="{y - 0.35:.2f}" width="{w + 0.70:.2f}" height="{h + 0.70:.2f}" rx="1.1" fill="#63481c" opacity="0.88"/>',
        f'<rect x="{x + 0.45:.2f}" y="{y + 0.45:.2f}" width="{w - 0.90:.2f}" height="{h - 0.90:.2f}" rx="0.8" fill="url(#lcdInnerBevel)"/>',
        f'<rect x="{x + 1.35:.2f}" y="{y + 1.35:.2f}" width="{w - 2.70:.2f}" height="{h - 2.70:.2f}" rx="0.55" fill="#f4d9a9" stroke="#a68958" stroke-width="0.65"/>',
        f'<path d="M {x+1.5:.2f},{y+h-1.6:.2f} L {x+1.5:.2f},{y+1.5:.2f} L {x+w-1.6:.2f},{y+1.5:.2f}" fill="none" stroke="#8e7242" stroke-width="0.68" stroke-linecap="round"/>',
        # 3D engraved horizontal divider groove (bronze upper groove + warm ivory lower catch)
        hline(x + 3.8, y + 13.45, w - 7.6, "#fff7e2", sw=0.65, opacity=0.82),
        hline(x + 3.8, y + 12.85, w - 7.6, "#866a3a", sw=0.85),
    ]
    if time_text:
        parts.append(
            f'<text x="{x + w*0.50:.1f}" y="{y + 10.6:.1f}" text-anchor="middle" '
            f'font-family="{FONT_COND}" font-size="8.6" font-weight="700" letter-spacing="0.8" fill="#75572c">{time_text}</text>'
        )
    parts.append(draw_chiseled_mini_transport(x + 3.2, y + 19.8))
    # Chiseled 3D colon ':' at right of mini-transport bar
    for cy_dot in (y + 17.7, y + 20.7):
        parts.append(f'<rect x="{x + 81.75:.2f}" y="{cy_dot - 0.25:.2f}" width="1.15" height="1.15" rx="0.2" fill="#fffdf6" opacity="0.9"/>')
        parts.append(f'<rect x="{x + 82.05:.2f}" y="{cy_dot:.2f}" width="1.15" height="1.15" rx="0.2" fill="#7e6234"/>')
    return "\n  ".join(parts)


def draw_playlist_gold(path):
    return "".join(
        f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}"/>'
        for width, color in [(2, "#4d3418"), (1.78, "#81501f"), (1.51, "#a9712e"),
                             (1.25, "#c6954a"), (1.02, "#e6b462"), (.77, "#f5d489"),
                             (.52, "#ffe6a2"), (.30, "#fff2bb")]
    )


def draw_playlist_glass_corner(x, y, width, height, flip_x=1, flip_y=1):
    r = 3.2 if flip_y == 1 else 2.25
    turn = 1 + r
    return (
        f'<g transform="translate({x} {y}) scale({flip_x} {flip_y})">'
        f'<path d="M0 0H{turn}Q0 0 0 {turn}Z" fill="#bab4a9"/>'
        f'{draw_playlist_gold(f"M1 {height}V{turn}A{r} {r} 0 0 1 {turn} 1H{width}")}</g>'
    )


def draw_playlist_side_join(x, y, side):
    if side == "Left":
        return f'<rect x="{x+6}" y="{y}" width="4.5" height="2.1" fill="url(#glassWallL)"/>'
    return f'<rect x="{x-4.5}" y="{y}" width="3.5" height="2.1" fill="url(#pleditGlassRightLip)"/>'


def draw_pledit_bottom_deck_bg(x, y, w, *, glass=True, left_trim=0, right_trim=0):
    return "\n  ".join([
        *frame_metal(x, y, w, 38, bool(left_trim), bool(right_trim), bottom=True),
        f'<rect x="{x+left_trim}" y="{y}" width="{w-left_trim-right_trim}" height="3" fill="#f4d9a9"/>',
        f'<rect x="{x+left_trim}" y="{y}" width="{w-left_trim-right_trim}" height="3.0" fill="url(#pleditGlassBotLip)"/>',
        # dy=3..4: crisp dark bronze glass-to-metal groove
        f'<rect x="{x}" y="{y+3.8}" width="{w}" height="3.1" fill="url(#playlistDeckJoin)"/>',
        draw_playlist_gold(f'M{x} {y+3}h{w}') if glass else "",
    ])


def draw_nucleo_visualizer_emblem_and_wordmark(ox=205, oy=0):
    """
    Custom 1:1 vector paths for the Nucleo emblem & squared-off Eurostile/Microgramma wordmark
    inside PLEDIT wide-playlist plaque (x=205..280, y=0..38), traced from PLEDIT_decoded.png (x=212..273, y=14..27):
    - Circular emblem at (218.0, 20.5) with 4 cardinal dark nibs (top, bottom, left, right) + H-bridged double wing
    - Custom squared-off geometric letters N-u-c-l-e-o!
    """
    col = "#7e6335"
    hi = "#9e8150"
    return "\n  ".join([
        # 1. Circular emblem at (cx=218.0, cy=20.5, r=6.0)
        f'<circle cx="{ox+13.0:.2f}" cy="{oy+20.5:.2f}" r="5.9" fill="none" stroke="{hi}" stroke-width="0.95"/>',
        # 4 cardinal dark nibs on the outer ring (top, bottom, left, right)
        f'<rect x="{ox+12.0:.2f}" y="{oy+14.0:.2f}" width="2.0" height="1.15" fill="{col}"/>',
        f'<rect x="{ox+12.0:.2f}" y="{oy+25.9:.2f}" width="2.0" height="1.15" fill="{col}"/>',
        f'<rect x="{ox+6.5:.2f}" y="{oy+19.5:.2f}" width="1.15" height="2.0" fill="{col}"/>',
        f'<rect x="{ox+18.4:.2f}" y="{oy+19.5:.2f}" width="1.15" height="2.0" fill="{col}"/>',
        # Inner H-bridged double wing silhouette
        f'<path d="M {ox+8.3:.2f},{oy+18.2:.2f} L {ox+11.2:.2f},{oy+19.8:.2f} L {ox+14.8:.2f},{oy+19.8:.2f} '
        f'L {ox+17.7:.2f},{oy+18.2:.2f} L {ox+17.7:.2f},{oy+22.6:.2f} L {ox+15.0:.2f},{oy+23.8:.2f} '
        f'L {ox+15.0:.2f},{oy+21.0:.2f} L {ox+11.0:.2f},{oy+21.0:.2f} L {ox+11.0:.2f},{oy+23.8:.2f} '
        f'L {ox+8.3:.2f},{oy+22.6:.2f} Z" fill="{col}"/>',

        # 2. Custom squared-off geometric wordmark "Nucleo" (x=227..273, y=17..24)
        # 'N' (x=227..236.6, y=17.0..24.0)
        f'<path d="M {ox+22.0:.2f},{oy+24.0:.2f} L {ox+22.0:.2f},{oy+17.0:.2f} L {ox+24.3:.2f},{oy+17.0:.2f} '
        f'L {ox+29.8:.2f},{oy+22.2:.2f} L {ox+29.8:.2f},{oy+17.0:.2f} L {ox+31.5:.2f},{oy+17.0:.2f} '
        f'L {ox+31.5:.2f},{oy+24.0:.2f} L {ox+29.2:.2f},{oy+24.0:.2f} L {ox+23.7:.2f},{oy+18.8:.2f} '
        f'L {ox+23.7:.2f},{oy+24.0:.2f} Z" fill="{col}"/>',

        # 'u' (x=238.2..245.5, y=19.0..24.0, squared-off bottom bowl + right stem)
        f'<path d="M {ox+33.2:.2f},{oy+19.0:.2f} L {ox+34.9:.2f},{oy+19.0:.2f} L {ox+34.9:.2f},{oy+22.7:.2f} '
        f'L {ox+38.8:.2f},{oy+22.7:.2f} L {ox+38.8:.2f},{oy+19.0:.2f} L {ox+40.5:.2f},{oy+19.0:.2f} '
        f'L {ox+40.5:.2f},{oy+24.0:.2f} L {ox+34.4:.2f},{oy+24.0:.2f} Q {ox+33.2:.2f},{oy+24.0:.2f} {ox+33.2:.2f},{oy+22.8:.2f} Z" fill="{col}"/>',

        # 'c' (x=247.2..253.4, y=19.0..24.0, squared-off wide C)
        f'<path d="M {ox+48.4:.2f},{oy+19.0:.2f} L {ox+48.4:.2f},{oy+20.25:.2f} L {ox+43.9:.2f},{oy+20.25:.2f} '
        f'L {ox+43.9:.2f},{oy+22.75:.2f} L {ox+48.4:.2f},{oy+22.75:.2f} L {ox+48.4:.2f},{oy+24.0:.2f} '
        f'L {ox+43.3:.2f},{oy+24.0:.2f} Q {ox+42.2:.2f},{oy+24.0:.2f} {ox+42.2:.2f},{oy+22.8:.2f} '
        f'L {ox+42.2:.2f},{oy+20.2:.2f} Q {ox+42.2:.2f},{oy+19.0:.2f} {ox+43.3:.2f},{oy+19.0:.2f} Z" fill="{col}"/>',

        # 'l' (x=254.6..256.4, y=17.0..24.0)
        f'<rect x="{ox+49.6:.2f}" y="{oy+17.0:.2f}" width="1.75" height="7.0" fill="{col}"/>',

        # 'e' (x=258.0..265.0, y=19.0..24.0, squared-off wide E with closed/open right loop)
        f'<path d="M {ox+53.0:.2f},{oy+20.1:.2f} Q {ox+53.0:.2f},{oy+19.0:.2f} {ox+54.1:.2f},{oy+19.0:.2f} '
        f'L {ox+58.9:.2f},{oy+19.0:.2f} Q {ox+60.0:.2f},{oy+19.0:.2f} {ox+60.0:.2f},{oy+20.1:.2f} '
        f'L {ox+60.0:.2f},{oy+21.95:.2f} L {ox+54.7:.2f},{oy+21.95:.2f} L {ox+54.7:.2f},{oy+22.8:.2f} '
        f'L {ox+59.8:.2f},{oy+22.8:.2f} L {ox+59.8:.2f},{oy+24.0:.2f} L {ox+54.1:.2f},{oy+24.0:.2f} '
        f'Q {ox+53.0:.2f},{oy+24.0:.2f} {ox+53.0:.2f},{oy+22.9:.2f} Z '
        f'M {ox+54.7:.2f},{oy+20.15:.2f} L {ox+54.7:.2f},{oy+20.95:.2f} L {ox+58.3:.2f},{oy+20.95:.2f} '
        f'L {ox+58.3:.2f},{oy+20.15:.2f} Z" fill="{col}" fill-rule="evenodd"/>',

        # 'o' (x=266.4..273.4, y=19.0..24.0, squared-off wide rectangular O)
        f'<path d="M {ox+61.4:.2f},{oy+20.2:.2f} Q {ox+61.4:.2f},{oy+19.0:.2f} {ox+62.6:.2f},{oy+19.0:.2f} '
        f'L {ox+67.2:.2f},{oy+19.0:.2f} Q {ox+68.4:.2f},{oy+19.0:.2f} {ox+68.4:.2f},{oy+20.2:.2f} '
        f'L {ox+68.4:.2f},{oy+22.8:.2f} Q {ox+68.4:.2f},{oy+24.0:.2f} {ox+67.2:.2f},{oy+24.0:.2f} '
        f'L {ox+62.6:.2f},{oy+24.0:.2f} Q {ox+61.4:.2f},{oy+24.0:.2f} {ox+61.4:.2f},{oy+22.8:.2f} Z '
        f'M {ox+63.15:.2f},{oy+20.25:.2f} L {ox+63.15:.2f},{oy+22.75:.2f} L {ox+66.65:.2f},{oy+22.75:.2f} '
        f'L {ox+66.65:.2f},{oy+20.25:.2f} Z" fill="{col}" fill-rule="evenodd"/>',
    ])


def build_pledit_svg():
    parts = []
    # 1. Active (y=0..20) & Inactive (y=21..41) Top Titlebars:
    # The entire cap must be opaque behind the curved gold strokes, including both outer arcs.
    for y, act in [(0, True), (21, False)]:
        for tx, tw in [(0, 25), (26, 100), (127, 25), (153, 25)]:
            left, right = tx == 0, tx == 153
            parts.extend(frame_metal(tx, y, tw, 20, left, right, top=True))
            if not (left or right):
                parts.append(draw_playlist_gold(f'M{tx} {y+5}h{tw}'))
            a, w = tx + 5*left, tw - 5*(left or right)
            parts.append(f'<rect x="{a}" y="{y+6}" width="{w}" height="14" fill="#f4d9a9"/>')
            parts.append(f'<rect x="{a}" y="{y+5.8}" width="{w}" height="9.2" fill="url(#tbShadow)"/>')

        parts.append(f'<rect x="6.0" y="{y+5.8}" width="4.5" height="14.2" fill="url(#glassWallL)"/>')

        # Center warm incandescent bulb glow (26..126)
        parts.append(f'<ellipse cx="76" cy="{y + 12.0}" rx="48" ry="8.0" fill="{"url(#bulbGlow)" if act else "url(#bulbGlowSoft)"}"/>')

        parts.append(f'<rect x="169.5" y="{y+5.8}" width="3.5" height="14.2" fill="url(#pleditGlassRightLip)"/>')
        parts.append(draw_playlist_glass_corner(4, y+4, 21, 16))
        parts.append(draw_playlist_glass_corner(174, y+4, 21, 16, -1))
        parts.append(f'<rect x="167" y="{y+17}" width="2" height="3" rx=".9" fill="url(#pleditTrackGroove)"/>')
        parts.append(f'<rect x="167" y="{y+19}" width="2" height="1" fill="url(#pleditTrackGroove)"/>')
        parts.append(draw_tiny_pip(161.5, y + 9.5))
        parts.append(draw_tiny_pip(168.5, y + 9.5))

    # 2. Bottom Center Stretch Tile (179,0,25,38) — continuous HD vertical gradients!
    parts.append(draw_pledit_bottom_deck_bg(179, 0, 25))

    # 3. Wide-playlist Nucleo Visualizer Plaque (205,0,75,38) — continuous HD frame & gradients!
    parts.append(draw_pledit_bottom_deck_bg(205, 0, 75))
    parts.append('<rect x="206.8" y="5.8" width="71.4" height="26.4" rx="1.1" fill="#684e22"/>')
    parts.append('<rect x="207.7" y="6.7" width="69.6" height="24.6" rx="0.7" fill="url(#lcdInnerBevel)"/>')
    parts.append('<rect x="208.7" y="7.7" width="67.6" height="22.6" rx="0.4" fill="#f4d9a9"/>')
    parts.append('<rect x="208.7" y="7.7" width="67.6" height="9.5" fill="url(#tbShadow)"/>')
    parts.append('<rect x="208.7" y="7.7" width="4.5" height="22.6" fill="url(#glassWallL)"/>')
    parts.append('<rect x="271.8" y="7.7" width="4.5" height="22.6" fill="url(#pleditGlassRightLip)"/>')
    parts.append('<rect x="208.7" y="28.3" width="67.6" height="2.0" fill="url(#pleditGlassBotLip)" opacity="0.75"/>')
    parts.append('<ellipse cx="246.0" cy="14.5" rx="26.0" ry="7.5" fill="url(#bulbGlow)"/>')
    parts.append(draw_nucleo_visualizer_emblem_and_wordmark(205, 0))

    # 4. Left Middle Border (x=0..25, y=42..71) & Right Middle Border (x=26..51, y=42..71) — continuous HD gradients!
    parts.append('<rect x="0" y="42" width="25" height="29" fill="#f4d9a9"/>')
    parts.extend(frame_metal(0, 42, 4, 29, True, False))
    parts.append(draw_playlist_gold(f'M{4.0+1} {42}v{29}'))
    parts.append('<rect x="6.0" y="42" width="4.5" height="29" fill="url(#glassWallL)"/>')

    parts.append('<rect x="26" y="42" width="25" height="29" fill="#f4d9a9"/>')
    # Smooth 3D recessed vertical scrollbar track micro-channel at x=40..42
    parts.append('<rect x="40.0" y="42" width="2.0" height="29" fill="url(#pleditTrackGroove)"/>')
    # Smooth right glass lip gradient (x=42.5..46) + dark groove (x=46..47) + continuous right metal frame (x=47..51)
    parts.append('<rect x="42.5" y="42" width="3.5" height="29" fill="url(#pleditGlassRightLip)"/>')
    parts.append(draw_playlist_gold(f'M{45.0+1} {42}v{29}'))
    parts.extend(frame_metal(47, 42, 4, 29, False, True))

    # Transparent press overlays leave the assembled titlebar and bevel visible.
    for x, offset in [(52, 1.5), (62, 3.5), (150, 3.5)]:
        parts.append(draw_tiny_pip(x + offset, 48.5, pressed=True))

    # 6. Pointed 3D metallic scrollbar thumbs (52,53,8,18 normal & 61,53,8,18 pressed) over smooth 2-tone vertical track!
    for tx, pr in [(52, False), (61, True)]:
        parts.append(draw_pledit_scroll_thumb(tx, 53.0, pressed=pr))

    # 7. Playlist Shade Mode Bars:
    # - (72,42,25,14): Shade Left End (closed on left at x=74)
    # - (72,57,25,14): Shade Middle Stretch Tile (OPEN on both left & right x=72..97 so it tiles seamlessly!)
    for sy, is_left_cap in [(42, True), (57, False)]:
        parts.append(f'<rect x="72" y="{sy}" width="25" height="14" fill="url(#metalDeck)"/>')
        parts.append(strip_grain(72, sy, 25, 14))
        parts.append(f'<rect x="72" y="{sy}" width="25" height="2.2" fill="url(#pleditTopMetal)"/>')
        parts.append(strip_grain(72, sy, 25, 2.2))
        parts.append(f'<rect x="72" y="{sy+12.8}" width="25" height="1.2" fill="#888176"/>')
        gx0 = 74 if is_left_cap else 72
        gw = 23 if is_left_cap else 25
        parts.append(f'<rect x="{gx0}" y="{sy+2.0}" width="{gw}" height="1.0" fill="#725626"/>')
        parts.append(f'<rect x="{gx0}" y="{sy+3.0}" width="{gw}" height="1.0" fill="#fff4dc"/>')
        parts.append(f'<rect x="{gx0}" y="{sy+4.0}" width="{gw}" height="8.0" fill="#f4d9a9"/>')
        parts.append(f'<rect x="{gx0}" y="{sy+12.0}" width="{gw}" height="1.0" fill="#ae9060"/>')
        if is_left_cap:
            parts.append(f'<rect x="72" y="{sy+2.0}" width="2.0" height="11.0" fill="url(#pleditLeftMetal)"/>')
            parts.append(strip_grain(72, sy+2.0, 2.0, 11.0))
            parts.append(f'<rect x="74" y="{sy+2.0}" width="1.0" height="11.0" fill="#725626"/>')
            parts.append(f'<rect x="75" y="{sy+3.0}" width="1.0" height="9.0" fill="#ffffff"/>')

    # - (99,42,50,14) Active & (99,57,50,14) Inactive Shade Right Ends (50x14, open on left x=99!)
    for sy in [42, 57]:
        parts.append(f'<rect x="99" y="{sy}" width="50" height="14" fill="url(#metalDeck)"/>')
        parts.append(strip_grain(99, sy, 50, 14))
        parts.append(f'<rect x="99" y="{sy}" width="49" height="2.2" fill="url(#pleditTopMetal)"/>')
        parts.append(strip_grain(99, sy, 49, 2.2))
        parts.append(f'<rect x="145.5" y="{sy}" width="3.5" height="14" fill="url(#pleditRightMetal)"/>')
        parts.append(strip_grain(145.5, sy, 3.5, 14))
        parts.append(f'<rect x="99" y="{sy+12.8}" width="50" height="1.2" fill="#888176"/>')
        # Smooth continuous stepped amber glass cavity with rounded S-step at x=121..125!
        sh_outer = f"M 99,{sy+2.0} L 121.8,{sy+2.0} L 124.8,{sy+4.0} L 145.8,{sy+4.0} L 145.8,{sy+12.8} L 99,{sy+12.8} Z"
        sh_inner = f"M 99,{sy+3.0} L 121.5,{sy+3.0} L 124.5,{sy+5.0} L 144.8,{sy+5.0} L 144.8,{sy+12.0} L 99,{sy+12.0} Z"
        parts.append(f'<path d="{sh_outer}" fill="#725626"/>')
        parts.append(f'<path d="{sh_inner}" fill="#f4d9a9"/>')
        parts.append(hline(99, sy+12, 45.8, "#ae9060"))
        parts.append(f'<path d="M 99,{sy+3.5} L 121.5,{sy+3.5} L 124.5,{sy+5.5} L 144.5,{sy+5.5}" fill="none" stroke="#fff4dc" stroke-width="1" stroke-linejoin="round"/>')
        parts.append(f'<rect x="124.2" y="{sy+5.8}" width="20.2" height="5.5" fill="url(#tbShadow)"/>')
        # 3D chiseled left-pointing resize arrow '◁' at x=120..123 + dark dot at x=125.0
        parts.append(f'<polygon points="120.0,{sy+8.2} 123.3,{sy+5.7} 123.3,{sy+10.7}" fill="#fff8e4" opacity="0.88"/>')
        parts.append(f'<polygon points="120.3,{sy+8.0} 123.1,{sy+5.6} 123.1,{sy+10.4}" fill="url(#miniTransFace)" stroke="#725626" stroke-width="0.22"/>')
        parts.append(f'<rect x="124.9" y="{sy + 7.4}" width="1.25" height="1.25" rx="0.2" fill="#2c2212"/>')
        parts.append(f'<rect x="144" y="{sy+6}" width=".85" height="6" fill="#fbe0b0"/>')
        parts.append(draw_tiny_pip(132.5, sy + 9.5))
        parts.append(draw_tiny_pip(139.5, sy + 9.5))

    # 8. Bottom Left Bar (0..125, 72..110)
    parts.append(draw_pledit_bottom_deck_bg(0, 72, 125, glass=False, left_trim=5))
    parts.append(draw_playlist_side_join(0, 72, "Left"))
    parts.append(draw_playlist_glass_corner(4, 76, 121, 4, 1, -1))
    parts.append(draw_nucleo_pill_btn(14, 80, "ADD", icon="plus"))
    parts.append(draw_nucleo_pill_btn(43, 80, "REM", icon="minus"))
    parts.append(draw_nucleo_pill_btn(72, 80, "SEL", icon="sel"))
    parts.append(draw_nucleo_pill_btn(101, 80, "MISC", icon="gear"))

    # 9. Bottom Right Bar (126..276, 72..110)
    parts.append(draw_pledit_bottom_deck_bg(126, 72, 150, glass=False, right_trim=5))
    parts.append(draw_playlist_side_join(272, 72, "Right"))
    parts.append('<path d="M265 72h2v.72a1 1 0 0 1-2 0Z" fill="url(#pleditTrackGroove)"/>')
    parts.append(draw_playlist_glass_corner(272, 76, 146, 4, -1, -1))
    parts.append(draw_rivet(271.5, 102.5, 1.05))
    parts.append(draw_pledit_lcd_box(128.0, 78.0, 98.0, 26.5, time_text=None))
    parts.append(draw_nucleo_pill_btn(232, 80, "LIST", icon="list"))

    # Popup buttons are 18 pt tall on a 19 pt pitch.
    menu_cols = [
        (0, 23, 48, "plus", ["url", "dir", "file"]),
        (54, 77, 100, "minus", ["lines3", "crop", "check", "question"]),
        (104, 127, 150, "sel", ["inv", "zero", "lines3"]),
        (154, 177, 200, "gear", ["sort", "info", "opt"]),
        (204, 227, 250, "list", ["new", "save", "load"]),
    ]
    for x_norm, x_pr, x_bar, ic, glyphs in menu_cols:
        parts.append(draw_menu_rail(x_bar, len(glyphs)))
        for my, g in zip((111, 130, 149, 168), glyphs):
            for mx, pr in [(x_norm, False), (x_pr, True)]:
                if my != 149:
                    # Cover track text down to the exact edge of the list, 10 pt into the penultimate item.
                    height = 10 if my == 130 else 18
                    parts.append(f'<rect x="{mx}" y="{my}" width="22" height="{height}" fill="#f4d9a9"/>')
                parts.append(draw_nucleo_pill_btn(mx, my, icon=ic, right_icon=g, pressed=pr))

    return svg_wrap(280, 186, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 15. MB.PNG (242x119)
# ---------------------------------------------------------------------------

def frame_metal(x, y, w, h, left, right, *, top=False, bottom=False):
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#bbb5aa"/>']
    if left:
        parts.append(f'<rect x="{x}" y="{y}" width="3" height="{h}" fill="url(#frameLeft)"/>')
    if right:
        parts.append(f'<rect x="{x+w-3}" y="{y}" width="3" height="{h}" fill="url(#frameRight)"/>')
    # Carry the same fine lines over the bevels and every partial rail tile.
    grain = "".join(f"M{x} {y+i+.5}h{w}" for i in range(h))
    parts.append(f'<path d="{grain}" stroke="#726b61" stroke-width=".25" opacity=".14"/>')
    if top or bottom:
        # Cut edges share a row profile. Shorter brush marks break up the broad faces.
        start = y + (1 if top else 3)
        length = h - 5
        parts.append(strip_grain(x, start, w, length))
        if w > 25 or left or right:
            parts.append(draw_brushed_grain(x + 1, start, w - 2, length))
    if top:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="3.25" fill="url(#frameLight)"/>')
        parts.append(hline(x, y, w, "#fffefa", sw=.5))
    elif bottom:
        # The original Browser shades the entire lower deck, starting 28 pt above the rim.
        depth = min(28, h-2)
        parts.append(f'<rect x="{x}" y="{y+h-depth}" width="{w}" height="{depth}" fill="url(#frameShade)"/>')
    return parts


def frame_strip(x, y, w, h, left=False, right=False, top=False):
    parts = frame_metal(x, y, w, h, left, right, top=top, bottom=not top)
    # Turn the bronze inset onto the rails with a short chamfer and a reflected lower edge.
    a, b = x + 11*left, x+w - 8*right
    edge, dy = (y+h, -1) if top else (y, 1)
    for size, colour in [(2, "#9a896c" if top else "#d4d0c9"), (1, "#765b2b")]:
        l, r = a-size*left, b+size*right
        parts.append(f'<path d="M{l} {edge}v{.5*dy}L{a} {edge+size*dy}H{b}L{r} {edge+.5*dy}V{edge}Z" fill="{colour}"/>')
    if left and not top:
        parts.append(vline(a-2, edge, .75, "#9a896c"))
    if right and not top:
        parts.append(vline(b+1, edge, .75, "#9a896c"))
    return "".join(parts)


def frame_rails(gen=False):
    parts = []
    for x, h in ([(127, 29), (158, 24)] if gen else [(127, 29)]):
        parts.extend(frame_metal(x, 42, 11, h, True, False))
        parts.extend(frame_metal(x+12, 42, 8, h, False, True))
        parts.extend([
            vline(x+9, 42, h, "#9a896c"), vline(x+10, 42, h, "#765b2b"),
            vline(x+12, 42, h, "#765b2b"), vline(x+13, 42, h, "#9a896c"),
        ])
    parts.append(draw_tiny_pip(152.5, 46.5, pressed=True))
    return "".join(parts)


def frame_groove(x, y, w, left, right, opacity=1):
    # Keep both semicircles concentric. Only straight sections cross the tile cuts.
    a, b = x+4*left, x+w-4*right

    def oval(radius, fill):
        end = f"a{radius} {radius} 0 0 1 0 {2*radius}" if right else f"v{2*radius}"
        start = f"a{radius} {radius} 0 0 1 0 {-2*radius}" if left else ""
        shape = f"M{a} {y+4-radius}H{b}{end}H{a}{start}Z"
        return f'<path d="{shape}" fill="url(#{fill})" opacity="{opacity}"/>'

    parts = [oval(4, "headerRim")]
    if left:
        parts.append(f'<path d="M{a} {y}a4 4 0 0 0 0 8Z" fill="url(#headerWest)" opacity="{opacity}"/>')
    if right:
        parts.append(f'<path d="M{b} {y}a4 4 0 0 1 0 8Z" fill="url(#headerEast)" opacity="{opacity}"/>')
    parts.append(oval(2.45, "headerFloor"))
    return "".join(parts)


def title_plate(x, y, w, left=True, right=True):
    # On GEN only the straight bevels continue into the repeated middle tile.
    edge = x + w
    parts = [f'<rect x="{x}" y="{y+4.5}" width="{w}" height="11" rx="1.4" fill="url(#plateGrad)"/>']
    if not left or not right:
        start, end = x + 2*left, edge - 2*right
        parts.append(f'<rect x="{start}" y="{y+4.5}" width="{end-start}" height="11" fill="url(#plateGrad)"/>')
    for cap, dy, color, side in [(left, 4.5, "#faf8f4", x), (right, 14.8, "#5c554b", edge-.8)]:
        parts.append(hline(x+.5*left, y+dy, w-.5*(left+right), color, sw=.85))
        if cap:
            parts.append(vline(side, y+5, 10, color, sw=.85))
    for cap, rx in [(left, x+2), (right, edge-2)]:
        if cap:
            parts.extend([draw_rivet(rx, y+6.3, .7), draw_rivet(rx, y+13.5, .7)])
    return "".join(parts)


def build_media_svg(video):
    title = "VIDEO" if video else "BROWSER"
    parts = [frame_rails()]
    for y, act in [(0, True), (21, False)]:
        for tx, tw in [(0, 25), (26, 100), (127, 25), (153, 25)]:
            parts.append(frame_strip(tx, y, tw, 20, tx == 0, tx == 153, top=True))
        for x, w, l, r in [(12, 13, 1, 0), (26, 6, 0, 1), (34, 19, 1, 1),
                            (98, 19, 1, 1), (119, 7, 1, 0), (127, 25, 0, 0), (153, 11, 0, 1)]:
            parts.append(frame_groove(x, y+6, w, l, r))
        parts.append(title_plate(57, y, 38))
        parts.append(legend(title, 76, y+10.25, 17 if video else 26.5, color="#2a251e" if act else "#6d665c"))
        parts.append(draw_tiny_pip(171.5, y + 7.5))

    for x, y, w in [(0, 42, 125), (127, 81, 25), (0, 81, 125)]:
        parts.append(frame_strip(x, y, w, 38, y == 42, x == 0 and y == 81))
        start = x + (88 if y == 42 else 0)
        end = x + w - ((21 if video else 8) if y == 81 and x == 0 else 0)
        turn = int(end < x+w)
        parts.append(f'<path d="M{start} {y+6}H{end}l{turn} {turn}v{24-2*turn}l{-turn} {turn}H{start}Z" fill="#765b2b"/>')
        parts.append(f'<rect x="{start}" y="{y+7}" width="{end-start}" height="22" fill="#f4d9a9"/>')
        for row, colour in [(5, "#a39b8f"), (7, "#ffffff"), (8, "#9f8b6a"),
                            (9, "#cab28a"), (26, "#e4c999"), (27, "#d5ba8a")]:
            parts.append(hline(start, y+row, end-start, colour))
        parts.append(f'<path d="M{start} {y+30}H{end}q0 2.5 {-2*turn} 2.5H{start}Z" fill="url(#frameLight)" opacity=".49"/>')
        if turn:
            parts.append(vline(end-1, y+7, 22, "#fff6df"))
    if video:
        parts.append(draw_rivet(119.5, 113, .95))
        for dx in (0, 4):
            parts.append(f'<path d="M{108+dx} 112L118 {102+dx}" stroke="#5c554b" stroke-width=".95" stroke-linecap="round"/>')
            parts.append(f'<path d="M{108.7+dx} 112.5L118.7 {102.5+dx}" stroke="#faf8f4" stroke-width=".7" stroke-linecap="round"/>')
    else:
        parts.extend([vline(101.5, 92, 15, "#8a6d3c", sw=.8),
                      legend("URL", 109, 99, 10, 6, "#8b6e3e"),
                      draw_rivet(120, 113, 1.05)])
    # Double-tiered 5-button plate matching MAIN transport plate!
    parts.append('<rect x="4.5" y="48.5" width="84.0" height="25.0" rx="2.2" fill="#c7c1b7"/>')
    parts.append('<path d="M 4.9,71.5 L 4.9,50.5 Q 4.9,48.9 6.5,48.9 L 86.5,48.9" fill="none" stroke="#ffffff" stroke-width="0.9"/>')
    parts.append('<path d="M 88.1,50.5 L 88.1,71.5 Q 88.1,73.1 86.5,73.1 L 6.5,73.1" fill="none" stroke="#5c554b" stroke-width="0.9"/>')
    mb_inner = (
        "M 10.2,50.6 L 82.8,50.6 Q 83.2,53.6 86.0,54.0 L 86.0,68.0 "
        "Q 83.2,68.4 82.8,71.4 L 10.2,71.4 Q 9.8,68.4 7.0,68.0 "
        "L 7.0,54.0 Q 9.8,53.6 10.2,50.6 Z"
    )
    parts.append(f'<path d="{mb_inner}" fill="url(#plateGrad)"/>')
    parts.append('<path d="M 7.0,68.0 L 7.0,54.0 Q 9.8,53.6 10.2,50.6 L 82.8,50.6" fill="none" stroke="#f7f5f0" stroke-width="0.8"/>')
    parts.append('<path d="M 86.0,54.0 L 86.0,68.0 Q 83.2,68.4 82.8,71.4 L 10.2,71.4" fill="none" stroke="#6c655b" stroke-width="0.8"/>')
    for sx, sy in [(7.5, 51.5), (85.5, 51.5), (7.5, 70.5), (85.5, 70.5)]:
        parts.append(draw_rivet(sx, sy, 0.9))
    parts.append(draw_media_buttons(9, 51, video, False))
    parts.append(draw_media_buttons(158, 42, video, True))
    return svg_wrap(234 if video else 242, 119, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 16. GEN.PNG (194x109) — Nucleo-styled Media Library / AVS / Album Art Frame
# ---------------------------------------------------------------------------

def build_gen_svg():
    """
    Nucleo-styled GEN.PNG (194x109):
    - 6 titlebar pieces at x=i*26 (25x20), active y=0, inactive y=21
    - Brushed champagne-aluminum chassis with sculpted stadium pill grooves & recessed 3x3 close pip
    - Active A..Z at y=88..94 (7px) & Inactive A..Z at y=96..102 (7px) with opaque delimiters and transparent fields
    """
    parts = [
        '<rect width="194" height="88" fill="#00c6ff"/>',
        '<rect y="95" width="194" height="1" fill="#00c6ff"/>',
        '<rect y="103" width="194" height="6" fill="#00c6ff"/>',
    ]

    for y, act in [(0, True), (21, False)]:
        grooves = [(12, 13, 1, 0), (0, 14.5, 0, 1), None, (10.5, 14.5, 1, 0), (0, 25, 0, 0), (0, 11, 0, 1)]
        for i, groove in enumerate(grooves):
            parts.append(f'<g transform="translate({i*26}, {y})">')
            parts.append(frame_strip(0, 0, 25, 20, i == 0, i == 5, top=True))
            if groove:
                x, w, l, r = groove
                parts.append(frame_groove(x, 6, w, l, r, 1 if act else .72))
            if i == 1:
                parts.append(title_plate(18.5, 0, 6.5, right=False))
            elif i == 2:
                parts.append(title_plate(0, 0, 25, left=False, right=False))
            elif i == 3:
                parts.append(title_plate(0, 0, 6.5, left=False))
            if i == 5:
                # Close rect is (bounds.width - 11, 3, 9, 9) -> in piece 5: (14, 3, 9, 9), center=(18.5, 7.5)
                parts.append(draw_tiny_pip(18.5, 7.5, pressed=False))
            parts.append("</g>")

    # Bottom Left (0, 42, 125x14)
    parts.extend([
        frame_strip(0, 42, 125, 14, left=True),
        draw_rivet(6.5, 49.0, 1.05),
        '<path d="M 16.5,46.5 L 125,46.5 L 125,51.5 L 16.5,51.5 A 2.5,2.5 0 0 1 16.5,46.5 Z" fill="url(#pillWellVert)" opacity="0.88"/>',
    ])

    # Bottom Right (0, 57, 125x14) with 3D resize grip & Phillips micro-rivet
    parts.extend([
        frame_strip(0, 57, 125, 14, right=True),
        '<path d="M 0,61.5 L 98,61.5 A 2.5,2.5 0 0 1 98,66.5 L 0,66.5 Z" fill="url(#pillWellVert)" opacity="0.88"/>',
        # Tactile diagonal resize ridges
        '<line x1="108" y1="67" x2="115" y2="60" stroke="#5c554b" stroke-width="0.9" stroke-linecap="round"/>',
        '<line x1="108.7" y1="67.5" x2="115.7" y2="60.5" stroke="#faf8f4" stroke-width="0.7" stroke-linecap="round"/>',
        '<line x1="112" y1="67" x2="117" y2="62" stroke="#5c554b" stroke-width="0.9" stroke-linecap="round"/>',
        '<line x1="112.7" y1="67.5" x2="117.7" y2="62.5" stroke="#faf8f4" stroke-width="0.7" stroke-linecap="round"/>',
        draw_rivet(120.0, 65.5, 0.95),
    ])

    # Bottom Center Fill (127, 72, 25x14)
    parts.extend([
        frame_strip(127, 72, 25, 14),
        '<rect x="127" y="76.5" width="25" height="5.0" fill="url(#pillWellVert)" opacity="0.88"/>',
    ])

    parts.append(frame_rails(gen=True))

    # GEN uses one opaque separator column and an integral advance per letter.
    for row_y, col in [(88, "#2a251e"), (96, "#6d665c")]:
        end = 0
        for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            width = STAMP_WIDTH.get(ch, 3)
            advance = max(3, math.ceil(width) + 1)
            parts.append(f'<rect x="{end}" y="{row_y}" width="1" height="7" fill="#786b53"/>')
            parts.append(legend(ch, end+1+advance/2, row_y+3.5, width, color=col))
            end += advance + 1
        parts.append(f'<rect x="{end}" y="{row_y}" width="{194-end}" height="7" fill="#786b53"/>')
    return svg_wrap(194, 109, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 17. GENEX.PNG (130x75) — Nucleo Amber & Champagne Library Theme + Scrollbars
# ---------------------------------------------------------------------------

GENEX_SWATCHES = [
    (0, "#f4d9a9"),   # itemBackground (Nucleo pledit.txt NormalBG)
    (1, "#56391d"),   # itemForeground (Nucleo pledit.txt Current)
    (2, "#bbb5aa"),   # windowBackground (champagne-aluminum chassis)
    (3, "#2a251e"),   # buttonText
    (4, "#2a251e"),   # windowText
    (5, "#765b2b"),   # divider
    (6, "#e5c792"),   # playlistSelection (Nucleo pledit.txt SelectedBG)
    (7, "#c4beb4"),   # headerBackground
    (8, "#2a251e"),   # headerText
    (9, "#faf8f4"),   # headerFrameTop
    (10, "#9c958a"),  # headerFrameMiddle
    (11, "#5c554b"),  # headerFrameBottom
    (12, "#aba499"),  # headerEmpty
    (13, "#d8bc88"),  # scrollbarForeground
    (14, "#f4d9a9"),  # scrollbarBackground
    (15, "#8e7242"),  # scrollbarInverseForeground
    (16, "#c8a872"),  # scrollbarInverseBackground
    (17, "#aba499"),  # scrollbarDeadArea
    (18, "#2b1d08"),  # selectionText
    (19, "#d8b26e"),  # selectionBackground
    (20, "#56391d"),  # inactiveSelectionText
    (21, "#e5c792"),  # inactiveSelectionBackground
]


def draw_genex_bevel_box(x, y, w, h, pressed=False):
    tl = "#5c554b" if pressed else "#faf8f4"
    br = "#eae5dc" if pressed else "#5c554b"
    in_tl = "#867f73" if pressed else "#ece7e0"
    in_br = "#d0cbc2" if pressed else "#8b8479"
    face = "url(#genexPressedFace)" if pressed else "url(#plateGrad)"
    return "\n  ".join([
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{face}"/>',
        hline(x, y, w, tl, sw=1.0),
        vline(x, y, h, tl, sw=1.0),
        hline(x, y + h - 1, w, br, sw=1.0),
        vline(x + w - 1, y, h, br, sw=1.0),
        hline(x + 1, y + 1, w - 2, in_tl, sw=0.7),
        vline(x + 1, y + 1, h - 2, in_tl, sw=0.7),
        hline(x + 1, y + h - 1.7, w - 2, in_br, sw=0.7),
        vline(x + w - 1.7, y + 1, h - 2, in_br, sw=0.7),
    ])


def draw_genex_arrow_btn(x, y, direction, pressed=False):
    parts = [draw_genex_bevel_box(x, y, 14, 14, pressed=pressed)]
    off = 0.45 if pressed else 0.0
    cx, cy = x + 7.0 + off, y + 7.0 + off
    if direction == "up":
        pts = [(cx, cy - 2.8), (cx + 3.6, cy + 2.2), (cx - 3.6, cy + 2.2)]
    elif direction == "down":
        pts = [(cx - 3.6, cy - 2.2), (cx + 3.6, cy - 2.2), (cx, cy + 2.8)]
    elif direction == "left":
        pts = [(cx - 2.8, cy), (cx + 2.2, cy - 3.6), (cx + 2.2, cy + 3.6)]
    else:
        pts = [(cx - 2.2, cy - 3.6), (cx + 2.8, cy), (cx - 2.2, cy + 3.6)]
    p_hi = " ".join(f"{px - 0.3:.2f},{py - 0.3:.2f}" for px, py in pts)
    p_mn = " ".join(f"{px:.2f},{py:.2f}" for px, py in pts)
    parts.append(f'<polygon points="{p_hi}" fill="#ffffff" opacity="0.72"/>')
    parts.append(f'<polygon points="{p_mn}" fill="#4a381d" stroke="#2c200e" stroke-width="0.25" stroke-linejoin="round"/>')
    return "\n  ".join(parts)


def build_genex_svg():
    """GENEX.PNG (130x75): Nucleo champagne & amber-glass 22-swatch theme + 9-patch buttons + scrollbars."""
    parts = [
        '<rect width="130" height="75" fill="#00c6ff"/>',
        draw_genex_bevel_box(0, 0, 47, 15, pressed=False),
        draw_genex_bevel_box(0, 15, 47, 15, pressed=True),
    ]
    for slot, hex_col in GENEX_SWATCHES:
        parts.append(f'<rect x="{48 + slot * 2}" y="0" width="1" height="1" fill="{hex_col}"/>')

    # Scrollbar arrows (14x14)
    for ax, dir_n, pr in [(0, "up", False), (14, "down", False), (28, "up", True), (42, "down", True)]:
        parts.append(draw_genex_arrow_btn(ax, 31, dir_n, pressed=pr))
    for ax, dir_n, pr in [(0, "left", False), (14, "right", False), (28, "left", True), (42, "right", True)]:
        parts.append(draw_genex_arrow_btn(ax, 45, dir_n, pressed=pr))

    # Vertical scrollbar thumb (14x28): Normal (56,31) & Pressed (70,31)
    for tx, pr in [(56, False), (70, True)]:
        parts.append(draw_genex_bevel_box(tx, 31, 14, 28, pressed=pr))
        off = 0.45 if pr else 0.0
        for idx, gy in enumerate([41.5, 44.5, 47.5]):
            col = "#da4e2c" if idx == 1 else "#4a4339"
            parts.append(f'<rect x="{tx + 3.8 + off:.2f}" y="{gy + off:.2f}" width="6.4" height="1.15" rx="0.3" fill="{col}"/>')
            parts.append(f'<line x1="{tx + 4.0 + off:.2f}" y1="{gy + 1.35 + off:.2f}" x2="{tx + 10.0 + off:.2f}" y2="{gy + 1.35 + off:.2f}" stroke="#ffffff" stroke-width="0.45" opacity="0.65"/>')

    # Horizontal scrollbar thumb (28x14): Normal (84,31) & Pressed (84,45)
    for ty, pr in [(31, False), (45, True)]:
        parts.append(draw_genex_bevel_box(84, ty, 28, 14, pressed=pr))
        off = 0.45 if pr else 0.0
        for idx, gx in enumerate([94.5, 97.5, 100.5]):
            col = "#da4e2c" if idx == 1 else "#4a4339"
            parts.append(f'<rect x="{gx + off:.2f}" y="{ty + 3.8 + off:.2f}" width="1.15" height="6.4" rx="0.3" fill="{col}"/>')
            parts.append(f'<line x1="{gx + 1.35 + off:.2f}" y1="{ty + 4.0 + off:.2f}" x2="{gx + 1.35 + off:.2f}" y2="{ty + 10.0 + off:.2f}" stroke="#ffffff" stroke-width="0.45" opacity="0.65"/>')

    return svg_wrap(130, 75, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# 18. VIDEO.PNG (234x119) — Nucleo-styled Video Window Frame
# ---------------------------------------------------------------------------

def draw_media_buttons(x, y, video, pressed):
    parts = [f'<rect x="{x}" y="{y}" width="75" height="18" fill="#bcb6ab"/>']
    for i in range(5):
        cx = x + 7.5 + i * 15
        if i:
            parts.append(vline(cx - 7.5, y+1, 16, "#4c463d", sw=.8))
            parts.append(vline(cx - 6.7, y+1, 16, "#ece7e0", sw=.7))
        iy = y + (4.0 if pressed else 3.6)
        col = "#464037"
        if not video:
            icon = ("◀", "▶", "■", "↻", "⏏")[i]
            parts.append(f'<text x="{cx}" y="{iy+2}" text-anchor="middle" font-family="Helvetica Neue, Arial, sans-serif" font-size="6.2" fill="{col}">{icon}</text>')
        elif i == 0:
            # Fullscreen 4-corner expand box
            parts.append(f'<rect x="{cx - 3.6:.2f}" y="{iy - 2.2:.2f}" width="7.2" height="4.4" rx="0.4" fill="none" stroke="{col}" stroke-width="0.75"/>')
            parts.append(f'<rect x="{cx - 1.8:.2f}" y="{iy - 1.0:.2f}" width="3.6" height="2.0" fill="{col}" opacity="0.65"/>')
        elif i == 1:
            parts.append(f'<text x="{cx:.2f}" y="{iy + 2.0:.2f}" text-anchor="middle" font-family="{FONT_COND}" font-size="6.4" font-weight="700" fill="{col}">1x</text>')
        elif i == 2:
            parts.append(f'<text x="{cx:.2f}" y="{iy + 2.0:.2f}" text-anchor="middle" font-family="{FONT_COND}" font-size="6.4" font-weight="700" fill="{col}">2x</text>')
        elif i == 3:
            parts.append(f'<text x="{cx:.2f}" y="{iy + 2.0:.2f}" text-anchor="middle" font-family="{FONT_COND}" font-size="6.2" font-weight="700" fill="{col}">TV</text>')
        elif i == 4:
            parts.append(f'<polygon points="{cx - 2.8:.2f},{iy - 1.5:.2f} {cx + 2.8:.2f},{iy - 1.5:.2f} {cx:.2f},{iy + 2.2:.2f}" fill="{col}"/>')
        parts.append(draw_sphere_btn(cx, y + (12.9 if pressed else 12.5), r=3.1, pressed=pressed, bezel=True))
    return "\n  ".join(parts)


def build_preview_stack_svg():
    parts = []
    # 1. Main Window (y=0..116)
    main_body = build_main_svg(include_live=True).split("</defs>")[1].rsplit("</svg>", 1)[0]
    parts.append(f'<g transform="translate(0, 0)">{main_body}')
    parts.append(draw_clutter(10, 22))
    parts.append('<path d="M 27.0,27.8 L 32.5,31.0 L 27.0,34.2 Z" fill="#7c6036"/>')
    for dx, ch in [(48, "2"), (60, "4"), (78, "2"), (90, "0")]:
        parts.append(draw_nucleo_digit(dx, 26.0, ch, col="#755930"))
    heights = [11, 13, 9, 14, 12, 14, 11, 8, 6, 4, 7, 5, 3, 4, 3, 5, 4, 2, 2]
    for i, bh in enumerate(heights):
        parts.append(f'<rect x="{24 + i * 4}" y="{59 - bh}" width="3" height="{bh}" fill="#a28757"/>')
    parts.append(f'<text x="112" y="34.0" font-family="{FONT_COND}" font-size="8.0" font-weight="700" letter-spacing="0.2" fill="#755930">1. MILES DAVIS - SO WHAT (9:22)</text>')
    parts.append(f'<text x="114" y="49.0" font-family="{FONT_COND}" font-size="8.0" font-weight="700" fill="#755930">320</text>')
    parts.append(f'<text x="157" y="49.0" font-family="{FONT_COND}" font-size="8.0" font-weight="700" fill="#755930">44</text>')
    parts.append(draw_rotary_knob(142.0, 63.5, r=5.4, angle_deg=-45.0))
    parts.append(draw_balance_knob(197, 63.5))
    parts.append(draw_sphere_btn(234, 61.65, r=2.9, pressed=True))
    parts.append(draw_sphere_btn(253.5, 61.65, r=2.9, pressed=True))
    parts.append(draw_posbar_thumb(111.0, 72.0, pressed=False))
    for cx, sr in [(27.5, 3.4), (50.5, 4.4), (73.5, 4.4), (96.5, 4.4), (119.0, 3.4)]:
        parts.append(draw_transport_button(cx, 99.4, sr))
    parts.append(draw_transport_button(147, 97, 3.4))
    parts.append('</g>')

    # 2. Equalizer Window (y=116..232)
    eq_frames = [14, 17, 20, 17, 11, 12, 15, 17, 20, 22, 23]
    eq_body = "\n  ".join(build_eqmain_body_parts(knob_frames=eq_frames))
    parts.append(f'<g transform="translate(0, 116)">{eq_body}')
    parts.append(draw_full_title_pips(0, 0, True))
    curve = "M88 23.15C106 23.15 111 31.7 131 32.5S157 23.2 172 22.4S191 22.0 196 22.7"
    parts.append(hline(88, 26, 109, "#ccae78"))
    parts.append(f'<path d="{curve}" fill="none" stroke="#a28757" stroke-width="1" stroke-linecap="round"/>')
    parts.append(draw_eq_status(18, 21))
    parts.append(draw_eq_status(44, 21, on=True))
    parts.append(draw_eq_status(228, 21))
    parts.append('</g>')

    # 3. Playlist Window (y=232..348, 275x116) — continuous HD gradients (ZERO 1px staircase bands!)
    parts.append('<g transform="translate(0, 232)">')
    parts.extend(frame_metal(0, 0, 275, 78, True, True, top=True))
    parts.append('<rect x="4" y="4" width="267" height="78" rx="4.2" fill="#f4d9a9"/>')
    # Each shadow band follows the rounded glass on all four sides.
    for inset in range(8, 0, -1):
        gap = inset * .27
        parts.append(f'<rect x="{5+gap}" y="{5+gap}" width="{265-2*gap}" height="{76-2*gap}" rx="{3.2-gap}" fill="none" stroke="#513516" stroke-width=".58" opacity="{.025 + (8-inset)*.009}"/>')

    parts.append(draw_3_bulbs(6, 11.8, 263, ry=9.0))
    parts.append(draw_tiny_pip(258.5, 9.5))
    parts.append(draw_tiny_pip(265.5, 9.5))
    # Smooth 2-tone recessed vertical scrollbar track + 3D pointed scrollbar thumb (pointing LEFT ◁)!
    parts.append('<rect x="264.0" y="17" width="2.0" height="62.7" rx=".9" fill="url(#pleditTrackGroove)"/>')
    parts.append(draw_pledit_scroll_thumb(260.0, 23.0, pressed=False))
    tracks = [
        ("1. Miles Davis - So What", "9:22", False, True),
        ("2. Miles Davis - Freddie Freeloader", "9:46", True, False),
        ("3. Miles Davis - Blue in Green", "5:37", False, False),
        ("4. Miles Davis - All Blues", "11:33", False, False),
        ("5. Miles Davis - Flamenco Sketches", "9:26", False, False),
    ]
    for idx, (nm, dur, sel, cur) in enumerate(tracks):
        ty = 20 + idx * 10.5
        if sel:
            parts.append(f'<rect x="7" y="{ty - 1}" width="248" height="10" fill="#e5c792"/>')
        col = "#56391d" if cur else "#9e804b"
        parts.append(f'<text x="10" y="{ty + 7}" font-family="{FONT_COND}" font-size="8.2" font-weight="700" fill="{col}">{nm}</text>')
        parts.append(f'<text x="252" y="{ty + 7}" text-anchor="end" font-family="{FONT_COND}" font-size="8.2" font-weight="700" fill="{col}">{dur}</text>')
    parts.append(draw_pledit_bottom_deck_bg(0, 78, 275, glass=False, left_trim=6, right_trim=6))
    parts.append(draw_playlist_side_join(0, 78, "Left"))
    parts.append(draw_playlist_side_join(271, 78, "Right"))
    parts.append('<path d="M264 78h2v.72a1 1 0 0 1-2 0Z" fill="url(#pleditTrackGroove)"/>')
    parts.append(draw_playlist_gold("M8.2 5H266.8A3.2 3.2 0 0 1 270 8.2V78.75A2.25 2.25 0 0 1 267.75 81H7.25A2.25 2.25 0 0 1 5 78.75V8.2A3.2 3.2 0 0 1 8.2 5Z"))
    parts.append(draw_nucleo_pill_btn(14, 86, "ADD", icon="plus"))
    parts.append(draw_nucleo_pill_btn(43, 86, "REM", icon="minus"))
    parts.append(draw_nucleo_pill_btn(72, 86, "SEL", icon="sel"))
    parts.append(draw_nucleo_pill_btn(101, 86, "MISC", icon="gear"))
    parts.append(draw_pledit_lcd_box(128.0, 84.0, 98.0, 26.5, time_text="02:45 / 45:44"))
    parts.append(draw_nucleo_pill_btn(231, 86, "LIST", icon="list"))
    parts.append(draw_rivet(270.5, 108.5, 1.05))
    parts.append('</g>')

    return svg_wrap(275, 348, "\n  ".join(parts))


# ---------------------------------------------------------------------------
# Main FigCraft Pipeline
# ---------------------------------------------------------------------------

def build_sheets(decoded):
    return [
        ("01. PREVIEW_FULL_STACK_HD (275x348)", None, build_preview_stack_svg(), 0, 0),
        ("MAIN", "MAIN", build_main_svg(), 320, 0),
        ("TITLEBAR", "TITLEBAR", build_titlebar_svg(), 320, 145),
        ("POSBAR", "POSBAR", build_posbar_svg(), 320, 260),
        ("CBUTTONS", "CBUTTONS", build_cbuttons_svg(), 320, 295),
        ("SHUFREP", "SHUFREP", build_shufrep_svg(), 480, 295),
        ("MONOSTER", "MONOSTER", build_monoster_svg(), 320, 355),
        ("PLAYPAUS", "PLAYPAUS", build_playpaus_svg(), 395, 355),
        ("NUMBERS", "NUMBERS", build_numbers_svg(), 320, 405),
        ("TEXT", "TEXT", build_text_svg(decoded), 320, 445),
        ("EQMAIN", "EQMAIN", build_eqmain_svg(), 700, 0),
        ("EQ_EX", "EQ_EX", build_eq_ex_svg(), 700, 345),
        ("PLEDIT", "PLEDIT", build_pledit_svg(), 1015, 0),
        ("MB", "MB", build_media_svg(video=False), 1335, 0),
        ("GEN", "GEN", build_gen_svg(), 1335, 145),
        ("GENEX", "GENEX", build_genex_svg(), 1335, 280),
        ("VIDEO", "VIDEO", build_media_svg(video=True), 1335, 380),
        ("VOLUME", "VOLUME", build_volume_svg(), 1605, 0),
        ("BALANCE", "BALANCE", build_balance_svg(), 1700, 0),
    ]
