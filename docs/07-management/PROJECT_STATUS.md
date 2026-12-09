# Project Status — Local Identity, Signatures & Audit

**Date:** 2026-12-09  
**Phase:** 2 — single-device reference runtime  
**Repository:** metsam-mastem/2  
**Status:** local identity, signatures and audit prototype merged; LAN runtime remains next.

## Completed and merged
- Project charter, manifesto, product, architecture, management and research documentation.
- Eleven JSON Schema contracts and eleven reference fixtures; contract CI passes.
- Python Seed local workspace and encrypted Ed25519 owner key.
- Entity create/list/show, public descriptor export/import.
- Detached Ed25519 manifest sign/verify with owner-key binding.
- Hash-chained JSONL audit events for entity create/import/export/sign.
- Owner-signed audit checkpoints and chain/checkpoint verification.
- CLI commands: doctor, init, entity create/list/show/export/import/sign/verify, audit list/sign/verify.
- Python unit tests, contract validation and CLI smoke tests passed in GitHub Actions.

## Verified workflows
- Contract validation: PASS.
- Python unit tests: PASS.
- CLI create/sign/verify: PASS.
- CLI audit list/sign/verify: PASS.
- Audit chain tamper rejection: PASS.

## Not yet implemented
- External trust store, key rotation and signed portable descriptor bundles.
- Peer runtime, LAN discovery, realm admission, authorization enforcement and task execution.
- Device simulator, firmware, PCB, hardware bench test or independent security review.
- Production runtime language selection and libp2p implementation spike.

## Next actions
1. Research and benchmark Rust and TypeScript libp2p bindings on desktop and Android.
2. Implement a native node with peer identity, secure handshake and mDNS discovery.
3. Add Realm host/join/admission and explicit capability grants.
4. Delegate one bounded deterministic task between two devices.
5. Add simulator parity and first telemetry-only MCU adapter.

## Evidence
Latest merged baseline: contract, Python and CLI workflows PASS. Network and hardware behavior: NOT RUN.
