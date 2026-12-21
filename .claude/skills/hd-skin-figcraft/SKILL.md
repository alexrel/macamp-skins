---
name: hd-skin-figcraft
description: Remaster or audit Winamp and MacAmp skins in FigCraft. Compare WSZ and MSZ overlays, controls, REGION.TXT cutouts, transparency, custom window corners and tiled seams at 150% and other MacAmp scales.
metadata:
  author: macamp
  version: "4.40"
  category: design-automation
---

# FigCraft HD skin remastering

Requires macOS, FigCraft and Python 3 with Pillow. Follow the skin's builder for FigCraft CLI or local automation.

Work on one named skin at a time and start from its original WSZ. Inspect the latest FigCraft document and the user's comparison crops. Decode the original with [inspect_wsz.py](scripts/inspect_wsz.py) and read the MacAmp slicing and composition code for each affected sheet. [Sheet contracts](references/WINAMP-SHEET-CONTRACTS.md) list common coordinates and metadata rows. Use the [component review](references/COMPONENT-REVIEW.md) to inventory the original before drawing and check the result after export. For a full remaster, cover every component and state in the skin. For a local repair, cover the affected sprites, their states and the pieces they join.

Start each skin with the [per-skin checklist](references/COMPONENT-REVIEW.md#checklist-for-each-skin) and its existing `audit/FINDINGS.md`. Find and log discrepancies independently before presenting a pass. When a recurring issue comes up, add the general check to the shared checklist immediately and keep its measurements with that skin. Review the same component in every window that uses it.

On a full pass, run the [MacAmp comparison](#repeatable-macamp-comparison) and review `alpha.md`, `frames.md` and `controls.md` yourself. Include [cutouts and hosted windows](references/CUTOUTS-AND-SEAMS.md), the [frame review](references/COMPONENT-REVIEW.md#assembled-frame-review) and the [lettering pass](references/COMPONENT-REVIEW.md#lettering-pass) from the first review. A user's crop identifies a family to check across all windows. Keep approved artwork intact when no defect is confirmed. For a read-only check, keep fresh evidence in a separate temporary run.

## Remaster, not upscale

An HD skin is a remaster: the same skin, drawn with what a 4× canvas allows and pixels never could. The two halves
of the work follow different sources:

- **Where things are comes from the classic:** positions of buttons, labels and indicators, the length and placement
  of lines, titles and their width, slice sizes, frame joins. A user who knows the skin must find everything where it
  was. Check this with the audit below, not by eye.
- **How things look is the remaster's own:** depth, bevels, materials, light and reflections, smooth curves, glyph
  shapes, micro-detail that only resolves at 4×. Add detail where the pixel art could only hint at it (a chamfer that
  was one grey pixel, a lens that was a dot, a grille that was a dither). Don't copy pixel staircases or one-pixel
  bevels as they are, and don't just enlarge.

When the two pull apart (a classic offset that looks wrong at 4×, a frame shadow that breaks the joins), judge the
assembled window, not the sheet, and ask the author before changing a decision recorded in the skin's FINDINGS.md.

## Remaster HD output

Export exactly one density at 4× the logical sprite dimensions. Use `<Skin Name> Remaster HD` as the display name and the filename stem of both the `.msz` and the `.figcraft` document, for example `Winamp 5 Classified Remaster HD.msz`. Keep the multiplier out of the name. When describing the resolution, say that the graphics have four times as many pixels along each axis as the original.

## Draw each control in context

1. Compare the original, the preferred HD version, and any visual target at equal logical window width. Use nearest-neighbour enlargement to inspect the original pixels. Record each component's slice and placement, visible silhouette and corner radii, proportions, states, and the edge colors that meet neighboring pieces. Use the original for its recognizable design and the chosen visual target to refine typography, materials and lighting.
2. Redraw at logical 1× with editable paths and fractional coordinates. Preserve the outer silhouette, icon direction, optical center, relative ink area, letter spacing and state distinctions. Check the revised control adjacent to its neighbours.
3. Choose a material and lighting direction for each surface. Use fractional geometry, richer color ramps and reflections to clarify what the original depicts. Draw a square miter for a square cap, a sloped undercut for a recessed switch, and a grip cut for a part that moves. Place a highlight where a chamfer catches light and a darker face where it turns away. Keep the surface quiet beneath labels. Add micro-detail that resolves at final density and belongs to that material.
4. Draw the indicator seat, lens, and catch light inside the original footprint. Use the same geometry for the off and on states. Separate the lens catch light from the reflection on the host surface. Preserve the reference's light falloff and the surfaces that actually catch the light.
5. Draw labels from source ink, one glyph at a time. Measure cap height, individual glyph widths and gaps. Preserve apertures and distinctive cuts. Choose the lettering style from the preferred reference. For LCD and custom pixel glyphs, use closed contours with subtle corner smoothing and check that holes survive SVG import. For Base 2.91, the SHUFFLE ink spans logical columns 12 through 40 and rows 5 through 9 within a 47 × 15 cell. Repeat uses a bent arrowhead in a 9 × 5 mark. Inspect ON/AUTO and EQ/PL against their own source cells.
6. Share artwork between the atlas and its assembled preview for moving parts and states. Leave dynamic caps, thumbs and digits out of MAIN and EQMAIN backgrounds wherever MacAmp draws them as overlays. Keep the original positions and alignment of buttons and labels in the assembled window. Check that transparent gutters reveal the underlying panel.

## Build and verify in FigCraft

- Before showing the first pass of a full remaster, walk the [component inventory](references/COMPONENT-REVIEW.md) in the assembled windows. Compare geometry, color, light and state changes at equal window sizes. Fix visible failures in the same pass and disclose any state you could not inspect.
- When one label is off, run the [lettering pass](references/COMPONENT-REVIEW.md#lettering-pass) across all windows before reporting back. Save the measurements and a regression check for the full row, including PREAMP and all ten frequencies. Fix confirmed drift and recheck every affected state.
- For each corrected control, update both its atlas frame and its instance in Full Preview on the same canvas. Inspect the preview export at the same scale as the atlas before handing off. If preserving manual edits requires a local update, replace only the affected child layers and check the pixels outside the edited area against the previous preview. State explicitly if the open document, preview and MSZ are at different revisions.


- Inspect the current tab, path and save state. For a local correction, reuse the clean open document that matches the delivered skin and replace only the affected frames and preview. Validate exports before removing those older frames. For a full regeneration, use a fresh tab and a staging directory inside an automation write root.
- Keep exact logical frame dimensions, including custom short or narrow sheets. Clip artwork at sprite boundaries. Preserve tile joins, GEN letter delimiters, GENEX swatches and sentinel, alpha at shaped edges, and the source TXT, CUR and XML bytes unless a resource is intentionally redrawn. Put such overrides in the skin’s `resources/` and pass the directory to the verifier with `--resources`.
- Import vectors and export PNG through the [FigCraft control server](references/FIGCRAFT-RPC.md) or the bundled CLI used by NeoX. Use lines or paths for hairlines when the SVG importer tapers long thin rectangles. Inspect the exported pixels, especially fills with holes and layered gradients.
- For a mitered frame, render the same gradient profile with parallel strokes that end at the corner cut. Check the title-to-body join and compare edge profiles at the center and near both corners. On PLEDIT, use the same profiles on corners and repeat tiles and check runtime composition at the default width and a wider size. The five Base playlist toolbar buttons start at y=80 in the bottom sprites (8 px below their top), aligned with their pressed overlays.
- For a curved bevel, draw the rim and highlight from one centerline. Check the exported width through the straight run and bend. Keep all toggle states inside their slices with the same outer contour.
- For Shuffle and Repeat, inspect MAIN alone first. If the button and lamp share a recess, draw its taper and lamp seat on MAIN. Let the highlight fade along the curve so it leaves no open arc beside the lamp. Compare off, on, pressed-off and pressed-on in MacAmp at the same crop. The seat should stay fixed as the cap moves. Check the EQ/PL rows of SHUFREP against the previous export.
- For transport controls, overlay the assembled MAIN with CBUTTONS in both states. Measure each cap's top, middle and bottom separately. A tilted key can have a vertical icon. Keep the recess fixed on MAIN when it extends beyond the sprite. Check the shorter Eject cell independently.
- Centre paired arrows on the lit face of each cap. Compare the two baselines and the space above and below the ink. When changing only the arrows, check that pixels outside both glyphs are unchanged in both states and Full Preview.
- For Classified, trace the five-row button letters as square-cornered paths. Centre the visible five rows on the cap and leave the Q tail below them. Keep PRESETS at 34 pt wide on the 44 pt cap, with 4 pt letters, 1 pt gaps and 5 pt side margins in both states. Check the raised EQ/PL platform separately from the two button seats, with its upper highlight and lower edge visible even when pressed.
- On the Classified EQ, align each sign's horizontal stroke to its tick row (39, 67, 97). Compare the whole ink mask including the gaps on both sides. Centre the five-row footer lettering by its visible bounds between dividers. PREAMP spans 23 pt with 3.5 pt clear on each side.
- Where a raised panel crosses the 14 pt title cut, share the shadow and edge profiles across both title states and the body. Extend the slopes 2 pt under the title so downsampling picks up the same edge. Check both shoulders on the assembled EQ at 100% and 150% Retina.
- Measure the active and inactive title lettering separately. Classified EQUALIZER spans columns 30–82 and rows 9–13 in both slices. Keep the Q inside row 13 and the next row transparent. Sample the inactive ink row by row, as it shades from graphite to black.
- Trace the bright face of raised lettering separately from its shadow. Classified metal titles use rows 5–12 for the face and row 13 for the bottom shadow. Fit both into each seven-row GEN cell and check the clear rows below both alphabets. Compare short and long assembled titles at playback scale.
- For slider thumbs, compare the original resting and pressed cells before shading. Trace the straight runs and chamfers separately from the background. Check the reflection along the direction of travel and overlay the assembled sliders at both limits and the midpoint in MacAmp. Measure the visible grip against the track’s dark and light edges after composition. Transparent padding in the 14 × 11 volume and balance slices affects the alignment. Check the pressed image at the same value for a jump.
- Fit the silver face and the recessed ring separately before shading. For oval keys, sample the light-to-dark boundary along radial lines outside the icon. Fit centre, radii and tilt, then reuse one reference outline over the original, previous and current window. If measured tilt is within the source pixel uncertainty, keep the key upright. Check the crisp inner edge at native 4× without resampling. The Classified example is in `skins/winamp5-classified-hd/audit/trace_transport.py` in the local checkout.
- For shaped windows, trace [all supplied masks](references/CUTOUTS-AND-SEAMS.md#player-and-equalizer) before shading. Preserve deliberate cuts and winding. Decide which layer defines each edge and check the final alpha of the assembled window, including shade mode and the gallery screenshot.
- For PLEDIT popups, use the actual 18-pixel slice heights and atlas row starts. Keep rounded corners transparent in both normal and selected art. Check the menu on top of the track list and footer.
  Composite the 3 pt bar and 22 pt rows before judging the outline. In Classified the bar continues the left bevel. The blue shadow stops at the separator. Opaque mirrored walls in the metal must cover the closed socket to the tangent of its bottom arc. Keep each socket inside the 25 pt popup. The first four cap centres are 9.5 pt into the item, the folder centre is 10 pt in. REM uses atlas rows 3, 0, 1, 2.
- If updating LCD glass, match the static color at the analyzer with its live VISCOLOR background and dot colors. Check both stopped and running modes.
- Sample the top, bottom and side reflections separately. Scaling a copy of a wide LCD outline creates unequal insets. Fade the reflections on the glass contour, check the corners and any shelf cutout, and compare the edge brightness against the original after reducing the 4× export to 1×.
- Verify the export at 4× and check 200% Scale on Retina. MacAmp Scale affects all windows, while the classic Double Size command leaves the playlist at its own size.
- The skins live in their own repository, [macamp-skins](https://github.com/alexrel/macamp-skins), checked out next to MacAmp: `skins/<skin dir>/` holds the builder, the `.figcraft`, `resources/` and the `.msz`; its `audit/` is local and gitignored. Build with its `build.py <staging dir> <skin dir>`; it takes the plug-in kit (`plugins/tools/figcraft_skin.py`) and the classic originals (`skin/`) from the MacAmp checkout (`../MacAmp`, or env `MACAMP`), and these scripts from this skill. The pack: its `build_pack.py`.

## Audit against the classic (places, lines, lengths)

Run it on every skin before calling it done, and again after each fix. [audit_overlay.py](scripts/audit_overlay.py)
greys each HD sheet and draws the classic sheet's edges on it in red at their 4× positions: a red line that doesn't
sit on an HD edge is a place where the remaster moved, stretched or reshaped something.

```bash
# Overlay the sheets supplied by the original. For missing layouts see the fallback procedure below.
python3 scripts/audit_overlay.py skin "<classic.wsz>" "<Skin> Remaster HD.msz" "<run>/sheets"
# For RPC builders with build_sheets, rebuild the changed sheets through FigCraft scratch frames.
python3 scripts/audit_overlay.py build <classic.wsz> <skin dir>/build_*_in_figcraft.py /tmp/audit PLEDIT TITLEBAR
# close-up in logical sheet coordinates
python3 scripts/audit_overlay.py crop /tmp/audit PLEDIT 126 72 276 110 3
```

1. Match the installed skin to its document and archive before editing. Compare decoded sheets if a staging build has the same filename. For a local fix, check the new archive against that baseline outside the intended change.
   When the source lacks a layout, [overlay the fallback separately](references/CUTOUTS-AND-SEAMS.md#missing-layouts). For the NeoX CLI builder run `python3 build.py <new-staging-folder> neox-hd` from the skins repo. Its verified PNGs sit directly in `<new-staging-folder>/neox-hd/`. Use that directory in place of `<export>/4x` below.
   For an assembled screenshot, crop each window at its own outer edges, exclude desktop margins, and align it to the logical size of the corresponding MacAmp window. Use `audit_overlay.overlay` with the 1× reference and the 4× RGBA render. Review the whole window, then each control, before and after. Compare like states and skip dynamic content such as song titles when measuring the skin. Confirm ambiguous edges against the decoded classic.
   Walk every sheet, not only MAIN, EQMAIN and PLEDIT. The secondary ones drift most because they get fixed last:
   GEN, MB and VIDEO frames, PLEDIT's bottom right (time boxes, mini transport, page arrows, LIST OPTS), TITLEBAR's
   shade row and easter-egg title, PLAYPAUS, EQ_EX, POSBAR, MONOSTER, NUMBERS, TEXT, VOLUME, BALANCE, GENEX.
2. Write what you find into `<skin dir>/audit/FINDINGS.md` with four parts: fixed (with date), left as the remaster
   (the author's decision and why), found, not checked yet. The Base 2.91 file is the example:
   `skins/base-2.91-hd/audit/FINDINGS.md` (local, not in git).
3. For a delegated audit and repair, report findings as you go and fix confirmed discrepancies in the same pass.
   Work on one component family at a time and save a before/after crop. Preserve approved exceptions.
   For a review-only request, report the list and wait for a repair request.
4. After each fix, update the sheet and its Full Preview instance, save the FigCraft document (`file.saveAs`), rebuild
   the `.msz` and re-run the overlay on the touched sheets.

What follows the classic exactly, and what doesn't (lessons from Base 2.91):

- **Exactly:** right edges of the PLEDIT time boxes on one line; the mini transport in its classic rows and columns;
  page arrows centred on their buttons; shade-mode transport and the TITLEBAR easter-egg title at classic width and
  place; PLAYPAUS glyph columns; EQ band tracks centred under the thumbs (6.5 pt in a 14 pt slot); dB labels on their
  tick rows, the sign as its own glyph.
- **Window frames as on the playlist:** MAIN, EQMAIN, GEN, MB and VIDEO use the same symmetric bevel profile as
  PLEDIT, so sides, bottom and corners meet without steps. Don't redraw the classic one-sided "shadow" on the right and
  bottom: at 4× it reads as a broken frame. GEN/MB/VIDEO content gets a rim, dark on top and left, light on the right
  and bottom. (Base 2.91. A skin whose classic bevel already joins cleanly, like OS8 AMP's Platinum frame, keeps it.)
- **Pressed buttons:** the classic shifts the content by 1 px; at 4× a full 1 pt shift pushes labels out of the cap.
  Shift by 0.4–0.5 pt.
- **EQ graph.** Keep the panel visible through the grid. Check the original EQMAIN grid (0,294,113,19) with EQ off,
  flat and at extremes. Compare row 9 separately from the movable PREAMP slice (0,314,113,1). Base 2.91 uses
  uniform grid lines. Classified has a solid blue 0 dB row even with EQ off and darker columns at dash crossings.
  A flat curve or a centred preamp can hide a missing row. Check the preview for a duplicate line too.
- **Approved styling.** Preserve the chosen drawing of buttons, grips and displays. Still check silhouettes, relief, alignment, lighting and state changes on the assembled panel.

## Window frames: draw all pieces at once, then check every join

A window frame is many sprites that MacAmp stacks and tiles: title corners and fills, side tiles, the short side
ends of GEN, the bottom bar's left, fill and right parts, the shaded playlist's strip. Fixed one at a time they drift:
a line one pixel off in the side tile becomes a step at every join, on every window (playlist, Library and every
plug-in window through GEN, Video, Album Art).

- **Cut every piece from one window.** Describe the frame once as a function of the distance to the window's edges
  (outer line, bevel, face band, inner line, body, wells, grow box) and draw each piece as its slice of one virtual
  window. The OS8 builder's `os8_px` / `os8_piece` is the example: it was measured on the classic playlist and matches
  it pixel for pixel. Change the function, never one piece, and rebuild all pieces of all frame sheets together.
- **Lines on the pixel grid.** A frame line, a well edge or a title-bar box at a half-pixel position (y + 2.5, a 1 px
  stroke centred on an integer) blurs across two rows at 4×. Draw frame lines as whole pixels; keep fractional
  geometry for shapes inside (the apple, button caps, icons).
- **Sprites that sit on an edge carry it.** MONOSTER, the PLEDIT boxes and similar overlays must contain the edge they
  cover (the classic MONOSTER has the display's white bottom row and right column); check them composited on MAIN.
- **Inspect the assembled frame after each build** with [seam_check.py](scripts/seam_check.py).
  Compare the classic, last approved HD and new export. The script assembles PLEDIT, GEN, MB and VIDEO at
  six sizes including 337 × 161, where the last tiles are cut short. It samples every exported pixel across each
  join, including alpha. It flags changes above the neighbouring slope by more than 5 levels out of 255 and
  isolated hairlines. In `*-joins.png`, red marks candidates on a run. Amber marks changes where a side meets
  the top or bottom or where a GEN title cap ends. Green marks pixels with alpha below 255 across the assembled
  frame. Confirm intended cutouts against the original. Check both focus states on contrasting backgrounds. A deliberate
  separator can trigger the check and gradual drift can pass it. Compare the four corner crops individually.
  For gradients, follow the same highlight, dark edge and reflected light from a corner across the repeat and
  into the opposite corner. Check slope and direction on the last partial tile as well as the full one.
- **Inspect both ends of each side.** Compare the last two rows of the title with the first two rows of the side.
  Follow the silver reflection through the joint, then compare the first rows of the footer and the bottom corner
  against the classic. A zero repeat count leaves these transitions unchecked. In Classified the highlight narrows
  from four columns to two below the divider, then darkens with the panel. Keep the left and right bevels mirrored.
  Use the renderer's `retina150` captures for the fractional bounds of resizable frames. MacAmp rounds the window
  in points before drawing at Retina density, so a 275-wide window there spans 826 pixels. Inspect the last partial
  tile and both outside edges for a transparent row or column. MAIN and EQ keep their fixed logical bounds.
  Compare their 826-pixel-wide `retina150` captures with the exact 825-pixel-wide 3× captures for grid measurements.
- **Measure titles against their dividers.** Compare the face of the capitals, their shadow and the bright
  band between the two dark edges separately. Check the distance from the face centre to the band centre on
  both sides, active and inactive, including short and long GEN titles. In Classified the fixed capitals span
  rows 5–12 and the silver rows 7–9. A stroke drawn over the fill can shift its visible centre. Sample the
  exported rows at 1× to catch missing reflections or a half-point offset.
- **Measure the whole header.** Compare the empty space above and below the title, plate and side grooves against the full frame and the skin's own MB and VIDEO. Moving every element to the same high baseline still leaves the row too high. Repeat just the face and bevels of a raised plate. Keep screws and end caps on the two fixed tiles. See [GEN placement](references/WINAMP-SHEET-CONTRACTS.md#gen-title-placement).
- **Read the full GEN alphabet in a window.** Compare A–Z without the delimiter columns and inspect
  MacAmp Library and Effects Mixer at each scale. Check the face width, upright stroke weight and spacing.
  If the author requests new proportions, size the faces first and allocate whole-point advances with room for
  shadows. Keep both rows aligned and check all 26 slices in MacAmp. Recheck centring when a title crosses
  a 25 pt tile boundary. Compare individual letters by their own bounds after changing the advances.
- **Check controls on their backgrounds.** The `*-states.png` pairs put normal and pressed sprites side by side.
  Look for a second outline, old icon, missing rail, or cyan fringe. Keep anti-aliased edges on transparency
  inside a keyed sheet. The loader drops the colour key but can leave pixels mixed with it. Check the loaded
  sprite against a live title gradient. Inspect all GENEX palette entries, both button states, four arrows and
  both thumb orientations. MacAmp stretches a 47 × 15 button with 4 pt borders and divides the 28 pt thumb into
  4 / 5 / 10 / 5 / 4 sections. Keep the grooves inside the central 10 pt and inspect short and long thumbs.
- **Check partial tiles and states in MacAmp.** Use short and long GEN titles and a width that crops a tile.
  Render MB and VIDEO with empty status text for pixel comparisons, then with text for alignment. Each pressed
  15 × 18 patch starts at (158 + 15i, 42) and covers (9 + 15i, height − 29). The surrounding bevel should stay still.
  In playlist shade mode (72, 57) is the repeating middle. Keep both ends flat and fit whole pattern periods into
  its 25 pt width. Check the assembled strip with active and inactive right caps.
  Compare both shade displays to their own classic windows. Classified has three rows of faint dots between the
  reflections. Continue the light along the repeat and turn it only at the two outer caps. At 150% Retina inspect
  the cropped column just before the right cap separately from the full repeats.
- **Compare resize grips from the outer corner.** In Classified, the last 16 × 16 pt of PLEDIT, VIDEO and MB are identical in the original. Share the footer profile and draw the three grooves once. Check the corner crops for pixel equality at 4× and for alignment after resizing.
  The Classified HD decoration by the bolt on MAIN reuses those three grooves on lighter metal. The classic MAIN has four. Check spacing, highlight direction and the curved silhouette independently of the panel colour.
  For an enamel inlay, check the colour mask separately from the metal lip. On Classified MAIN, the bolt spans x 246–259 and y 93–108. Both long edges sit at about 32° to horizontal. Check the dark upper-left bevel and light lower-right bevel in the assembled window.

```bash
python3 scripts/seam_check.py <build>/4x 4 /tmp/seams          # HD sheets
python3 scripts/seam_check.py <build>/original/_decoded 1 /tmp/seams-classic
```

### Repeatable MacAmp comparison

On Apple silicon with a current MacAmp Debug build, run from the skill directory. The renderer uses the sibling
MacAmp checkout or `MACAMP` and an isolated home and unique archive names. Use trusted local archives. The output
directory for the renderer must be new. Rebuild Debug in MacAmp with `./build.sh build` after source changes.

```bash
# Use the unpacked directory containing the BMPs and _decoded from inspect_wsz.py or build.py.
# Add --resources "<skin dir>/resources" when the skin overrides classic resources.
python3 scripts/verify_hd_skin.py "<original>" "<export>/4x" "<remaster>.msz" --scale 4
python3 scripts/seam_check.py "<export>/4x" 4 "<run>/seams"
zsh scripts/render_macamp.zsh "<classic>.wsz" "<remaster>.msz" "<run>/views"
python3 scripts/audit_overlay.py windows "<run>/views" "<run>/overlays"
python3 scripts/test_seam_check.py
python3 scripts/test_review_controls.py
```

[The renderer](scripts/render_macamp.swift) draws the actual MacAmp views offscreen at 1×–4×. Pair `classic-`
and `hd-` by the rest of each filename. Review the 4× overlays and both colour renders at the target scale.
The `windows` command runs [review_frames.py](scripts/review_frames.py). Read `overlays/alpha.md` first. It compares the four player and EQ silhouettes and checks each hosted GEN window for leaks, including pixels inside the content well that `frames.md` excludes. Follow the [150% procedure](references/CUTOUTS-AND-SEAMS.md#hosted-windows-at-150) even when the frame looks clean. Then open `overlays/frames.md`, its title strips and full-height edge crops. Resolve flagged locations against the reference and inspect unmarked turns. Rerun older incomplete sets in a new directory or record missing captures as untested.

Use `overlays/controls.md` to walk each comparison. Each row measures the largest channel change within one control
in the classic and HD renders. Investigate `REVIEW`, `UNTESTED`, HD-only and subtle changes (peak at most 10/255).
A change anywhere in a rectangle can mask a missing detail. Inspect the actual shapes, colours and joins.
Check transport, title buttons, switches in pairs and individually, slider endpoints and centre with and without
pressure, inactive and shaded titles, all five playlist menus and their 16 highlights, resized panels and GENEX.
Read the separate popup bounds section for all 16 highlights at both Retina scales. Inspect missing changes and changes outside a row. The renderer lays out LIST against the rounded right edge before opening it.
In the main and EQ control snapshots, `off` and `on` use centred sliders. `left` and `right` light one of each pair.
The suffix `-down` keeps the controls pressed without invoking their actions. For rows marked `held off` or
`held on`, inspect whether switching the neighbouring control changes the stationary one in either skin.

Compare `eq-off` first. The verifier composites the panel and graph using MacAmp colour keys, then compares
the median contrast against adjacent rows at 1×. A fixed stroke with classic contrast ≥12/255 that loses more
than half its contrast fails verification. Inspect dashed or faint strokes, extra lines, colour and endpoints
visually. A missing decoded source or a short atlas needs a separate review. Compare `eq-on` with
`eq-preamp-minus` and `eq-preamp-plus` to separate the moving PREAMP from the flat response.

Compare the five Clutterbar marks on MAIN in the regular, clutter-active and clutter-hidden renders. Check their
bounds on the LCD grid at 3× as well as 4×. Keep single-pixel marks square and align the preview to the same origin.
The media press sheet shows the five patches simultaneously. Test menu navigation, dragging and playback separately
when behaviour is in scope. Report missing states explicitly. After optimization, compare a fresh render to the
approved version and confirm that changes outside the intended crops are absent.

Never import into the author's open FigCraft tab by accident: `file.new` doesn't switch tabs. Import scratch frames
off-canvas and delete them by id, or check `document.inspect` first. If something landed in the wrong document,
delete your frames by id rather than undoing (the author's own edits may sit on top of the history).

## Shrink the PNGs before packing (lossless)

FigCraft's PNG export is barely compressed. Run `optipng -quiet -o7 <sheet>.png` on every exported sheet before it goes into the `.msz` (Homebrew `optipng`; build-time only, users never need it). Measured on MacAmp Base 2.91 Remaster HD: sheets 1340 → 671 KB, archive 917 → 623 KB, every pixel identical (compared RGBA bytes).

- Never add `-strip all`. Every FigCraft sheet carries an `sRGB` chunk; stripping it leaves the pixels equal but lets macOS show the colors slightly differently, so the screen would no longer match the editor.
- optipng may turn a sheet with 256 colors or fewer into an indexed PNG (PLTE, tRNS). That is lossless; MacAmp reads it as before.
- After this step the `.png` files in the archive are not FigCraft's export byte for byte: smaller, sometimes indexed. When a file seems to differ from what the editor shows, compare decoded pixels, not file bytes, or rebuild without optipng to rule it out.
- Never shrink with a palette (pngquant, 256-color quantize): the HD sheets have thousands of colors, and the EQ background gradient visibly breaks into steps.

Run [verify_hd_skin.py](scripts/verify_hd_skin.py) on each exported archive. Compare original, previous HD and remaster at assembled size and at 4–6× logical zoom. Review the details changed during this pass and their neighboring sprites. Render the requested scale through MacAmp when the runtime is available. Check overlays against the underlying panel, including EQ track gutters, the mono/stereo labels, and gaps between transport keys. Save the editable FigCraft document, one installable Remaster HD archive and a compact visual comparison.
