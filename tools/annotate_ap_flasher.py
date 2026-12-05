from pathlib import Path
from callouts import annotate,save_audit
root=Path(__file__).resolve().parents[1];S=root/'docs/_static/screenshots'
annotate(S/'opendot-kit3.png','opendot-firmware-kit3.svg',[
    ('Device: 3-item kit',20,430,330,222,18),
    ('Wi-Fi AP Camera',440,430,750,222,18),
    ('Version: 1.0.0-apcam',900,430,1050,222,18)],canvas_size=(1242,520))
annotate(S/'opendot-confirm-kit3.png','opendot-confirm-kit3.svg',[
    ('Check the AP Camera release\nand hardware notes',730,50,600,108,17),
    ('Read, then tick\nthe acknowledgment',730,270,38,452,17,[(710,470),(15,470),(15,452)]),
    ('Install the selected firmware',730,425,665,510,17)],canvas_size=(1080,559))
annotate(S/'opendot-progress-kit3.png','opendot-progress-kit3.svg',[
    ('Actual transfer: keep USB connected',250,120,630,39,18)],canvas_size=(1049,190))
annotate(S/'opendot-success-kit3.png','opendot-success-kit3.svg',[
    ('AP Camera / matched version',20,565,600,73,18,[(10,540),(10,73)]),
    ('Write verified and complete',740,565,800,494,18)],canvas_size=(1242,640))
if (S/'esp-tool-kit3.png').exists():
    annotate(S/'esp-tool-kit3.png','esp-tool-kit3.svg',[
        ('Check this file row',470,40,24,113,17,[(445,85),(24,85)]),
        ('opendot-ap-camera.bin',470,115,260,113,17),
        ('Merged image: 0x0',470,210,358,113,17),
        ('Keep DoNotChgBin',470,310,190,328,17,[(445,295),(190,295)]),
        ('Select your actual COM\n460800 baud',470,480,345,630,17),
        ('START; wait for FINISH',470,610,65,650,17,[(445,705),(65,705)])],canvas_size=(870,730))
if (S/'esp-tool-ap-finish.png').exists():
    annotate(S/'esp-tool-ap-finish.png','esp-tool-ap-finish.svg',[
        ('FINISH: AP Camera written',120,20,70,45,17)],canvas_size=(485,110))
save_audit()
