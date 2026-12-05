from pathlib import Path
from callouts import annotate, save_audit
D=Path(__file__).resolve().parents[1]/'docs';S=D/'_static/screenshots';A=D/'_static/annotated';A.mkdir(exist_ok=True)
annotate(S/'xiaozhi-home.png','xiaozhi-console.svg',[('Choose English',800,70,1048,34),('Open Console',865,420,838,530)])
annotate(S/'xiaozhi-login.png','xiaozhi-phone.svg',[('Select country code',80,160,446,253),('Enter your phone number',865,195,835,253)])
annotate(S/'xiaozhi-login.png','xiaozhi-sms.svg',[('Enter the image code yourself',35,245,446,307),('Request SMS',900,285,835,358),('Enter the SMS code',75,365,446,359)])
annotate(S/'xiaozhi-login.png','xiaozhi-login.svg',[('Read the terms',78,320,447,403),('Log in',890,410,835,461)])
# Hardware callouts are vector overlays; the approved original PNG pixels stay unchanged.
base=D/'_static/approved/kit3/ESP32S3CAM_Shield_实物参考修复.png'
annotate(base,'hardware-connect.svg',[('Use CH343 USB-C',55,1110,580,985),('RESET',45,780,380,850),('BOOT',695,725,632,850),('LCD2: BL38',670,32,364,187)])
annotate(D/'_static/approved/kit7/04_Audio_Display.png','audio-headers.svg',[('Microphone',20,188,150,350),('Amplifier',665,188,506,340),('Use LCD2 / BL38',245,188,241,304)])
R=D/'_static/reference/xiaozhi'
if R.exists():
 annotate(R/'step-04.png','reference-profile.svg',[('Required fields',20,350,280,390,16),('Confirm',900,525,835,545,16)])
 annotate(R/'step-08.png','reference-password.svg',[('Your own password',20,350,327,375,16),('Repeat password',20,430,327,453,16),('Confirm',865,485,785,505,16)])
 annotate(R/'step-16.png','reference-role.svg',[('Choose\nEnglish',8,330,158,360,14),('Choose\na voice',965,330,925,360,14),('Write the\nagent role',950,445,925,478,14)])
if (S/'esp-tool-chip.png').exists():
 annotate(S/'esp-tool-chip.png','esp-tool-chip.svg',[
  ('ChipType: ESP32-S3',280,10,202,56,17),
  ('WorkMode: Develop',280,88,202,96,17),
  ('LoadMode: UART',280,165,202,138,17)],canvas_size=(650,240))
 for n,file in [(4,'camera-live-preview.bin'),(7,'xiaozhi-peripheral-control.bin')]:
  annotate(S/f'esp-tool-kit{n}.png',f'esp-tool-kit{n}.svg',[
   ('Check this file row',470,40,24,108,17,[(445,85),(24,85)]),
   (file.replace('-peripheral-','-\nperipheral-'),470,115,280,113,17),
   ('Merged image: 0x0',470,210,390,113,17),
   ('Keep DoNotChgBin',470,310,190,322,17,[(445,295),(190,295)]),
   ('Choose your actual COM\n460800 baud',470,480,414,630,17),
   ('START; wait for FINISH',470,610,39,657,17,[(445,705),(39,705)])],canvas_size=(870,720))
 for n,tx in [(3,150),(4,420),(7,690),(11,960)]:
  if (S/'opendot-device.png').exists():
   annotate(S/'opendot-device.png',f'opendot-device-kit{n}.svg',[
    (f'Choose the {n}-item package',360,500,tx,438,20)],canvas_size=(1121,570))
  # Kit 3 has AP Camera-specific captures and its own annotation generator.
  if n not in (3,11) and (S/f'opendot-kit{n}.png').exists():
   label={4:'Camera live preview',7:'XiaoZhi voice & vision'}.get(n,'Hardware starter')
   version={4:'1.0.0',7:'2.5.3'}.get(n,'No firmware')
   annotate(S/f'opendot-kit{n}.png',f'opendot-firmware-kit{n}.svg',[
    (f'Device: {n}-item kit',20,440,220,244,18),
    (label,440,440,640,244,18),
    (f'Version: {version}',920,440,1020,244,18)],canvas_size=(1242,540))
 if (S/'opendot-actions.png').exists():
  annotate(S/'opendot-actions.png','opendot-actions.svg',[
   ('Start at 460800',470,350,690,125,18,[(720,320),(720,125)]),
   ('Erase Flash removes settings',880,350,755,116,18,[(1230,325),(1230,78),(755,78)]),
   ('Connect your CH343 port first',20,435,310,220,18,[(10,315),(10,220)]),
   ('Then Flash → review → Install',880,435,930,220,18,[(1230,410),(1230,220)])],canvas_size=(1242,520))
 if (S/'opendot-no-port.png').exists():
  annotate(S/'opendot-no-port.png','opendot-no-port.svg',[
   ('No compatible port listed:\ncheck cable, CH343 and driver',490,125,330,217,17),
   ('Cancel, fix USB, then retry',490,350,366,412,17)],canvas_size=(900,485))
save_audit()
print('Created screenshot and hardware arrow overlays:',len(list(A.glob('*.svg'))))
