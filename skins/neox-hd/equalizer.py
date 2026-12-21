"""NeoX EQMAIN and EQ_EX, in classic MacAmp sprite coordinates."""
from bronze import FINISH, box, disk, group, p
from lcd import LCD, word
from player import bezel, glass, screw, window_key


FINISH.update({
    'eqDeck': 'v 0:b19d83 10:89745c 25:76634f 68:715e4a 100:584635',
    'eqFloor': 'v 0:30261b 7:645341 22:88745f 47:745e49 85:5d4b39 100:382617',
    'eqArm': 'v 0:e9d6ba 15:baa081 20:887158 42:6f5b47 88:75604a 100:544130',
    'eqChassis': 'v 0:ad947b 12:7a6650 43:75614e 78:574230 89:7a6651 100:604c39',
    'eqChannel': 'h 0:51402e 10:916f51 18:654f39 43:776049 76:75614c 95:634d36 100:493625',
    'eqRail': 'v 0:66513d 8:d4b797 18:f3d8b6 31:ffefcf 55:e6c7a4 69:988268 79:c7a488 100:604937',
    'eqGrip': 'v 0:fff2d7 9:ffefd7 16:d5bba0 26:a0876c 62:92775b 77:bea58b 89:715841 100:301e10',
    'eqCrown': 'v 0:4f402c 9:9a7e61 25:d9bc95 43:fff0d5 55:f3d9bb 73:c8ae8f 90:59432e 100:1c0f06',
    'eqLED': 'h 0:320701 10:810600 27:f20c06 49:ff3115 72:f91103 90:960400 100:3d0903',
    'eqIce': 'h 0:121633 13:344da7 29:50c6ff 50:a4fcff 72:6adeff 88:354eaa 100:121533',
    'eqRuby': 'v 0:26040a 26:610818 54:8c0e23 82:5c0916 100:2b0609',
    'eqStem': 'h 0:3a291c 16:73614b 31:f7d3a9 39:62503c 63:58432f 76:2f2117 92:bda68e 100:514230',
    'eqUnder': 'v 0:31362e 10:4a5449 21:87947f 28:6a7668 57:515b51 100:2c332b',
    'eqStrip': 'v 0:252a23 25:434c42 60:5d695b 86:85917e 100:a0af99',
    'eqChrome': 'd 0:543d2e 20:f4d9b4 36:fff1dc 53:c7a685 84:68513c 100:39281a',
    'eqLine': 'h 0:616f61 5:849080 23:798877 76:788775 95:7b897b 100:576252',
})


def inscription(text, cx, y, width, height=4, color='28180f'):
    # Compress the same hand-drawn characters as the main window without clipping their counters.
    lettering = word(text,0,0,color)
    return group('Inscription',f'<g transform="scale({width/(len(text)*5-1):.5f} {height/5})">{lettering}</g>',
                 cx-width/2,y)


def stamp(text, cx, y, w):
    return (inscription(text,cx+.07,y+.23,w,3.66,'bc9d7c') +
            inscription(text,cx,y,w,3.66))


def gain(sign, x, y):
    # Original NeoX scale artwork is marked ±20db. The host owns the actual gain range.
    result = ''
    for dy,c in [(.26,'b59674'),(0,'29190e')]:
        mark = ''
        if sign:
            mark += box(0,1.82,2.5,.77,c)
            if sign>0:
                mark += box(.87,.93,.76,2.55,c)
        k = 3.05 if sign else 0
        mark += inscription('20' if sign else '0', k + (3.15 if sign else 1.5), 0, 6.25 if sign else 3,4,c)
        k += 6.8 if sign else 3.65
        mark += group('d',p('M2.12 0H2.91V4H.54L0 3.46V1.7L.56 1.14H2.12Z M.8 1.86V3.27H2.12V1.86Z',c),k,0)
        mark += group('b',p('M0 0H.79V1.14H2.35L2.91 1.7V3.46L2.37 4H0Z M.79 1.86V3.27H2.11V1.86Z',c),k+3.4,0)
        result += group('Gain',mark,x,y+dy)
    return result


