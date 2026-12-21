# Winamp 2.91 / MacAmp 18-Sheet Pixel Contracts

Every HD sheet MUST be authored in its exact `1x` logical coordinate space (`viewBox="0 0 W H"`) and exported at exactly `4x` so `Skin.image(for:)` can multiply `SpriteCatalog` coordinates by `scale`.

## Canonical Sheet Dimensions (`base-2.91.wsz`)

| # | Sheet | 1x Size | 4x Size | Critical MacAmp Contract |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `MAIN` | `275×116` | `1100×464` | Unbroken outer bezel (`x=0/1/274`, `y=0/1/115`), inner groove (`x=4..6`, `y=13..15`, `x=269..271`, `y=110..112`), LCD (`13,23,90,41`), Marquee (`109,24,157,12`), `kbps` (`109,41,18,10`), `kHz` (`154,41,13,10`), seek trench (`16,72,248,10`). |
| 2 | `TITLEBAR` | `344×87` | `1376×348` | 6 bars at `x=27` (`275×14`: `y=0,15,29,42,57,72`), outer bevel `x=0/1/274` preserved through titlebar; top-left buttons (`0..27, 0..36`); shade seek (`0..26, 36..43`); Clutterbar strips (`304..344, 0..87`). |
| 3 | `CBUTTONS` | `136×36` | `544×144` | 6 transport buttons: widths `23,23,23,23,22,22`; heights `18` (`eject` is `16`), normal row `y=0`, pressed row `y=18` (`eject` at `y=16`). |
| 4 | `SHUFREP` | `92×85` | `368×340` | Repeat (`0,y,28,15`) & Shuffle (`28,y,47,15`) at `y=0,15,30,45`; EQ (`0/46,61/73,23,12`) & PL (`23/69,61/73,23,12`). |
| 5 | `POSBAR` | `307×10` | `1228×40` | Track (`0,0,248,10`), thumb normal (`248,0,29,10`), thumb pressed (`278,0,29,10`). |
| 6 | `MONOSTER` | `58×24` | `232×96` | `stereo` (`0,0/12,29,12`), `mono` (`29,0/12,27,12`). |
| 7 | `PLAYPAUS` | `42×9` | `168×36` | Play (`0`), Pause (`9`), Stop (`18`), Blank (`27`), WorkGreen (`36,3×9`), WorkRed (`39,3×9`). |
| 8 | `NUMBERS` | `99×13` | `396×52` | 10 digits `0..9` (`x=d*9, w=9, h=13`) + blank (`90,0,9,13`). Minus sign sampled from `(20,6,5,1)`. Optional `NUMS_EX` (`108×13`) adds dedicated minus at `x=99`. |
| 9 | `TEXT` | `155×74` | `620×296` | 3 rows of 31 `5×6` glyphs (`A..Z"@`, `0..9...`, `ÄÖÅ?*`), repeated across 4 blocks (black/blue/black/blue). |
| 10 | `VOLUME` | `68×433` | `272×1732` | 28 frames of `68×13` at `y=f*15`; thumbs at `y=422` (`0,422,14,11` pressed, `15,422,14,11` normal). If height < 430 in custom skin, thumb is baked into frames. |
| 11 | `BALANCE` | `68×433` | `272×1732` | 28 frames (`38×13` at `x=9, y=f*15`, or `x=0` if sheet width < 47); thumbs at `y=422`. |
| 12 | `EQMAIN` | `275×315` | `1100×1260` | Main bg (`0,0,275,116`), close (`0,116/125,9,9`), ON/AUTO (`10..245,119,12`), titlebars (`0,134/149,275,14`), thumbs (`0,164/176,11,11`), PRESETS (`224,164/176,44,12`), 28 tracks (`13+col*15, 164+row*65, 14, 63`), graph bg (`0,294,113,19`), spline colors (`115,294,1,19`), movable PREAMP stroke (`0,314,113,1`). With EQ off, check the fixed 0 dB row separately at window (`86,26,113,1`). Its pixels can come from the graph at y=303, the panel at y=26 or both. |
| 13 | `EQ_EX` | `275×82` | `1100×328` | Shade bars (`0,0/15,275,14`), mini thumbs (`y=30, 3×7`), shade/close buttons (`y=38/47, 9×9`). |
| 14 | `PLEDIT` | `280×186` | `1120×744` | Top tiles (`y=0/21`: `0,26,127,153`), bottom fill (`179,0,25,38` — flat fill!), wide vis box (`205,0,75,38`), sides (`0,42,12,29` & `31,42,20,29`), scroll thumbs (`52/61,53,8,18`), shade bars (`72/99,42/57`), bottom left (`0,72,125,38`), bottom right (`126,72,150,38`), 16 popup button pairs + 5 vertical `3px` bars (`y=111..186`). |
| 15 | `GEN` | `194×109` | `776×436` | 6 title tiles (`x=i*26, y=0/21, 25×20`), bottom left/right (`0,42/57,125,14`), bottom fill (`127,72,25,14`), sides (`127/139/158/170, 42`), close pressed (`148,42,9,9`), **26 `A..Z` letters on `y=88..94` (active) & `y=96..102` (inactive)** separated by the color at `(0, 88)`. Classic atlases use cyan. Transparent glyph cells need an opaque separator that survives chroma keying. |
| 16 | `GENEX` | `130×75` | `520×300` | 9-patch buttons (`0,0/15,47,15`), **22 palette swatches at `(48 + slot*2, 0)`** (`(111,0)` = unset sentinel `#00C6FF`), scrollbar arrows (`0/14/28/42, 31/45, 14×14`), vertical thumb (`56/70,31,14,28`), horizontal thumb (`84,31/45,28,14`). |
| 17 | `MB` | `234×119` | `936×476` | Same layout as `VIDEO`: top tiles (`y=0/21`: `0,26,127,153`), sides (`127,42,11,29` & `139,42,8,29`), close pressed (`148,42,9,9`), bottom left with 5 icons (`0,42,125,38`), pressed 5-icon strip (`158,42,75,18`), bottom right (`0,81,125,38`), bottom fill (`127,81,25,38`). |
| 18 | `VIDEO` | `234×119` | `936×476` | Same layout as `MB`; 5 bottom icons are Fullscreen, `1x`, `2x`, TV, Menu. |

