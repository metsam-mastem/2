# Full-corpus indexing run — 2026-12-16

## Run result

The local Knowledge Atlas CLI was executed against the actual offline package manifest and extracted-text directory.

- Manifest records loaded: **683**
- Unique source IDs persisted: **683**
- Non-empty extracted text bodies indexed: **393**
- Metadata-only records: **290**
- SQLite database created successfully with FTS5 full-text search.
- Search smoke test for `ACNF cognitive architecture`: **3 source hits**.

The 290 metadata-only records are not all failures: 288 are log/dump sources intentionally left as source records for later format-aware parsing; one OTHdoc entry is an XLSX not yet parsed by this CLI; one source resolves to an empty text sidecar and needs review. Twenty PDFs have little/no extractable text and remain in the OCR/visual review queue; some may have a short text fragment but still need page-level review.

## Duplicate-content finding

The source manifest contains **7 SHA-256 duplicate groups**, involving **18 archive members** (11 extra copies). This does not mean the records should be deleted. Each path is preserved as a separate source record because archive location, context, version and provenance matter. The CLI therefore derives source IDs from archive + member path + content hash, rather than content hash alone.

## Runtime database

The SQLite database is generated locally and is not committed to Git. It contains source metadata and extracted text in the local FTS index. Keep it alongside the offline corpus and regenerate it after manifest or extraction changes.

## Limits

This run verifies the indexer against the current manifest and text sidecars. It does not validate factual correctness, fully parse logs, OCR scanned pages, execute HTML/JavaScript, resolve licenses, or prove that the provisional taxonomy is correct. FTS search is lexical, not semantic.
