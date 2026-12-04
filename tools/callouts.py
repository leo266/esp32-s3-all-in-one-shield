"""Draw editable SVG callouts without crossing a text card."""
from pathlib import Path
import base64
import heapq
import html
import json
import math
from PIL import Image, ImageFont

OUT = Path(__file__).resolve().parents[1] / 'docs/_static/annotated'
FONT = next((p for p in [Path('C:/Windows/Fonts/arialbd.ttf'), Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')] if p.exists()), None)
AUDITS = []

def enters(a, b, rect):
    """Whether a segment enters the open interior of a rectangle."""
    x, y, w, h = rect
    lower, upper = 0.0, 1.0
    for start, delta, lo, hi in [(a[0], b[0]-a[0], x+0.01, x+w-0.01), (a[1], b[1]-a[1], y+0.01, y+h-0.01)]:
        if abs(delta) < 1e-9:
            if not lo < start < hi:
                return False
        else:
            t1, t2 = sorted(((lo-start)/delta, (hi-start)/delta))
            lower, upper = max(lower, t1), min(upper, t2)
            if lower >= upper:
                return False
    return upper > 0 and lower < 1

def route(start, target, boxes):
    expanded = [(x-9, y-9, w+18, h+18) for x,y,w,h in boxes]
    nodes = [start, target]
    for x,y,w,h in expanded:
        nodes += [(x,y), (x+w,y), (x,y+h), (x+w,y+h)]
    best = {0: (0.0, [0])}
    queue = [(0.0, 0)]
    while queue:
        distance, i = heapq.heappop(queue)
        if distance > best[i][0]:
            continue
        if i == 1:
            return [nodes[k] for k in best[i][1]]
        for j, point in enumerate(nodes):
            if j == i or any(enters(nodes[i], point, r) for r in expanded):
                continue
            trial = distance + math.dist(nodes[i], point)
            if trial < best.get(j, (math.inf, []))[0]:
                best[j] = trial, best[i][1] + [j]
                heapq.heappush(queue, (trial, j))
    raise ValueError('No arrow route avoids the label cards')

def annotate(src, name, items, canvas_size=None):
    with Image.open(src) as im:
        iw,ih = im.size
        mime = Image.MIME.get(im.format, 'image/png')
    w,h = canvas_size or (iw,ih)
    assert w >= iw and h >= ih, 'A callout canvas may extend, but must not crop the source'
    cards = []
    for number, item in enumerate(items,1):
        label,x,y,tx,ty,*extra = item
        size = extra[0] if extra else 18
        font = ImageFont.truetype(str(FONT),size) if FONT else ImageFont.load_default()
        lines = label.split('\n')
        width = max(font.getlength(f'{number}. '+lines[0]), *(font.getlength(s) for s in lines[1:]))+26 if len(lines)>1 else font.getlength(f'{number}. {label}')+26
        height = len(lines)*(size+4)+16
        if x+width > w-5:
            x = w-width-5
        if y+height > h-5:
            y = h-height-5
        cards.append({'label':label,'box':(x,y,width,height),'target':(tx,ty),'size':size,'number':number,'via':extra[1] if len(extra)>1 else []})
    boxes = [c['box'] for c in cards]
    paths = []
    for c in cards:
        x,y,bw,bh = c['box']; tx,ty = c['target']; cx,cy = x+bw/2,y+bh/2
        dx,dy=tx-cx,ty-cy
        if abs(dx)/(bw/2) > abs(dy)/(bh/2):
            t=(bw/2)/abs(dx); start=(cx+math.copysign(bw/2+10,dx),cy+dy*t)
        else:
            t=(bh/2)/abs(dy); start=(cx+dx*t,cy+math.copysign(bh/2+10,dy))
        if any(x0 <= tx <= x0+w0 and y0 <= ty <= y0+h0 for x0,y0,w0,h0 in boxes):
            raise ValueError(f'{name}: target is inside a label card')
        points=[start]
        for point in [*c['via'],c['target']]:
            points.extend(route(points[-1],point,boxes)[1:])
        for a,b in zip(points,points[1:]):
            assert not any(enters(a,b,r) for r in boxes), (name,a,b)
        paths.append(points)
    encoded=base64.b64encode(src.read_bytes()).decode()
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#cf2929"/></marker></defs><rect width="{w}" height="{h}" fill="white"/><image href="data:{mime};base64,{encoded}" width="{iw}" height="{ih}"/>','<g id="arrows">']
    for points in paths:
        d='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in points)
        parts += [f'<path d="{d}" stroke="white" stroke-width="7" stroke-linejoin="round" fill="none"/>',f'<path d="{d}" stroke="#cf2929" stroke-width="3.5" stroke-linejoin="round" fill="none" marker-end="url(#arrow)"/>']
    parts += ['</g><g id="labels">']
    for c in cards:
        x,y,bw,bh=c['box']; size=c['size']
        parts += [f'<rect x="{x:.2f}" y="{y:.2f}" width="{bw:.2f}" height="{bh:.2f}" rx="7" fill="white" stroke="#cf2929" stroke-width="2"/>']
        for i,line in enumerate(c['label'].split('\n')):
            prefix=str(c['number'])+'. ' if i==0 else ''
            parts += [f'<text x="{x+13:.2f}" y="{y+size+7+i*(size+4):.2f}" font-family="Arial,DejaVu Sans,sans-serif" font-size="{size}" font-weight="600" fill="#b52222">{html.escape(prefix+line)}</text>']
    parts += ['</g></svg>']
    OUT.mkdir(exist_ok=True,parents=True)
    (OUT/name).write_text(''.join(parts),encoding='utf8')
    AUDITS.append({'file':name,'boxes':boxes,'paths':paths,'targets':[c['target'] for c in cards]})

def save_audit():
    p=Path(__file__).resolve().parents[1]/'release-assets/annotation-review'
    p.mkdir(parents=True,exist_ok=True)
    (p/'routes.json').write_text(json.dumps(AUDITS,indent=2),encoding='utf8')
    print(f'Checked {sum(len(a["paths"]) for a in AUDITS)} arrows in {len(AUDITS)} SVGs: no text-card crossings.')
