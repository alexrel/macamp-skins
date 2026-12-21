"""NeoX, transport study. Coordinates are in the 275 × 116 player grid."""
from math import cos, sin, radians

# Each recipe describes stops on a single machined surface.
FINISH = {
    'lip': 'v 0:fff6de 31:ffe5c7 46:e7d1b9 77:c7a689 100:9f886d',
    'sill': 'h 0:b49c84 6:f3debe 19:fff5dc 54:f5d9b9 78:ecc9a8 94:fff5dc 100:d6b693',
    'edge': 'd 0:fffceb 22:ffe7c5 41:bea288 55:8b7159 80:543e2c 100:2e2118',
    'rib': 'v 0:231910 9:493526 18:a68e74 30:d6bea2 77:c5b39b 100:d8bba1',
    'wing': 'v 0:514032 22:bdab95 33:e7d5bc 65:c2ae93 100:a78d76',
    'root': 'v 0:fff7dd 4:f4dbbf 20:cda889 36:998369 66:88745e 96:705c4c 100:5a4637',
    'label': 'v 0:a38c74 31:89715b 70:715e4b 86:675746 100:584835',
    'under': 'v 0:21140d 14:634d3a 27:967b62 40:705a44 76:76634f 100:473427',
    'wall': 'v 0:302116 16:4a3727 20:f5dec3 27:f6dec3 32:9c8068 38:765f49 54:63513f 72:756046 78:9a7e5f 81:ffe0bf 87:f5dbbf 92:57412d 100:392b1f',
    'track': 'h 0:322315 2:8e765d 7:d1b89a 11:ffeac7 22:bfa17e 27:ffebce 38:b39977 44:fce1c4 54:d8b693 65:ffeacf 73:b79b7d 80:f6dcb8 91:bfa383 96:ffe8c5 100:372516',
    'bore': 'v 0:28170d 23:201209 46:553820 68:b39272 87:efc99f 100:fff2d6',
    'deep': 'r 0:070401 57:100802 82:1d0f05 100:422a18',
    'slide': 'v 0:ffffdf 11:e7cfaf 22:a68c70 76:b1987a 89:766148 100:412d20',
    'inset': 'v 0:3a2c1f 23:725e46 48:988465 76:edd9b6 100:fff3d9',
    'slot': 'v 0:0b0704 40:120a03 75:2e1f10 100:705036',
    'red': 'h 0:2b0301 15:960c04 39:e12a0c 49:ff7452 58:ef2608 84:b21006 100:350402',
    'key': 'v 0:e8ccb0 18:d6baa0 45:c9af95 49:bea387 54:a58b72 90:97816a 100:857058',
    'keyTop': 'v 0:fff9e2 29:fff1db 67:f2d5b4 100:c2aa8d',
    'keyBase': 'v 0:5a4636 48:38281d 78:271b12 100:5f4c3a',
    'pushed': 'v 0:3a291c 13:6c5845 36:8b745f 47:8d735b 53:78614f 88:66513f 100:503b2b',
    'ink': 'v 0:130a06 62:382115 100:4e3324',
    'bed': 'd 0:422d1d 18:342319 47:231811 68:705b49 91:b29578 100:e0c5a8',
    'shoulder': 'd 0:fffdea 9:fff4d6 25:f6dbba 45:a38869 52:aa9177 73:715943 91:392519 100:25180f',
    'ring': 'd 0:be9d78 10:fff9e5 21:fff1cf 38:d2b493 50:91785e 60:b79a7f 76:8a6e58 93:503c2b 100:785c43',
    'step': 'r 0:48321f 70:563b29 76:765b46 82:a18467 87:cead89 93:a98763 100:664c37',
    'dish': 'v 0:362417 13:58402c 38:715942 66:95785c 88:ba9876 100:e5c29d',
    'pushDish': 'v 0:1a1009 15:291c12 32:46301f 67:634732 100:ac8864',
    'eject': 'v 0:977c60 17:ac9275 73:c19e7f 89:e1c3a1 100:f6ddbd',
}


def gradients():
    parts = []
    for name, recipe in FINISH.items():
        orientation, *stops = recipe.split()
        tag = 'radialGradient' if orientation == 'r' else 'linearGradient'
        if orientation == 'r':
            axis = 'cx="50%" cy="50%" r="50%"'
        else:
            x2, y2 = (0 if orientation == 'v' else 100), (0 if orientation == 'h' else 100)
            axis = f'x1="0%" y1="0%" x2="{x2}%" y2="{y2}%"'
        parts.append(f'<{tag} id="{name}" {axis}>')
        for stop in stops:
            pos, color = stop.split(':')
            parts.append(f'<stop offset="{pos}%" stop-color="#{color}"/>')
        parts.append(f'</{tag}>')
    return '<defs>' + ''.join(parts) + '</defs>'


