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
assert PINS == dict(SERVO_GPIO=14, AIOT_DHT_GPIO=3, AIOT_TRIG_GPIO=43, AIOT_ECHO_GPIO=46, AIOT_STRIP_GPIO=48)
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
    f=Figure('kit11-gpio-locations','Find the five peripheral GPIO connections','View with LCD headers at the top and the DC socket at the bottom.',height=1210)
    f.photo(BOARD,(0,0,1005,1565),490,165,543,845)
    scale=543/1005
    def p(x,y): return (round(490+x*scale,1),round(165+y*scale,1))
    targets={'dht':p(173,764),'echo':p(173,804),'servo':p(173,1042),'trig':p(703,360),'rgb':p(828,883)}
    cards=[('dht',35,300,'DHT11 DATA → GPIO3','Left GPIO bank, row 3, blue S pin.'),
           ('echo',35,510,'ECHO → divider → GPIO46','Left GPIO bank, row 46, blue S pin.'),
           ('servo',35,760,'SG90 signal → GPIO14','Left GPIO bank, row 14, blue S pin.'),
           ('trig',1105,245,'TRIG → TX0 / GPIO43','Mainboard TX socket: breakout required\nwhen covered by the installed board.'),
           ('rgb',1105,630,'RGB DIN ← GPIO48','Right GPIO bank, row 48, blue S pin.')]
    for key,x,y,title,desc in cards:
        f.rect(x,y,455,135,stroke=COLORS[key])
        f.text(x+18,y+38,title,27,weight=700,color=COLORS[key])
        f.text(x+18,y+76,desc,21)
        tx,ty=targets[key]
        if x<500:
            sy=y+110; elbow={'dht':505,'echo':530,'servo':550}[key]
            points=[(x+455,sy),(elbow,sy),(elbow,ty),(tx-16,ty)]
        else:
            points=[(x,y+108),(1070,y+108),(1070,ty),(tx+16,ty)]
        f.wire(points,COLORS[key],4)
        f.ring(tx,ty,COLORS[key])
    f.rect(35,1030,1525,135,'#eef5f5')
    f.text(60,1068,'Read the column labels before inserting any wire',27,weight=700)
    f.text(60,1110,'Left bank (left → right): G | 3V3 | S.     Right bank: S | 3V3 | G.',26)
    f.text(60,1145,'G = ground.  3V3 = 3.3 V.  S = GPIO signal.  TX0 / GPIO43 is NOT bottom UART TX17.',23,weight=700,color='#a21d2d')
    f.save()


def overview():
    f=Figure('kit11-wiring-overview','11-item kit: peripheral connection map','Signal map for the supplied AIoT11 firmware. Detailed power/terminal diagrams follow.',height=1210)
    f.rect(40,175,425,795)
    f.text(65,220,'ESP32-S3 + Shield',30,weight=700)
    f.text(65,260,'Keep LCD and audio connected.',23)
    rows=[('servo',300,'GPIO14','SG90 servo','SIGNAL',190,(390,875,230,155)),
          ('dht',480,'GPIO3','DHT11','DATA / OUT',370,(650,900,245,110)),
          ('trig',680,'TX0 / GPIO43','HC-SR04','TRIG',560,(930,880,280,155)),
          ('echo',735,'GPIO46','HC-SR04','ECHO',None,None),
          ('rgb',900,'GPIO48','8-pixel RGB strip','DIN',810,(55,1110,1140,88))]
    # Pair the module signal with the controller on exactly the same horizontal line.
    for key,y,gpio,title,terminal,top,crop in rows:
        if top is not None:
            height=190 if key=='trig' else 150
            f.rect(1070,top,490,height)
            f.text(1095,top+37,title,28,weight=700)
            f.photo(PRODUCT,crop,1335,top+45,195,height-55)
        f.port(465,y,gpio,COLORS[key],'right')
        f.port(1070,y,terminal,COLORS[key],'left')
        if key=='echo':
            f.wire([(465,y),(650,y)],COLORS[key]);f.wire([(905,y),(1070,y)],COLORS[key])
            f.rect(650,700,255,75,'#eefafa',COLORS[key],9)
            f.text(777,730,'1 kΩ / 2 kΩ divider',23,anchor='middle',weight=700)
            f.text(777,758,'Never connect ECHO directly',18,anchor='middle')
        else:f.wire([(465,y),(1070,y)],COLORS[key])
    f.text(65,950,'CH343 USB-C powers the board.',23)
    f.rect(40,1000,1520,165,'#eef5f5')
    f.text(65,1040,'Power connections are just as important as the GPIO wires',28,weight=700)
    f.text(65,1082,'Shield 3.3 V → DHT11 VCC.     External regulated 5 V → servo V+, HC-SR04 VCC and strip 5V.',25)
    f.text(65,1123,'Join every module GND, external supply − and ESP32 GND. Use level shifting for the 5 V strip when needed.',24)
    f.text(65,1152,'The module pictures identify the parts; terminal positions in this map are symbolic.',21,color='#48616a')
    f.save()


