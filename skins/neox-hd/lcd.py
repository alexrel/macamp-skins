"""NeoX LCD type, seven-segment numerals and status annunciators."""
from bronze import FINISH, box, group, p

LCD = '606960'  # VISCOLOR rows 0 and 1, also the live spectrum's backing.
FINISH.update({
    'phosphor': 'v 0:a5b7a3 15:9caf98 70:93a58f 100:859483',
    'crystal': 'v 0:afbfab 19:97aa95 55:90a18d 100:81917e',
    'shadeInk': 'v 0:82927e 100:707d70',

    'lcdEdge': 'v 0:22291f 20:364133 78:535e51 100:bac2ac',
    'lcdReflection': 'v 0:c0d0b7 35:98a995 70:798777 100:606960',
    'lcdBottom': 'v 0:606960 65:81927c 100:b1c4a9',
    'lcdLeft': 'h 0:9aa998 100:606960',
    'lcdRight': 'h 0:606960 100:414e40',
    'trace': 'h 0:606960 24:748372 50:b1c4b2 76:748372 100:606960'
})

# A four-unit face leaves one unit of tracking in each MacAmp 5 × 6 cell.
LETTER = {
    'A':'M0 5V.83L.83 0H3.17L4 .83V5H3V3.22H1V5Z M1 .94V2.34H3V.94Z',
    'B':'M0 0H3.24L4 .76V2L3.44 2.46L4 3V4.26L3.26 5H0Z M1 .89V2.02H3V.89Z M1 2.9V4.11H3V2.9Z',
    'C':'M4 0V.97H1.27L1 1.24V3.76L1.27 4.03H4V5H.88L0 4.12V.88L.88 0Z',
    'D':'M0 0H2.88L4 1.12V3.88L2.88 5H0Z M1 .95V4.05H2.52L3 3.57V1.43L2.52 .95Z',
    'E':'M0 0H4V.95H1V2H3.23V2.93H1V4.05H4V5H0Z',
    'F':'M0 0H4V.95H1V2H3.23V2.95H1V5H0Z',
    'G':'M4 0V.92H1.22L1 1.14V3.82L1.26 4.08H3V2.96H2.02V2.06H4V5H.83L0 4.17V.83L.83 0Z',
    'H':'M0 0H1V2H3V0H4V5H3V2.98H1V5H0Z',
    'I':'M.2 0H3.8V.94H2.5V4.06H3.8V5H.2V4.06H1.5V.94H.2Z',
    'J':'M.5 0H4V4.15L3.15 5H.75L0 4.25V3.2H1V4.03H3V.94H.5Z',
    'K':'M0 0H1V2.01L2.84 0H4L1.87 2.37L4.07 5H2.83L1 2.84V5H0Z',
    'L':'M0 0H1V4.03H4V5H0Z',
    'M':'M0 5V0H.87L2 1.48L3.13 0H4V5H3.04V1.67L2 3L.96 1.67V5Z',
    'N':'M0 0H.94L3.06 3.1V0H4V5H3.06L.94 1.9V5H0Z',
    'O':'M0 .83L.83 0H3.17L4 .83V4.17L3.17 5H.83L0 4.17Z M1 1.16V3.84L1.22 4.06H2.78L3 3.84V1.16L2.78 .94H1.22Z',
    'P':'M0 5V0H3.2L4 .8V2.4L3.2 3.2H1V5Z M1 .93V2.27H3V.93Z',
    'Q':'M0 .83L.83 0H3.17L4 .83V3.77L3.59 4.18L4.13 5H.83L0 4.17Z M1 1V4H2.51L1.94 3H2.96V1Z',
    'R':'M0 5V0H3.2L4 .8V2.33L3.18 3.11L4.08 5H2.97L2.05 3.11H1V5Z M1 .93V2.2H3V.93Z',
    'S':'M4 0V.94H1V2.03H3.3L4 2.73V4.23L3.23 5H0V4.06H3V2.96H.7L0 2.26V.77L.77 0Z',
    'T':'M0 0H4V.97H2.5V5H1.5V.97H0Z',
    'U':'M0 0H1V3.83L1.22 4.05H2.78L3 3.83V0H4V4.17L3.17 5H.83L0 4.17Z',
    'V':'M0 0H1.05L2 3.67L2.95 0H4L2.58 5H1.42Z',
    'W':'M0 0H.94V3.4L2 2.05L3.06 3.4V0H4V5H3.1L2 3.65L.9 5H0Z',
    'X':'M0 0H1.17L2 1.58L2.83 0H4L2.57 2.43L4 5H2.87L2 3.35L1.13 5H0L1.43 2.43Z',
    'Y':'M0 0H1.12L2 1.8L2.88 0H4L2.5 2.86V5H1.5V2.86Z',
    'Z':'M0 0H4V.96L1.24 4.03H4V5H0V4.04L2.76 .97H0Z',
    '1':'M.54 1.28L1.9 0H2.83V5H1.8V1.29L.54 2.35Z',
    '2':'M0 0H3.24L4 .76V2.25L3.25 3H1V4.06H4V5H0V2.8L.74 2.06H3V.94H0Z',
    '3':'M0 0H3.25L4 .75V2L3.52 2.5L4 3V4.25L3.25 5H0V4.06H3V2.98H1.25V2.02H3V.94H0Z',
    '4':'M0 0H1V2.36H2.86V0H3.86V5H2.86V3.28H0Z',
    '6':'M4 0V.93H1V2H3.24L4 2.76V4.24L3.24 5H.76L0 4.24V.76L.76 0Z M1 2.92V4.07H3V2.92Z',
    '7':'M0 0H4V1.02L1.85 5H.66L2.92 .96H0Z',
    '8':'M.75 0H3.25L4 .75V2.03L3.5 2.5L4 2.97V4.25L3.25 5H.75L0 4.25V2.97L.5 2.5L0 2.03V.75Z M1 .91V2.03H3V.91Z M1 2.97V4.09H3V2.97Z',
    '9':'M0 .75L.75 0H3.25L4 .75V4.25L3.25 5H0V4.07H3V3H.75L0 2.25Z M1 .94V2.08H3V.94Z',
    '"':'M.5 0H1.52V1.75H.5Z M2.44 0H3.46V1.75H2.44Z',
    '@':'M4 3.62H1.53V1.66H2.42V2.8H3.14V.85H.85V4.15H4V5H.75L0 4.25V.75L.75 0H3.25L4 .75Z',
    '…':'M0 4H.89V5H0Z M1.67 4H2.56V5H1.67Z M3.34 4H4.23V5H3.34Z',
    '.':'M1.4 3.87H2.55V5H1.4Z', ':':'M1.44 .7H2.56V1.84H1.44Z M1.44 3.3H2.56V4.44H1.44Z',
    '(':'M1 1.17L2.15 0H3L2 1.43V3.57L3 5H2.15L1 3.83Z',
    ')':'M3 1.17L1.85 0H1L2 1.43V3.57L1 5H1.85L3 3.83Z',
    '-':'M0 2H4V3H0Z', "'":'M1.4 0H2.52V1.27L1.4 2.17Z',
    '!':'M1.45 0H2.55V3.28H1.45Z M1.45 4H2.55V5H1.45Z',
    '_':'M0 4H4V5H0Z','+':'M0 2H1.5V.52H2.5V2H4V3H2.5V4.48H1.5V3H0Z',
    '/':'M0 5L3 0H4L1 5Z','\\':'M0 0H1L4 5H3Z',
    '[':'M1 0H3.4V.92H2V4.08H3.4V5H1Z',']':'M3 0H.6V.92H2V4.08H.6V5H3Z',
    '^':'M0 2L1.55 0H2.45L4 2H2.88L2 .98L1.12 2Z',
    '&':'M1 0H3.16V.84H1.61V1.64L2.6 2.76L3.12 2H4L3.22 3.49L4.27 4.98H3.15L2.66 4.44L2.11 5H.82L0 4.18V3L1.06 2.02L.63 1.7V.37Z M1 3.22V4.06H1.84L2 3.79L1.35 2.9Z',
    '%':'M0 0H1.32V1.32H0Z M2.68 3.68H4V5H2.68Z M0 5L3.1 0H4L.9 5Z',
    ',':'M1.4 3.52H2.65V4.6L1.54 5.7H.81L1.4 4.73Z',
    '=':'M0 1H4V2H0Z M0 3H4V4H0Z',
    '#':'M.54 0H1.38V1H2.61V0H3.45V1H4V1.9H3.45V3H4V3.9H3.45V5H2.61V3.9H1.38V5H.54V3.9H0V3H.54V1.9H0V1H.54Z M1.38 1.9V3H2.61V1.9Z',
    '?':'M0 0H3.27L4 .73V2.13L2.5 3.28H1.5V2.69L3 1.64V.91H0Z M1.45 4H2.55V5H1.45Z',
    '*':'M0 1.72L.6 .91L1.54 1.67V.52H2.46V1.67L3.4 .91L4 1.72L2.59 2.53L3.7 3.93L2.95 4.53L2 3.12L1.05 4.53L.3 3.93L1.41 2.53Z'
}
LETTER.update({'0': LETTER['O'], '5': LETTER['S'], '$': LETTER['S']+' M1.66 0H2.34V5H1.66Z'})


