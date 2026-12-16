# EKTA source corpus inventory — 2026-12-16

## Archive-level register

| Archive | Records | SHA-256 |
|---|---:|---|
| `Html .zip` | 78 | `ef83d70fcfcce59c3103e85497d889e54bcba7a17d2e6bcb690772eddd7d25a3` |
| `LOGS.zip` | 288 | `d45012c041b3ba965a12305ad0b1e8da4b27aed223bf720fda95c7424c499f47` |
| `MD.zip` | 182 | `466abe7be38f3a75ddb4b827ec5d6dbcc06f15561a3f3674d507150e59b07632` |
| `OTHdoc.zip` | 40 | `78518634ebd51877d33de876ab72734c6b9226640659a2106ad9c4bb29c4f9cc` |
| `Pdfdocs.zip` | 95 | `e27ad94fa5608d53afb747975b3b9f43266a4bd61bbb47e8d0ad1c6429b1e3f2` |
| **Total** | **683** | — |

The count is archive member files, not deduplicated unique knowledge objects. Directory entries are excluded.

## Provisional topic distribution

| Topic label in source manifest | Records |
|---|---:|
| Software engineering, architecture and lifecycle | 409 |
| AI, agents and cognition | 132 |
| General / needs review | 46 |
| Knowledge, memory and information | 32 |
| Brand, art, design and media | 30 |
| Organization, smart city and workflow | 21 |
| Hardware, Android and reverse engineering | 8 |
| Fabrication, tools and industrial engineering | 4 |
| Learning, research and public resources | 1 |
| **Total** | **683** |

These are provisional machine-assigned categories from the archive manifest. They must be curated before publication.

## Extraction coverage

- 78 HTML text sidecars were generated (static extraction only; no script execution).
- 182 Markdown text sidecars were generated.
- 95 PDF text sidecars were generated; 75 contain useful extractable text and 20 have little/no extractable text and require OCR or visual inspection.
- 40 OTHdoc sidecars were generated (including conversion of one spreadsheet).
- The 288 log/dump files were inventoried; they have not been comprehensively parsed, correlated or normalized.
- The offline package contains 396 sidecar files across these extraction directories, including low-text PDF outputs and one log inventory artifact.

## Full corpus package

The complete offline package is `EKTA_Knowledge_Atlas_v0.2.zip` (SHA-256 `01eb65fc00c310c1ad214e63a16cb1dd3a814fb2ca2b36a80f15822f28d80475`). It contains the source ZIPs, manifest, extracted text, initial six books, forest, QA report and search utility. The original source archives are preserved unchanged inside it.

The package is not committed to Git because the PDF archive exceeds GitHub's ordinary per-file limit and raw logs may contain private or identifying data. Use the local package with `tools/knowledge_atlas.py`; keep the SQLite index local and out of version control.

## Rights and privacy

No blanket redistribution license is inferred. The source archives are retained for the owner's private research workflow. Before publishing any source or derived asset, review its license, attribution requirements, personal data and confidentiality. Hashes establish byte identity, not ownership or permission.
