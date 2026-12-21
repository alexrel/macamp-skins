"""NeoX PLEDIT in Winamp coordinates, including the unused wide visualization panel."""
from bronze import FINISH, box, disk, group, p
from lcd import LCD, word
from player import glass, window_key
from equalizer import inscription

FINISH.update({
    'plCrown':'v 0:fff8e1 9:f8dcbc 28:fff3d8 47:f2d1b1 53:b29b82 60:917a63 100:493a2e',
    'plGroove':'v 0:584933 14:8c826b 26:463726 47:080502 71:100b06 84:664d34 100:fee1bc',
    'plLip':'v 0:ffd2b0 34:fffce3 49:f5dcbc 61:ae9783 100:665441',
    'plFlute':'h 0:6b5846 15:ffe5cc 27:e2c5a7 57:a48b71 83:655644 100:46392d',
    'plRim':'h 0:584734 47:c0a688 55:c9b299 100:786249',
    'plRail':'h 0:534636 15:a08a71 25:d3bda8 35:ffe6cc 46:e2c7aa 69:ab937b 100:574535',
    'plTrack':'h 0:442f1d 13:80674e 48:685442 79:816b55 100:473425',
    'plScroll':'h 0:322217 9:ffecce 33:fbe4c9 57:b6997b 82:7c644f 92:ad9276 100:473626',
    'plLight':'v 0:4a0502 16:970703 45:e71a07 54:ec270b 77:a00602 100:620502',
    'plPad':'v 0:493927 15:6d5845 24:76604b 61:786450 89:6d5947 100:614f3e',
    'plShoulder':'v 0:493927 60:6d5845 96:76604b 100:76604b',
    'plSkirt':'v 0:82745e 12:fffadf 23:f6e1bf 43:c6aa8d 66:917961 75:735c49 90:483628 100:24170f',
    'plDeck':'v 0:382a20 10:846b52 27:614f3e 71:594938 100:37281c',
    'plKey':'v 0:d1ba9d 21:fff4d6 44:edceb0 56:7a6450 65:271b11 94:100b06 100:38281d',
    'plColumn':'h 0:291a10 33:fae1c2 56:caac8f 73:77624f 100:3e2e20',
    'plLetter':'v 0:a8b8a6 100:879784',
    'plFaint':'v 0:889786 100:788676',
    'plActive':'v 0:c3d6bf 100:a2b39f',
    'plDim':'v 0:788674 100:6b7a6b',
    'plWell':'v 0:364031 13:7a8979 31:657063 55:5c665c 100:4a554a',
    'plWest':'h 0:909e8f 48:778374 100:606960',
    'plEast':'h 0:606960 62:7b8778 100:899787',
    'plReturn':'v 0:606960 33:758174 55:93a18e 67:acb9a5 79:393d32 100:373a31',
})


def wall(right, h):
    if not right:
        return (box(0,0,12,h,'251812') + box(1,0,3,h,'plFlute') + box(4,0,4,h,'plFlute')
                + box(8,0,4,h,'33392f') + box(9,0,3,h,'plWest'))
    return (box(0,0,20,h,'271b13') + box(0,0,2,h,'plEast')
            + box(2,0,1,h,'33392f') + box(3,0,11,h,'534335') + box(3,0,2,h,'plRim') + box(13,0,2,h,'plRim')
            + box(5,0,8,h,'plTrack') + box(15,0,4,h,'plRail'))


def scroll_rail():
    # Keep all three holes inside the repeat. A shortened last tile must meet a solid stop.
    a = wall(True,29)
    for y in (3.25,12.5,22):
        a += disk(9,y,2.72,'bore') + disk(9,y,2.18,'deep')
    return a


def thumb(down):
    a = box(0,0,8,18,'plScroll') + box(0,0,8,1,'lip') + box(0,17,8,1,'keyBase')
    a += box(.65,1,6.7,16,'edge') + box(1.12,1.55,5.76,14.9,'inset')
    a += box(1.62,2.1,4.76,13.8,'ink') + box(2,2.5,4,13,'plLight' if down else 'plScroll')
    if not down:
        a += box(2.14,2.5,1.63,13,'fff2d8') + box(4,2.5,1.16,13,'2c1f14')
    else:
        a += box(2.35,7.52,3.3,.84,'ff9371',.48) + box(2.15,3,.32,11.9,'ffb19a',.57)
    return a + box(1,1.03,6,.38,'fffbe4') + box(1,16.33,6,.36,'d3b598')


