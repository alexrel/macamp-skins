"""NeoX mini-browser and the MacAmp video window in the same casting."""
from bronze import FINISH, box, disk, group, p
from lcd import LCD
from player import glass, window_key
from playlist import base, header, resize_grip, title_plate

FINISH.update({
    'mbChannel':'h 0:695643 35:dec6ac 51:f5daba 76:aa8f76 100:554635',
    'mbTurn':'h 0:584838 38:dbc0a0 62:f4dbc0 100:655440',
    'mbField':'v 0:353c33 10:8d9c8a 19:606960 80:606960 91:919f8c 100:42483c',
    'mbFoot':'v 0:606960 27:738070 56:899784 74:373b33 100:363932',
    'mbGlyph':'v 0:a0ae9c 46:909f8f 100:829480',
    'mbPressed':'v 0:dae7d2 56:b3c7ae 100:9aae96',
    'mbButton':'v 0:889984 20:758574 72:71806c 100:80927d',
    'mbTouch':'v 0:394638 30:465344 77:515e50 100:606d5c',
})


def jamb(right,h):
    if right:
        return (box(0,0,8,h,'20160f') + box(0,0,1,h,'plEast')
                + box(1,0,3,h,'mbChannel') + box(4,0,3,h,'plRail'))
    return (box(0,0,11,h,'251812') + box(1,0,3,h,'plFlute') + box(4,0,5,h,'plFlute')
            + box(9,0,2,h,'42473e') + box(10,0,1,h,'plWest'))


def corners():
    left = header(25) + box(1,2,22,8,'plDeck') + box(22,3,2,6,'mbTurn')
    left += p('M1 1H14L20 10L23 15H1Z','plCrown') + box(0,0,1,16,'1c110a')
    left += p('M14 1L15 1L21 10H20Z','edge')
    left += group('Return',jamb(False,4),0,16)
    left += box(9,16,2,1,'34392e') + p('M10 17H11V20Z','lcdReflection')
    right = header(25) + box(2,2,22,8,'plDeck') + box(1,3,2,6,'mbTurn')
    right += p('M11 1H24V15H2L5 10Z','plCrown') + box(24,0,1,16,'241710')
    right += p('M10 1H11L5 10H4Z','edge')
    right += group('Close',window_key(3),14,3) + group('Return',jamb(True,4),17,16)
    right += box(17,16,1,1,'34392e') + p('M17 17H18L17 20Z','lcdReflection')
    return left,right


def top(label,dim):
    left,right = corners()
    return (group('Left',left) + group('Caption',title_plate(label,dim),26)
            + group('Groove',header(25),127) + group('Right',right,153))


def browser_icon(i,ink):
    if i==2:
        return (disk(7.5,9.5,4.65,ink) + disk(7.5,9.5,3.53,LCD)
                + disk(7.5,9.5,2.48,ink) + disk(7.5,9.5,1.34,LCD))
    shapes = [
        'M10 7V12L6.7 9.5Z M14 7V12L10.7 9.5Z',
        'M5 7V12L8.3 9.5Z M9 7V12L12.3 9.5Z',
        '',
        'M3.5 8L6.6 5.9V7.45H9.8Q12.3 7.45 12.3 10Q12.3 12.6 9.8 12.6H4V11.5H9.8Q11.1 11.5 11.1 10Q11.1 8.52 9.8 8.52H6.6V10Z',
        'M2.8 9.8L6.6 6L10.4 9.8Z M2.8 11H10.4V12.3H2.8Z',
    ]
    return p(shapes[i],ink)


