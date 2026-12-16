# EKTA Archive Intelligence Engine v1.0

## Purpose
A standalone, object-oriented Python pipeline for safely cataloguing ZIP corpora, preserving source provenance, extracting text, building an offline SQLite/FTS5 index, and producing machine-readable knowledge-forest and QA outputs.

## Verified initial corpus run (2026-12-16)
- 5 ZIP archives, 683 members.
- 78 HTML, 288 TXT/log, 182 Markdown, 40 miscellaneous documents (including one XLSX), 95 PDF.
- All five source ZIP archives passed ZIP CRC validation.
- 683 source records created; 590 FTS rows created (the large log is chunked into bounded FTS segments).
- 587 members extracted through normal text/document paths; one 252.6 MB log was streamed to a complete text sidecar and only the configured first 8 MiB were added to FTS; 95 PDFs were catalogued as metadata-only for this run.
- 8 duplicate-content groups detected. Duplicate members are retained; they are not deleted.
- Search smoke test for "cognitive architecture" returned matching Markdown documents.

## Safety and provenance
- Original archives are never modified.
- ZIP Slip paths, encrypted members, excessive compression ratios, and configured size limits are guarded.
- Source IDs combine archive hash, member path, and member content hash.
- Full large-text sidecars are retained separately from the bounded FTS text index.
- Topic labels are provisional keyword classifications, not semantic verification.
- PDF OCR/text extraction is a separate follow-up stage; metadata-only does not mean the PDF is empty.

## Run
The engine package contains the Python engine, config JSON, a job JSON, and tests. Put the source ZIPs in the configured input directory, then run:

```bash
python ekta_engine.py run-job ekta_job_initial_corpus.json
python ekta_engine.py stats --db ./ekta_output/ekta_knowledge.sqlite
python ekta_engine.py search "cognitive architecture" --db ./ekta_output/ekta_knowledge.sqlite
```

Optional parsers: `pip install pypdf python-docx openpyxl python-pptx`. PDF extraction is disabled by default to avoid unbounded batch runtimes; OCR is not yet automated.

## Output contract
- SQLite database with source metadata and FTS5.
- `source_manifest.csv`, `duplicate_groups.csv`, `ocr_queue.csv`.
- `knowledge_forest.json`, `stats.json`, `RUN_REPORT.md`.
- Complete extracted text sidecars under `extracted_text/`.

## Known gaps
No recursive nested-archive processing, OCR pipeline, image OCR, audio/video transcription, or semantic entity/claim resolution in v1.0. These are explicit next-stage tasks, not capabilities claimed by this release.