def header(w):
    # All four pieces have the same vertical profile, even for a one-pixel remainder.
    return (box(0,0,w,20,'211710') + box(0,1,w,1,'lip') + box(0,2,w,7,'plGroove')
            + box(0,9,w,1,'68533f') + box(0,10,w,5,'plLip') + box(0,15,w,5,'34392e')
            + box(0,17,w,3,'lcdReflection'))


def window_keys():
    return ''.join(group('Close' if i==3 else 'Shade', window_key(i),x,3)
                   for i,x in [(2,5),(3,14)])


def title_plate(label,dim):
    pitch = 4.69 if label=='PLAY LIST' else 5
    x = 28 if label=='PLAY LIST' else (101-len(label)*pitch)/2
    centre = header(100) + box(6,1,88,13,'plCrown')
    centre += box(6,2,3,11,'plRail') + box(91,2,3,11,'plRail')
    centre += p('M9 2H91V16L89 18H11L9 16Z','edge') + box(10,3,80,15,'281e17')
    centre += box(10.75,3.75,78.5,13.5,'cast') + box(11,4.6,78,11.2,'lip')
    centre += box(12,5.72,76,9.58,'32362e') + glass(13,6.5,74,7.5,1.5,.45,1.1)
    centre += word(label,x,8,'plDim' if dim else 'plLetter',pitch)
    return centre


def title(dim):
    left = header(25)+box(0,1,22,14,'plCrown')+box(0,0,1,16,'1c110a')
    left += box(18,1,4,14,'plRail')+box(22,2,2,8,'cast')
    left += group('LeftReturn',wall(False,4),0,16)
    left += box(8,16,4,1,'34392e') + p('M9 17H12V20Z','lcdReflection')
    right = header(25)+box(3,1,22,14,'plCrown')+box(1,2,2,8,'cast')+box(3,1,2,14,'plRail')+window_keys()
    right += group('RightReturn',wall(True,4),5,16)
    right += box(5,16,3,1,'34392e') + p('M5 17H7L5 20Z','lcdReflection')
    return (group('Left',left) + group('Plate',title_plate('PLAY LIST',dim),26) + group('Repeat',header(25),127)
            + group('Right',right,153))


def shade_strip(w):
    return (box(0,0,w,14,'1d140e') + box(0,1,w,12,'edge') + box(0,1,w,1,'ffdfbf')
            + box(0,2,w,10,'7a6554') + box(0,3,w,8,'30372f') + box(0,4,w,6,LCD)
            + box(0,4,w,.5,'778273') + box(0,10,w,.6,'484f46')
            + box(0,11,w,1,'b29d85') + box(0,12,w,1,'e5c6aa'))


def compact():
    left = shade_strip(25) + box(0,0,1,14,'24160e') + box(1,1,2,12,'plFlute') + box(3,3,1,8,'33382f')
    a = group('Cap',left,72,42)+group('Repeat',shade_strip(25),72,57)
    for y in (42,57):
        right = shade_strip(50) + box(23,3,1,8,'30372f') + box(24,1,2,12,'plFlute')
        right += box(26,1,24,12,'plCrown') + box(26,1,4,12,'plRail')
        a += group('Keys',right+group('Buttons',window_keys(),25),99,y)
    return a


def button_label(text, cx, y, color):
    return inscription(text,cx,y,14 if len(text)==3 else 16,4.85,color)


