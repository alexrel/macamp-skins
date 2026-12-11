---
name: winamp-reference
description: >-
  Winamp 2.x canonical reference for MacAmp development. Exact pixel dimensions,
  EQ band specs, playlist layout, sprite coordinates, context menus, and UI behavior
  extracted from webamp — the most accurate JS reimplementation of Winamp 2.x.
  Use when implementing any UI feature to get the authentic dimensions and behavior.
argument-hint: "[feature: eq|playlist|main|sprites|menus|all]"
---

# Winamp 2.x Reference (from webamp source)

Source: `webamp-master/packages/webamp/js/` — faithful pixel-accurate reimplementation.

---

## Core Window Dimensions

```
Window width:           275 px
Window height:          116 px
Title bar height:       14 px
Playlist track height:  13 px
Resize grid step X:     25 px  (275 / 11)
Resize grid step Y:     29 px  (116 / 4)
Character width:        5 px
```

All values are in `constants.ts` → already mirrored in MacAmp `AppConstants`.

---

## Visualizer

Cycle order (click to advance): **BAR → OSCILLOSCOPE → NONE → BAR...**

```swift
// MacAmp VisualizerMode maps as:
// .spectrum      = BAR
// .oscilloscope  = OSCILLOSCOPE
// .off           = NONE
// Cycle: (mode.rawValue + 1) % 3  ← already implemented in TitleBarView
```

---

## Equalizer Window

See `references/EQ.md` for full layout and sprite details.

### 10 Band Frequencies (Hz)
```
60 · 170 · 310 · 600 · 1000 · 3000 · 6000 · 12000 · 14000 · 16000
```
Plus **preamp** slider (separate, left of bands).

### Slider Value Range
- Internal storage: **0–100** (webamp convention, 50 = 0 dB)
- AVFoundation mapping: `gain = (value - 50) / 50 * 12.0`  → **-12 dB to +12 dB**
- Sprite: 28 frames (0–27). `spriteNumber = round(value / 100 * 27)`

### Snap-to-Center
When dragging a band slider, **snap to 50** (0 dB) if within ±5 of center:
```swift
if abs(value - 50) < 5 { value = 50 }
```

### Preset Buttons
- `+12dB` → all bands to 100
- `0dB` → all bands to 50 (mid)
- `-12dB` → all bands to 0

### EQ State
- `on: Bool` — master bypass (EQ enabled/disabled)
- `auto: Bool` — auto-EQ per track (not implemented in webamp, keep as placeholder)
- Shade mode: EQ window collapses to title bar only (same as main window shade)

---

## Playlist Window

See `references/PLAYLIST.md` for full layout.

### Window Structure (top → bottom)
```
playlist-top          Title bar + shade button + close button   (draggable)
playlist-middle       Track list + scrollbar
playlist-bottom       Bottom toolbar
  bottom-left:        [ADD] [REM] [SEL] [MISC]
  bottom-center:      (empty, stretch)
  bottom-right:       Visualizer (if wide) · [LIST] · scroll ↑↓ · resize handle
```

### Track Row
- Height: **13 px**
- Format: `{padded_index}. {artist} - {title}` on left, `{mm:ss}` on right
- Index padded to width of max track count (e.g. 3 tracks → " 1.", "10." → " 1.", "10.")
- Double-click = play track
- Single click = select (highlight)
- Drag = reorder selected tracks

### Bottom Toolbar Menus
```
ADD:   Add file, Add URL, Add dir
REM:   Remove selected, Remove all, Crop (keep selected only)
SEL:   Select all, Select none, Invert selection
MISC:  Sort by title/filename/path/date, Reverse, Randomize
LIST:  Load list, Save list, New list
```

### Scrolling
- Scroll wheel: moves by 1 track
- Scroll buttons: move by 4 tracks
- Scroll bar: proportional drag

### Running Time Display
Total duration of all tracks shown in bottom-right area.
Format: `{h}:{mm}:{ss}` or `{m}:{ss}` if < 1 hour.

---

## Main Window — ClutterBar

5 buttons left of title, IDs: **O · A · I · D · V**

```
O  = Options (right-click context menu)
A  = (reserved / placeholder in original)
I  = (reserved / placeholder in original)
D  = Double-size toggle (2x scale mode)
V  = (reserved / placeholder in original)
```

Only **O** (options menu) and **D** (double size) are functional in Winamp 2.x.

---

## Main Context Menu Structure

Right-click on main window:
```
Winamp...            (About)
─────────────────
Play
  File...            (hotkey L)
  URL...
─────────────────
Equalizer
Playlist
─────────────────
Skins
─────────────────
Options
  Always on top
  Double size
  Easy move
  ...
Playback
  Loop
  Shuffle
  ...
─────────────────
Exit
```

---

## Shade Mode

Available on: Main, Equalizer, Playlist windows — each independently.

**Main shade**: collapses to 14px tall titlebar strip.
Shows: progress slider + mini volume + time + playback buttons + eject.

**EQ shade**: collapses to title bar with EQ on/off toggle only.

**Playlist shade**: collapses to title bar with total time display.

Double-click on title bar toggles shade mode.

---

## Sprite System

Winamp skins are bitmap files. Sprites are cropped by pixel offset.

Key skin files:
```
MAIN.BMP      275×116   Main player background + all button sprites
CBUTTONS.BMP  136×36    Control buttons (prev/play/pause/stop/next/eject)
TITLEBAR.BMP  344×87    Title bar + shade mode sprites
EQ_MAIN.BMP   275×116   Equalizer background + band sprites
EQMAIN.BMP              Alternate name used in some skins
PLEDIT.BMP    384×56    Playlist editor decorations
TEXT.BMP      155×74    Scrolling text / character font
NUMBERS.BMP   150×13    Large time display digits
POSBAR.BMP    248×10    Seek bar
MONOSTER.BMP  56×12     Mono / Stereo indicators
```

**Font character map** (TEXT.BMP, 5×6 px per char):
Each character is 5px wide. Row 0 = a-z + `"@`. Row 1 = 0-9 + punctuation.
Full map in `webamp-master/packages/webamp/js/skinSprites.ts` → `FONT_LOOKUP`.

---

## Audio Engine Notes (webamp approach)

Webamp uses Web Audio API — different from AVFoundation, but logic is identical:

- EQ is an `IIRFilterNode` chain (or `BiquadFilterNode` per band)
- Chain: `source → gainNode (preamp) → [10 × BiquadFilter] → destination`
- AVFoundation equivalent: `playerNode → AVAudioUnitEQ → mainMixerNode`
- Preamp = `eqNode.globalGain` (dB, typically -12 to +12)
- Per-band = `eqNode.bands[i].gain` (dB)

---

## Hotkeys (original Winamp 2.x)

```
Z    Previous track
X    Play
C    Pause
V    Stop
B    Next track
L    Open file
J    Jump to time
R    Toggle repeat
S    Toggle shuffle
```

Worth implementing as keyboard shortcuts in MacAmp via `.keyboardShortcut()` or `NSEvent`.
