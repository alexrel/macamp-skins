# MacAmp Skins

HD skins for [MacAmp](https://github.com/alexrel/macamp), Winamp 2.95 for the Mac. A `.msz` skin is drawn with four
times the pixels of a classic `.wsz` skin, sharp at 200% and on Retina screens.

## Download

[The latest release](https://github.com/alexrel/macamp-skins/releases/latest) has each skin as a `.msz` file (open it
in MacAmp or drop it on the player) and `MacAmp-HD-Skins.zip`, a pack MacAmp installs in one go: unzip it and
double-click the `.macampplugin` inside.

## Skins

| | Skin | Made from |
|---|---|---|
| <img src="skins/macamp-graphite-hd/preview.png" width="275" alt="MacAmp Graphite"> | MacAmp Graphite | MacAmp's own skin by AlexReL: Base 2.91's layout in the look of MacAmp's plug-in windows |
| <img src="skins/base-2.91-hd/preview.png" width="275" alt="MacAmp Base 2.91 Remaster HD"> | MacAmp Base 2.91 Remaster HD | Winamp 2.91 base skin by Nullsoft; built into MacAmp as `<Base Skin HD>` |
| <img src="skins/macos8-platinum-hd/preview.png" width="275" alt="OS8 AMP Remaster HD"> | OS8 AMP Remaster HD | OS8 AMP v1.5 by DeeLight, after The Mad Yeti's OS8 AMP: Mac OS 8 Platinum |
| <img src="skins/liquid-glass-light-hd/preview.png" width="275" alt="Liquid Glass Light HD"> | Liquid Glass Light HD | An original design: light glass, after the glass of macOS; the desktop shows through the windows |
| <img src="skins/liquid-glass-dark-hd/preview.png" width="275" alt="Liquid Glass Dark HD"> | Liquid Glass Dark HD | An original design: smoked glass, after the glass of macOS; the desktop shows through the windows |

MacAmp also opens classic `.wsz` skins as they are: many more are in the [Winamp Skin Museum](https://skins.webamp.org/).

## Building

Each `skins/<skin>/` folder holds the skin's FigCraft builder, its vector document (`.figcraft`), the text resources
that go into the archive (`resources/`), the built `.msz` and its README preview.

The builders need [FigCraft](https://github.com/storytold/figcraft) (started with `--control 19876` and this folder
as an automation write root), Python 3 with Pillow, optipng, and a MacAmp checkout next to this one (`../MacAmp`, or
set `MACAMP`): they use its plug-in kit `plugins/tools/figcraft_skin.py` and the classic originals in its `skin/`
folder (without that folder, Base 2.91 is taken from its `MacAmp/Resources/`).

```bash
python3 build.py _staging macamp-graphite-hd   # FigCraft document and .msz in _staging/macamp-graphite-hd
python3 build_pack.py "MacAmp HD Skins" "MacAmp HD skins" skins/macamp-graphite-hd/*.msz   # build/MacAmp-HD-Skins.zip
```

The two Liquid Glass skins don't use FigCraft: `skins/liquid-glass-shared/` has the Python script that draws both as SVG,
and the font of their lettering (Inter, SIL Open Font License). It needs Python 3 with Pillow and
[resvg](https://github.com/linebender/resvg), and writes each `.msz` into its skin's folder:

```bash
python3 skins/liquid-glass-shared/build_liquid_glass.py
```

## Make your own

A `.msz` is a zip archive laid out like a classic `.wsz`: the same sheets (`MAIN`, `TITLEBAR`, `CBUTTONS`...), text
files (`VISCOLOR.TXT`, `PLEDIT.TXT`, `REGION.TXT`) and cursors, with every sheet at four times its classic size.
`MAIN` must be 1100×464 and every sheet's sides multiples of 4, or MacAmp refuses the skin. All sheet sizes are in
[WINAMP-SHEET-CONTRACTS.md](.claude/skills/hd-skin-figcraft/references/WINAMP-SHEET-CONTRACTS.md). Any image editor
works; `build_pack.py` checks the `MAIN` size of each `.msz` it packs.

With Claude Code, the `hd-skin-figcraft` skill in `.claude/skills/` remasters a classic skin in FigCraft: audit against
the original, redraw, export and verify.
