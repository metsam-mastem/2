# LDU Knowledge Realm — Integration Specification (v0.1)

**Purpose:** integrate the EKTA Universal Knowledge Atlas as a first-class, local-first knowledge subsystem inside Living Digital Universe (LDU), without replacing LDU identity, security, realm, or runtime architecture.

## Source-grounded corpus baseline
The supplied five archives contain 683 files: 78 HTML, 288 LOGS, 182 Markdown, 40 OTHdoc and 95 PDF. The current manifest assigns provisional topics to these records. It is an inventory, not proof of complete reading or verification. 396 extracted text sidecars are present in the offline package; some sources (including image-heavy PDFs and binary/application assets) need additional extraction.

Provisional topic counts from the manifest:
- Software engineering, architecture and lifecycle: 409
- AI, agents and cognition: 132
- General / review required: 46
- Knowledge, memory and information: 32
- Brand, art, design and media: 30
- Organization and workflow: 21
- Hardware and Android: 8
- Fabrication and industrial engineering: 4
- Learning and research: 1

These counts are machine-assigned labels and require human review. They are not a measure of subject importance or completeness.

## LDU integration boundary
- LDU remains authoritative for Entity IDs, owner identity, capability grants, realm membership, audit, package policy and runtime execution.
- Knowledge Realm owns source records, extraction jobs, taxonomies, topic nodes, claim cards, citations, graph edges, derived books and search indexes.
- Knowledge assets are data. Importing a source or package never executes its code.
- Private memory is not exported by default. A knowledge item can be shared only through an explicit, scoped capability.
- Source originals stay immutable; transformations create new derived artifacts with parent/source references and digests.

## Architecture mapping
| LDU concept | Knowledge Realm use |
|---|---|
| Entity | curator, author, source owner, knowledge agent |
| Capability | ingest, annotate, classify, publish, share, export |
| Realm | private library, project library, organization library |
| Audit event | import, extraction, classification, edit, publish, export |
| Entity DNA package | portable signed knowledge capsule (future) |
| Task envelope/result | bounded extraction, OCR, deduplication, review tasks |
| Device adapter | scanner/camera/offline acquisition source |

## Processing lifecycle
DISCOVERED → HASHED → EXTRACTED → INDEXED → CLASSIFIED → REVIEWED → SYNTHESIZED → VERIFIED → PUBLISHED.

States are independent evidence labels. Never infer VERIFIED from EXTRACTED, INDEXED or SYNTHESIZED. Failed or unsupported extraction remains visible as BLOCKED / NEEDS_OCR / NEEDS_REVIEW.

## Corpus evidence
See [archive inventory, checksums and extraction coverage](CORPUS_INVENTORY.md). The initial editorial volumes are in [books/](books/).

## Offline prototype
The reference CLI in `tools/knowledge_atlas.py` uses Python standard library and SQLite. It builds a local index from the manifest and extracted text sidecars, then supports search, tree and stats. It does not execute source HTML/JS, perform OCR, infer factual truth, or replace LDU's authorization layer.

## Next integration gates
1. Add JSON Schemas and fixtures for source, topic, claim and citation records.
2. Connect CLI operations to LDU audit events and capability grants.
3. Add a read-only local API and UI.
4. Add OCR and format-specific extractors with deterministic job records.
5. Add semantic deduplication and reviewed cross-source claims.
6. Add signed portable knowledge capsules using the existing package trust model.
7. Add two-peer, explicitly authorized knowledge exchange only after LAN runtime passes its own acceptance tests.