def power(auto, on, pressed):
    name = 'AUTO' if auto else 'POWER'
    width = 22 if auto else 19
    x = 1 if auto else 2
    cx = x+width/2
    cap = box(x-.57,2.7,width+1.14,4.71,'bed',1,.29)
    cap += box(x,3.27,width,3.78,'ink')
    if on or pressed:
        glow = 'eqIce' if auto else 'eqLED'
        cap += box(x+.52,4.13,width-1.04,3.12,'0f0b09')
        cap += box(x+1,4.37,width-2,2.23,glow,.19 if pressed else .4,.34)
        cap += box(x+1.1,5,width-2.2,1.16,glow,.66 if pressed else 1,.15)
        cap += box(x+width*.29,5.12,width*.42,.39,'e0ffff' if auto else 'ffaba1',.33 if pressed else .83)
    y = 1.11 if pressed else (.36 if on else 3.11)
    cap += box(x,y+.3,width,3.37,'keyBase')
    cap += box(x+.44,y+.48,width-.88,2.36,'mid' if pressed else 'key')
    cap += p(f'M{x} {y}h{width}l-1.18 1.13H{x+1.18}Z','keyTop')
    cap += box(x+.25,y,width-.5,.38,'sill')
    cap += box(x+1.4,y+2.67,width-2.8,.25,'ebcfad',.53)
    cap += stamp(name,cx,8.08,15.27 if auto else 20.26)
    if auto:
        cap += box(26,0,5.9,12,'burnish') + box(26,0,1.08,12,'fff2d4')
    return group(name,cap)


def presets(pressed):
    face = box(2,0,36,12,'bed') + box(3,0,34,12,'ink')
    face += box(4,1,32,10.66,'mid') + box(5,2,30,9.2,'slot')
    if pressed:
        face += glass(6.14,4.18,27.7,6.48,1.12,.53,.76)
        face += inscription('PRESETS',20,5,24.7,5,'phosphor')
    height = 2.14 if pressed else 7.85
    face += box(5.3,2.2,29.4,height,'key')
    face += p('M5 2H35L33.64 3.37H6.36Z','keyTop')
    face += box(5.25,height+1.88,29.5,.62,'3a2919')
    for x in [3.7,34.23]:
        face += box(x,5.05,2.04,1.37,'lip')
    return group('Presets',face)


def grip(held):
    cap = box(.37,.57,10.28,10.4,'keyBase',1,.58)
    cap += p('M.5 .23H10.5V8.92H.5Z','eqGrip')
    cap += p('M.5 .23H10.5L9.47 1.22H1.53Z','keyTop')
    cap += p('M.5 .23L1.59 1.37V7.44L.5 9Z','sill')
    cap += p('M10.5 .23L9.42 1.37V7.44L10.5 9Z','label')
    cap += box(1.89,2.05,7.22,5.92,'inset',1,.43)
    cap += box(2.16,2.43,6.68,5.24,'eqRuby' if held else 'slot',1,.34)
    if held:
        cap += box(3.05,4.39,4.9,2.41,'a5062b',.63,.59)
        cap += box(3.54,5.01,3.92,1.09,'rubyOn',1,.23)
        cap += box(3.85,5.05,3.33,.31,'ff987b',.76,.12)
    else:
        cap += p('M2.96 6.75V3.81L3.66 3.18H8.08V4.15H4.04V6.75Z','keyTop')
        cap += box(4.22,5.03,2.94,.94,'keyTop')
        cap += box(4.36,5.16,2.66,.23,'fff7e1')
    cap += box(.6,8.91,9.8,.74,'543c29')
    return group('Held-grip' if held else 'Grip',cap)


def rail(index):
    # Native thumb starts one unit into a 14-unit tile. Slot axis = 1 + 11/2.
    track = box(1,0,11,62,'ink')
    track += box(2,1,9,60.8,'eqChannel')
    track += box(2,1,1,60.25,'eqRail') + box(10,1,1,60.25,'eqRail')
    track += box(2.97,1,.36,60.25,'302115',.62) + box(9.65,1,.35,60.25,'25170b',.51)
    track += box(4,3,.17,56,'f2c597',.24) + box(8.77,3,.17,56,'301c0e',.3)
    for j in range(7):
        y = 3.5+9*j
        track += disk(6.5,y,2.89,'bore') + disk(6.5,y-.09,2.4,'deep')
        track += disk(6.5,y+.04,1.98,'0a0603',.64)
    # The original changes only a narrow reflection in the top bore.
    t = [0]*13+[6,1,1,2,3,4,5,7,8,10,11,12,14,15,13]
    if t[index]:
        track += box(4.76,2.03,3.48,.69,'c7a280',t[index]/145,.31)
    track += box(1,61.64,11,.47,'292015')
    return group('Rail-'+str(index),track)


