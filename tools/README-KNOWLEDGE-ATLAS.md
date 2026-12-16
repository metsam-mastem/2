# LDU Knowledge Atlas CLI

Offline index/search reference tool. Python 3.10+, standard library only.

## Build
Unpack the separate EKTA Knowledge Atlas offline package. Then run:

```bash
python tools/knowledge_atlas.py build \
  --manifest EKTA_Knowledge_Atlas_v0.2/04_SOURCE_CATALOGS/master_manifest.json \
  --text-root EKTA_Knowledge_Atlas_v0.2/05_EXTRACTED_TEXT \
  --db .ldu/knowledge.sqlite
```

## Navigate
```bash
python tools/knowledge_atlas.py stats
python tools/knowledge_atlas.py tree
python tools/knowledge_atlas.py search "ACNF cognitive architecture" --limit 25
```

The SQLite database is local runtime data and should not be committed. Raw archives and extracted source files remain in the offline package. This tool indexes text; it does not execute HTML/JavaScript, OCR scanned pages, establish license rights, or mark content verified.