def word(txt, x, y, color='phosphor', pitch=5):
    return ''.join(group(f'Glyph-{ord(ch)}', p(LETTER[ch], color), x+i*pitch, y)
                   for i, ch in enumerate(txt) if ch != ' ')


def bitmap():
    rows = ['ABCDEFGHIJKLMNOPQRSTUVWXYZ"@', "0123456789….:()-'!_+\\/[]^&%,=$#", 'AOA?*']
    assert len(rows[1]) == 31
    result = box(0, 0, 155, 18, LCD)
    for i, text in enumerate(rows):
        result += word(text, 0, i*6)
    for x in (0, 5):
        result += box(x, 12, 1, .77, '9aab98') + box(x+3, 12, 1, .77, '9aab98')
    return result + box(11.5, 12, 1, .72, '9aab98')


def digits():
    seg = {}
    for name, y in zip('agd', [0, 5.1, 10.25]):
        seg[name] = group('Bar', p('M.42 .35L.81 0H8.23L8.62 .35L7.23 1.82H1.79Z', 'crystal'), 0, y)
    for name, x, y in [('f',0,0),('b',7,0),('e',0,5.33),('c',7,5.33)]:
        d = ('M0 .56L1.84 2.35V5.02L0 6.39Z' if not x else
             'M2 .56L.16 2.35V5.02L2 6.39Z')
        seg[name] = group('Cell', p(d,'crystal'), x, y)
    result = box(0, 0, 109, 13, LCD)
    for i, parts in enumerate(['abcdef','bc','abged','abgcd','fgbc','afgcd','afgecd','abc','abcdefg','abfgcd']):
        result += group('Digit-'+str(i), ''.join(seg[j] for j in parts), i*9)
    return result + box(101, 6, 5, 1, 'a2b39e')


def status():
    return (box(0, 0, 42, 9, LCD)
            + p('M3 1L7.31 4.5L3 8Z','phosphor')
            + box(9, 1, 2.83, 7, 'phosphor') + box(14.83, 1, 2.83, 7, 'phosphor')
            + box(20, 1, 6, 6, 'phosphor') + box(36, 0, 3, 3, 'phosphor')
            + box(39, 6, 3, 3, 'phosphor'))
