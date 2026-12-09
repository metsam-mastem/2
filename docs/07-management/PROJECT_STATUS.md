# Project Status — Local Identity, Signatures & Audit

**Date:** 2026-12-09  
**Phase:** 2 — single-device reference runtime  
**Repository:** metsam-mastem/2  
**Status:** local identity, signing and audit prototype increment in development.

## Completed and merged
- Project charter, manifesto, product, architecture, management and research documentation.
- Eleven JSON Schema contracts and eleven reference fixtures.
- Node/Ajv contract validation in GitHub Actions.
- Python Seed local workspace, encrypted Ed25519 owner key, entity create/list/show, descriptor export/import.
- Detached Ed25519 entity manifest signature and local verify command.
- Python unit tests and CLI smoke test for entity create/sign/verify passed on merged baseline.

## Current increment
- Append-only JSONL audit event chain with sequence and previous-event hash.
- Automatic lifecycle events for entity create/import/export/sign.
- Owner-signed audit checkpoint and verification of chain/checkpoint.
- CLI audit list/sign/verify.
- Contract fixtures and tests for audit event and checkpoint.

## Not yet implemented
- External trust store, key rotation and signed portable descriptor bundles.
- Remote peer runtime, LAN discovery, realm admission, authorization enforcement and task execution.
- Device simulator, firmware, PCB, hardware bench test or independent security review.
- Production runtime language decision.

## Next actions
1. Pass CI for audit chain and checkpoint increment.
2. Add public-key trust exchange and signed portable entity bundles.
3. Benchmark Rust and TypeScript libp2p bindings.
4. Implement two-peer LAN room with admission, grant and bounded deterministic task.
5. Build simulator/hardware adapter with identical capability contract.

## Evidence
Merged baseline entity-signing tests and CLI smoke test: PASS. Audit increment: pending CI. Network and hardware behavior: NOT RUN.
