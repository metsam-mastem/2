# Project Status — Verified Local Seed; Native LAN Node Not Yet Built

**Date:** 2026-12-10  
**Phase:** 2 complete; Phase 3 network spike prepared  
**Repository:** metsam-mastem/2

## Completed and merged
- Project charter, manifesto, product, architecture, management and research documentation.
- Twelve JSON Schema contracts and twelve reference fixtures; contract CI passes.
- Python Seed local workspace and encrypted Ed25519 owner key.
- Entity create/list/show, public descriptor export/import.
- Detached Ed25519 manifest sign/verify with owner-key binding.
- Hash-chained JSONL audit events and owner-signed audit checkpoints.
- CLI: doctor, init, entity create/list/show/export/import/sign/verify, audit list/sign/verify.
- Python unit tests, contract validation and CLI smoke tests passed in GitHub Actions.

## Current architecture research
- Rust libp2p is the leading native-node prototype candidate; no permanent language lock.
- Initial profile: Tokio, TCP, Noise, Yamux, mDNS, Identify, Ping and Request-Response.
- Browser UI remains a local client through an authenticated loopback gateway.
- QUIC, mobile transports, NAT traversal and federation require separate tests.

## Not yet implemented
- Rust native node and persistent peer identity.
- mDNS discovery and authenticated peer sessions.
- Realm host/join/admission and authorization enforcement.
- Task execution between peers.
- External trust store, key rotation and signed portable descriptor bundles.
- Device simulator, firmware, PCB, hardware bench test or independent security review.

## Next actions
1. Build a headless Rust node and pin a released libp2p version.
2. Verify discovery and secure connection between two physical LAN computers.
3. Add connection/stream/queue/payload limits and disconnect/reconnect tests.
4. Add realm admission and explicit capability grants.
5. Delegate one bounded deterministic task between two peers.
6. Evaluate Android and iOS local-network lifecycle/permission constraints.

## Evidence
Contract, Python and CLI workflows: PASS. Network and hardware behavior: NOT RUN.


## Authoritative scope clarification — 2026-12-10

The current phase is **local Seed prototype complete; native LAN transport implementation not started**. The following distinctions are mandatory in status reports:

| Capability | Status | Evidence boundary |
|---|---|---|
| Eleven schemas and fixtures | PASS | Contract CI |
| Python local workspace and entity lifecycle | PASS | Python tests and CLI smoke test |
| Local Ed25519 manifest sign/verify | PASS | Prototype tests; exact-file-byte local profile |
| Local hash-chain audit and signed checkpoint | PASS | Prototype tests; local trust boundary |
| Rust native node | NOT RUN | No Cargo project/runtime in repository |
| mDNS peer discovery | NOT RUN | Research and acceptance spec only |
| Authenticated encrypted LAN session | NOT RUN | No two-peer implementation/test |
| Realm admission and cross-peer tasks | NOT RUN | Not implemented |
| Simulator, firmware, PCB and physical hardware | NOT RUN | No bench evidence |
| Independent security review | NOT RUN | Not commissioned/performed |

The Python Seed is not the network runtime. A successful CI run is not evidence of physical LAN connectivity. A signed local manifest is not a cross-device trust system; a local audit checkpoint is not an external immutable timestamp.

## Next measurable exit gate

Deliver a headless native node that (1) creates and persists a peer identity, (2) binds only to an explicitly selected LAN interface, (3) discovers peers on a supported subnet with manual-address fallback, (4) authenticates and encrypts the session, (5) enforces connection/stream/queue/payload/time limits, and (6) reports clean disconnect/reconnect. Validate on two physical computers before declaring LAN transport PASS.

Entity DNA now has a first machine-readable v0.1 package-manifest schema and fixture. It is not yet a portable archive or installable package: deterministic packing, package signatures, signer trust, import quarantine, compatibility execution and round-trip tests remain unimplemented.


## Entity DNA package contract increment — 2026-12-10

A first machine-readable Entity DNA package-manifest contract and reference fixture have been added to the validation suite. The contract is deliberately metadata-only: it describes components, artifact digests, dependencies, platform compatibility and permission requirements. It does not grant permissions, execute package content, install artifacts or export private memory by default. The schema's conditional memory-export rule requires recipient identities when encrypted selected scopes are requested. This is a package-manifest contract only; deterministic archive packing, package signatures, signer trust, import quarantine and migration remain unimplemented.


---

## Development Addendum v0.3 — Knowledge Realm integration (2026-12-16)

A separate feature branch, `feat/knowledge-atlas-integration`, introduces the first Knowledge Realm increment. This is an additive subsystem; LDU's entity identity, capability security, realm protocol, Python Seed and network roadmap remain authoritative and unchanged.

### Added on this branch
- Knowledge Realm architecture, source/claim provenance model and provisional 10-branch forest.
- Six initial thematic editorial volumes transferred from the EKTA Knowledge Atlas working repository.
- Four JSON Schema contracts and fixtures for source records, forest nodes, atomic claims and graph edges.
- Offline-first Python/SQLite reference CLI for source indexing, search, topic tree and corpus statistics.
- Separate GitHub Actions workflow for Python compilation and unit tests.
- Root README and documentation navigation updated.

### Corpus evidence
The source inventory records 683 archive members: 78 HTML, 288 LOGS, 182 Markdown, 40 OTHdoc and 95 PDF. The manifest's provisional classification is led by software engineering (409), AI/agents (132), general/review (46), knowledge/memory (32), brand/art/media (30), organization/workflow (21), hardware/Android (8), fabrication (4) and learning/research (1).

The offline package contains extracted text sidecars for HTML, Markdown, PDF and OTHdoc. Twenty PDFs have little or no extractable text and require OCR/visual review. The 288 logs are inventoried but not fully parsed or correlated. Automated topic labels are provisional.

### Status boundary
This increment does not implement a Knowledge Realm UI, network sharing, OCR, semantic deduplication, automatic fact verification, or signed knowledge capsules. The local indexer is a reference tool and is not yet connected to LDU capability grants or audit events. This increment was merged through PR #17 after the contract validation, Knowledge Atlas test workflow and existing Python Seed test workflow all passed.


## Verification Addendum v0.3.1 — merged and tested (2026-12-16)

- Pull request [#17](https://github.com/metsam-mastem/2/pull/17) was squash-merged into `main`.
- Merge commit: `1d0f6aa597d9b42b133e4a5fb0c5206c6858827c`.
- GitHub Actions: `validate` PASS, `atlas-tests` PASS, `test` PASS.
- The full local corpus build indexed 683 source records, including 393 non-empty extracted text bodies. A SQLite FTS5 search smoke test returned three ACNF-related source records.
- Seven duplicate SHA-256 groups (18 source records) were found. Source identity is path-scoped so duplicate content does not collapse separate provenance records.
- The generated SQLite index is a local artifact and is not committed to Git. Raw archives and extracted source files remain in the offline package.