def menus():
    # A press draws the last item alone. Keep both rails within its 22 pt and leave the separate 3 pt strip clear.
    a = ''
    for x,words in [(0,['URL','DIR','FILE']), (54,['ALL','CROP','FILE','MISC']),
                    (104,['INV','ZERO','ALL']), (154,['SORT','INF','OPT']), (204,['NEW','SAVE','LOAD'])]:
        first = 3 if len(words) == 4 else 0  # REM displays MISC from the last atlas row first.
        for i,text in enumerate(words):
            bottom = i == 2
            h = 13 if bottom else 18
            top = 3 if bottom else 4
            for lit in (0,1):
                cell = box(0,0,22,h,'281b11') + box(.25,0,1.5,h,'plColumn') + box(20.25,0,1.5,h,'plColumn')
                cell += box(1.75,1,18.5,1,'lip') + box(1.75,2,18.5,h-2,'33372f')
                if i == first:
                    cell += box(0,0,22,1,'281b11') + box(.5,1,21,1,'lip')
                cell += glass(1.75,top,18.5,h-1-top,1.6,.5,.8)
                if lit:
                    cell += box(1.75,top,18.5,h-1-top,'1e311e',.38)
                cell += button_label(text,11,5 if bottom else 8,'plActive' if lit else 'plFaint')
                a += group(text+('Selected' if lit else ''),cell,x+23*lit,111+19*i)
    return a


def base(w):
    # Both corner castings and the 25 pt insert share the lip against the list.
    return (box(0,0,w,38,'24170f') + box(0,0,w,5,'plReturn') + box(0,6,w,1,'ffdfc0')
            + box(0,7,w,23,'plDeck') + box(0,30,w,8,'plSkirt'))


def handle(cx):
    a = box(0,0,22,6,'291c11') + box(1,0,20,5,'plKey')
    a += box(1,.58,20,.41,'ffeed1') + box(0,0,1,5,'plRail') + box(21,0,1,5,'plFlute')
    a += box(1,5,20,1,'plLip')
    return group('Lever',a,cx-11,21)


def glints(x,y,n,step,r):
    return ''.join(disk(x+i*step,y,r,'bed') + disk(x+i*step,y,r*.74,'ring')
                   for i in range(n))


def bottom_left():
    a = base(125) + group('Trim',moulding(1),124) + group('LowerReturn',wall(False,5),0,0)
    a += box(8,4,4,1,'34392e') + p('M9 4L12 0V5H9Z','plReturn')
    a += box(0,5,8,2,'251812') + box(1,5,3,2,'plFlute') + box(4,5,4,2,'plFlute')
    a += p('M1 7H9V8H2V30L1 31Z','f2d4b6')
    a += box(13,8,111,20,'281b11') + box(14,9,109,1,'lip')
    a += box(14,10,109,11,'33372f') + glass(15,11,107,9,1.6,.5,.8)
    for i,name in enumerate(['ADD','DEL','SEL','MISC']):
        cx = 25+29*i
        a += handle(cx)
        a += button_label(name,cx,13,'plLetter')
    # Roll the bright sill into the screw plate without restarting the gradient at the join.
    a += box(2,28,88,2,'plShoulder') + box(90,28,34,8,'plPad')
    a += p('M89 30H90Q94 30 94 34V36L93 38H89Z','plSkirt')
    a += box(94,34,30,2,'8c806c') + box(94,35,30,1,'efd6b7')
    a += box(122,28,2,7,'plRail') + box(123,28,1,8,'efd6b7') + box(124,28,.75,8,'291910')
    a += glints(99,31.5,3,9,2)
    return a


def transport():
    icons = [
        'M0 0H1V5H0Z M5 0V5L1.45 2.5Z',
        'M0 0L3.65 2.5L0 5Z',
        'M0 0H1.14V5H0Z M2.11 0H3.25V5H2.11Z',
        'M0 .42H4.18V4.6H0Z',
        'M0 0L3.55 2.5L0 5Z M4 0H5V5H4Z',
        'M0 2.7L2.55 0L5.1 2.7Z M0 3.62H5.1V4.75H0Z',
    ]
    return ''.join(group('Transport',p(d,'plLetter'),x,24)
                   for d,x in zip(icons,[9,19,27,35,43,53]))


def time_display():
    a = box(.75,3,103.25,30.5,'27190e') + box(1.5,4,101.5,28.75,'plLip')
    a += box(2.25,5,99.75,27.5,'cast') + box(3,6,98,26,'edge')
    a += box(4,7,96,24.5,'261e16') + box(5,8,94,23,'363c34')
    a += glass(5.5,9,93,21,2.5,.75,1.15)
    a += box(7,17,90,.64,'849181',.55) + box(7,21,90,.64,'849181',.55)
    # MacAmp draws the digits only. These two dots stay visible through the pause blink.
    a += box(83,25,2,1,'plLetter') + box(83,27,2,1,'plLetter') + transport()
    return a