def paint(c, a):
    fill = 'url(#' + c + ')' if c in FINISH else '#' + c
    return f'fill="{fill}" opacity="{a}"/>'


def box(x, y, w, h, c, a=1, r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ' + paint(c, a)


def disk(x, y, r, c, a=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" ' + paint(c, a)


def p(d, c, a=1):
    return f'<path d="{d}" ' + paint(c, a)


def group(name, content, x=0, y=0):
    return f'<g id="{name}" transform="translate({x} {y})">{content}</g>'


def rail(preview=False):
    width = 147 if preview else 248
    # The intermittent extra pixel between drills is present in the original POSBAR.
    centres = [2.5, 11.5, 20.5, 29.5, 38.5, 47.5, 57.5, 66.5, 76.5, 85.5, 94.5, 103.5,
               113.5, 122.5, 132.5, 141.5, 150.5, 159.5, 169.5, 178.5, 188.5, 197.5,
               206.5, 215.5, 225.5, 234.5, 243.5]
    outline = 'M0 0H248V10H0Z' if width == 248 else 'M0 0H94V1H147V10H0Z'
    track = p(outline, 'wall') + box(0, 2, width, 6.65, 'track', .11)
    track += box(0, 2, width, .86, 'track') + box(0, 8, width, .77, 'track')
    for y in (2.8, 3.55, 4.1, 5.65, 6.1, 7.48):
        track += box(0, y, width, .14, 'fff2d6', .10)
    for x in centres:
        if x > width:
            break
        x = max(x, 2.77)
        r = min(x, 2.93)
        track += group('Countersink', disk(x, 5.4, r, 'bore') + disk(x, 5.32, r - .46, 'deep')
                       + disk(x, 5.52, r - .87, '080503', .63))
    return group('Perforations', track)


def thumb(down, cut=False):
    c = 'Held' if down else 'Rest'
    face = box(0, 1, 29, 9, '372a1c') + box(.17, 1, 28.12, 8.1, 'slide')
    top = 8 if cut else 29
    face += box(0, 0, top, 1, '372a1c') + box(.17, .45, top-.22, .55, 'slide')
    face += box(.28, 1, 27.8, .55, 'sill') + box(.3, .65, .68, 7.3, 'fff2d0')
    face += box(1.12, 1.98, 25.94, 5.83, 'inset', 1, .36)
    face += box(2, 2.88, 24.06, 4.01, 'slide', 1, .18)
    face += box(2.92, 4, 22.35, 2.14, 'slot') + box(3.16, 4.2, 21.84, 1.42, 'red' if down else '090501')
    for x in (1.52, 26.3):
        face += box(x, 3.1, .64, 3.75, 'f1dcc1')
    for x in (1.28, 26.2):
        for y in (3.5, 4.5, 5.5):
            face += box(x, y, 1, .28, '47331f', .79)
    return group('Shuttle-' + c, face)


def escutcheon():
    # The stationary collar is wider than Eject's 22 × 16 hit rectangle.
    ring = disk(0, .45, 13.58, 'bed') + disk(0, 0, 13.55, 'shoulder')
    ring += disk(0, 0, 12.86, '140d07') + disk(0, -.1, 11.95, 'ring')
    ring += disk(0, -.32, 11.21, 'step') + disk(0, -.32, 10.2, 'ring')
    ring += disk(0, -.25, 9.47, 'inset') + disk(0, -.2, 8.93, '27180f')
    ring += disk(0, -.2, 8.45, 'dish')
    # Crescents on the rolled lip, narrow reflections from the tool marks.
    ring += p('M-11.89 -.9 A11.94 11.94 0 0 1 1.4 -11.93 Q-9.9 -11.2 -11.89 -.9Z', 'fff9de', .96)
    ring += p('M8.3 8.6 Q1 14.3 -7.6 9.1 Q.1 14.9 8.3 8.6Z', 'ffe1be', .45)
    for angle in range(0, 360, 5):
        a = radians(angle)
        x, y = cos(a), sin(a)
        r = 11.04 if angle % 15 else 10.81
        coords = [(x*rad - y*w, -.2 + y*rad + x*w)
                  for rad, w in [(r, -.055), (11.72, -.055), (11.72, .055), (r, .055)]]
        d = 'M' + 'L'.join('%.3f %.3f' % xy for xy in coords) + 'Z'
        ring += p(d, '3d2515', .25 if angle % 15 else .43)
    return group('Fixed-collar', ring, 146.5, 97.2)


def chassis(bleed=True):
    # Allow for texture sampling at 150%. Only the region should antialias the cut.
    if bleed:
        body = p('M13 71H164V116H66V110H14V105H7V91L13 83Z', '594837')
    else:
        body = p('M14 72H110V73H163V116H67V109H15V104H8V92L14 84Z M50 83V90H94L101 83Z', '594837')
    body += box(14, 72, 96, 1, '77634d') + box(14, 73, 149, 9, '4c3c2b')
    body += box(14, 72, 2, 10, 'wall') + box(14, 82, 149, 1, '53422f')
    body += p('M14 83H50V90H9.5L14 84Z', 'rib') + p('M14 83H50V90H49V84H14Z', '3c2e21')
    body += p('M14 84H49V84.49H13.63Z', 'f2dbc1', .55)
    body += p('M14 84L9.5 90H11L15.3 84Z', 'fff3db', .43)
    body += p('M101 83H106V90H94Z', '584636')
    body += p('M101 83H102.2L95.2 90H94Z', 'sill')
    body += disk(101.5, 86.4, 1.52, 'bed') + disk(101.5, 86.23, 1.12, 'edge')
    body += box(106, 83, 57, 7, 'wing') + box(106, 84, 1, 6, 'fff3d7', .73)
    body += box(106, 83, 57, .56, 'sill')
    body += box(8, 92, 123, 12, 'label')
    body += p('M9.5 90H135V92H8Z', 'lip') + p('M9.5 90H136V90.83H8.88Z', 'sill')
    body += box(8.24, 92, .53, 12, 'fae3c7', .47)
    for y in (92.37, 93.08, 94.78, 95.35, 96.24):
        body += box(9, y, 121, .12, 'fff1cf', .11)
    body += box(14, 96, 117, 8, '90806a') + box(15, 97, 116, 12, '180f09')
    body += box(15, 106.95, 116, 1.93, 'lip') + box(15, 107, 116, .63, 'sill')
    body += box(67, 109, 64, 7, 'under') + box(67, 115, 94, 1, '322217')
    for x, w in [(68, 36), (105, 25)]:
        body += box(x, 109.75, w, 5.12, 'label') + box(x, 109.75, w, .88, 'sill')
        body += box(x, 110, .83, 4.65, 'f7e2c2') + box(x+w-1, 110.55, 1, 4.32, '493829')
    for x in (109, 115, 121, 127):
        body += box(x-1.25, 111.45, 2.56, 2.6, 'bed') + box(x-1, 111.64, 2.05, 2, 'edge')
    body += p('M130 92Q134 83 146 83H163V116H130Z', 'root')
    body += p('M130 92Q134 83 146 83H152Q137 83 131 94V115H130Z', 'sill')
    body += box(130, 96, 1, 20, '3b2c1f') + box(132.1, 97, 1, 18, '5d4532')
    body += box(134, 97, 25, 18, 'label') + box(159, 95, 1.2, 20, '463426')
    body += box(161.8, 87, 1.2, 29, '2c1c11') + box(130, 115, 33, 1, '352619')
    return group('Bridge', body + escutcheon())


def eject(down):
    center = disk(0, 0, 7.76, 'pushDish' if down else 'dish')
    center += disk(0, 0, 7.44, '372417' if down else '70563f', .86)
    mark = 'M-5.3 .32L0 -5.09L5.3 .32ZM-5.3 2.32H5.3V4.17H-5.3Z'
    center += p('M-5.35 .38L-5.35 -.56L0 -6.35L5.35 -.56V.38Z M-5.35 1.6H5.35V4.2H-5.35Z', '28160c')
    center += group('Chamfer', p(mark, 'fff0d3', .74), 0, .38)
    center += group('Pictogram', p(mark, '937354' if down else 'eject'), 0, .25 if down else 0)
    return group('Eject', center, 10.5, 8)


# Four-unit cap height, flat counters and chamfered corners like the fascia.
GLYPH = {
    'P': 'M0 4V0H2.45L3 .55V2L2.45 2.55H.83V4Z M.83 .74V1.81H2.18V.74Z',
    'R': 'M0 4V0H2.45L3 .55V2L2.4 2.52L3.12 4H2.18L1.51 2.52H.83V4Z M.83 .74V1.79H2.18V.74Z',
    'E': 'M0 0H3V.76H.84V1.6H2.56V2.33H.84V3.24H3V4H0Z',
    'V': 'M0 0H.84L1.56 2.94L2.29 0H3.13L2.01 4H1.1Z',
    'L': 'M0 0H.87V3.2H3V4H0Z',
    'A': 'M0 4V.56L.56 0H2.44L3 .56V4H2.16V2.62H.84V4Z M.84 .76V1.87H2.16V.76Z',
    'Y': 'M0 0H.93L1.54 1.55L2.2 0H3.1L1.96 2.47V4H1.1V2.47Z',
    'U': 'M0 0H.85V3.22H2.15V0H3V3.45L2.45 4H.55L0 3.45Z',
    'S': 'M3 0V.74H.82V1.57H2.48L3 2.1V3.48L2.48 4H0V3.23H2.18V2.34H.55L0 1.81V.52L.52 0Z',
    'T': 'M0 0H3V.79H1.93V4H1.07V.79H0Z',
    'O': 'M0 .53L.54 0H2.46L3 .53V3.47L2.46 4H.54L0 3.47Z M.84 .76V3.24H2.16V.76Z',
    'N': 'M0 0H.82L2.2 2.44V0H3V4H2.21L.8 1.56V4H0Z',
    'X': 'M0 0H.92L1.55 1.29L2.19 0H3.1L2.04 1.96L3.12 4H2.19L1.55 2.67L.91 4H0L1.06 1.96Z'
}
ICONS = [
    'M-2.7 -1.95H-1.68V1.95H-2.7Z M-1.41 0L2.34 -1.96V1.96Z',
    'M-1.38 -1.99L2.25 0L-1.38 1.99Z',
    'M-1.95 -1.95H-.67V1.95H-1.95Z M.67 -1.95H1.95V1.95H.67Z',
    'M-1.84 -1.84H1.84V1.84H-1.84Z',
    'M2.7 -1.95H1.68V1.95H2.7Z M1.41 0L-2.34 -1.96V1.96Z'
]


def transport(down):
    row = ''
    for i, name in enumerate(('PREV', 'PLAY', 'PAUSE', 'STOP', 'NEXT')):
        label = ''
        for j, letter in enumerate(name):
            x = 9.5 + (j - (len(name)-1)/2) * 4
            label += group(letter, p(GLYPH[letter], 'ffe2c2', .62), x, 4.28)
            label += group(letter, p(GLYPH[letter], '28170e'), x, 4)
        cap = box(.03, 10, 21.94, 8, 'keyBase')
        if down:
            cap += box(.55, 10.61, 20.9, 7.12, 'pushed') + box(.56, 10.48, 20.88, .56, 'b79d80')
            cap += box(.73, 17.25, 20.53, .39, 'dec39d')
        else:
            cap += p('M0 10L2 11.8V15.82L0 18Z', 'lip')
            cap += p('M22 10L20 11.8V15.82L22 18Z', 'edge')
            cap += box(1.9, 11.52, 18.2, 4.53, 'key')
            cap += p('M0 10H22L20 11.95H2Z', 'keyTop') + box(0, 10, 22, .51, 'sill')
            cap += p('M0 18L2 16H20L22 18Z', 'keyBase') + box(.05, 17.46, 21.9, .52, '8b785d')
            cap += box(2, 12, 18, .19, 'fff1dc', .55) + box(2, 15.85, 18, .2, 'e6cfa9', .35)
        cy = 14.52 if down else 13.84
        cap += group('Lower-cut', p(ICONS[i], 'fbe0c0', .68), 11.03, cy+.31)
        cap += group('Symbol', p(ICONS[i], '170c06' if down else 'ink'), 11, cy)
        row += group(name, label + cap, 23*i)
    return group('Pressed' if down else 'Released', row)


def sheets():
    buttons = ''.join(group('Key-row', transport(d), 0, 18*d) + group('Round-key', eject(d), 114, 16*d)
                      for d in (False, True))
    seek = rail() + group('Normal', thumb(False), 248) + group('Pressed', thumb(True), 278)
    art = {'MAIN': (275, 116, chassis()), 'CBUTTONS': (136, 36, buttons), 'POSBAR': (307, 10, seek)}
    for held, title in enumerate(('Bronze', 'Bronze-pressed')):
        panel = chassis(bleed=False) + group('Seek', rail(preview=True), 16, 72)
        panel += group('Slider', thumb(held, cut=True), 102, 72)
        panel += group('Controls', transport(held), 16, 88) + group('Load', eject(held), 136, 89)
        art[title] = (155, 44, group('Assembly', panel, -8, -72))
    return art
