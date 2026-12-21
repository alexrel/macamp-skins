"""Full-size and windowshade player artwork, in NeoX logical units."""
from bronze import FINISH, box, disk, group, p, chassis, sheets
from lcd import LCD, word, status, digits, bitmap

FINISH.update({
    'cast': 'v 0:b19a81 14:907860 35:6d5845 53:574436 87:695541 100:392919',
    'band': 'v 0:281b10 8:efdbbd 19:c2a387 25:826b55 43:675340 82:554230 100:332418',
    'burnish': 'h 0:543d29 17:b69d7d 39:fff0d0 64:e0be97 79:856d50 100:362518',
    'bolt': 'd 0:fff4ce 20:e5c9a1 47:ab8f69 60:e4c5a3 85:a4876d 100:5b4738',
    'marqueeLip': 'v 0:3d2b1d 9:513f32 13:baa587 23:ffebd1 36:ddc0a0 63:9c8064 84:7a6550 100:5f4b39',
    'header': 'v 0:dbc4a6 19:b3987c 31:74614e 66:524332 100:473523',
    'case': 'v 0:ffefd3 4:fff3e1 11:e5cdb1 17:c7ac90 22:9a8064 40:846e59 81:76624c 100:423023',
    'stem': 'h 0:221911 12:574230 24:a08873 38:63513e 72:76604b 82:472f20 100:1d140e',
    'keyBed': 'v 0:20130e 17:39281d 25:a49176 43:ffebcb 71:c9b091 89:634c35 100:23190e',
    'backlight': 'h 0:670a00 13:bc1106 30:ff180a 50:ff5342 70:ff1707 87:b91205 100:650600',
    'guide': 'v 0:312319 10:79614f 18:fff0d7 25:c8ab8c 34:634937 41:20110b 60:160d07 67:caae93 77:e5caaf 87:7a6350 100:38271c',
    'shroud': 'h 0:241508 4:422d1d 11:543827 50:dbb78d 89:543827 96:3c2818 100:170d08',
    'mid': 'v 0:d5b89b 18:b79a7e 45:a48d72 52:a68d72 92:917760 100:4b3526',
    'blue': 'v 0:2771a6 42:93dafa 100:347dad',
    'ruby': 'v 0:690711 40:d43c4b 100:8e0c27',
    'rubyOn': 'v 0:a70a1c 58:ff6174 100:981123'
})


def screw(x, y, r=1.56):
    return (disk(x, y, r, 'bed') + disk(x, y-.09, r*.8, 'bolt')
            + p(f'M{x-r*.57} {y+r*.44}l{r} {-r}l.22 .22l{-r} {r}Z', '3a2717', .92))


def glass(x, y, w, h, top=3, foot=1, side=1.15):
    g = box(0, 0, w, h, LCD)
    g += box(0, 0, side, h, 'lcdLeft') + box(w-side, 0, side, h, 'lcdRight')
    g += box(0, 0, w, top, 'lcdReflection', .89) + box(0, h-foot, w, foot, 'lcdBottom', .81)
    g += box(0, 0, w, .5, '212e1f', .47) + box(.5, .55, w-1, .28, 'dae8d4', .38)
    g += p(f'M.26 .48L{w*.83} .48L.26 {top*.94}Z', 'fbfff2', .096)
    g += box(.22, .8, .26, h-1.4, 'e9ffdf', .27)
    return group('Glass', g, x, y)


def bezel(x, y, w, h):
    return (box(x, y, w, h, '281a11') + box(x+.86, y+.86, w-1.72, h-1.72, 'inset')
            + box(x+1.35, y+1.35, w-2.7, h-2.7, 'edge')
            + box(x+2.34, y+2.34, w-4.68, h-4.68, 'lcdEdge'))


