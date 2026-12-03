# ESP32-S3 All-in-One Shield · four kit tutorials

English Sphinx / Read the Docs documentation for the 3-, 4-, 7- and 11-item ESP32-S3 N16R8 + GC0308 kits. The front page has four clickable product-image cards; each kit includes complete Shield and mainboard manuals and its own application lesson.

## Local build

```text
python -m pip install -r docs/requirements.txt
python -m sphinx -b html -n -W --keep-going docs docs/_build/html
```

Open `docs/_build/html/index.html`. Downloadable firmware and source are listed in `docs/downloads.md` with SHA-256 hashes.

## Publish on Read the Docs

1. Sign into https://app.readthedocs.org/ using your own account.
2. Add/import this public repository: https://github.com/leo266/esp32-s3-all-in-one-shield . Use the public HTTPS Git URL and branch `main`.
3. Suggested project slug: `esp32-s3-all-in-one-shield`; set documentation language to English.
4. Use the root `.readthedocs.yaml`; it points to `docs/conf.py` and installs pinned documentation requirements.
5. Start the `latest` build. After success, open the actual public documentation URL from the dashboard and check all four cards and Downloads.
6. Enable/verify the GitHub webhook integration so subsequent pushes rebuild automatically. If the slug is already taken, use the slug assigned to your project; this repository does not assume that an uncreated RTD URL is live.

All tutorial pages are part of one RTD project. Each kit has its own section and URL beneath that project. Firmware/source downloads are hosted by GitHub; the instructional content stays on RTD.

## Firmware

The four-item preview and seven-item GC0308 applications retain their supplied local release versions. The dedicated eleven-item board adds DHT11, HC-SR04 and eight-LED strip tools while preserving LCD and audio pins. See the online validation page before treating a build as physically accepted.

Complete source packages, including third-party dependencies, are attached to the tagged GitHub release. The `firmware/aiot11` directory contains the new board and integration patch for convenient review. Build the complete source package, not that board directory alone.