def video_icon(i,ink):
    if i in (1,2):
        number = ('M3.3 8.2L5 6.8H6.15V11.6H7.35V12.6H3.65V11.6H4.98V8.3L3.3 9.5Z'
                  if i==1 else 'M3 6.8H6.7L7.4 7.5V9.55L6.65 10.32H4.2V11.5H7.5V12.6H3V9.98L3.7 9.25H6.25V7.9H3Z')
        return p(number+' M8.3 8.6H9.6L10.5 9.8L11.4 8.6H12.7L11.2 10.5L12.8 12.6H11.5L10.5 11.3L9.5 12.6H8.2L9.8 10.5Z',ink)
    if i==0:
        return p('M10.5 5.4L12.3 7.2H11V8.5H10V7.2H8.7Z M10.5 13.6L8.7 11.8H10V10.5H11V11.8H12.3Z '
                 'M6.4 9.5L8.2 7.7V9H9.5V10H8.2V11.3Z M14.6 9.5L12.8 11.3V10H11.5V9H12.8V7.7Z',ink)
    if i==3:
        return (box(2.5,6.5,10,6.9,ink,1,.7) + box(3.65,7.45,5.8,4.85,LCD,1,.46)
                + disk(10.95,8.5,.55,LCD) + disk(10.95,10.5,.55,LCD)
                + p('M4.4 3.75H5.95L7.5 5.55L9.1 3.75H10.55L7.85 6.95H7.1Z M4 13H5V14.3H4Z M10 13H11V14.3H10Z',ink))
    return p('M2 7H11L6.5 12.2Z',ink)


def icon(video,i,pressed):
    ink = 'mbPressed' if pressed else 'mbGlyph'
    outlined = i in ((1,2) if video else (1,3))
    a = ''
    if outlined:
        a = box(.5,5,14,9,'mbPressed' if pressed else 'mbButton',1,2.1)
        a += box(1.46,5.96,12.08,7.08,'mbTouch' if pressed else LCD,1,1.34)
    return a + (video_icon if video else browser_icon)(i,ink)


def panel(w):
    # MacAmp paints the address or filename on the unbroken LCD at x=92…width-25.
    return (base(w) + box(0,0,w,3,'mbFoot') + box(0,3,w,1,'2a1c17')
            + box(0,4,w,1,'ecd7bb') + box(0,5,w,2,'plDeck') + box(0,7,w,1,'c1aa90')
            + box(0,8,w,18,'mbField') + box(0,11,w,12,LCD)
            + box(0,26,w,1,'f6dabe') + box(0,27,w,1,'302317'))


def controls(video):
    a = base(125) + box(0,0,87,3,'mbFoot') + group('Field',panel(38),87)
    a += group('LeftReturn',jamb(False,8))
    a += p('M10 2L11 0V3H10Z','mbFoot') + box(9,3,2,2,'28190e')
    a += box(0,8,11,25,'271a10') + box(1,9,10,23,'edge') + box(2,10,8,21,'plDeck')
    a += box(10,3,77,30.5,'2b1c11') + box(10,4,76,28.75,'plLip')
    a += box(11,5,74,27.5,'cast') + box(12,6,72,26,'edge')
    a += box(13,7,70,24.5,'231912') + box(13.5,8,69,23,'31372e')
    a += glass(14,9,68,21,5.2,1.7,1.65) + box(20,25,60,.66,'trace',.73)
    for i in range(5):
        a += group('Key',icon(video,i,False),9+15*i,9)
    return a


def grip():
    a = panel(125)
    a += group('RightReturn',jamb(True,4),117)
    a += p('M117 0L118 2V3H117Z','mbFoot') + box(117,3,8,1,'2a1c17')
    a += box(99,9,1,16,'plWest') + box(100,8,3,19,'353a30')
    a += box(101,8,1,19,'efd6ba') + box(102,7,23,23,'plDeck')
    return a + group('Grip',resize_grip(),103)


def media_sheets():
    sheets = {}
    for name,width,label in [('MB',242,'BROWSER'),('VIDEO',234,'VIDEO')]:
        video = name=='VIDEO'
        a = group('Active',top(label,False))+group('Inactive',top(label,True),0,21)
        a += group('Toolbar',controls(video),0,42) + group('Grip',grip(),0,81)
        a += group('West',jamb(False,29),127,42) + group('East',jamb(True,29),139,42)
        a += group('CloseDown',window_key(3,True),148,42) + group('Field',panel(25),127,81)
        for i in range(5):
            # Only redraw the illuminated symbol so the bevels never move.
            a += group('Pressed',icon(video,i,True),158+15*i,42)
        sheets[name] = (width,119,a)
    return sheets