def display():
    a = box(0, 14, 110, 53, 'cast') + box(0, 14, 110, 2, '554332')
    a += box(1, 17, 8, 40, 'stem') + box(2, 17, 7, 40, 'case')
    a += box(3, 18, 5.4, 38.1, 'bed') + box(4, 18.35, 3.5, 37.42, '373024')
    a += p('M0 56H10V67H8L0 59Z','mid') + p('M0 56L10 66H7L0 59Z','slot')
    a += p('M1 57L9.7 65.7V64.5L2.1 57Z','sill')
    a += box(8, 15, 96, 52, 'ink') + box(9, 15, 95, 51, 'cast') + box(9,15,95,5,'lip')
    a += box(9, 15, 94.2, 1.2, 'sill') + box(9, 16, 1.08, 49, 'ffe4c9')
    a += box(10, 19, 93, 45.6, 'lcdEdge') + box(10, 19, 93, 2, '796957', .47) + box(10, 64, 93, 1.24, 'inset')
    a += glass(11, 21, 91, 42, 5.05, 4, 1.52)
    a += box(19, 26.1, 1, 33.4, '788775', .39)
    a += box(20, 40.89, 80, .87, 'a6b8a4', .24) + box(20, 42, 80, .68, '202c1c', .24)
    for y in (28, 35):
        a += box(73, y, 2.05, 2.06, 'crystal', 1, .2)
    # This etch only shows when MacAmp hides the live analyzer.
    a += box(24, 51, 76, .76, 'trace', .65)
    for i, h in enumerate([.6,1,1.8,3.3,1.2,2.8,4.4,1.9,5.2,3.4,1.2,2.4]):
        for x in (26+2.1*i, 97-2.1*i):
            a += p(f'M{x-1} 51.4L{x} {51.4-h}L{x+1} 51.4L{x} {51.4+h}Z','cce3bf', .1+i*.009)
    a += box(52, 48, 20, 7, LCD) + word('NEOX', 52.6, 49, 'crystal')
    a += box(41, 66, 9, 7, 'stem') + box(42, 67, 7, 5, 'label') + screw(45.3, 69.6, 1.39)
    return group('Spectrum-and-time', a)


def bridge():
    a = box(104, 12, 165, 11, 'cast') + box(104, 13, 165, 1, 'ink')
    a += box(104, 14, 171, 1.19, '524131') + box(105, 15.3, 170, .72, 'keyBase')
    a += box(112, 13, 91, 10, 'bed') + box(113, 14, 89, 9, 'header')
    for x in (116, 145, 174):
        a += box(x-1, 16.15, 26.9, 6.3, 'edge') + box(x, 17, 25, 4.7, 'ink')
        a += box(x+1, 17, 23, 1, '34281c') + box(x, 21, 25, .76, 'ceb096')
    a += box(225, 15, 50, 3, 'header') + box(225, 17, 50, 5, 'ink')
    a += box(254, 18, 18, 5, 'label') + box(254, 18, .88, 5, 'mid')
    for x,y in [(108,15.1),(108,19.3),(207,19),(212,19),(217,19),(222,19)]:
        a += screw(x, y+.1, 1.06)
    a += bezel(104, 22, 165, 17) + box(105,22,163,2,'header')
    a += box(107,25,159,12,'lcdEdge') + glass(108,26,157,10,1,.57,.94)
    a += box(105.5, 24, 161.95, .84, 'sill') + box(105.5, 24.78, .95, 12.21, 'efd6b7')
    a += box(105.5, 37, 161.95, 1, '9e896e')
    a += box(104, 39, 115, 18, 'stem') + box(105, 39, 104, 18, 'cast')
    a += box(125, 39, 83, 7, 'ink') + box(127, 42, 80, 1, 'sill')
    a += box(128, 43.2, 79, .8, 'mid') + box(128, 45, 79, 1, '836748')
    a += box(109, 46, 99, 10, 'marqueeLip') + box(109, 49.1, 99, .67, 'sill')
    a += box(110, 54, 97, .72, '584431') + box(109, 55.1, 99, 1.4, 'keyBase')
    for x,w in ((107,22),(152,17)):
        a += bezel(x,38,w,15) + glass(x+2.6,41.77,w-5.2,8.65,1.21,.86,.79)
    a += box(208, 39, 11, 18, 'stem') + box(208, 41, 10, 15, 'cast')
    for y in (45,53):
        a += box(210,y-2.8,8,5.6,'bed') + box(211,y-2,6,4,'mid') + screw(215,y,1.74)
    a += bezel(217,41,51,16) + glass(220,44,45,10,3,1,1)
    a += box(217,56,52,15,'cast') + box(217,57,1,13,'sill')
    a += box(218,57,49,12,'stem') + box(218,69.5,50,.66,'b19578')
    a += box(104,56,111,16,'stem') + box(107,57,106,13,'cast') + box(107,57,106,.82,'e7cbad') + box(107,69,106,1,'ink')
    a += box(109,70,105,1,'mid') + box(208,70,7,4,'stem')
    return group('Bridge-and-readouts', a)


