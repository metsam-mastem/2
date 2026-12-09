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
