# MacAmp Skins

Original designs and HD remasters for [MacAmp](https://github.com/alexrel/macamp), Winamp 2.95 for the Mac.
Each `.msz` sprite sheet is four times the width and height of its classic `.wsz` counterpart, so the controls
stay sharp at 200% on Retina displays.

## Download

**One skin** — Click a name in the [gallery](#skins) to download its `.msz` file. Open it in MacAmp
or drop it on the player.

**Skin pack** — [Download MacAmp-HD-Skins.zip](https://github.com/alexrel/macamp-skins/releases/latest/download/MacAmp-HD-Skins.zip),
unzip it and double-click `MacAmp HD Skins.macampplugin`. MacAmp already includes Base 2.91 HD, so the pack
leaves it out. See the [release notes](https://github.com/alexrel/macamp-skins/releases/latest) for the full list.

## Skins

| Preview | Skin | Design |
|---|---|---|
| <img src="skins/float-hd/preview-orbit.png" width="275" alt="Float Orbit with round controls and a dark equalizer"> | [MacAmp Float Orbit](skins/float-hd/MacAmp%20Float%20Orbit.msz?raw=true) | A silver frame with cutouts that show the desktop, round transport buttons and a dark glass equalizer. |
| <img src="skins/float-hd/preview-air.png" width="275" alt="Float Air with a separate playback bar and a silver equalizer"> | [MacAmp Float Air](skins/float-hd/MacAmp%20Float%20Air.msz?raw=true) | A wide glass display floats above a separate playback bar. The equalizer pairs a silver panel with cyan level indicators. |
| <img src="skins/macamp-graphite-hd/preview.png" width="275" alt="MacAmp Graphite"> | [MacAmp Graphite](skins/macamp-graphite-hd/MacAmp%20Graphite.msz?raw=true) | AlexReL combines the Base 2.91 layout with the look of MacAmp's plug-in windows. |
| <img src="skins/winamp5-classified-hd/preview.png" width="275" alt="Winamp 5 Classified with a blue glass display and silver controls"> | [Winamp 5 Classified Remaster HD](skins/winamp5-classified-hd/Winamp%205%20Classified%20Remaster%20HD.msz?raw=true) | Winamp5 Classified v5.5 brings Sven Kistner’s design to the classic layout. Zarko Jovic and GuidoD made the classic version, with edits by Wildrose-Wally. |
| <img src="skins/nucleo-nlog-hd/preview.png" width="275" alt="Nucleo N-Log with an amber display, brushed metal and an analog meter"> | [Nucleo N-Log Remaster HD](skins/nucleo-nlog-hd/Nucleo%20NLog%20Remaster%20HD.msz?raw=true) | Nucleo’s N-Log v1.02 pairs an amber display with a brushed metal faceplate, a chrome speaker grille and illuminated equalizer sliders. |
| <img src="skins/neox-hd/preview.png" width="275" alt="NeoX with green displays and cutouts in the bronze player and equalizer"> | [NeoX Remaster HD](skins/neox-hd/NeoX%20Remaster%20HD.msz?raw=true) | Tonny Hart’s Neo X frames green glass displays in bronze. Cutouts in the player and equalizer let the desktop show through. |
| <img src="skins/base-2.91-hd/preview.png" width="275" alt="MacAmp Base 2.91 Remaster HD"> | [MacAmp Base 2.91 Remaster HD](skins/base-2.91-hd/MacAmp%20Base%202.91%20Remaster%20HD.msz?raw=true) | Nullsoft's Winamp 2.91 base skin, built into MacAmp as `<Base Skin HD>`. |
| <img src="skins/macos8-platinum-hd/preview.png" width="275" alt="OS8 AMP Remaster HD"> | [OS8 AMP Remaster HD](skins/macos8-platinum-hd/OS8%20AMP%20Remaster%20HD.msz?raw=true) | Mac OS 8 Platinum styling from DeeLight's OS8 AMP v1.5, based on The Mad Yeti's OS8 AMP. |

More HD skins, in their own repositories:

- [Liquid Glass for MacAmp](https://github.com/juanra/macamp-liquid-glass) by juanra: an original design after the glass
  of macOS, light and dark, in 16 colours.

MacAmp also opens classic `.wsz` skins as they are: many more are in the [Winamp Skin Museum](https://skins.webamp.org/).

## Building

Each folder under `skins/` contains the builder, editable FigCraft documents, archive resources, finished
`.msz` files and screenshots captured in MacAmp.

### Float Orbit and Air

The two original Float skins share [one builder](skins/float-hd/build.zsh). It uses the CLI bundled with
[FigCraft](https://github.com/storytold/figcraft) in `/Applications`, Node.js, the Swift compiler, optipng
and the SF Pro OpenType fonts in `/Library/Fonts`.

```bash
zsh skins/float-hd/build.zsh   # Builds both designs in _staging-float/Orbit and _staging-float/Air
```

### Graphite and the remasters

The builders need Python 3 with Pillow, optipng and a MacAmp checkout in `../MacAmp` or at the path set in
`MACAMP`. They use its plug-in kit `plugins/tools/figcraft_skin.py` and classic originals in `skin/`.
Place `Winamp5_Classified_v5.5.wsz`, `Nucleo_NLog_v102_.wsz` or `NeoX.wsz` in that folder for the corresponding
remaster. Base 2.91 can also come from `MacAmp/Resources/`.

NeoX uses the CLI bundled with FigCraft in `/Applications`. For the other builders, start FigCraft with
`--control 19876` and this folder as an automation write root.

```bash
python3 build.py _staging macamp-graphite-hd   # FigCraft document and .msz in _staging/macamp-graphite-hd
python3 build.py _staging winamp5-classified-hd nucleo-nlog-hd
python3 build.py _staging neox-hd
```

### Skin pack

To build `build/MacAmp-HD-Skins.zip` from the checked-in skins, run the following command. MacAmp already
includes Base 2.91 HD.

```bash
python3 build_pack.py "MacAmp HD Skins" "MacAmp HD skins" \
  skins/float-hd/*.msz skins/macamp-graphite-hd/*.msz \
  skins/winamp5-classified-hd/*.msz skins/nucleo-nlog-hd/*.msz \
  skins/neox-hd/*.msz "skins/macos8-platinum-hd/OS8 AMP Remaster HD.msz"
```

## Make your own

A `.msz` is a zip archive laid out like a classic `.wsz`: the same sheets (`MAIN`, `TITLEBAR`, `CBUTTONS`...), text
files (`VISCOLOR.TXT`, `PLEDIT.TXT`, `REGION.TXT`) and cursors, with every sheet at four times its classic size.
`MAIN` must be 1100×464 and every sheet's sides multiples of 4, or MacAmp refuses the skin. All sheet sizes are in
[WINAMP-SHEET-CONTRACTS.md](.claude/skills/hd-skin-figcraft/references/WINAMP-SHEET-CONTRACTS.md). Any image editor
works; `build_pack.py` checks the `MAIN` size of each `.msz` it packs.

With Claude Code, the `hd-skin-figcraft` skill in `.claude/skills/` remasters a classic skin in FigCraft: audit against
the original, redraw, export and verify.
