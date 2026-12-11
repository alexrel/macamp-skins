# Equalizer Window — Detailed Reference

Source: `webamp-master/packages/webamp/js/components/EqualizerWindow/`

## Layout (275×116 px)

```
┌─────────────────────────────────────────┐  y=0
│ [=] EQUALIZER          [shade] [close]  │  title bar (14px)
├─────────────────────────────────────────┤  y=14
│ [ON]  [AUTO]   ┌──────────────────────┐ │
│                │    EQ graph curve    │ │  graph area
│                └──────────────────────┘ │
│ PREAMP  60 170 310 600  1K  3K  6K 12K 14K 16K │  bands
│  [|||]  [|] [|] [|] [|] [|] [|] [|] [|] [|] [|] │
│ +12dB           0dB          -12dB      │  scale labels
└─────────────────────────────────────────┘
```

## Band Slider Specs

- 11 sliders total: preamp + 10 frequency bands
- Each slider: **14×63 px** (including 1px border)
- Handle: **11×11 px**, positioned within slider track
- Value 0–100 maps top→bottom (inverted in rendering: `value = 1 - sliderPos`)
- Visual sprite: 28 frames in EQMAIN.BMP (columns=14, rows=2, each 15×65 px)

```swift
// Sprite frame calculation (from webamp Band.tsx):
let frame = Int(round(value / 100.0 * 27.0))  // 0–27
let col = frame % 14
let row = frame / 14
let xOffset = col * 15
let yOffset = row * 65
```

## Gain Conversion

Webamp stores 0–100. AVFoundation `AVAudioUnitEQ` uses dB (-12 to +12):
```swift
// webamp value 0–100 → dB
func gainFromSliderValue(_ value: Float) -> Float {
    return (value - 50.0) / 50.0 * 12.0
}

// dB → webamp value
func sliderValueFromGain(_ gain: Float) -> Float {
    return (gain / 12.0 * 50.0) + 50.0
}
```

## Preamp

`eqNode.globalGain` (property of `AVAudioUnitEQ`):
```swift
eqNode.globalGain = gainFromSliderValue(preampValue)
```

## EQ Graph

EQ graph is a visual-only curve drawn over the band area. Shows approximate
frequency response curve based on current band values. Not interactive.
Can be implemented as a Canvas/SwiftUI `Path` overlay connecting band values.

## EqOn / EqAuto Buttons

These are toggle buttons in EQMAIN.BMP sprite sheet.
- EqOn: enables/disables entire EQ (`eqNode.bypass`)
- EqAuto: per-track presets loading — NOT implemented in webamp, keep as placeholder

## Presets Context Menu

Accessed via [PRESETS] button on EQ title bar:
```
Load preset
  Factory presets →  (Classical, Club, Dance, Full Bass, etc.)
  User presets →
Save preset
Delete preset
```

Preset = named set of 11 slider values (preamp + 10 bands).
Store in `AppState` as `[String: [Float]]` dictionary.

## EQ Shade Mode

Collapses to 14px title bar showing:
- EQ label text
- [ON] button (still functional)
- [shade] and [close] buttons

## Band Filter Type in AVFoundation

```swift
eqNode.bands[i].filterType = .parametric
eqNode.bands[i].frequency  = Float(frequencies[i])
eqNode.bands[i].bandwidth  = 1.0  // octaves
eqNode.bands[i].bypass     = false
```

Bandwidth of 1.0 octave matches Winamp 2.x original EQ behavior.