def graph():
    grid = box(0,0,113,19,'393e33') + glass(1,0,111,18,4.36,2.04,1.61)
    grid += box(1,0,111,18,LCD,.35)
    # Perspective grid. The straight PREAMP stroke has its own sprite and remains movable.
    for i in range(-4,5):
        x0, x1 = 56.5+6.53*i, 56.5+13.13*i
        grid += p(f'M{x0-.31} 1.02L{x0+.31} 1.02L{x1+.61} 15.83H{x1-.61}Z','a6b89d',.125)
    for y, width, opacity in [(2.22,52,.1),(5,71,.14),(9,89,.13),(14,102,.14)]:
        grid += box((113-width)/2,y,width,.84 if y!=9 else 1,'a4b597',opacity)
    return group('Perspective',grid,0,294)


def palette():
    # MacAmp reads the curve colour from the centre of each of these 19 cells.
    values = ['707c6f','758274','798779']+['7b897b']*13+['727f72','7c877c','363932']
    assert len(values)==19
    scale = ''.join(box(115,294+i,1,1,tone) for i,tone in enumerate(values))
    return scale + box(0,314,113,1,'eqLine')



def top_keys(dim=False):
    return (group('Collapse',window_key(2,shade=dim),254,3)
            + group('Close',window_key(3,shade=dim),264,3))


def header(dim=False):
    # The left tab starts at x=55. Bleed behind the cutout to avoid two antialiased edges.
    a = box(52,0,223,14,'band') + box(55,2,20,7,'stem')
    a += box(55,1.85,18.1,6.66,'burnish') + box(55.6,2.2,1,6.19,'ffeed3')
    a += screw(65.8,5.56,1.19) + screw(70,5.56,1.19)
    a += p('M54 14L59 9H73V14Z','label') + p('M54 14L59 9H60L55 14Z','sill')
    a += box(74,1,37,13,'eqArm') + bezel(77,3,32,11)
    a += glass(80,6,26,6.94,1,.76,.82)
    a += inscription('EQ-ZR',93.15,7,23,5,'shadeInk' if dim else 'phosphor')
    a += box(113,1,125.4,11,'header')
    for x,w in [(116,24),(146,23),(175,23),(207,27)]:
        a += box(x-1.4,2.99,w+2.8,6.34,'edge')
        a += box(x,4,w,4,'slot') + box(x,7,w,.77,'e0c9a8')
    a += box(113,10,125,2.16,'lip') + box(113,10,125,.55,'sill')
    a += box(201,0,3,14,'stem') + box(202.22,0,.79,14,'ffecd2')
    a += box(239,1,36,13,'case') + box(241.32,1.33,.9,12.67,'ffefcf')
    return a+top_keys(dim)


def stud(x, y, r=5.2):
    a = disk(0,0,r,'shoulder') + disk(0,0,r-.64,'bed')
    a += disk(0,0,r-1.16,'label') + disk(-.08,-.12,r-1.68,'bolt')
    a += disk(-.43,-.61,r*.35,'fff2dc',.24)
    return group('Rivet',a,x,y)


def dial():
    # Offset relief plate around the slotted insert, between the two fixing pins.
    a = disk(0,.32,13.29,'bed') + disk(0,0,12.79,'shoulder')
    a += disk(0,0,12.02,'slot') + disk(0,-.24,11.32,'ring')
    a += disk(0,-.08,10.51,'step') + disk(0,-.2,9.89,'eqChrome')
    a += disk(0,0,8.31,'bed') + disk(0,0,7.61,'label')
    a += disk(0,0,7.28,'827057',.68)
    a += p('M-10.88 -1Q-9.27 -11.29 1 -11.23Q-8 -10.66 -10.88 -1Z','fff5dc',.88)
    a += p('M-5.83 -2.05H5.68V2.19H-5.83Z','inset')
    a += box(-5.48,-1.71,10.86,3.27,'ink') + box(-4.86,-.92,9.77,2.08,'mid')
    a += box(-5.25,1.42,10.58,.38,'ffefce')
    return group('Recessed-slotted-disc',a,59.7,71.1)


