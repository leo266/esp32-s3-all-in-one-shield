"""Illustrated connection map, explicitly distinct from operating-system screenshots."""
from pathlib import Path
import base64
import html
import io
import qrcode

root=Path(__file__).resolve().parents[1]
out=root/'docs/_static/diagrams'
def qr(text):
    image=qrcode.make(text,box_size=6,border=3)
    buffer=io.BytesIO();image.save(buffer,format='PNG')
    return 'data:image/png;base64,'+base64.b64encode(buffer.getvalue()).decode()
photo=root/'docs/_static/approved/kit3/主图.png'
uri='data:image/png;base64,'+base64.b64encode(photo.read_bytes()).decode()
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="860" viewBox="0 0 1440 860">',
 '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#039dce"/></marker></defs>',
 '<rect width="1440" height="860" rx="20" fill="#edf5f8"/>']
def text(x,y,value,size=24,color='#173442',weight=400):
    parts.append(f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{html.escape(value)}</text>')
text(45,64,'opendot · 3-item AP Camera',34,weight=700)
text(45,104,'Connection guide: power the board → join its Wi-Fi → open the local page',23)
for x in [35,520,1005]:parts.append(f'<rect x="{x}" y="145" width="400" height="640" rx="18" fill="white" stroke="#c9dce6" stroke-width="2"/>')
for x in [455,940]:parts.append(f'<path d="M{x} 440H{x+43}" fill="none" stroke="#039dce" stroke-width="5" marker-end="url(#a)"/>')
text(60,198,'1  Power through USB',25,weight=700)
parts.append(f'<image href="{uri}" x="65" y="226" width="340" height="350"/>')
text(65,623,'Use CH343 USB-C.',23,weight=700)
text(65,663,'AP Camera firmware installed.',21)
text(65,701,'BOOT released; press RESET.',21)
text(545,198,'2  Join the camera Wi-Fi',25,weight=700)
text(550,255,'Network',18,color='#66818e')
text(550,294,'ESP32S3 CAM',31,weight=700)
text(550,345,'Password',18,color='#66818e')
text(550,384,'No password',31,weight=700)
parts.append(f'<image href="{qr("WIFI:T:nopass;S:ESP32S3 CAM;;")}" x="615" y="414" width="210" height="210"/>')
text(550,670,'Keep this network when your',20)
text(550,701,'device says “No Internet”.',20)
text(1030,198,'3  Open your browser',25,weight=700)
text(1035,258,'Enter in the address bar:',20)
text(1035,304,'http://192.168.4.1',28,weight=700)
parts.append(f'<image href="{qr("http://192.168.4.1")}" x="1100" y="350" width="210" height="210"/>')
text(1035,623,'The live picture starts.',23,weight=700)
text(1035,663,'Pause / resume / save photo.',20)
text(1035,701,'No router or account needed.',20)
text(45,826,'QR support varies by device. This figure is a connection map, not a Wi-Fi settings screenshot.',19,color='#587480')
parts.append('</svg>')
(out/'kit3-ap-connect.svg').write_text(''.join(parts),encoding='utf8')
print('Created kit3-ap-connect.svg with Wi-Fi and local-page QR codes.')