## Non-bitmap resources

Preserve supplied bytes unless an intentional override is checked into `resources/` and passed to the verifier. Use each source's actual dimensions. The table describes Base. When a layout is absent, [mark the fallback](CUTOUTS-AND-SEAMS.md#missing-layouts) and keep its measurements separate.

- `VISCOLOR.TXT` (24 RGB lines for spectrum/oscilloscope colors)
- `PLEDIT.TXT` (`Normal`, `Current`, `NormalBG`, `SelectedBG`, `Font`, `MbFG`, `MbBG`)
- `REGION.TXT` when supplied. [Normal, WindowShade, Equalizer and EqualizerWS](CUTOUTS-AND-SEAMS.md#player-and-equalizer) use logical coordinates and nonzero winding. The runtime also accepts EqualizerWindowShade. Check the composite after switching size and mask.
- All `*.CUR` cursor files

## GEN title placement

The classic seven-row letter strip starts at y=4 in a 20 pt header. MacAmp builds supporting `GenTitleY` accept an optional top coordinate in the HD skin's `PLEDIT.TXT` under `[Text]`. Valid values are 0 through 13 logical points, including fractions. Older builds, classic skins, missing settings and fallback GEN use y=4. Both focus states share the coordinate. With centred glyphs, `GenTitleY=6.5` puts the strip centre at y=10. Change it only when the panel calls for it. Save the override in `resources/PLEDIT.TXT`, preserve the existing keys and pass the directory to `verify_hd_skin.py --resources`.

Nucleo uses the same raised plate as MB and VIDEO. The two caps extend 6.5 pt beyond the 25 pt centre tiles, leaving 4 pt between the cap and its groove. Keep the letter cells transparent, including the spaces between glyphs. Check the outer highlight, underside, label and actual title width in MacAmp.