def preamp():
    a = box(37,36,36,80,'eqChassis')
    a += box(37,36,1.12,76,'sill') + box(38,112.84,34,1.03,'mid')
    a += p('M38 42H50V44.38H38Z M38 56.5H50V58.6H38Z M38 108.1H49V110.4H38Z','inset')
    a += box(38.29,41.51,11.65,1.18,'453320')+box(38.29,56.12,11.65,1,'453320')
    a += box(38.29,108.75,10.55,.93,'75614d') + box(38.29,109.73,10.55,.49,'d0b696')
    a += box(38.29,107.67,10.55,1,'433020')
    a += p('M41 107V69L54.5 55.5H66.4L72 59V79L60 99.5H53V107Z','edge')
    a += p('M42.46 105.94V69.61L55.29 56.66H66L71.3 60V78L59.46 98.23H52V105.94Z','cast')
    a += p('M42 106V69.31L51 60.31V62L43.08 69.92V106Z','sill')
    a += p('M61 99.75L73 77.93V81L62.3 100Z','label')
    a += box(58.32,39,3.1,61.3,'eqStem')
    a += stud(59.84,42.6,5.37)+stud(59.84,99.54,5.31)+dial()
    a += gain(1,41,48)+gain(0,45.63,84.15)+gain(-1,50.64,108)
    return group('Preamp-plate',a)


def well(x, width, pre=False):
    a = box(x,37,width,65,'ink') + box(x+1,38,width-2,62.9,'eqStrip')
    a += box(x+1,38,width-2,12,'eqStrip')
    a += box(x+1,49.12,width-2,.65,'364233')
    a += box(x+1,50,width-2,38,'cast') + box(x+1,50,width-2,5.52,'wing')
    a += box(x+1,87,width-2,13,'eqUnder')
    a += box(x+1,100,width-2,.99,'1b180f')
    a += box(x,101,width,.99,'lip')
    if not pre:
        # The printed separators belong to the backplate, not to the moving tiles.
        for i in range(11):
            cx = 75.49 + i*18
            a += box(cx-1.58,38.8,.43,10.95,'262d25',.65)
            a += box(cx-1.58,88.39,.43,10.75,'364435',.71)
            a += screw(cx,52.88,1.48) + screw(cx,84.31,1.24)
            if 0 < i < 10:
                a += box(cx-3.52,55,7.04,27.47,'slot')
                a += box(cx-2.79,55.41,5.58,25.6,'eqChassis')
                a += box(cx-2.37,55.96,4.74,24.91,'604e3e')
                a += box(cx-3.44,66.79,6.88,3,'bed') + box(cx-3.38,67.81,6.76,1.38,'mid')
                a += box(cx-3.27,68,6.54,.41,'ffe3b8')
            else:
                a += box(cx-1.27,55.38,2.48,27.1,'stem') + box(cx-1.4,67,2.8,2,'mid')
    return group('Preamp-gutter' if pre else 'Band-gutter',a)


