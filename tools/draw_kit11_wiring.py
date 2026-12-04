"""Generate exact, editable wiring diagrams from the AIoT11 pin configuration.

Approved bitmap artwork is embedded unchanged. Wiring and terminal labels are
vector graphics; the product scenes are never used to infer connector nets.
"""
from pathlib import Path
import base64
import html
import json
import re
from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/_static/diagrams'
BOARD = ROOT / 'docs/_static/approved/kit3/ESP32-S3_完整丝印_俯视图.png'
PRODUCT = ROOT / 'docs/_static/approved/kit11/主图.png'
COLORS = dict(servo='#ad5d08', dht='#2563eb', trig='#178044', echo='#087e8b',
              rgb='#7c3aed', v5='#cb243c', v3='#b85c00', gnd='#364152')
INK = '#132c35'
FONT_PATH = next((p for p in [Path('C:/Windows/Fonts/arial.ttf'), Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')] if p.exists()), None)
PIN_CONFIG = (ROOT / 'firmware/aiot11/gotry-shield-aiot11/config.h').read_text()
PINS = {key: int(re.search(r'#define\s+' + key + r'\s+GPIO_NUM_(\d+)', PIN_CONFIG)[1])
        for key in ['SERVO_GPIO','AIOT_DHT_GPIO','AIOT_TRIG_GPIO','AIOT_ECHO_GPIO','AIOT_STRIP_GPIO']}
assert PINS == dict(SERVO_GPIO=14, AIOT_DHT_GPIO=3, AIOT_TRIG_GPIO=48, AIOT_ECHO_GPIO=46, AIOT_STRIP_GPIO=48)
AUDIT = []


class Figure:
    def __init__(self, name, title, subtitle, width=1600, height=1100):
        self.name, self.w, self.h = name, width, height
        self.defs, self.images, self.panels, self.wires, self.labels, self.marks = [], [], [], [], [], []
        self.assets = {}
        self.rect(0, 0, width, height, '#f7fafb', stroke='none', radius=0)
        self.text(45, 65, title, 40, weight=700)
        self.text(45, 106, subtitle, 23, color='#48616a')
        self.text(width-45, 52, 'opendot', 24, anchor='end', weight=700, color='#36772b')

    def rect(self, x, y, w, h, fill='white', stroke='#d8e3e8', radius=16):
        self.panels.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')

    def text(self, x, y, value, size=26, color=INK, weight=400, anchor='start', line=1.35):
        for i, s in enumerate(value.split('\n')):
            # Check against the canvas, including separately wrapped text lines.
            f = ImageFont.truetype(str(FONT_PATH), size) if FONT_PATH else ImageFont.load_default()
            tw = f.getlength(s)
            left = x-tw if anchor == 'end' else x-tw/2 if anchor == 'middle' else x
            assert left >= 0 and left+tw <= self.w, (self.name, s, left, tw)
            assert 0 < y+i*size*line <= self.h, (self.name, s, y)
            self.labels.append(f'<text x="{x}" y="{y+i*size*line}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(s)}</text>')

    def wire(self, points, color, width=6, dash=False):
        assert all(0 <= x <= self.w and 0 <= y <= self.h for x,y in points)
        d='M'+' L'.join(f'{x} {y}' for x,y in points)
        self.wires.append(f'<path d="{d}" fill="none" stroke="white" stroke-width="{width+5}" stroke-linejoin="round" stroke-linecap="round"/>')
        self.wires.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"'+(' stroke-dasharray="10 9"' if dash else '')+'/>')

    def dot(self, x, y, color, r=8):
        self.marks.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="white" stroke-width="2"/>')

    def ring(self, x, y, color, r=13):
        self.marks.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="white" stroke-width="8"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{color}" stroke-width="4"/>')

    def photo(self, src, crop, x, y, w, h, highlights=()):
        if src not in self.assets:
            key='asset'+str(len(self.assets))
            self.assets[src]=key
            with Image.open(src) as im: iw,ih=im.size
            data=base64.b64encode(src.read_bytes()).decode()
            self.defs.append(f'<image id="{key}" width="{iw}" height="{ih}" href="data:image/png;base64,{data}"/>')
        key=self.assets[src]
        cx,cy,cw,ch=crop
        clip='crop'+str(len(self.images))
        self.defs.append(f'<clipPath id="{clip}"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}"/></clipPath>')
        parts=[f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{cx} {cy} {cw} {ch}" preserveAspectRatio="xMidYMid meet"><g clip-path="url(#{clip})"><use href="#{key}"/>']
        for px,py,color in highlights:
            parts.append(f'<circle cx="{px}" cy="{py}" r="12" fill="none" stroke="white" stroke-width="9"/><circle cx="{px}" cy="{py}" r="12" fill="none" stroke="{color}" stroke-width="5"/>')
        parts.append('</g></svg>')
        self.images.append(''.join(parts))

    def port(self, x, y, label, color, side):
        if side == 'right': self.text(x-24, y+9, label, 27, anchor='end', weight=700, color=color)
        else: self.text(x+24, y+9, label, 27, weight=700, color=color)
        self.dot(x,y,color)

    def save(self):
        OUT.mkdir(parents=True, exist_ok=True)
        # Panels/images precede wires; text and terminal markers always stay above wires.
        xml=f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img"><title>{html.escape(self.name)}</title><defs>'+''.join(self.defs)+'</defs><g font-family="Arial,DejaVu Sans,sans-serif">'+''.join(self.panels+self.images+self.wires+self.labels+self.marks)+'</g></svg>'
        (OUT/(self.name+'.svg')).write_text(xml, encoding='utf8')
        AUDIT.append(dict(file=self.name+'.svg', width=self.w, height=self.h, labels=len(self.labels), paths=len(self.wires)//2))



def locations():
    f=Figure('kit11-gpio-locations','Find the GPIOs for your selected firmware','Both profiles retain BOOT click-to-talk, LCD, audio and camera connections.',height=1210)
    f.photo(BOARD,(0,0,1005,1565),490,165,543,845)
    scale=543/1005
    def point(x,y):return (round(490+x*scale,1),round(165+y*scale,1))
    targets={'dht':point(173,764),'echo':point(173,804),'servo':point(173,1042),'rgb':point(828,883),'boot':point(828,804)}
    cards=[('dht',35,300,'DHT11 DATA → GPIO3','Both profiles: left row 3, blue S pin.'),
           ('echo',35,510,'ECHO → GPIO46','Ultrasonic only: left row 46, blue S.'),
           ('servo',35,760,'Servo signal → GPIO14','Both profiles: left row 14, blue S pin.')]
    for key,x,y,title,desc in cards:
        color=COLORS[key];f.rect(x,y,455,135,stroke=color)
        f.text(x+18,y+38,title,27,weight=700,color=color);f.text(x+18,y+76,desc,21)
        tx,ty=targets[key];elbow={'dht':505,'echo':530,'servo':550}[key]
        f.wire([(490,y+110),(elbow,y+110),(elbow,ty),(tx-16,ty)],color,4);f.ring(tx,ty,color)
    f.rect(1105,245,455,135,stroke='#48616a')
    f.text(1123,283,'GPIO0 / BOOT: leave free',26,weight=700)
    f.text(1123,321,'No peripheral wire on GPIO0.\nBOOT still starts / stops listening.',21)
    tx,ty=targets['boot'];f.wire([(1105,353),(1090,353),(1090,ty),(tx+16,ty)],'#48616a',4);f.ring(tx,ty,'#48616a')
    f.rect(1105,630,455,180,stroke=COLORS['rgb'])
    f.text(1123,668,'GPIO48: choose ONE use',26,weight=700,color=COLORS['rgb'])
    f.text(1123,708,'RGB firmware: strip DIN\nUltrasonic firmware: TRIG\nRight row 48, blue S pin.',21)
    tx,ty=targets['rgb'];f.wire([(1105,795),(1070,795),(1070,ty),(tx+16,ty)],COLORS['rgb'],4);f.ring(tx,ty,COLORS['rgb'])
    f.rect(35,1030,1525,135,'#eef5f5')
    f.text(60,1068,'Use the exact named signal, 3V3 and GND terminals',27,weight=700)
    f.text(60,1110,'Left bank (left → right): G | 3V3 | S.     Right bank: S | 3V3 | G.',26)
    f.text(60,1145,'G = ground.  3V3 = 3.3 V.  S = GPIO signal.  Power off before changing profiles or wiring.',23)
    f.save()


def overview(profile):
    is_rgb=profile=='rgb'
    f=Figure('kit11-wiring-'+profile,'11-item kit: '+('RGB firmware' if is_rgb else 'ultrasonic firmware'),
             'GPIO48 has one owner. Use the matching BIN and connection map.',height=1210)
    f.rect(40,175,425,795);f.text(65,220,'ESP32-S3 + Shield',30,weight=700)
    f.text(65,260,'Keep LCD and audio connected.',23)
    rows=[('servo',335,'GPIO14','SG90 servo','SIGNAL',230,(390,875,230,155)),
          ('dht',565,'GPIO3','DHT11','DATA / OUT',460,(650,900,245,110))]
    if is_rgb:rows += [('rgb',795,'GPIO48','8-pixel RGB strip','DIN',690,(55,1110,1140,88))]
    else:rows += [('trig',780,'GPIO48','Ultrasonic module','TRIG',690,(930,880,280,155)),('echo',865,'GPIO46','Ultrasonic module','ECHO',None,None)]
    for key,y,gpio,title,terminal,top,crop in rows:
        if top is not None:
            f.rect(1070,top,490,210);f.text(1095,top+38,title,28,weight=700)
            f.photo(PRODUCT,crop,1335,top+55,195,135)
        f.port(465,y,gpio,COLORS[key],'right');f.port(1070,y,terminal,COLORS[key],'left')
        f.wire([(465,y),(1070,y)],COLORS[key])
    f.text(65,950,'BOOT / GPIO0 remains available.',23)
    f.rect(40,1000,1520,165,'#eef5f5')
    f.text(65,1040,'All module power terminals → Shield 3V3; all GND terminals → Shield G',27,weight=700)
    f.text(65,1082,'Use the supplied parts and the 3.3-5 V-compatible ultrasonic module. ECHO connects directly at 3.3 V.',24)
    f.text(65,1123,'Disconnect '+('the ultrasonic module. Connect only strip DIN to S48.' if is_rgb else 'the RGB strip. Connect only ultrasonic TRIG to S48.'),25,weight=700)
    f.text(65,1152,'Module photos identify the parts; the terminal positions in this map are symbolic.',21,color='#48616a')
    f.save()


def detail_header(name,title,subtitle,key,crop,board_crop,highlight):
    f=Figure(name,title,subtitle,height=1120)
    f.rect(40,140,735,210);f.photo(BOARD,board_crop,60,155,330,180,highlight)
    f.text(415,195,'Find this connection',26,weight=700)
    lines={'servo':['Left GPIO bank, row 14','S = signal, 3V3 = power','G = GND'],
           'dht':['Left GPIO bank, row 3','S = DATA, 3V3 = VCC','G = GND'],
           'echo':['Right row 48 S: TRIG','Left row 46 S: ECHO','Power: 3V3 and GND'],
           'rgb':['Right GPIO bank, row 48','S = DIN, 3V3 = power','G = GND']}[key]
    for i,line in enumerate(lines):f.text(415,236+i*32,line,23,color=COLORS[key] if i==0 else INK)
    f.rect(805,140,755,210);f.photo(PRODUCT,crop,825,155,330,175)
    f.text(1175,202,'Read the module labels',24,weight=700)
    f.text(1175,245,'Use separate jumper wires.\nPhysical pin order can vary.',22)
    return f


def dht():
    f=detail_header('kit11-wire-dht11','DHT11: DATA to GPIO3, VCC to 3.3 V','Power off first. Connect the three named terminals separately.','dht',(650,900,245,110),(60,680,265,180),[(173,764,COLORS['dht']),(133,764,COLORS['v3']),(90,764,COLORS['gnd'])])
    f.rect(40,390,425,415);f.text(65,435,'Shield: GPIO3 row',28,weight=700)
    f.rect(1070,390,490,415);f.text(1095,435,'DHT11 module',28,weight=700)
    for y,a,b,key in [(505,'S / GPIO3','DATA / OUT','dht'),(625,'3V3','VCC / +','v3'),(745,'G','GND / −','gnd')]:
        f.port(465,y,a,COLORS[key],'right');f.port(1070,y,b,COLORS[key],'left');f.wire([(465,y),(1070,y)],COLORS[key])
    f.text(765,485,'DATA SIGNAL',22,anchor='middle',color=COLORS['dht'],weight=700)
    f.text(765,605,'3.3 V POWER — NOT 5 V',22,anchor='middle',color=COLORS['v3'],weight=700)
    f.text(765,725,'GROUND',22,anchor='middle',color=COLORS['gnd'],weight=700)
    f.rect(40,840,1520,235,'#eef5f5')
    f.text(65,884,'Connect by the terminal names, not by connector color or position.',28,weight=700)
    f.text(65,932,'A DHT11 carrier normally has a DATA pull-up. If absent, add 4.7–10 kΩ between DATA and 3.3 V.',25)
    f.text(65,975,'Do not connect DATA or its pull-up to 5 V. Do not push the module directly onto a mismatched 3-pin row.',25)
    f.text(65,1030,'After wiring: use the matching AIoT11 profile and ask for room temperature and humidity.',24)
    f.save()



def three_wire_detail(profile):
    if profile=='servo':
        f=detail_header('kit11-wire-servo','Servo: signal to GPIO14, power to Shield 3V3',
            'Both firmware profiles. Start with the servo unloaded and free to move.',
            'servo',(390,875,230,155),(60,955,265,160),[(173,1042,COLORS['servo']),(133,1042,COLORS['v3']),(90,1042,COLORS['gnd'])])
        left='Shield: GPIO14 row';right='SG90 servo';signal='SIGNAL';pin='S / GPIO14';key='servo'
    else:
        f=detail_header('kit11-wire-rgb','RGB firmware: DIN to GPIO48, power to Shield 3V3',
            'RGB profile only. Disconnect the ultrasonic module before connecting the strip.',
            'rgb',(55,1110,1140,88),(730,785,250,185),[(828,883,COLORS['rgb']),(868,883,COLORS['v3']),(911,883,COLORS['gnd'])])
        left='Shield: GPIO48 row';right='8-pixel RGB strip';signal='DIN (input end)';pin='S / GPIO48';key='rgb'
    f.rect(40,390,425,500);f.text(65,435,left,28,weight=700)
    f.rect(1070,390,490,500);f.text(1095,435,right,28,weight=700)
    for y,a,b,color_key in [(505,pin,signal,key),(655,'3V3','V+ / power','v3'),(805,'G','GND / -','gnd')]:
        f.port(465,y,a,COLORS[color_key],'right');f.port(1070,y,b,COLORS[color_key],'left')
        f.wire([(465,y),(1070,y)],COLORS[color_key])
    f.rect(40,930,1520,145,'#eef5f5')
    if profile=='servo':
        f.text(65,973,'Typical leads: signal orange/yellow; power red; ground brown/black. Verify the supplied servo.',25)
        f.text(65,1025,'Test 60 degrees → 90 degrees → 120 degrees → 90 degrees before fitting a mechanism.',26,weight=700)
    else:
        f.text(65,973,'Use DIN, not DOUT. Pixels are numbered 0-7; the onboard RGB mirrors external pixel 0.',25)
        f.text(65,1025,'Use the supplied strip at 3.3 V. GPIO48 cannot drive the strip and ultrasonic TRIG together.',25,weight=700)
    f.save()


def ultrasonic():
    f=detail_header('kit11-wire-ultrasonic','Ultrasonic firmware: TRIG48, ECHO46, 3.3 V',
        'For the supplied 3.3-5 V-compatible module, powered at 3.3 V. Disconnect the RGB strip.',
        'echo',(938,888,260,125),(730,785,250,185),[(828,883,COLORS['trig'])])
    f.rect(40,390,425,500);f.text(65,435,'ESP32-S3 / Shield',28,weight=700)
    f.rect(1070,390,490,500);f.text(1095,435,'Ultrasonic module',28,weight=700)
    for y,a,b,key in [(500,'S / GPIO48','TRIG','trig'),(605,'S / GPIO46','ECHO','echo'),(710,'3V3','VCC','v3'),(815,'G','GND','gnd')]:
        f.port(465,y,a,COLORS[key],'right');f.port(1070,y,b,COLORS[key],'left')
        f.wire([(465,y),(1070,y)],COLORS[key])
    f.rect(40,930,1520,145,'#eef5f5')
    f.text(65,973,'ECHO connects directly for this 3.3 V setup. No divider or external 5 V rail is used.',26,weight=700)
    f.text(65,1025,'Use a flat target in front of both transducers. Keep GPIO0 free for the BOOT listening button.',25)
    f.save()


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.out:OUT=args.out
    locations();overview('rgb');overview('ultrasonic');dht();three_wire_detail('servo');ultrasonic();three_wire_detail('rgb')
    review=ROOT/'release-assets/wiring-review';review.mkdir(parents=True,exist_ok=True)
    (review/'diagram-audit.json').write_text(json.dumps({'profile_pins':{'rgb':{'servo':14,'dht':3,'rgb':48},'ultrasonic':{'servo':14,'dht':3,'trig':48,'echo':46}},'figures':AUDIT},indent=2),encoding='utf8')
    print('Generated',len(AUDIT),'wiring figures. Profile ownership and text bounds checked.')
