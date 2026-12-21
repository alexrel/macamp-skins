"""NeoX general window artwork on the Base 2.91 GEN and GENEX layouts."""
from string import ascii_uppercase

from bronze import FINISH, box, group, p
from lcd import LCD, word
from media import corners, jamb
from player import window_key
from playlist import glints, header

FINISH.update({
    'genKey': 'v 0:ffedcf 14:f1d8bb 42:d7bd9e 52:caae90 80:c1a284 100:8b725a',
    'genDown': 'v 0:68503b 14:a6896b 42:c7a989 84:dfc4a5 100:fbe6c7',
    'genThumb': 'h 0:826446 14:ffeaca 32:eed3b1 57:c6a483 87:876a51 100:4d3b2a',
    'genThumbDown': 'h 0:493526 15:94714c 36:d4b48f 70:b89776 100:574330',
})


def plate(end):
    # The 25 pt middle repeats. Only the two fixed caps carry vertical reflections.
    left, right = end == 'Left', end == 'Right'
    def strip(inset, y, height, color, alpha=1):
        x = inset if left else 0
        w = 25 - inset if left or right else 25
        return box(x,y,w,height,color,alpha)

    a = header(25) + strip(6,1,13,'plCrown')
    if left or right:
        a += box(6 if left else 16,2,3,11,'plRail')
    a += strip(9,2,16,'lip') + strip(10,3,15,'281e17')
    a += strip(10.75,3.75,13.5,'cast') + strip(11,4.6,11.2,'lip')
    a += strip(12,5.72,9.58,'32362e') + strip(13,6.5,7.5,LCD)
    if left or right:
        a += box(13 if left else 10.9,6.5,1.1,7.5,'lcdLeft' if left else 'lcdRight')
    a += strip(13,6.5,1.5,'lcdReflection',.89) + strip(13,13.55,.45,'lcdBottom',.81)
    return a + strip(13,6.5,.5,'212e1f',.47) + strip(13.5,7.05,.28,'dae8d4',.38)


def foot(w, end=None):
    a = (box(0,0,w,14,'24170f') + box(0,0,w,3,'mbFoot') + box(0,3,w,1,'2a1c17')
         + box(0,4,w,2,'plDeck') + box(0,6,w,8,'plSkirt'))
    if end == 'Left':
        a += jamb(False,4) + p('M10 2L11 0V3H10Z','mbFoot') + box(9,3,2,1,'28190e')
    if end == 'Right':
        a += group('Return',jamb(True,4),w-8) + p('M117 0L118 2V3H117Z','mbFoot')
        a += box(117,3,8,1,'2a1c17') + box(103,2.75,22,3.25,'24170f')
        a += box(103.5,3,20.75,2.85,'plDeck') + glints(108,4.4,3,5,1.18)
    return a


def frame():
    west,east = corners()
    row = (group('West',west) + group('CapL',plate('Left'),26)
           + group('Glass',plate('Middle'),52) + group('CapR',plate('Right'),78)
           + group('Groove',header(25),104) + group('East',east,130))
    art = group('Focused',row) + group('Dimmed',row,0,21)
    art += group('BaseL',foot(125,'Left'),0,42) + group('BaseR',foot(125,'Right'),0,57)
    art += group('BaseFill',foot(25),127,72) + group('CloseDown',window_key(3,True),148,42)
    for x,h in [(127,29),(158,24)]:
        art += group('LeftRail',jamb(False,h),x,42) + group('RightRail',jamb(True,h),x+12,42)
    # VIDEO advances 5 pt. Split the 0/0.5 pt rightward rounding of MacAmp's first glyph.
    for y,color in [(88,'plLetter'),(96,'plDim')]:
        for i,ch in enumerate(ascii_uppercase):
            art += box(6*i,y,1,7,'353c33') + word(ch,6*i+1.25,y+1,color)
        art += box(156,y,38,7,'353c33')
    return art


# WADLG, sampled at x=48+2i. The LCD list and bronze housing have separate text colors.
PALETTE = (
    '414a41','dce7d4','5c4b3c','23170e','fff1d7','302318','768a72',
    'c6aa8d','241b13','ffe8c8','94785e','413022','6e5945',
    '554737','635240','b59776','907457','4a392b',
    '202920','c2d3b6','f5f9ef','586957',
)


def key(w,h,down,thumb=False):
    surface = 'genDown' if down else 'genKey'
    if thumb and h>w:
        surface = 'genThumbDown' if down else 'genThumb'
    bevel = 'inset' if down else 'edge'
    return (box(0,0,w,h,'291b12') + box(.5,.5,w-1,h-1,bevel)
            + box(1.25,1.25,w-2.5,h-2.5,'604c39') + box(1.65,1.65,w-3.3,h-3.3,surface)
            + box(2,1.75,w-4,.55,'503721' if down else 'fff4d4',.8))


def controls():
    assert len(PALETTE) == 22
    a = box(0,0,130,75,'00c6ff')
    for i,ink in enumerate(PALETTE):
        a += box(48+i*2,0,1,1,ink)
    for down in (False,True):
        d = .5 if down else 0
        a += group('Button',key(47,15,down),0,15*down)
        for i,path in enumerate(['M0 5L3.5 0L7 5Z','M0 0H7L3.5 5Z','M5 0V7L0 3.5Z','M0 0L5 3.5L0 7Z']):
            x,y = (3.5,4.5) if i<2 else (4.5,3.5)
            arrow = group('Light',p(path,'fff7da',.8),x+d,y+d+.57)
            arrow += group('Arrow',p(path,'351e12' if not down else '700d08'),x+d,y+d)
            a += group('Step',key(14,14,down)+arrow,28*down+14*(i%2),31+14*(i//2))
        # MacAmp stretches the two 5 pt bands around the fixed 10 pt grip.
        vertical,horizontal = key(14,28,down,True),key(28,14,down,True)
        for i in (10.5,13.5,16.5):
            vertical += box(3.75+d,i+d,6.5,1.6,'inset') + box(4+d,i+d,6,.82,'ink')
            horizontal += box(i+d,3.75+d,1.6,6.5,'plFlute') + box(i+d,4+d,.82,6,'ink')
        a += group('Vertical',vertical,56+14*down,31) + group('Horizontal',horizontal,84,31+14*down)
    return a


def custom_sheets():
    return {'GEN': (194,109,frame()), 'GENEX': (130,75,controls())}