def channels():
    # The split is invisible because the uninterrupted glass stays on MAIN.
    result = ''
    for txt,x,sx in [('STEREO',0,.823),('MONO',38,.842)]:
        letters = word(txt,0,0)
        result += group(txt,f'<g transform="scale({sx} 1)">{letters}</g>',x,6)
    return result


def window_key(index, down=False, shade=False):
    if index == 0:
        return box(1.95, 4, 3, 2.16, 'phosphor' if down else 'crystal')
    face = box(.11, .7, 8.78, 7.42, 'edge', 1, .46)
    face += box(.53, 1.46, 7.94, 6.12, 'bed', 1, .38) + box(.95, 2.1, 7.1, 5.17,'ink')
    if not down:
        face += box(1.28,2.65,6.44,3.47,'keyTop') + box(1.28,5.89,6.44,.48,'b09678')
    lamp = 'rubyOn' if index==3 else 'blue'
    if shade:
        lamp='inset'
    if down:
        face += box(1.41, 2.6, 6.18, 3.72, 'ruby' if index==3 else '21629a', .83, .33)
    face += box(2.41, 3.92, 4.18, 1.38, lamp, 1, .23)
    if down:
        face += box(2.78, 4.14, 3.42, .68, 'ffe9da' if index==3 else 'e8faff')
    return face


