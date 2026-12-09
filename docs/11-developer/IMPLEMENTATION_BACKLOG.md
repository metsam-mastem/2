# Implementation Backlog — First Executable Milestones

This backlog is ordered by dependency, not excitement. Every item needs an issue, acceptance tests and a traceability link.

## P0 — Contract and local identity
- [ ] Validate every schema and fixture in CI.
- [ ] Add negative fixtures for invitation, task and result contracts.
- [ ] Decide peer-key and owner-key custody ADR.
- [x] Implement local entity create/list/inspect/export/import prototype with stable entity ID.\n- [x] Generate local Ed25519 owner key encrypted at rest for the reference prototype.\n- [ ] Add manifest signatures and verified owner-key binding.
- [ ] Implement append-only local audit records with hash chaining.

## P1 — Local node and realm
- [ ] Spike Rust and TypeScript libp2p implementations; record benchmarks and platform matrix.
- [ ] Implement node identity and secure peer handshake.
- [ ] Implement mDNS discovery and QR/manual fallback.
- [ ] Implement realm host/client and admission approval.
- [ ] Implement capability grant/revoke and short-lived authorization.
- [ ] Implement deterministic text-transform capability.
- [ ] Implement task timeout, quotas, cancellation and idempotency.

## P2 — Developer experience
- [x] CLI bootstrap: doctor, init, entity inspect/list/export/import (Python reference prototype).
- [ ] Realm commands and local status dashboard.
- [ ] Explain/trace view for policy decisions and task provenance.
- [ ] Entity and skill bundle export/import with signatures.
- [ ] Reproducible dev environment and one-command tests.

## P3 — Hardware
- [ ] Device simulator implementing the same capability contract as hardware.
- [ ] MCU adapter prototype with telemetry-only capability first.
- [ ] Device identity, firmware provenance and signed update design.
- [ ] Hardware-in-the-loop test harness.
- [ ] Safety interlocks before any actuator capability.

## P4 — Organization and federation
- [ ] Organization roles, realm policy templates and audit export.
- [ ] Realm-to-realm trust model and revocation propagation.
- [ ] Offline synchronization conflict policy.
- [ ] Federation security and interoperability suite.

## Explicit non-goals before LAN MVP
Custom silicon, arbitrary remote code execution, public relay, marketplace payments, autonomous self-modification, and cross-node tensor-parallel inference.