def detail_header(name,title,subtitle,key,crop,board_crop,highlight):
    f=Figure(name,title,subtitle,height=1120)
    f.rect(40,140,735,210)
    f.photo(BOARD,board_crop,60,155,330,180,highlight)
    f.text(415,195,'Find this connection',26,weight=700)
    for i,line in enumerate({'servo':['Left GPIO bank','Row 14: blue S pin','G is the black column.'],
                              'dht':['Left GPIO bank, row 3','S = DATA, 3V3 = VCC','G = GND'],
                              'echo':['TX0 / GPIO43: TRIG','Left row 46 S: ECHO','Use a mainboard breakout.'],
                              'rgb':['Right GPIO bank','Row 48: blue S pin','Use DIN, not DOUT.']}[key]):
        f.text(415,236+i*32,line,23,color=COLORS[key] if i==0 else INK)
    f.rect(805,140,755,210)
    f.photo(PRODUCT,crop,825,155,330,175)
    f.text(1175,202,'Read the module labels',24,weight=700)
    f.text(1175,245,'Use separate jumper wires.\nPhysical pin order can vary.',22)
    return f


def common_power(f,module,right_vcc_y=920):
    # Common GND lies above the external +5 V wire, avoiding ambiguous crossings.
    f.rect(40,775,425,205,'#fff5f5',COLORS['v5'])
    f.text(65,818,'External regulated 5 V',27,weight=700,color=COLORS['v5'])
    f.port(465,855,'− / GND',COLORS['gnd'],'right')
    f.port(465,920,'+5 V',COLORS['v5'],'right')
    f.port(465,720,'ESP32 GND',COLORS['gnd'],'right')
    f.port(1070,720,'GND',COLORS['gnd'],'left')
    f.port(1070,right_vcc_y,'VCC / +5V' if module!='servo' else 'V+ / power',COLORS['v5'],'left')
    f.wire([(465,720),(1070,720)],COLORS['gnd'])
    f.wire([(465,855),(600,855),(600,720)],COLORS['gnd'])
    f.dot(600,720,COLORS['gnd'])
    f.wire([(465,920),(1070,right_vcc_y)],COLORS['v5'])
    f.text(900 if module=='hc' else 750,695,'COMMON GROUND',23,anchor='middle',weight=700,color=COLORS['gnd'])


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
    f.text(65,1030,'After wiring: use the factory AIoT11 program and ask for room temperature and humidity.',24)
    f.save()


def servo():
    f=detail_header('kit11-wire-servo','SG90 servo: signal to GPIO14, power from external 5 V','The Shield side row provides 3.3 V. Split the servo power leads away from that row.','servo',(390,875,230,155),(60,955,265,160),[(173,1042,COLORS['servo']),(90,1042,COLORS['gnd'])])
    f.rect(40,390,425,360);f.text(65,433,'ESP32-S3 / Shield',28,weight=700)
    f.rect(1070,390,490,590);f.text(1095,433,'SG90 servo',28,weight=700)
    f.port(465,500,'S / GPIO14',COLORS['servo'],'right');f.port(1070,500,'SIGNAL',COLORS['servo'],'left')
    f.wire([(465,500),(1070,500)],COLORS['servo'])
    f.text(765,475,'PWM SIGNAL',23,anchor='middle',weight=700,color=COLORS['servo'])
    f.text(1095,565,'Typical leads: signal orange/yellow,\npower red, ground brown/black.\nVerify your servo before wiring.',23)
    common_power(f,'servo')
    f.text(65,1030,'Never plug all three servo wires onto S / 3V3 / G. Only the signal goes to S14; power uses external 5 V.',25,weight=700,color='#a21d2d')
    f.text(65,1073,'Start unloaded. Test 60°, 90° and 120° before attaching a mechanism.',25)
    f.save()


