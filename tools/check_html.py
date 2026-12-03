"""Verify generated local page, image, download and anchor destinations."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
import sys
root=Path(sys.argv[1] if len(sys.argv)>1 else 'docs/_build/html').resolve()
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__();self.links=[];self.ids=set();self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        for key in ['href','src']:
            if key in a:self.links.append(a[key])
pages={p:Page(p.read_text(encoding='utf8')) for p in root.rglob('*.html')}
errors=[];checked=0
for p,page in pages.items():
    for link in page.links:
        u=urlparse(link)
        if u.scheme or u.netloc or not link or link.startswith('data:'):continue
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        if target.is_dir():target=target/'index.html'
        checked+=1
        if not target.exists():errors.append(f'{p.relative_to(root)}: missing {link}')
        elif u.fragment and target.suffix=='.html' and target in pages and unquote(u.fragment) not in pages[target].ids:
            errors.append(f'{p.relative_to(root)}: missing anchor {link}')
print(f'Checked {len(pages)} HTML pages and {checked} local destinations; {len(errors)} errors.')
for e in errors:print(e)
raise SystemExit(bool(errors))
