# Cutouts and seams in MacAmp

Use the archived WSZ and MSZ in the [MacAmp comparison](../SKILL.md#repeatable-macamp-comparison). Check the packaged result at the same origin, focus, scale and state. Keep RGBA until the last step. A desktop screenshot can hide a leak against a matching background.

## Player and equalizer

1. Read the actual `REGION.TXT` and inventory each supplied path. MacAmp selects one path after the window changes size. An absent path leaves that state unmasked. Check the surface behind each dark area. A drilled recess can have a solid floor right beside a slot open to the desktop.

   | Window | Section | Logical size | NeoX polygons / vertices |
   |---|---|---|---|
   | Player | Normal | 275 × 116 | 11 / 159 |
   | Player shade | WindowShade | 275 × 14 | 2 / 12 |
   | EQ | Equalizer | 275 × 116 | 5 / 66 |
   | EQ shade | EqualizerWS or EqualizerWindowShade | 275 × 14 | 4 / 24 |

2. Start with one editable compound SVG path per state. Split PointList into x,y pairs using NumPoints. Preserve the origin, polygon order, overlaps and winding. Close each subpath and use the same nonzero fill as MacAmp. Round-trip counts and coordinates back to logical units before shading. See `skins/neox-hd/study.py` and `masks/`. Keep the mask frames for inspection. Package the runtime region with the sheets and exclude the mask PNGs.
3. Check the first material sample across a real cut, a panel join and a moving control. Where the region defines the edge, extend the opaque substrate under it. Two coincident antialiased edges can multiply their alpha and expose a hairline on a diagonal at 150%. NeoX needed about 1 pt of extra backing at the transport and EQ shoulder. Where the approved HD contour smooths a stepped outline, one smooth artwork edge can sit just inside the mask. Never expand a mask across an intentional slot to hide a leak.
4. Check the region comparison from `verify_hd_skin.py`. A changed sequence needs visual review even when counts match. MacAmp appends repeated PointList lines and consumes the declared vertices. Keep unused legacy coordinates visible in the report. If a different rasterizer softens a diagonal, isolate the region by rendering the same art with only the region changed in a disposable archive. A raw sheet corner can be opaque. The runtime composite decides coverage.
5. Open `alpha.md`. The fixed windows have 40 pairs across both focus states, normal and shade, at 1×–4× and rounded Retina 150%. Inspect the linked masks at native size. Red marks lost HD coverage, cyan extra coverage. Compare counts **and positions** including partial alpha. For preserved paths, investigate even a single differing pixel. Record approved changes to rounded contours with crops. Review presses and slider travel next to cuts against the matching state.
6. For gallery screenshots and special renderers, set the final bounds first and call `PlayerCoordinator.applyWindowMask` with the matching path on both windows. Inspect on white, charcoal and saturated green. Compare alpha to the reference at the same size before and after PNG optimization. Keep the transparent PNG, including the gaps between stacked windows.

## Missing layouts

Inventory the original before assuming a canonical sheet size. NeoX supplies a 242 pt MB and lacks VIDEO, GEN and GENEX. Use the corresponding Base 2.91 layouts as guides for missing sheets only. Bring their editable frames or SVGs into the working document, preserve slice coordinates and draw from the skin's own material and title samples. In NeoX the reference for bronze, glass and engraving is Browser.

From the skill directory, with `MACAMP` set to the MacAmp checkout, run the missing sheets separately. Adapt the list to the source.

```bash
python3 scripts/audit_overlay.py skin "$MACAMP/MacAmp/Resources/base-2.91.wsz" "<skin>.msz" "<run>/fallback" VIDEO GEN GENEX
```

For archive verification, use a temporary copy of the unpacked original with only the missing BMP layouts added. Keep decoded colours and TXT resources from the source. Check replacement GENEX swatches against the intended palette and sentinel separately. Record the source for each sheet. Do not present fallback overlays as the original artist's drawing.

## Hosted windows at 150%

1. Check [all frame joins](COMPONENT-REVIEW.md#assembled-frame-review) on the atlas and in `frames.md`. Then inspect `views/hosted/`. The frame report masks out the content well. The adjacent pixel **inside** it was where NeoX leaked. A title reading “MacAmp Library” on a generic list never exercises SwiftUI layout.
2. Use a real `WinampWindow`, `setContentSize` and `updateContentScale`. The renderer attaches Lyrics, a plug-in list with a bottom bar, Album Art and `ScaledHostingContent(MediaLibraryView())` with isolated sample data. Check the empty library and the 90-track case visually for a scrollbar. Each library window resizes through widths 275, 500, 525, 550 and 553 at height 406. Inspect both rails, the first and last content pixels, the bar against the footer and all four inside turns.
3. The 78 hosted pairs cover 100%, 150%, 200% and 1×/2× raster targets. Record the actual screen backing from the renderer log separately. At 150% MacAmp rounds each 275 pt column and the remainder independently before applying backing scale. A 275 pt wide window renders at 413 or 826 pixels. A 525 × 406 library renders at 788 × 609 or 1576 × 1218. An exact 3× stretch misses these cases.
4. In `alpha.md`, white marks **any** alpha below 255 in either hosted image, even when the two alpha channels agree. Inspect marked areas against the design. An intentional transparent outside corner is different from a gap through an opaque inner lip. Bounds start at the top left and exclude their right and bottom limits. Missing pairs are UNTESTED. Inspect colour and texture joins separately even when every pixel is opaque.
5. Reproduce a suspect join in Base, at neighbouring widths, and at 100% and 200%. If the sheets and tiled frame are clean and the gap follows the hosted view across skins, trace content rounding, clipping and the backing fill in MacAmp. Preserve the art. Check the project rules before changing the player. The fill must meet the same pixel boundary as the rails and use the content's background colour.
6. Replay the failing capture after a fix. The NeoX regressions were a left edge at x=16 on 1× and a single column at x=1551 on 2×, with 1,021 affected pixels in the 525 × 406 library. Verify both edges and compare RGB outside previously translucent pixels. Repeat with a scrollbar and after resizing the same window. Record the affected build, skin, dimensions, zoom, backing, states and any cases still untested.
