# Playlist Window — Detailed Reference

Source: `webamp-master/packages/webamp/js/components/PlaylistWindow/`

## Layout

```
┌──────────────────────────────────┐  y=0
│ ░░░ PLAYLIST EDITOR ░░░ [≡][×]  │  playlist-top (draggable, 20px)
├──────────────────────────────────┤
│  1. Artist - Track Title  3:45   │  ← track row, 13px tall
│  2. Artist - Track Title  4:12   │  ← selected = highlighted
│  3. ...                   2:58   │
│  ...                             │  playlist-middle (stretches)
│                         │scroll│ │
├──────────────────────────────────┤
│ [ADD][REM][SEL][MISC]  [vis][LIST]│↕ │  playlist-bottom (24px)
└──────────────────────────────────┘
```

## Track Row Details

- Height: **13 px** (TRACK_HEIGHT constant)
- Left column: padded index + title (`" 1. Artist - Title"`)
- Right column: duration (`"3:45"`)
- Index padding: matches length of largest index (e.g. 99 tracks → `" 1."`, `"10."`, `"99."`)
- Double-click → play immediately
- Single click → select (deselects others)
- Shift+click → range select
- Ctrl/Cmd+click → multi-select
- Drag selected tracks → reorder

## Bottom Toolbar Buttons

Width of each button area expands with window width.

### ADD menu
```
Add file(s)...       (NSOpenPanel)
Add URL...           (URL input)
Add directory...     (folder picker, recursive)
```

### REM menu
```
Remove selected      (delete highlighted tracks)
Remove all           (clear playlist)
Crop                 (remove everything except selected)
```

### SEL menu
```
Select all           (Cmd+A)
Select none          (Escape)
Invert selection
```

### MISC menu (Sort submenu)
```
Sort by title
Sort by filename
Sort by full path
Randomize list       (Fisher-Yates shuffle)
Reverse list
```

### LIST menu
```
New playlist         (clear + start fresh)
Load list...         (.m3u / .pls file picker)
Save list...         (save as .m3u)
```

## Scrollbar

- Proportional thumb: `thumbHeight = visibleTracks / totalTracks * trackListHeight`
- Drag scrollbar thumb → scroll continuously
- Click above/below thumb → scroll by page
- Scroll wheel on track list → 1 track per notch
- Up/Down arrow buttons → 4 tracks each

## Running Time Display

Bottom-right, next to LIST button:
```swift
// Format examples:
// 2:34:05  (hours:minutes:seconds)
// 45:23    (minutes:seconds if < 1 hour)
func formatTotalTime(_ seconds: TimeInterval) -> String {
    let h = Int(seconds) / 3600
    let m = (Int(seconds) % 3600) / 60
    let s = Int(seconds) % 60
    if h > 0 {
        return String(format: "%d:%02d:%02d", h, m, s)
    }
    return String(format: "%d:%02d", m, s)
}
```

## Shade Mode

Collapses to 14px title bar:
- Shows total time display (right side)
- Shade/close buttons
- Playlist title text

## Resize Behavior

Playlist is resizable. Snaps to grid:
- Width: multiples of 25px (min 275px)
- Height: multiples of 29px (min 116px)

These match Winamp window grid so resized playlist always aligns with
1x/2x/3x scaled main window.

## Skin Colors (PLEDIT.BMP)

Playlist uses skin-defined colors, not hardcoded:
- `normal`:      track text color
- `normalbg`:    track background color
- `selected`:    selected track text color
- `selectedbg`:  selected track background color
- `mbFg`:        title bar text
- `mbBg`:        title bar background
- `font`:        font name (fallback to Arial)

For MacAmp: read these from the active skin or use hardcoded Winamp classic defaults:
```swift
// Winamp classic default palette:
let normalText    = Color(hex: "00FF00")  // bright green
let normalBg      = Color(hex: "000000")  // black
let selectedText  = Color(hex: "FFFFFF")  // white
let selectedBg    = Color(hex: "0000C6")  // dark blue
```

## Drag-Drop File Import

Files dropped anywhere on playlist window:
1. Resolve to file URLs
2. Determine drop position from Y coordinate: `atIndex = (dropY - headerHeight) / TRACK_HEIGHT`
3. Insert tracks at that position (not append)
4. If dropped on empty area → append

```swift
// Insert position calculation:
let atIndex = max(0, min(Int((dropY - 20) / 13.0) + scrollOffset, playlist.count))
```

## M3U Playlist Format

Basic format for save/load (future):
```
#EXTM3U
#EXTINF:225,Artist - Title
/path/to/file.mp3
#EXTINF:182,Artist2 - Title2
/path/to/file2.mp3
```
