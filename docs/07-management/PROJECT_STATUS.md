# Project Status — Local Entity Bootstrap Prototype

**Date:** 2026-12-09  
**Phase:** 2 — single-device reference runtime  
**Repository:** metsam-mastem/2  
**Status:** experimental Python Seed CLI added; CI verification pending.

## Completed
- Phase 0 documentation foundation merged.
- Nine machine-readable v0.1 contracts and nine reference fixtures added.
- Node/Ajv contract validation and GitHub Actions workflow merged; previous contract workflow passed all nine fixtures and three negative checks.
- Developer workflow, implementation backlog, trust/identity guidance, protocol profile and research findings added.
- Python Seed prototype added for local workspace init, encrypted Ed25519 owner-key generation, entity create/list/show, public descriptor export/import and integrity checking.
- Python unit tests and a separate GitHub Actions workflow added.
- Export format explicitly identifies itself as unsigned and untrusted; no private key or memory is exported.

## Not yet verified
- Python prototype workflow has not yet run on GitHub Actions.
- No signed entity manifests or cryptographic ownership verification.
- No peer runtime, LAN discovery, realm admission, authorization enforcement or task execution.
- No simulator/device adapter, firmware, PCB, hardware bench test or independent security review.
- Production runtime language remains open; Python is a reference prototype only.

## Next actions
1. Run and fix Python prototype CI.
2. Add manifest signature and owner-key verification tests.
3. Implement local append-only audit log.
4. Prototype the libp2p language/platform spike.
5. Implement two-peer LAN realm and bounded deterministic task.

## Evidence vocabulary
PASS, FAIL, NOT RUN, BLOCKED, ASSUMED. A workflow that has not run is NOT RUN. Documentation and diagrams do not count as implementation evidence.
