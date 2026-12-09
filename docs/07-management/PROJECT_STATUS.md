# Project Status — Local Identity & Signature Prototype

**Date:** 2026-12-09  
**Phase:** 2 — single-device reference runtime  
**Repository:** metsam-mastem/2  
**Status:** local entity bootstrap merged; detached signature work in progress.

## Completed
- Phase 0 documentation foundation merged.
- Nine v0.1 contracts and fixtures validated in GitHub Actions.
- Node/Ajv contract validator and CI workflow.
- Python Seed CLI for workspace init, encrypted Ed25519 owner key, entity create/list/show, public descriptor export/import.
- Python unit tests and CLI smoke test passed in GitHub Actions.
- Export bundles are explicitly unsigned/untrusted; only public descriptors are exported.

## Current increment
- Detached Ed25519 manifest signature sidecar.
- Owner-key and entity-owner binding checks.
- Verification detects changed manifest bytes.
- Signature schema and placeholder schema fixture.
- Negative tests for tampering and owner mismatch.

## Not yet implemented
- Cross-device trust store, key rotation and signed portable bundles.
- Append-only signed audit log.
- Peer runtime, LAN discovery, realm admission, authorization enforcement and task execution.
- Device simulator, firmware, PCB, hardware bench test or independent security review.
- Production runtime language selection.

## Next actions
1. Pass Python and contract CI for detached signature increment.
2. Add signed append-only local audit log.
3. Add public-key export and explicit trust-on-first-use/import flow.
4. Benchmark Rust and TypeScript libp2p bindings.
5. Implement two-peer LAN room with bounded deterministic task.

## Evidence
Latest merged baseline: Python tests and CLI smoke test PASS. Signature increment: pending CI until merged. Hardware/network behavior remains NOT RUN.
