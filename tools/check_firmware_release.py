"""Check that public factory downloads match their source-release metadata."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
release = json.loads((ROOT / 'firmware/releases/v1.7.0.json').read_text())
downloads = ROOT / 'docs/_static/downloads'
checksums = {
    line.split(None, 1)[1].strip(): line.split(None, 1)[0]
    for line in (downloads / 'SHA256SUMS.txt').read_text().splitlines()
    if line.strip()
}
expected = {'kit3': '1.4.0-apcam', 'kit4': '1.2.0',
            'kit7': '2.5.4-factory', 'kit11': '2.5.3-aiot11.5'}
assert {kit['kit']: kit['version'] for kit in release['kits']} == expected
for kit in release['kits']:
    data = (downloads / kit['binary']).read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    assert len(data) == kit['bytes'] and sha == kit['sha256']
    assert checksums[kit['binary']] == sha
    offset = 0x10000 if kit['kit'] in ('kit3', 'kit4') else 0x20000
    assert data[offset + 0x30:offset + 0x50].split(b'\0')[0].decode() == kit['version']
    assert all(byte == 255 for byte in data[0x9000:0xD000]), 'Private NVS in release'
    assert checksums[kit['source']] == kit['source_sha256']
    assert kit['source_url'].endswith('/' + kit['source']) and '/releases/download/' in kit['source_url']
    page = (ROOT / f'docs/kits/{kit["kit"]}/firmware.md').read_text(encoding='utf8')
    assert kit['source_url'] in page and kit['version'] in page
    print('RELEASE OK', kit['kit'], kit['version'])

assert (downloads / 'opendot-aiot11-rgb.bin').read_bytes() == (
    downloads / 'opendot-aiot11-project5.bin').read_bytes()
print('Verified four current applications, source references, blank settings and legacy Project 5 alias.')
