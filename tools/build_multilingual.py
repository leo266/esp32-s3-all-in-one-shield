"""Build complete English, Russian and Portuguese editions with shared assets."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit, urlunsplit, quote
import os
import zipfile

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = (('en', ''), ('ru', 'ru'), ('pt_BR', 'pt'))


def run(*args):
    subprocess.run([sys.executable, *map(str, args)], cwd=ROOT, check=True)


def share_assets(output, localized):
    """Keep language-specific search scripts; share byte-identical static resources."""
    replacements = {}
    for folder in ('_images', '_downloads', '_static'):
        directory = localized / folder
        if not directory.exists():
            continue
        for file in directory.rglob('*'):
            if not file.is_file():
                continue
            target = output / file.relative_to(localized)
            if target.is_file() and file.read_bytes() == target.read_bytes():
                replacements[file.resolve()] = target
    for page in localized.rglob('*.html'):
        def replace(match):
            url = urlsplit(html_unescape(match.group(2)))
            if url.scheme or url.netloc or not url.path:
                return match.group()
            target = (page.parent / unquote(url.path)).resolve()
            if target not in replacements:
                return match.group()
            path = Path(os.path.relpath(replacements[target], page.parent)).as_posix()
            path = quote(path, safe='/._-')
            return match.group(1) + urlunsplit(('', '', path, url.query, url.fragment)) + match.group(3)
        text = page.read_text(encoding='utf8')
        text = re.sub(r'((?:href|src)=")([^"]+)(")', replace, text)
        page.write_text(text, encoding='utf8')
    # A local search runtime may request some static JS by URL_ROOT; keep those.
    for file in replacements:
        relative = file.relative_to(localized)
        if relative.parts[0] == '_static' and len(relative.parts) == 2:
            continue
        file.unlink()
    for folder in ('_images', '_downloads', '_static'):
        directory = localized / folder
        if directory.exists():
            for child in sorted(directory.rglob('*'), reverse=True):
                if child.is_dir() and not any(child.iterdir()):
                    child.rmdir()
            if not any(directory.iterdir()):
                directory.rmdir()


def html_unescape(value):
    from html import unescape
    return unescape(value)


def archive(output, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, 'w', zipfile.ZIP_DEFLATED) as result:
        for file in sorted(output.rglob('*')):
            if file.is_file() and '.doctrees' not in file.parts:
                result.write(file, file.relative_to(output))
    print(f'Wrote three-language HTML archive: {destination}', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'docs/_build/html')
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--archive-only', action='store_true')
    args = parser.parse_args()
    output = args.output.resolve()
    if not args.archive_only:
        run('-m', 'sphinx', '-b', 'gettext', '-q', ROOT/'docs', ROOT/'docs/_build/gettext')
        run('tools/check_translations.py')
        for language, route in EDITIONS:
            destination = output / route
            print(f'Building {language}: {destination}', flush=True)
            run('-m', 'sphinx', '-b', 'html', '-E', '-n', '-W', '--keep-going',
                '-D', 'language='+language, '-d', ROOT/'docs/_build/doctrees'/language,
                ROOT/'docs', destination)
            if route:
                share_assets(output, destination)
        run('tools/check_translations.py', '--html', output)
        run('tools/check_html.py', output)
    if args.archive:
        archive(output, args.archive)


if __name__ == '__main__':
    main()
