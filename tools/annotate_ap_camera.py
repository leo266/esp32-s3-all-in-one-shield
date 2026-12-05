"""Annotate real AP Camera UI captures without intersecting label cards."""
from pathlib import Path
from callouts import annotate,save_audit
root=Path(__file__).resolve().parents[1]
S=root/'docs/_static/screenshots'
annotate(S/'ap-camera-live.jpg','ap-camera-live.svg',[
    ('Live connection',1050,130,980,246,23),
    ('Real camera picture',1050,450,840,540,23),
    ('Increasing frame count',1050,860,690,1027,23)],canvas_size=(1450,1110))
annotate(S/'ap-camera-pause.jpg','ap-camera-pause.svg',[
    ('Pause / Start live view',20,185,170,25,21,[(10,160),(10,5),(170,5)]),
    ('Read the paused message',600,185,460,88,21)],canvas_size=(1015,265))
annotate(S/'ap-camera-photo.jpg','ap-camera-photo.svg',[
    ('Save a fresh JPEG',20,185,307,38,21,[(10,160),(10,12),(307,12)]),
    ('Check browser Downloads',600,185,700,88,21)],canvas_size=(1015,265))
annotate(S/'ap-camera-controls.jpg','ap-camera-reconnect.svg',[
    ('Reconnect restarts live view',330,185,440,38,21,[(1005,165),(1005,38)])],canvas_size=(1015,265))
save_audit()
