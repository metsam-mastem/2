# Existing Repository Discovery & Integration Strategy

## Target repository finding
`metsam-mastem/2` was empty before initialization: no existing source tree or project implementation was found. No existing code was available to merge.

## Related repositories inspected
| Repository | Observed project | Relationship to LDU | Decision |
|---|---|---|---|
| [4 — SSG](https://github.com/metsam-mastem/4) | Symbolic Systems Grammar; graph-first knowledge model, provenance, visual projections, source ingestion | Strong fit for entity knowledge graph and provenance | Reuse concepts/contracts after source and license audit; adapter first |
| [1 — SOVEREIGN Workbench](https://github.com/metsam-mastem/1) | Local-first Git infrastructure and Android offline workspace, separate runtimes with Git Bundle interchange | Creator/workbench and portable project distribution | Integrate via adapter/bundle; do not merge runtimes |
| [GTC](https://github.com/metsam-mastem/GTC) | Source-traceable device/hardware atlas, taxonomy, evidence and license handling | Device/component catalog | Import through versioned contract; preserve licenses |
| [Project Harvester](https://github.com/metsam-mastem/Project-Harvester-) | Android local-first source discovery and archive intake with provenance | Optional source acquisition client | No automatic execution of downloaded sources |
| [HAA-D-3](https://github.com/metsam-mastem/HAA-D-3) | Graph, numerical, adapter, renderer, release capabilities retained alongside a separate incident-learning domain | Some generic graph/render/release patterns | Extract isolated components only after review; no domain merge |
| [Atomic-Z-Customi-Z](https://github.com/metsam-mastem/Atomic-Z-Customi-Z) | Godot 3D customization workbench and Android delivery | Possible creature/body customization surface | Optional visual client; not core protocol |
| [CORE-ON](https://github.com/metsam-mastem/CORE-ON) | Integrity-first multilingual source-grounded knowledge platform | Generic provenance and validation patterns | No domain merge; borrow governance patterns only |

## Recommended composition
- **LDU Core (repo 2):** owns entity identity, capability contracts, realm protocol, policy, runtime interfaces, and product requirements.
- **SSG adapter:** knowledge/provenance graph and visual projections.
- **GTC adapter:** device/component catalog and evidence/license metadata.
- **SOVEREIGN/UGI:** local developer workspace and Git Bundle exchange, not runtime dependency.
- **Harvester:** optional ingestion client.
- **Atomic-Z:** optional 3D creation surface/asset pipeline.
- **HAA-D-3:** isolated reusable algorithms only after review; current domain remains separate.
- **CORE-ON:** no direct domain integration.

## Integration gates
Inspect full tree/dependencies; confirm license; record upstream commit and provenance; review security/maintenance; define adapter/versioned contract; add tests/attribution; preserve independent release lifecycle; merge only with a concrete need.

**No external code was copied or merged in this documentation change.** This is an architectural composition proposal.

## Knowledge Atlas composition addendum (2026-12-16)

The EKTA Knowledge Atlas working corpus is integrated as a documentation and data subsystem under `docs/12-knowledge-atlas/` and `tools/knowledge_atlas.py`. This is not a wholesale code merge from another product. LDU retains its existing security, entity, protocol and runtime ownership. Knowledge records are imported as untrusted data with provenance; no HTML/JS is executed and no source license is presumed. Full raw archives and extracted sidecars remain in a separate offline package pending privacy, license and size review.