def ultrasonic():
    f=detail_header('kit11-wire-ultrasonic','HC-SR04: TRIG to GPIO43, divided ECHO to GPIO46','A 5 V ECHO output must pass through the resistor divider shown below.','echo',(938,888,260,125),(620,290,230,160),[(703,360,COLORS['trig'])])
    f.rect(40,390,425,360);f.text(65,432,'ESP32-S3 / Shield',28,weight=700)
    f.rect(1070,390,490,590);f.text(1095,432,'HC-SR04',28,weight=700)
    f.port(465,490,'TX0 / GPIO43',COLORS['trig'],'right');f.port(1070,490,'TRIG',COLORS['trig'],'left')
    f.wire([(465,490),(1070,490)],COLORS['trig'])
    f.port(465,580,'S / GPIO46',COLORS['echo'],'right');f.port(1070,580,'ECHO (5 V)',COLORS['echo'],'left')
    f.wire([(465,580),(1070,580)],COLORS['echo'])
    f.marks.append(f'<rect x="875" y="563" width="90" height="34" fill="white" stroke="{COLORS["echo"]}" stroke-width="3"/>');f.text(920,548,'1 kΩ',24,anchor='middle',weight=700)
    f.wire([(745,580),(745,720)],COLORS['gnd'])
    f.marks.append(f'<rect x="730" y="625" width="30" height="55" fill="white" stroke="{COLORS["gnd"]}" stroke-width="3"/>');f.text(795,660,'2 kΩ',24,weight=700)
    f.dot(745,580,COLORS['echo']);f.dot(745,720,COLORS['gnd'])
    f.text(605,550,'≈3.33 V junction',23,anchor='middle',color=COLORS['echo'],weight=700)
    common_power(f,'hc')
    f.text(65,1025,'ECHO → 1 kΩ → junction → GPIO46. Junction → 2 kΩ → common GND.',26,weight=700)
    f.text(65,1070,'Use a TX0 pass-through breakout if the mainboard covers the socket. Do not use the bottom UART TX17.',25,color='#a21d2d',weight=700)
    f.save()


def rgb():
    f=detail_header('kit11-wire-rgb','8-pixel RGB strip: DIN from GPIO48, external 5 V','Use the strip input end marked DIN. The drawing includes a 3.3 V → 5 V data buffer.','rgb',(55,1110,1140,88),(730,785,250,185),[(828,883,COLORS['rgb'])])
    f.rect(40,390,425,360);f.text(65,432,'ESP32-S3 / Shield',28,weight=700)
    f.rect(1070,390,490,590);f.text(1095,432,'8-pixel WS2812 strip',28,weight=700)
    f.port(465,500,'S / GPIO48',COLORS['rgb'],'right');f.port(1070,500,'DIN',COLORS['rgb'],'left')
    f.wire([(465,500),(650,500)],COLORS['rgb']);f.wire([(905,500),(1070,500)],COLORS['rgb'])
    f.rect(650,450,255,135,'#f4efff',COLORS['rgb'],10)
    f.text(777,483,'3.3 V → 5 V buffer',23,anchor='middle',weight=700)
    f.text(670,525,'IN',23,weight=700);f.text(885,525,'OUT',23,anchor='end',weight=700)
    f.text(777,565,'VCC = +5 V; GND = common',18,anchor='middle')
    f.text(660,620,'For AHCT125: enable the used gate\n(/OE low). Follow its board pinout.',22)
    common_power(f,'rgb')
    f.text(1095,580,'Eight pixels, indices 0–7.\nOnboard RGB mirrors pixel 0.\nGPIO21 remains the LCD reset.',23)
    f.text(65,1025,'Buffer VCC → external +5 V; buffer GND → common ground. The block shows signal roles, not IC pin order.',24)
    f.text(65,1065,'Only omit the buffer if the particular 5 V strip reliably accepts 3.3 V data. Never feed 5 V back into GPIO48.',24,color='#a21d2d',weight=700)
    f.save()


if __name__=='__main__':
    locations();overview();dht();servo();ultrasonic();rgb()
    review=ROOT/'release-assets/wiring-review';review.mkdir(parents=True,exist_ok=True)
    (review/'diagram-audit.json').write_text(json.dumps({'pins':PINS,'figures':AUDIT},indent=2),encoding='utf8')
    print('Generated',len(AUDIT),'wiring figures; GPIO labels match config.h and text stays within each canvas.')
