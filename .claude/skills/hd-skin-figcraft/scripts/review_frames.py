"""Measure the final MacAmp frames. Keep skin-specific tolerances in the skin's audit."""
from PIL import Image, ImageChops


def retina150(width, height):
    # WindowLayoutManager.scaled rounds each 275 pt column in screen points.
    cols, rest = divmod(width, 275)
    return 826*cols + 2*((3*rest+1)//2), 2*((3*height+1)//2)


def alpha_pairs():
    for name in ("main", "eq", "main-shade", "eq-shade"):
        h = 14 if name.endswith("-shade") else 116
        for focus in ("", "dim-"):
            for k in range(1, 5):
                yield False, f"{focus}{name}-{k}x.png", (275*k, h*k)
            yield False, f"{focus}{name}-retina150-3x.png", retina150(275, h)

    windows = [("lyrics", 275, 116), ("effects", 300, 145), ("cover", 275, 116)]
    windows.extend((f"library-{state}", width, 406) for state in ("empty", "scroll")
                   for width in (275, 500, 525, 550, 553))
    for name, w, h in windows:
        for zoom, size in [(100, (2*w, 2*h)), (150, retina150(w, h)), (200, (4*w, 4*h))]:
            for backing in (1, 2):
                yield True, f"{name}-{w}-{zoom}-{backing}x.png", tuple(v*backing//2 for v in size)


def review_alpha(src, out):
    """A cutout should match its reference. A shared leak inside hosted content still needs review."""
    rows = []
    missing = flagged = 0
    for hosted, state, size in alpha_pairs():
        folder = src / "hosted" if hosted else src
        paths = [folder / (key + state) for key in ("classic-", "hd-")]
        if not all(path.is_file() for path in paths):
            missing += 1
            rows.append(f"| UNTESTED | {state} | | | | |")
            continue
        channels = []
        for path in paths:
            with Image.open(path) as shot:
                if shot.size != size or ("A" not in shot.getbands() and "transparency" not in shot.info):
                    raise ValueError(f"Expected an alpha channel and size {size} for {path}, got {shot.mode} {shot.size}")
                channels.append(shot.getchannel("A") if "A" in shot.getbands() else shot.convert("RGBA").getchannel("A"))
        ref, hd = channels
        # Include the entire content well, especially the column just inside the right border.
        issue = ImageChops.invert(ImageChops.darker(ref, hd)) if hosted else ImageChops.difference(ref, hd)
        box = issue.getbbox()
        marked = sum(issue.histogram()[1:])
        proof = state
        if box or (not hosted and "retina150" in state):
            name = "alpha-" + state
            if hosted:
                issue.point(lambda v: 255 if v else 0).save(out / name)
            else:
                Image.merge("RGB", (ref, hd, hd)).save(out / name)
            proof = f"[{state}]({name})"
        flagged += bool(box)
        counts = [sum(a.histogram()[:-1]) for a in channels]
        rows.append(f"| {'REVIEW' if box else 'OK'} | {proof} | {counts[0]} | {counts[1]} | {marked} | {box or ''} |")
    summary = f"{len(rows)-missing} alpha pairs, {flagged} REVIEW, {missing} UNTESTED"
    lines = ["# Assembled window alpha", "", summary, "",
             "Player and EQ mark unequal alpha. Red means less coverage in HD, cyan more. Grey edges agree.",
             "Hosted windows mark any alpha below 255 in either capture in white, including shared content gaps.",
             "Bounds use physical pixels from top left with exclusive right and bottom. Check intentional shapes visually.", "",
             "| Status | Pair | Classic α < 255 | HD α < 255 | Marked | Bounds |", "|---|---|---|---|---|---|", *rows]
    (out / "alpha.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(summary)


def measure_frame(image, kind, k):
    """Exclude only the content well. Sample both rails, including the 24 pt GEN ends."""
    w, h = image.size
    left, right = (12, 20) if kind == "playlist" else (11, 8)
    footer = h - (14 if kind == "gen" else 38) * k
    alpha = image.getchannel("A")
    alpha.paste(255, (left*k, 20*k, w-right*k, footer))
    gaps = sum(alpha.histogram()[:-1])
    pixels = image.load()
    # At 150% a final repeat can be just one device pixel tall.
    turns = sorted({*range(20*k, h-38*k, 29*k), h-38*k, footer})

    def peak(columns, rows):
        # Rank a sudden step above the local slope. Retain the coordinates for inspection.
        worst = (0, 0, 0)
        for x in columns:
            for y in rows:
                for a, b, c, d in zip(pixels[x, y-2], pixels[x, y-1], pixels[x, y], pixels[x, y+1]):
                    excess = abs(c-b) - max(abs(b-a), abs(d-c))
                    if a == c or b == d:  # A one-pixel line can return to the same level immediately.
                        excess = abs(c-b)
                    if excess > worst[0]:
                        worst = (excess, x, y)
        return worst

    west = peak(range(left*k), turns)
    east = peak(range(w-right*k, w), turns)
    # A matching last row can hide a sharp step inside the lower bevel.
    inset = int(3.5*k)
    bottom = peak((inset, w//2, w-1-inset), range(h-int(4.5*k)+1, h-1))
    return gaps, west, east, bottom


def save_edges(frame, k, path):
    # Keep both full-height rails and all four corners at native resolution.
    span = 28*k
    strip = Image.new("RGB", (4*span+4, frame.height), "#20242c")
    strip.paste("#00ff66", (0, 0, 2*span, frame.height))
    for x, start in [(0, 0), (span, frame.width-span)]:
        side = frame.crop((start, 0, start+span, frame.height))
        for offset in (0, 2*span+4):
            strip.paste(side, (x+offset, 0), side)
    strip.save(path)


def frame_groups():
    """Use WindowLayoutManager.scaled, including its rounding per 275 pt column."""
    for width, height in [(275, 116), (300, 145), (325, 174), (337, 161), (350, 174),
                          (400, 203), (425, 145), (500, 145), (575, 145)]:
        primary = {275: "Lyrics", 325: "AlbumArt"}.get(width, "VisualizerStudio")
        names = {kind: kind for kind in ("mb", "video", "playlist")}
        for title in ("AVS", "Lyrics", "AlbumArt", "MilkDrop", "WhatAGoom", "EffectsMixer",
                      "MacAmpLibrary", "VisualizerStudio"):
            names["gen" if title == primary else "gen-" + title] = title
        rounded = retina150(width, height)
        for focus in ("", "dim-"):
            yield focus, f"{width}-retina150-3x.png", 3, rounded, names
            yield focus, f"{width}-4x.png", 4, (4*width, 4*height), names


def review_frames(src, out):
    rows, missing, links = [], [], []
    groups = {}
    for focus, suffix, k, size, names in frame_groups():
        titles = Image.new("RGB", (size[0], len(names)*22*k), "#20242c")
        captured = False
        for index, (name, label) in enumerate(names.items()):
            state = f"{focus}{name}-{suffix}"
            hd, classic = (src / (key + state) for key in ("hd-", "classic-"))
            if not hd.is_file() or not classic.is_file():
                missing.append(state)
                continue
            with Image.open(hd) as shot, Image.open(classic) as ref:
                if shot.size != size or ref.size != size:
                    raise ValueError(f"Expected {size} for {state}, got {shot.size} and {ref.size}")
                frame = shot.convert("RGBA")
            kind = name.split("-")[0]
            gaps, *peaks = measure_frame(frame, kind, k)
            # As in controls.md, keep subtle changes visible without promoting resampling noise.
            review = gaps or max(p[0] for p in peaks) > 10
            status = ""
            if review:
                # A designed divider can recur at every width. Keep all rows and group equal measurements.
                def relative_peak(n, x, y):
                    if n <= 10:
                        return None
                    edge = "centre" if x == frame.width//2 else x if x < frame.width//2 else x-frame.width
                    return n, edge, y if y < frame.height//2 else y-frame.height

                key = kind, k, gaps, tuple(relative_peak(*p) for p in peaks)
                if key not in groups:
                    groups[key] = (len(groups)+1, [])
                number, states = groups[key]
                states.append(state)
                status = f"REVIEW {number}"
            values = " | ".join(f"{n} at {x},{y}" if n else "0" for n, x, y in peaks)
            proof = ""
            if name == kind or review:
                save_edges(frame, k, out / ("edges-" + state))
                proof = f"[edges](edges-{state})"
            header = frame.crop((0, 0, frame.width, 20*k))
            titles.paste(header, (0, index*22*k), header)
            captured = True
            rows.append(f"| {status} | {label} · {state} | {proof} | {gaps} | {values} |")
        if captured:
            group = focus + suffix
            titles.save(out / ("titles-" + group))
            links.append(f"[{group}](titles-{group})")

    flagged = sum(len(states) for _, states in groups.values())
    summary = f"{len(rows)} frame pairs, {flagged} REVIEW, {len(missing)} UNTESTED"
    examples = [f"- REVIEW {number} · {len(states)} captures · [sample](edges-{states[0]})"
                for number, states in groups.values()]
    lines = ["# MacAmp frame review", "", summary, "",
             "HD pixels, origin at top left. Peaks show the largest channel step above the local slope, or a one-pixel line (0–255).",
             "Inspect values above 10 and all non-opaque pixels against the source. Intentional contours can trigger these markers.",
             "Each strip shows left and right on green, then on charcoal. Inspect both inner lips and the footer even on unmarked frames.", "",
             *examples, "", "Title strips in table order, with empty rows for missing pairs.", " · ".join(links), "",
             "| Status | Pair | Crops | Alpha < 255 | Left | Right | Lower bevel |",
             "|---|---|---|---|---|---|---|", *rows, ""]
    lines.extend(f"- UNTESTED {state}" for state in missing)
    (out / "frames.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(summary)