def title(shade, dim):
    art = box(0, 0, 275, 14, 'band') + box(0, 0, 275, 1, '271808')
    art += box(0, 0, 39, 14, 'stem') + box(1, 1, 35, 12.9, 'case')
    art += bezel(2,2,33,11.8) + glass(5,5,27,6.99,1.08,.87,1)
    art += box(36, 0, 1.55, 14, 'ink') + box(38, 1, .7, 12, 'e9ccb1')
    art += box(7.95, 7, 3, 2.16, 'shadeInk' if dim else 'crystal')
    amp = word('AMP',0,0,'shadeInk' if dim else 'crystal')
    art += group('AMP', f'<g transform="scale(.965 1)">{amp}</g>', 15, 6)
    art += box(39, 1, 200, 1.3, 'sill') + box(39, 9.76, 200, 1.2, 'sill')
    art += box(39, 11.33, 200, .56, '41291a')
    for x, w in ([(40,21)] if shade else [(40,25),(70,24),(211,23)]):
        art += box(x-1, 3, w+2, 6.13, 'inset') + box(x, 4, w, 4, 'ink')
        art += box(x+1, 5, w-1, 2, '3c3020')
    if not shade:
        art += p('M95 .9H97.2L105 10H102.6Z','edge')
        art += p('M96.1 1.76L102.5 9.53H97Z','mid')
        art += p('M197 10L206.6 0H209.28L200.41 10Z','sill')
        art += p('M201 9.77L208.33 2V9.77Z','label')
        art += box(239, 1, 36, 13, 'case') + box(241.58, 1, 1.12, 13, 'fff1dc')
        art += p('M239 1H243V7Z','sill')
    else:
        art += p('M64 0H76V12Z','keyTop') + p('M62 0H64L76 12H74Z','ink')
        art += box(75, 0, 200, 13, 'case')
        for x,w in [(76,44),(123,39),(164,60),(226,17)]:
            art += box(x,1,w,11,'inset') + box(x+.75,1.76,w-1.5,9.42,'lcdEdge')
            art += glass(x+1.5,3,w-3,7.06,1,.69,.8)
        art += box(144,4.62,1.12,1.12,'crystal') + box(144,7.7,1.12,1.12,'crystal')
        ink = 'shadeInk' if dim else 'crystal'
        for x,d in [(168,'M0 0H1V5H0Z M1.35 2.5L4.63 0V5Z'),
                    (179,'M0 0L3.62 2.5L0 5Z'),(187,'M0 0H1.31V5H0Z M2.73 0H4V5H2.73Z'),
                    (197,'M0 .5H4V4.5H0Z'),(205,'M0 0L3.13 2.5L0 5Z M3.56 0H4.64V5H3.56Z'),
                    (216,'M0 3L2.5 0L5 3Z M0 4H5V5H0Z')]:
            art += group('Mini',p(d,ink),x,4)
        art += box(0,12.95,275,1.05,'22160d')
    for i,x in enumerate([244,254,264]):
        art += group('Window-key',window_key(i+1,shade=shade),x,3)
    return art


def titlesheet():
    result = ''
    for y, shade, dim in [(0,False,False),(15,False,True),(29,True,False),(42,True,True)]:
        result += group('Shade' if shade else 'Title',title(shade,dim),27,y)
    for x,y,i,held,shade in [(0,0,0,0,0),(0,9,0,1,0),(9,0,1,0,0),(9,9,1,1,0),
                            (18,0,3,0,0),(18,9,3,1,0),(0,18,2,0,0),(9,18,2,1,0),
                            (0,27,2,0,1),(9,27,2,1,1)]:
        result += group('Key',window_key(i,held,shade),x,y)
    result += group('Mini-track',box(0,0,17,7,LCD)+box(0,3,17,.93,'83937e'),0,36)
    for i, path in enumerate(['M0 1.93L3 4.27V5.72L0 3.38Z','M1 1.86H2V5.12H1Z','M0 4.27L3 1.93V3.38L0 5.72Z']):
        result += group('Mini-thumb',p(path,'phosphor'),17+3*i,36)
    for x, y, active in [(304,0,-1),(312,0,-2)]+[(304+8*j,44,j) for j in range(5)]:
        # Both idle strips carry the same letters in NeoX. Leave the glass on MAIN.
        strip = ''
        for j, (letter,offset) in enumerate(zip('OAIDV',(3,11,18,25,33))):
            d = word(letter,0,0,'phosphor' if active==j else 'crystal')
            strip += group('Clutter-'+letter, f'<g transform="scale(1 1.16)">{d}</g>',3,offset+.31)
        result += group('OAIDV',strip,x,y)
    return result


