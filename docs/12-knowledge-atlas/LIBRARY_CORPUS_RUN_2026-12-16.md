# EKTA all-library ZIP corpus run — 2026-12-16

## Verified scope
- 37 ZIP archives discovered in the user's Library.
- 5,152 archive members indexed as source records.
- 641,152,765 bytes uncompressed; 250,058,290 bytes across the original ZIP files.
- All 37 archives passed ZIP CRC validation.
- 4,653 FTS5 rows representing 4,646 unique searchable source records.
- 534 duplicate-content groups containing 1,508 retained source members. No duplicate was deleted.

## File types
| Kind | Members |
|---|---:|
| Source code | 2,156 |
| Markdown | 1,566 |
| Unknown/binary | 324 |
| Logs | 299 |
| Structured data | 278 |
| Text | 218 |
| HTML | 111 |
| Images | 104 |
| PDF | 95 |
| Spreadsheet | 1 |

## Extraction status
- 4,670 normal extraction results.
- 386 metadata-only non-PDF files.
- 95 PDFs metadata-only; no PDF text extraction or OCR was run in this fast indexing pass.
- One 252.6 MB text log was streamed fully to a sidecar; only the configured first 8 MiB were added to FTS.
- 25 records reported an extraction result but produced no searchable text body; they remain in the manifest for review.

## Deliverables
The local run produced SQLite/FTS5, source and archive manifests, duplicate groups, a provisional knowledge forest, an OCR queue, and complete extracted-text sidecars. The complete package is delivered separately; raw device logs are not committed to this repository.

## Interpretation limits
This is a provenance-preserving catalogue and lexical index, not a claim that all 5,152 files have been semantically read or verified. Topic assignments are provisional keyword rules. Next stages: PDF text extraction/OCR, image OCR, entity/claim extraction, version/conflict resolution, license review, and semantic cross-linking.
