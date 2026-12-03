from pathlib import Path
import html,base64,json
from PIL import Image
D=Path(__file__).resolve().parents[1]/'docs';S=D/'_static/screenshots';A=D/'_static/annotated';A.mkdir(exist_ok=True)
def annotate(src,name,items):
 w,h=Image.open(src).size
 encoded=base64.b64encode(src.read_bytes()).decode();mime='image/png'
 parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#d93232"/></marker></defs><image href="data:{mime};base64,{encoded}" width="{w}" height="{h}"/>']
 for number,(label,x,y,tx,ty) in enumerate(items,1):
  width=max(110,len(label)*11+38)
  parts += [f'<rect x="{x}" y="{y}" width="{width}" height="40" rx="7" fill="#fff" stroke="#d93232" stroke-width="3"/>',f'<text x="{x+12}" y="{y+27}" font-family="Arial,sans-serif" font-size="20" font-weight="700" fill="#b52222">{number}. {html.escape(label)}</text>',f'<path d="M{x+width/2} {y+40} L{tx} {ty}" stroke="white" stroke-width="8" fill="none"/>',f'<path d="M{x+width/2} {y+40} L{tx} {ty}" stroke="#d93232" stroke-width="4" fill="none" marker-end="url(#arrow)"/>']
 parts.append('</svg>');(A/name).write_text(''.join(parts),encoding='utf8')
annotate(S/'xiaozhi-home.png','xiaozhi-console.svg',[('Choose English',800,70,1008,34),('Open Console',865,420,772,530)])
annotate(S/'xiaozhi-login.png','xiaozhi-phone.svg',[('Select country code',80,160,497,253),('Enter your phone number',865,195,675,253)])
annotate(S/'xiaozhi-login.png','xiaozhi-sms.svg',[('Enter the image code yourself',35,245,580,307),('Request SMS',900,285,780,358),('Enter the SMS code',75,365,586,359)])
annotate(S/'xiaozhi-login.png','xiaozhi-login.svg',[('Read the terms',78,320,460,403),('Log in',890,410,635,461)])
# Hardware callouts are vector overlays; the approved original PNG pixels stay unchanged.
base=D/'_static/approved/kit3/ESP32S3CAM_Shield_实物参考修复.png'
annotate(base,'hardware-connect.svg',[('Use CH343 USB-C',55,1110,580,985),('RESET',45,780,380,850),('BOOT',695,725,632,850),('LCD2: BL38',670,32,515,187)])
annotate(D/'_static/approved/kit7/04_Audio_Display.png','audio-headers.svg',[('Microphone',15,125,150,350),('Amplifier',715,480,506,340),('Use LCD2 / BL38',650,1050,320,290)])
R=D/'_static/reference/xiaozhi'
if R.exists():
 annotate(R/'step-04.png','reference-profile.svg',[('Complete required fields',20,170,555,390),('Confirm your profile',770,565,555,545)])
 annotate(R/'step-08.png','reference-password.svg',[('Enter your own password',15,220,555,375),('Confirm it, then submit',775,555,735,505)])
 annotate(R/'step-16.png','reference-role.svg',[('Choose English',20,300,355,360),('Choose a voice',750,290,730,360),('Write the agent role',485,565,540,465)])
print('Created screenshot and hardware arrow overlays:',len(list(A.glob('*.svg'))))
