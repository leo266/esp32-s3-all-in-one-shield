# Three-language customer tutorials

English Markdown in `docs/` is the maintained source for the 21 tutorial pages.
Russian and Portuguese translations are committed as Sphinx gettext catalogs:

- `ru/LC_MESSAGES/`: Russian; published at `ru/` below the existing RTD edition.
- `pt_BR/LC_MESSAGES/`: Portuguese (Brazilian usage); published at `pt/`.

Every language contains the entrance and all four complete kit tutorials. The
language buttons preserve the current article. Each edition has its own search
index, translated navigation, headings, captions, warnings, tables and examples.
The original product artwork and real software screenshots are shared. Hardware
identifiers, firmware filenames, command lines and the `Hi ESP` wake phrase must
not be translated. Screenshot button labels remain recognizable in the text.

Build and validate all editions without a translation-service dependency:

```text
python tools/build_multilingual.py --output docs/_build/html
```

CI and RTD use this same command. It checks the catalogs against freshly
extracted source messages, builds all editions with warnings treated as errors,
shares identical assets, then validates pages, language links, anchors and
downloads. New source paragraphs must have both translations before publication.

To update translations, extract messages with the Sphinx gettext builder and
edit the corresponding PO files. `tools/update_translations.py --translate` is
an optional authoring helper for initial draft translations; it contacts the
translation service only when explicitly run. Review the drafts, especially
pin assignments, power, actuator descriptions, UI names and language examples.
Reviewed overrides for that helper are in `tools/translation-overrides.json`.
Normal site builds use only the checked-in PO files.
