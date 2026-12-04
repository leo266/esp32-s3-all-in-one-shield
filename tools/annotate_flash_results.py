"""Annotate genuine, cropped software captures; keep arrows outside label cards."""
from pathlib import Path
from callouts import annotate, save_audit

root=Path(__file__).resolve().parents[1]
S=root/'docs/_static/screenshots'
for profile,label in [('rgb','RGB + servo + DHT11'),('ultrasonic','Ultrasonic + servo + DHT11')]:
    annotate(S/f'opendot-{profile}.png',f'opendot-firmware-{profile}.svg',[
        ('Device: 11-item kit',20,450,330,223,18),
        (label,430,450,750,223,18),
        ('Version: 2.5.3-aiot11.3',900,450,1020,223,18)],canvas_size=(1242,540))

annotate(S/'opendot-port-com9.png','opendot-port-com9.svg',[
    ('Select your CH343 port\nCOM9 is this computer\'s example',490,70,350,77,17),
    ('Confirm the connection',490,370,350,411,17)],canvas_size=(900,485))
annotate(S/'opendot-connected.png','opendot-connected.svg',[
    ('Serial connected',850,365,1210,45,18),
    ('Flash is now available',300,365,1160,197,18,[(1230,350),(1230,197)])],canvas_size=(1242,435))
for key in ['kit4','kit7','rgb']:
    from PIL import Image
    with Image.open(S/f'opendot-confirm-{key}.png') as im: w,h=im.size
    # All three are real confirmation dialogs, with differing hardware notes.
    box_y=h-108 if key=='rgb' else h-106
    install_y=h-50
    annotate(S/f'opendot-confirm-{key}.png',f'opendot-confirm-{key}.svg',[
        ('Check device, firmware\nand wiring notes',730,50,600,108,17),
        ('Read, then tick\nthe acknowledgment',730,270,38,box_y,17,[(710,h-90),(15,h-90),(15,box_y)]),
        ('Click Install',730,420,665,install_y,17)],canvas_size=(1040,max(h,510)))

annotate(S/'opendot-progress.png','opendot-progress.svg',[
    ('Writing: keep USB connected',20,125,400,42,18),
    ('A percentage is not completion',820,125,1160,12,18)],canvas_size=(1204,205))
for key in ['kit4','kit7','rgb']:
    with Image.open(S/f'opendot-success-{key}.png') as im: w,h=im.size
    annotate(S/f'opendot-success-{key}.png',f'opendot-success-{key}.svg',[
        ('Selected application',20,h+35,750,70 if key!='rgb' else 85,18,[(10,h+10),(10,5),(750,5)]),
        ('Write verified + completion message',640,h+35,450,h-34,18)],canvas_size=(1242,h+120))

for key,file in [('kit4','camera-live-preview.bin'),('kit7','xiaozhi-peripheral-control.bin'),('rgb','opendot-aiot11-rgb.bin'),('ultrasonic','opendot-aiot11-ultrasonic.bin')]:
    annotate(S/f'esp-tool-{key}.png',f'esp-tool-{key}.svg',[
        ('Check this file row',470,40,24,113,17,[(445,85),(24,85)]),
        (file,470,115,260,113,17),
        ('Merged image: 0x0',470,210,358,113,17),
        ('Keep DoNotChgBin',470,310,190,328,17,[(445,295),(190,295)]),
        ('Your actual COM port\n460800 baud',470,480,345,630,17),
        ('START; wait for FINISH',470,610,65,650,17,[(445,705),(65,705)])],canvas_size=(870,730))
if (S/'esp-tool-finish.png').exists():
    annotate(S/'esp-tool-finish.png','esp-tool-finish.svg',[
        ('FINISH: successful write',120,20,35,45,17)],canvas_size=(470,110))
save_audit()