def panel():
    # Let the single region path cut every slot through opaque metal, with bleed at the edges.
    a = box(0,12,275,104,'4b3b2f')
    a += box(8,13,64,20,'eqArm') + box(9,14,1.71,24,'sill')
    a += p('M8 22L16 13H67V21H12V34H9Z','wing')
    a += p('M8 21L16 13H55V14.17H16L9.23 21.85V35.74H8Z','sill')
    a += box(11,32.88,27,5,'inset') + box(12,33.95,24,2.24,'ink')
    a += box(12,20,54.94,12.83,'eqDeck') + box(38,32.5,29,3.54,'label')
    a += box(58,31,11.63,4,'burnish') + box(66,14,4,18,'burnish')
    a += box(67,14,13,3,'lip') + box(67,14,1.12,17,'fff6dd')
    a += box(69,15,17,21,'eqArm') + box(73,21,13,2,'bed') + screw(77.8,30.7,3.09)
    a += box(85,15,118,22,'ink') + box(86,16,115.84,20.25,'edge')
    a += box(87,17,112,18,'lcdEdge')
    a += box(201,13,3,24,'eqStem') + box(203,14,1,22,'fff0cf')
    a += box(204,14,71,19,'eqChassis') + box(204,14,70,2.39,'label')
    a += p('M209 20V15.5H219V16.9H210.67V21.53H204V20Z','inset')
    a += p('M204 29H210V33H262V37H260V34H209V30H204Z','edge')
    a += stud(204.49,25.51,4.57)
    a += box(219,16.37,37.12,15.78,'mid') + box(219,17,1,14,'sill')
    a += screw(262.64,23.47,3.09)
    a += box(210,32,55,2.2,'header') + box(211,36,48,.92,'fff1d9')
    a += box(9,38,12,64,'eqArm') + box(10,39,9,54,'eqStem')
    a += box(11,42,7,49.12,'bed') + box(12,43,5.76,46.55,'ink')
    a += p('M9 92L18.88 101L20.15 100L10 90.76V39H9Z','sill')
    a += box(15,101,23,15,'keyBase') + box(17,102,20,12.49,'label')
    a += p('M16.63 115V105L19.41 102H36.87V103.24H19.9L18 105.58V115Z','sill')
    for path in ['M22 105.4H24.4L33.1 110.2V111.29H31.1L22 106.62Z',
                 'M22 110.21L31.3 105.31H33.14V106.45L24.12 111.29H22Z']:
        a += p(path,'eqChrome')
    a += well(20,18,True) + well(68,191)
    a += box(258,36,8.21,80,'eqStem') + box(259,37,1,76.6,'sill')
    a += box(262,35,2.99,81,'label')
    a += box(72,102,188,11.94,'cast') + box(72,102,188,1,'keyBase')
    for i in range(37):
        x=75.86+5*i
        a += box(x-1.15,103.69,2.3,2.34,'bed')
        a += box(x-.98,103.8,1.96,1.94,'eqChrome')
    a += box(72,107,188,5.04,'lip') + box(72,107,188,.61,'sill')
    a += box(72,110.92,188,2.1,'keyBase') + box(72,113.08,188,.82,'ink')
    return group('Chassis',a+preamp())



def compact(dim):
    a = box(0,0,275,14,'band')
    a += box(0,0,275,1,'ink') + box(11,4,36,3.8,'ink')
    a += box(215,4,22,3.8,'ink') + box(214,3,1,6,'sill')
    a += p('M0 1L11 12H46V9.14H11.7L4 1Z M212 8H237V1H239V10H212Z','edge')
    a += p('M46 1H212V13.21H58Z','keyTop') + p('M47 1H50L60 13H57Z','keyBase')
    a += box(78,1,160,2,'eqFloor') + box(213,10,30,1,'sill')
    for x,w in [(59,101),(162,48)]:
        a += box(x,3,w,8.85,'inset',1,4.39)
        a += box(x+.62,3.51,w-1.24,7.6,'lcdEdge',1,3.76)
        a += box(x+1,4,w-2,6.87,LCD,1,3.35)
        a += box(x+2,4.41,w-4,.53,'a5b39c',.67,.26)
        a += box(x+2,7,w-4,.83,'889584' if not dim else '707f6e')
    a += p('M238 1H275V14H251Z','case') + p('M238 1H240L252 14H250Z','edge')
    a += box(0,13.25,275,.75,'ink') + top_keys(dim)
    return a


def shade_sheet():
    a = compact(False) + group('Inactive',compact(True),0,15)
    for x in (4,14):
        a += box(x+.93,31.98,1.14,3.2,'phosphor')
    for i,y in enumerate((38,47)):
        a += group('Restore',window_key(2,True),1,y)
        a += group('Close',window_key(3,bool(i)),11,y)
    return a


def equalizer_sheets():
    a = panel() + group('Focused',header(),0,134) + group('Inactive',header(True),0,149)
    for down in (0,1):
        a += group('Close',window_key(3,down),0,116+9*down)
        a += group('Thumb',grip(down),0,164+12*down)
        a += group('Presets',presets(down),224,164+12*down)
        for on in (0,1):
            offset = 59*on+118*down
            a += group('Power',power(False,on,down),10+offset,119)
            a += group('Auto',power(True,on,down),36+offset,119)
    for index in range(28):
        a += group('Channel',rail(index),13+15*(index%14),164+65*(index//14))
    return {'EQMAIN':(275,315,a+graph()+palette()), 'EQ_EX':(275,82,shade_sheet())}