def track(balance, frame):
    width = 38 if balance else 68
    start = 1 if balance else 2
    size = 33 if balance else 65
    a = box(0,0,width,13,'cast') + box(0,0,width,.82,'e7cbad') + box(0,12,width,1,'ink')
    a += box(start,1,size,10.8,'ink') + box(start+.64,1.67,size-1.28,9.15,'guide')
    a += box(start+1,2.48,size-2,7.9,'shroud',.27) + box(start+1,5,size-2,2.1,'080401')
    a += box(start+.75,4.6,size-1.5,.33,'140b06') + box(start+1,7.12,size-2,.64,'f1d7b8')
    for i in range(2):
        x = start+.8 if not i else start+size-3.38
        a += box(x,2,2.58,8,'23170e',.46)
        a += box(x+.5,2.5,1.58,7,'2d1c11',.47)
    # Keep the classic centre-out sequence, including its first three converging frames.
    if balance:
        l = [22,23,24,23,23,22,22,21,21,20,20,20,20,19,19,19,18,17,17,16,16,15,15,15,14,14,14,13][frame]-9
        right = (36 if frame<3 else 35)-l
        span = [10,8,6,7,7,9,9,10,10,10,10,8,8,10,10,10,10,12,12,12,12,12,12,10,12,12,12,12][frame]
        lights = [(l,right-l)] if frame<=6 else [(l,span/2), (right-span/2,span/2)]
    else:
        lights = [([6,8,10,12,14,15,17,19,21,22,24,26,28,30,31,33,35,37,38,40,42,44,46,47,49,51,53,54][frame],10)]
    for x, w in lights:
        a += box(x-.79,4.43,w+1.58,3.32,'backlight',.17,.5)
        a += box(x,5,w,2.07,'backlight') + box(x+.31,5.19,w-.62,.34,'ffaca0',.44,.13)
        a += box(x+.32*w,5.6,.36*w,1.28,'ff2610',.67)
    return group('Balance' if balance else 'Volume',a)


def tracks(balance):
    return ''.join(group('Frame-'+str(i),track(balance,i),9 if balance else 0,15*i) for i in range(28))



def latch(name, on, down):
    # The EQ/PL pair has a mechanical shutter above a small, separate LCD.
    w = 28 if name=='Repeat' else 23
    x = 3 if w==23 else 5
    y = 1 if w==23 else 2
    a = box(0,0,w,11.42,'cast') if w==23 else ''
    a += box(x-2,y-1,21,11,'ink') + box(x-1.6,y+.3,20.25,9.77,'bed')
    a += box(x,y+1,17,9,'slot') + glass(x+.7,y+2.67,15.6,6.35,1.4,.82,1)
    if on and not down:
        if name=='Repeat':
            a += group('Return', p('M0 2H5.5L4.3 .9L5.16 .2L7.65 2.56L5.16 4.88L4.3 4.12L5.5 3.04H0Z','phosphor'),x+4.9,y+3.45)
        else:
            a += word(name,x+4,y+3.56,'phosphor',5.15)
    if down:
        a += box(x+1,y+5.5,15,3.48,'536054')
        a += box(x+3,y+7,10,.52,'72806b',.39)
    travel = 7.63 if not on and not down else (4.94 if down else 2.14)
    a += box(x,y+.53,17,travel+.8,'351f12',.84)
    a += box(x,y+.29,17,travel,'key' if not down else 'mid')
    a += p(f'M{x-1} {y}h19l-1.03 1.19H{x}Z','keyTop')
    a += box(x+.08,y+travel-.17,16.84,.49,'352719')
    a += box(x+.4,y+.87,16,.26,'fff3d9',.68)
    for xx in (x-2.7,x+17.6):
        a += box(xx,y+3.1,2.1,1.25,'sill')
    return group(name,a)


def rocker(on, down):
    a = box(0,0,47,14,'label') + box(0,1,47,11,'ink')
    a += box(1,1.55,45,10.24,'bed') + box(1.5,2,44,9.5,'slot')
    a += p('M0 7L5 11H42L47 7V13H0Z','mid') + box(0,12.8,47,.95,'a68c70')
    a += box(21.81,2,4.58,9,'mid') + screw(24,6.45,1.16)
    for right in (False, True):
        lit = on == right
        sunk = lit != down
        d = 'M1 2H21V10H5L1 6Z' if not right else 'M27 2H46V6L42 10H27Z'
        a += group('Pivot', p(d,'keyBase'), 0,.91)
        a += p(d, 'mid' if sunk else 'key') + p(d,'261307',.23 if sunk else .06)
        a += box(2 if not right else 27,2,18.6,.7,'2f1c0c' if sunk else 'fff0d8',.83)
        for i in range(3):
            xx = (32.2 if right else 10.1) + (1.93 if right and i==1 else 0)
            yy = 4+i*1.98
            a += box(xx,yy+.29,6,1.04,'f5d6b1',.7)
            a += box(xx,yy,6,1.03,'170c04')
            if lit:
                a += box(xx-.22,yy-.32,6.44,1.61,'backlight',.31,.39)
                a += box(xx,yy,6,1,'backlight',1,.18)
                a += box(xx+1.26,yy+.09,3.48,.21,'ffaf8d',.72)
    a += screw(2.32,10.12,1.42)
    return group('Shuffle',a)


