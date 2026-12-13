---
name: hd-skin-figcraft
description: Remaster an existing classic Winamp or MacAmp skin as editable FigCraft vectors and Remaster HD MSZ sprite sheets. Use for a skin-by-skin redraw, a control-level design correction, or a Retina sprite-sheet audit.
metadata:
  author: macamp
  version: "4.8"
  category: design-automation
---

# FigCraft HD skin remastering

Requires macOS, FigCraft with local automation enabled, and Python 3 with Pillow.

Work on one named skin at a time and start from its original WSZ. Inspect the latest FigCraft document and the user's comparison crops. Decode the original with [inspect_wsz.py](scripts/inspect_wsz.py) and read the MacAmp slicing and composition code for each affected sheet. [Sheet contracts](references/WINAMP-SHEET-CONTRACTS.md) list common coordinates and metadata rows. Use the [component review](references/COMPONENT-REVIEW.md) to inventory the original before drawing and check the result after export. For a full remaster, cover every component and state in the skin. For a local repair, cover the affected sprites, their states and the pieces they join.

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
- For each corrected control, update both its atlas frame and its instance in Full Preview on the same canvas. Inspect the preview export at the same scale as the atlas before handing off. If preserving manual edits requires a local update, replace only the affected child layers and check the pixels outside the edited area against the previous preview. State explicitly if the open document, preview and MSZ are at different revisions.


- Inspect the current tab, path and save state. For a local correction, reuse the clean open document that matches the delivered skin and replace only the affected frames and preview. Validate exports before removing those older frames. For a full regeneration, use a fresh tab and a staging directory inside an automation write root.
- Keep exact logical frame dimensions, including custom short or narrow sheets. Clip artwork at sprite boundaries. Preserve tile joins, GEN letter delimiters, GENEX swatches and sentinel, alpha at shaped edges, and the source TXT, CUR and XML bytes unless a resource is intentionally redrawn. Put such overrides in the skin’s `resources/` and pass the directory to the verifier with `--resources`.
- Import vectors and export PNG through the [FigCraft control server](references/FIGCRAFT-RPC.md). Use lines or paths for hairlines when the SVG importer tapers long thin rectangles. Inspect the exported pixels, especially fills with holes and layered gradients.
- For a mitered frame, render the same gradient profile with parallel strokes that end at the corner cut. Check the title-to-body join and compare edge profiles at the center and near both corners. On PLEDIT, use the same profiles on corners and repeat tiles and check runtime composition at the default width and a wider size. The five Base playlist toolbar buttons start at y=80 in the bottom sprites (8 px below their top), aligned with their pressed overlays.
- For a curved bevel, draw the rim and highlight from one centerline. Check the exported width through the straight run and bend. Keep all toggle states inside their slices with the same outer contour.
- For shaped windows, check the final composite with MacAmp’s REGION.TXT mask applied. If the original region uses a staircase, let the smooth export supply the visible edge and fit the HD region just outside that edge. Inspect partial alpha on light and dark backgrounds.
- For PLEDIT popups, use the actual 18-pixel slice heights and atlas row starts. Keep rounded corners transparent in both normal and selected art. Check the menu on top of the track list and footer.
- If updating LCD glass, match the static color at the analyzer with its live VISCOLOR background and dot colors. Check both stopped and running modes.
- Verify the export at 4× and check 200% Scale on Retina. MacAmp Scale affects all windows, while the classic Double Size command leaves the playlist at its own size.
- The skins live in their own repository, [macamp-skins](https://github.com/alexrel/macamp-skins), checked out next to MacAmp: `skins/<skin dir>/` holds the builder, the `.figcraft`, `resources/` and the `.msz`; its `audit/` is local and gitignored. Build with its `build.py <staging dir> <skin dir>`; it takes the plug-in kit (`plugins/tools/figcraft_skin.py`) and the classic originals (`skin/`) from the MacAmp checkout (`../MacAmp`, or env `MACAMP`), and these scripts from this skill. The pack: its `build_pack.py`.

## Audit against the classic (places, lines, lengths)

Run it on every skin before calling it done, and again after each fix. [audit_overlay.py](scripts/audit_overlay.py)
greys each HD sheet and draws the classic sheet's edges on it in red at their 4× positions: a red line that doesn't
sit on an HD edge is a place where the remaster moved, stretched or reshaped something.

```bash
# whole skin: one overlay per sheet
python3 scripts/audit_overlay.py skin <classic.wsz> "<Skin> Remaster HD.msz" <skin dir>/audit
# fix loop: rebuild only the sheets you changed, through FigCraft scratch frames, and overlay them
python3 scripts/audit_overlay.py build <classic.wsz> <skin dir>/build_*_in_figcraft.py /tmp/audit PLEDIT TITLEBAR
# close-up in logical sheet coordinates
python3 scripts/audit_overlay.py crop /tmp/audit PLEDIT 126 72 276 110 3
```

1. Walk every sheet, not only MAIN, EQMAIN and PLEDIT. The secondary ones drift most because they get fixed last:
   GEN, MB and VIDEO frames, PLEDIT's bottom right (time boxes, mini transport, page arrows, LIST OPTS), TITLEBAR's
   shade row and easter-egg title, PLAYPAUS, EQ_EX, POSBAR, MONOSTER, NUMBERS, TEXT, VOLUME, BALANCE, GENEX.
2. Write what you find into `<skin dir>/audit/FINDINGS.md` with four parts: fixed (with date), left as the remaster
   (the author's decision and why), found, not checked yet. The Base 2.91 file is the example:
   `skins/base-2.91-hd/audit/FINDINGS.md` (local, not in git).
3. Show the author the list before fixing. Fix one sheet or one kind of problem at a time, re-run the overlay, show
   the before/after crop, then move on. Don't change everything in one pass.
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
- **EQ graph:** no fill behind the grid; all grid lines, the middle one included, in one colour and weight.
- **Style stays the remaster's:** the drawing of buttons (ADD..MISC, LIST OPTS, menu buttons), the resize grip, the
  display panel. Check only that their places match.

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
- **Check the joins after each build** with [seam_check.py](scripts/seam_check.py): it assembles the playlist, GEN
  and VIDEO windows from the sheets the way MacAmp lays them out, at three sizes, and lists the places where a line
  stops exactly at a join. Run it on the classic too: single steps where a well's white edge starts at its corner
  pixel are the bevel, and the classic has them as well. Then look at the saved windows' edges and corners.

```bash
python3 scripts/seam_check.py <build>/4x 4 /tmp/seams          # HD sheets
python3 scripts/seam_check.py <build>/original/_decoded 1 /tmp/seams-classic
```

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
