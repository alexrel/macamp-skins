# FigCraft Control Server RPC Reference

`/Applications/FigCraft.app` exposes a local newline-delimited JSON-RPC control server over TCP.

## Launching with Automation Enabled

Run from the macamp-skins checkout, with MacAmp next to it:

```bash
/Applications/FigCraft.app/Contents/MacOS/FigCraft \
  --control 19876 \
  --automation-read-root "$PWD/../MacAmp" \
  --automation-read-root "$PWD" \
  --automation-write-root "$PWD" &
```

> **Important:** Any path passed to `file.export` or `file.saveAs` MUST be inside a `--automation-write-root` directory, otherwise FigCraft rejects it with `automation path rejected`.

## Preventing macOS App Nap Timeouts

When FigCraft's window is hidden or covered, macOS App Nap pauses its `egui`/`winit` frame loop and TCP requests time out after ~10 seconds. Always bring FigCraft to front immediately before a batch of RPC calls:

```bash
osascript -e 'tell application "System Events" to set frontmost of process "FigCraft" to true'
```

## Protocol Format

One JSON object per line over TCP `127.0.0.1:19876`:

```json
{"id": 1, "method": "<top-level-method>", "params": {...}}
```

### Top-Level Methods

| Method | Params | Description |
| :--- | :--- | :--- |
| `document.inspect` | `{}` | Returns `{currentPage, name, path, pages, selection, ...}` |
| `node.get` | `{"id": 1}` | Inspects a node and its immediate children (`x, y, width, height, type, fills, strokes`) |
| `ui.screenshot` | `{}` | Captures the current FigCraft window as base64 PNG |
| `engine.execute` | `{"command": "<cmd>", "params": {...}}` | Executes any of FigCraft's 750+ design engine commands |

### Essential `engine.execute` Commands for HD Skins

| Command | Params | Purpose |
| :--- | :--- | :--- |
| `file.import` | `{"name": "MAIN.svg", "data": "<base64>", "x": 0, "y": 0}` | Imports SVG as a native, editable FigCraft `FRAME` with vector children. Returns `{"id": <frame_id>}`. |
| `node.set` | `{"id": 5, "name": "02. MAIN", "x": 320, "y": 0}` | Renames and repositions a frame/node cleanly on the canvas. |
| `node.find` | `{"type": "ELLIPSE"}` | Finds all nodes matching a type (used to verify `0` spurious ellipses). |
| `edit.delete` | `{"ids": [2, 3, ...]}` | Deletes explicitly selected nodes. Regeneration can use a fresh document instead. |
| `file.export` | `{"ids": [5], "format": "png", "scale": 4, "path": "/abs/MAIN.png"}` | Renders vector frame(s) via FigCraft's GPU renderer at the Remaster HD export density. |
| `file.saveAs` | `{"path": "/abs/Skin Name Remaster HD.figcraft"}` | Saves the editable `.figcraft` project archive. |
| `page.setBackground` | `{"color": "#1E1F29"}` | Sets a dark canvas background so metallic frames and labels stand out. |
| `view.zoomFit` | `{}` | Fits all frames on the canvas into the viewport. |

## Known SVG Importer Pitfall (`ELLIPSE` Misclassification)

When importing SVG via `file.import`, FigCraft classifies ultra-thin, wide `<rect>` elements (e.g. `width="263" height="1"`) as `ELLIPSE` nodes. Because an ellipse of `263×1` tapers toward `0px` thickness at its left and right ends, thin 1px highlight bars will look crooked/pointed at the corners.

**Fix:** Always draw 1px horizontal/vertical highlights using `<line>` at half-pixel centers:

```xml
<!-- Horizontal 1px highlight at integer row y -->
<line x1="6" y1="15.5" x2="269" y2="15.5" stroke="#656575" stroke-width="1"/>
<!-- Vertical 1px highlight at integer col x -->
<line x1="1.5" y1="1" x2="1.5" y2="115" stroke="#62626e" stroke-width="1"/>
```