def switches():
    result = ''
    for i in range(4):
        on, down = i>=2, i%2==1
        result += group('Mode',rocker(on,down),28,15*i)
        result += group('Loop',latch('Repeat',on,down),0,15*i)
        for j,name in enumerate(['EQ','PL']):
            result += group('Window',latch(name,on,down),23*j+46*down,61+12*on)
    return result


def bolt():
    cap = disk(0,.15,12.67,'bed') + disk(0,0,12.13,'shoulder')
    cap += disk(0,0,11.14,'slot') + disk(0,0,10.52,'ring') + disk(0,-.04,9.54,'bed')
    cap += disk(0,0,9.02,'bolt')
    cap += p('M-8.8 -1A8.97 8.97 0 0 1 1 -8.89Q-6.45 -7.15 -8.8 -1Z','fff3d7',.47)
    mark = 'M6.46 -6.8L1.48 -.95L4.32 -.43L-6.53 7.05L-1.66 .96L-4.51 .25Z'
    cap += group('Lower-facet',p(mark,'ffe2b4'),.25,.47)
    cap += group('Engraving',p(mark,'ink'),-.28,-.31) + p(mark,'label')
    cap += p('M-4.51 .25L6.46 -6.8L-1 -.29Z','362212')
    cap += p('M4.32 -.43L-6.53 7.05L1.13 .27Z','d2af8a',.76)
    return group('Library',cap,260.13,100.17)


def body():
    # The region is the single source of cutouts. Opaque bleed prevents double filtering.
    # TITLEBAR owns the first 14 rows. Leave two rows of overlap.
    full = box(0,12,275,104,'4e3d2c')
    full += display() + bridge()
    full += box(14,72,252,10,'wall') + box(16,82,250,1,'493723')
    full += box(163,88,103,27,'cast') + box(163,88,96,1.06,'302117')
    full += box(164,89,72,14,'slot') + box(163,95,84,8,'label')
    full += box(164,102,82,.93,'a68c70') + box(164,101,81,.92,'432e22')
    full += box(235,89,1,6,'sill') + box(235,94,12,1,'sill')
    full += box(246,95,1,8,'sill') + box(214,95,30,5,'mid')
    full += screw(242,99.3,1.56)
    full += p('M163 103H170L163 116Z M240 103H247V116Z','mid')
    full += box(246,114.8,20,1.2,'ink')
    full += chassis() + box(163,83,103,5,'lip')
    full += box(163,83,103,.63,'ffedd4') + box(163,88,103,1,'38271b')
    full += bolt()
    return full


def artwork():
    bronze = sheets()
    return {
        'MAIN':(275,116,body()), 'TITLEBAR':(344,87,titlesheet()),
        'VOLUME':(68,419,tracks(False)), 'BALANCE':(68,419,tracks(True)),
        'CBUTTONS':bronze['CBUTTONS'], 'POSBAR':bronze['POSBAR'],
        'MONOSTER':(58,24,channels()), 'SHUFREP':(92,85,switches()),
        'PLAYPAUS':(42,9,status()), 'TEXT':(155,18,bitmap()), 'NUMS_EX':(109,13,digits())}