def bottom_right():
    a = base(150) + moulding(1) + time_display()
    a += group('LowerReturn',wall(True,7),130,0)
    a += box(130,4,3,1,'34392e') + p('M130 0L132 4V5H130Z','plReturn')
    a += box(130,5,3,2,'34392f') + box(130,6,4,1,'efdbbd')
    a += box(104,8,24,20,'24170d') + box(106,9,22,1,'lip')
    a += box(106,10,22,11,'343930') + glass(107,11,20,9,1.6,.5,.75)
    a += button_label('LIST',117,13,'plLetter') + handle(117)
    return a + group('Grip',resize_grip(),128)


def resize_grip():
    a = box(0,7,22,18,'231610') + box(0,8,21,16,'edge')
    a += box(1,9,19,14,'plDeck') + box(0,24,21,1,'f6dabe')
    for y,d in [(12.65,'M0 0L5.65 3.9L11.3 0H8.5L5.65 1.9L2.8 0Z'),
                (17.2,'M0 3.9L5.65 0L11.3 3.9H8.5L5.65 2L2.8 3.9Z')]:
        a += group('Page',p(d,'ring'),5.45,y)
    return a + glints(5,28,3,5,1.18)


def moulding(w):
    return (box(0,9,w,1,'e5c7a8') + box(0,10,w,1,'362214')
            + box(0,24,w,1,'efd4b5') + box(0,25,w,1,'35271b'))


def insert():
    return (base(25) + moulding(25)
            + box(3,12,19,9,'edge',1,4.5) + box(4,13,17,7,'inset',1,3.5)
            + box(4.65,13.6,15.7,5.8,'plWell',1,3)
            + glints(3.5,28,5,5,1.13))


def badge():
    # Classic 75 pt visualization insert. MacAmp currently repeats the adjacent 25 pt insert.
    a = base(75)+box(0,4,75,33,'plCrown')+box(3,7,69,30,'plDeck')
    a += box(4,5,67,28,'ink',1,14) + box(5,6,65,25,'edge',1,12)
    a += box(7,8,61,21,'inset',1,10) + box(8.5,9.5,58,18,'plDeck',1,9)
    for x in (15,57):
        a += box(x,18,6,.92,'2d1e11') + box(x,18.92,6,.84,'ba9e80')
    # Engraved NeoX signature
    mark = ('M24 22L26 13H27.2L28.4 19.2L30 13H31.2L29.1 22H28L26.8 16L25.3 22Z '
            'M31 20Q31 16 35 16.4Q37.5 19 32.3 20Q32.5 22 35.8 20L35.5 21.3Q31 24 31 20Z '
            'M32.4 19Q35.8 18.5 34 17.5Q33 17.5 32.4 19Z '
            'M36 20Q36 16 40 16.5Q43.4 17.7 39.6 21.6Q36 23.5 36 20Z '
            'M37.4 20Q37.6 22 39.5 20Q41.2 17.4 39 17.7Q37.7 18 37.4 20Z '
            'M42 13H44.4L50.6 25H48.2Z M42 25L51 12H53L44.2 25Z '
            'M27 25Q32 22.5 42.5 22.7Q36 23.6 27 25Z')
    return a + group('Catchlight',p(mark,'d4bfa3',.65),.4,.4) + p(mark,'ink')


def playlist_sheet():
    a = group('Title',title(False))+group('Dim',title(True),0,21)
    a += group('Repeat',insert(),179)+group('NeoX',badge(),205)
    a += group('West',wall(False,29),0,42)+box(12,42,19,29,LCD)
    a += group('East',scroll_rail(),31,42)
    for x,i in [(52,3),(62,2),(150,2)]:
        a += group('Down',box(0,0,9,9,'plCrown')+window_key(i,True),x,42)
    a += group('Knob',thumb(False),52,53)+group('Drag',thumb(True),61,53)
    a += group('Shade',compact())
    a += group('Toolbar',bottom_left(),0,72) + group('Indicators',bottom_right(),126,72)
    a += group('Menus',menus())
    return {'PLEDIT':(280,186,a)}
