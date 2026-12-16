"""Maintain checked-in Sphinx catalogs. Translation requests are an authoring step only.

Usage: python tools/update_translations.py --translate
The normal documentation build never contacts a translation service.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import subprocess
import sys
import time

from babel.messages.catalog import Catalog
from babel.messages.pofile import read_po, write_po

ROOT = Path(__file__).resolve().parents[1]
POT = ROOT / 'docs/_build/gettext'
CACHE = ROOT / 'docs/_build/translation-cache.json'
LANGUAGES = {'ru': 'ru', 'pt_BR': 'pt'}
UI = ('Add Device', 'Open Source', 'Start Using', 'Console', 'Connect', 'Save',
      'Listening', 'Speaking', 'Standby', 'Activation', 'Wi-Fi Configuration',
      'Pause live view', 'Start live view', 'Save photo', 'Reconnect', 'Paused',
      'Download', 'Erase Flash', 'START', 'STOP', 'Add', 'Advanced', 'Wi-Fi Config')
TERMS = {
    'RGB strip': {'ru': 'RGB-лента', 'pt_BR': 'fita RGB'},
    'RGB LED strip': {'ru': 'светодиодная RGB-лента', 'pt_BR': 'fita de LEDs RGB'},
    'All-in-One Shield': {'ru': 'All-in-One Shield', 'pt_BR': 'All-in-One Shield'},
}
TECH = re.compile(r'\b(?:opendot|ESP32S3 CAM|ESP32-S3(?: CAM)?|ESP-IDF|Hi ESP|Add Device|AP Camera|GC0308|CH343|N16R8|GPIO\d+|COM\d+|3V3|GND|INMP441|MAX98357A|ST7789|SG90|DHT11|WS2812\w*|SCCB|PSRAM|RGB565|YUV422|MCP|BOOT|RESET|LCD[12]?|DIN|ECHO|TRIG|USB-C|USB-UART|Shield|XiaoZhi|Xiaozhi-8701)\b|\b\d+(?:[.×–:/−-]\d+)*(?:\s*(?:GHz|MHz|MB|mm|cm|ms|V|fps|µs))?\b')
LINK = re.compile(r'\[([^\]]+)\]\(([^)]+)\)|\{(ref|download)\}`([^`]+)`')
CODE = re.compile(r'`[^`]+`|https?://[^\s)<>`*]+')


def load_catalogs():
    return {p.stem: read_po(p.open('rb')) for p in POT.glob('*.pot')}


def is_code(source):
    return '\\build.cmd' in source or '\\flash.cmd' in source


def prepare(source, language, required):
    """Return a rendering closure; keep URLs, code, UI labels and numbers intact."""
    if source.startswith('<nav '):
        parts = re.split(r'(<[^>]*>)', source)
        renderers = []
        for part in parts:
            if part.startswith('<'):
                match = re.search(r'aria-label="([^"]+)"', part)
                if match:
                    label = match.group(1)
                    render = prepare(label, language, required)
                    renderers.append(lambda values, p=part, l=label, r=render: p.replace(l, html.escape(r(values), quote=True)))
                else:
                    renderers.append(lambda values, p=part: p)
            elif part.strip():
                before = part[:len(part)-len(part.lstrip())]
                after = part[len(part.rstrip()):]
                render = prepare(html.unescape(part.strip()), language, required)
                renderers.append(lambda values, b=before, a=after, r=render: b+html.escape(r(values), quote=False)+a)
            else:
                renderers.append(lambda values, p=part: p)
        return lambda values: ''.join(r(values) for r in renderers)
    if source.startswith('.. image::') or is_code(source):
        # Shell commands and their arguments must remain copyable byte for byte.
        return lambda values: source
    pieces = []

    def protect(value):
        token = f'XQZ{len(pieces):04d}ZQX'
        pieces.append(value if callable(value) else lambda values, v=value: v)
        return token

    def link(match):
        if match.group(1) is not None:
            label, target = match.group(1), match.group(2)
            render = prepare(label, language, required)
            return protect(lambda values: '['+render(values)+']('+target+')')
        role, body = match.group(3), match.group(4)
        if ' <' in body and body.endswith('>'):
            label, target = body.rsplit(' <', 1)
            render = prepare(label, language, required)
            return protect(lambda values: '{'+role+'}`'+render(values)+' <'+target+'`')
        return protect(match.group())

    text = LINK.sub(link, source)
    text = CODE.sub(lambda m: protect(m.group()), text)
    for term in sorted(TERMS, key=len, reverse=True):
        text = re.sub(r'\b'+re.escape(term)+r'\b', lambda m, t=term: protect(TERMS[t][language]), text, flags=re.I)
    for word in sorted(UI, key=len, reverse=True):
        text = text.replace('**'+word+'**', protect('**'+word+'**'))
    # Don't rematch digits inside placeholders.
    text = re.sub(r'XQZ\d{4}ZQX|'+TECH.pattern, lambda m: m.group() if m.group().startswith('XQZ') else protect(m.group()), text)
    if not re.search(r'[a-zA-Z]{2,}', re.sub(r'XQZ\d{4}ZQX', '', text)):
        translated = lambda values: text
    else:
        required.add(text)
        translated = lambda values: values[text]

    def render(values):
        result = translated(values)
        for i, value in enumerate(pieces):
            result = result.replace(f'XQZ{i:04d}ZQX', value(values))
        result = result.replace('\u200b', '')
        original = result
        def emphasis(match):
            before = ' ' if match.start() and original[match.start()-1].isalnum() else ''
            after = ' ' if match.end()<len(original) and original[match.end()].isalnum() else ''
            return before+'**'+match.group(1).strip()+'**'+after
        result = re.sub(r'\*\*([^*]+)\*\*', emphasis, result)
        return result
    return render


def translate_batch(language, items):
    import requests
    separator = '\n\nZXQBOUNDARYQXZ\n\n'
    query = separator.join(items)
    for attempt in range(5):
        try:
            response = requests.get('https://translate.googleapis.com/translate_a/single',
                params={'client': 'gtx', 'sl': 'en', 'tl': LANGUAGES[language], 'dt': 't', 'q': query},
                timeout=45)
            response.raise_for_status()
            translated = ''.join(row[0] or '' for row in response.json()[0])
            parts = re.split(r'\s*ZXQBOUNDARYQXZ\s*', translated)
            if len(parts) != len(items):
                if len(items) > 1:
                    result = {}
                    for item in items:
                        result.update(translate_batch(language, [item]))
                    return result
                raise ValueError('Translation boundary mismatch')
            result = {}
            for original, translated in zip(items, parts):
                expected = re.findall(r'XQZ\d{4}ZQX', original)
                found = re.findall(r'XQZ\d{4}ZQX', translated)
                if sorted(expected) != sorted(found):
                    if len(items) > 1:
                        result.update(translate_batch(language, [original]))
                        continue
                    sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z])', original)
                    if len(sentences) > 1:
                        values = [translate_batch(language, [sentence])[sentence] for sentence in sentences]
                        result[original] = ' '.join(values)
                        continue
                    clauses = original.split(', ')
                    if len(clauses) > 1:
                        values = [translate_batch(language, [clause])[clause] for clause in clauses]
                        result[original] = ', '.join(values)
                        continue
                    raise ValueError('Protected technical token changed: '+original[:80])
                translated = re.sub(r'\*\*\s+(.+?)\s+\*\*', r'**\1**', translated)
                result[original] = translated.strip()
            return result
        except Exception:
            if attempt == 4:
                raise
            time.sleep(1 + attempt)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--translate', action='store_true', help='Request missing draft translations during authoring')
    args = parser.parse_args()
    subprocess.run([sys.executable, '-m', 'sphinx', '-b', 'gettext', '-q', 'docs', str(POT)], cwd=ROOT, check=True)
    catalogs = load_catalogs()
    messages = {m.id for catalog in catalogs.values() for m in catalog if m.id}
    cache = json.loads(CACHE.read_text(encoding='utf8')) if CACHE.exists() else {}
    for language in LANGUAGES:
        required = set()
        renderers = {source: prepare(source, language, required) for source in sorted(messages)}
        values = cache.setdefault(language, {})
        missing = sorted(required-values.keys())
        print(f'{language}: {len(messages)} catalog entries; {len(missing)} missing translation segments', flush=True)
        if missing and not args.translate:
            raise SystemExit('Use --translate for an authoring update; committed catalogs need no network to build.')
        batches, batch, size = [], [], 0
        for text in missing:
            if batch and size+len(text) > 3300:
                batches.append(batch);batch=[];size=0
            batch.append(text);size+=len(text)+25
        if batch: batches.append(batch)
        with ThreadPoolExecutor(max_workers=4) as pool:
            jobs = [pool.submit(translate_batch, language, batch) for batch in batches]
            for i, job in enumerate(as_completed(jobs), 1):
                values.update(job.result())
                CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding='utf8')
                print(f'{language}: translated batch {i}/{len(jobs)}', flush=True)
        overrides_path = ROOT / 'tools/translation-overrides.json'
        overrides = json.loads(overrides_path.read_text(encoding='utf8')).get(language, {}) if overrides_path.exists() else {}
        for domain, template in catalogs.items():
            output = Catalog(locale=language, project='opendot ESP32-S3 CAM Kits',
                copyright_holder='opendot', msgid_bugs_address='',
                creation_date=datetime(2026,12,17,tzinfo=timezone.utc),
                revision_date=datetime(2026,12,17,tzinfo=timezone.utc))
            for message in template:
                if message.id:
                    translation = overrides.get(message.id, renderers[message.id](values))
                    output.add(message.id, translation, locations=message.locations)
            path = ROOT / f'docs/locales/{language}/LC_MESSAGES/{domain}.po'
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open('wb') as file:
                write_po(file, output, width=100, sort_output=True)
        print(f'{language}: wrote complete catalogs', flush=True)


if __name__ == '__main__':
    main()
