"""Reject missing translations, damaged code/downloads and incomplete editions."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re

from babel.messages.pofile import read_po

ROOT = Path(__file__).resolve().parents[1]


class Article(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links=[]; self.ids=set(); self.language=''; self.h1=[]
        self.in_h1=False; self.code_depth=0; self.broken_emphasis=False; self.text=[]; self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if tag in ('pre','code','script','style'):self.code_depth+=1
        if tag=='html': self.language=attrs.get('lang','')
        if 'href' in attrs: self.links.append(attrs['href'])
        if 'id' in attrs: self.ids.add(attrs['id'])
        if tag=='h1': self.in_h1=True

    def handle_endtag(self, tag):
        if tag=='h1': self.in_h1=False
        if tag in ('pre','code','script','style'):self.code_depth=max(0,self.code_depth-1)

    def handle_data(self, text):
        self.text.append(text)
        if self.in_h1: self.h1.append(text)
        if not self.code_depth and '**' in text:self.broken_emphasis=True


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--html',type=Path)
    args=parser.parse_args()
    count=0;errors=[]
    templates={p.stem:{m.id for m in read_po(p.open('rb')) if m.id}
               for p in (ROOT/'docs/_build/gettext').glob('*.pot')}
    for language in ('ru','pt_BR'):
        for domain,required in templates.items():
            path=ROOT/f'docs/locales/{language}/LC_MESSAGES/{domain}.po'
            if not path.is_file():errors.append(f'Missing catalog: {path}');continue
            available={m.id for m in read_po(path.open('rb')) if m.id}
            for missing in sorted(required-available):
                errors.append(f'{language}: new source text needs translation: {missing[:100]}')
        for path in (ROOT/f'docs/locales/{language}/LC_MESSAGES').glob('*.po'):
            catalog=read_po(path.open('rb'))
            for message in catalog:
                if not message.id: continue
                count+=1
                if not message.string or 'fuzzy' in message.flags:
                    errors.append(f'{language}: missing translation: {message.id[:80]}')
                if 'XQZ' in message.string or 'ZXQBOUNDARY' in message.string:
                    errors.append(f'{language}: unresolved translation token')
                if 'Hi ESP' in message.id and 'Hi ESP' not in message.string:
                    errors.append(f'{language}: changed firmware wake phrase')
                if re.findall(r'GPIO\d+|COM\d+',message.id)!=re.findall(r'GPIO\d+|COM\d+',message.string):
                    # Translation may reorder prose; the same identifiers must still occur.
                    if sorted(re.findall(r'GPIO\d+|COM\d+',message.id))!=sorted(re.findall(r'GPIO\d+|COM\d+',message.string)):
                        errors.append(f'{language}: changed GPIO/COM identifier: {message.id[:80]}')
                for pattern in (r'https?://[^\s)<>`*]+',r'<([^>]+)>',r'`[^`]+`'):
                    if pattern==r'<([^>]+)>':
                        if message.id.startswith('<nav '): continue
                    if pattern==r'`[^`]+`':
                        # Roles have translated link titles; literal code stays unchanged.
                        source=re.sub(r'\{(?:ref|download)\}`[^`]+`','',message.id)
                        target=re.sub(r'\{(?:ref|download)\}`[^`]+`','',message.string)
                    else:source,target=message.id,message.string
                    left=re.findall(pattern,source);right=re.findall(pattern,target)
                    if pattern.startswith('https?'):
                        left=[url.rstrip('.,;') for url in left];right=[url.rstrip('.,;') for url in right]
                    if sorted(left)!=sorted(right):
                        errors.append(f'{language}: changed technical reference: {message.id[:100]}')
    print(f'Checked {count} translated catalog entries.',flush=True)
    if args.html:
        sources=[p.relative_to(ROOT/'docs').with_suffix('.html') for p in (ROOT/'docs').rglob('*.md') if '_build' not in p.parts and 'locales' not in p.parts]
        for language,route in (('en',''),('ru','ru'),('pt-BR','pt')):
            for source in sources:
                path=args.html/route/source
                if not path.is_file():errors.append(f'Missing {route}/{source}');continue
                text=path.read_text(encoding='utf8'); page=Article(text)
                if page.language.lower()!=language.lower(): errors.append(f'Wrong HTML language: {path}')
                if page.broken_emphasis:errors.append(f'Unrendered translation markup: {path}')
                if 'kit-languages__buttons' not in text: errors.append(f'Missing language buttons: {path}')
                heading=''.join(page.h1)
                if language=='ru' and not re.search('[А-Яа-я]',heading): errors.append(f'Untranslated Russian heading: {source}')
                if language=='pt-BR' and heading.startswith('Step '): errors.append(f'Untranslated Portuguese heading: {source}')
            for kit in ('kit7','kit11'):
                path=args.html/route/f'kits/{kit}/functions.html'
                text=path.read_text(encoding='utf8'); page=Article(text)
                if not all(f'{kit}-setup-step{i}' in page.ids for i in range(1,11)):
                    errors.append(f'Missing activation flow anchors: {path}')
                if f'id="{kit}-setup-flow"' not in text or text.count('class="setup-flow__step"')!=9:
                    errors.append(f'Missing rendered setup flow: {path}')
                role={'en':'Answer in English.','ru':'Отвечай на русском языке','pt-BR':'Responda em português'}[language]
                if role not in ''.join(page.text):errors.append(f'Missing rendered agent role: {path}')
        print(f'Checked {len(sources)} complete tutorial pages per language.',flush=True)
    for error in errors:print(error)
    raise SystemExit(bool(errors))


if __name__=='__main__':main()
