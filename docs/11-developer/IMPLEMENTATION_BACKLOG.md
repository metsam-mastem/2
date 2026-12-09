# Implementation Backlog — First Executable Milestones

## P0 — Contract and local identity
- [x] Validate published schemas and fixtures in CI.
- [x] Local entity create/list/inspect/export/import prototype with stable entity ID.
- [x] Encrypted local Ed25519 owner key.
- [x] Detached Ed25519 manifest sign/verify prototype.
- [x] Append-only local audit chain and signed checkpoints (current PR; pending CI).
- [ ] Cross-device public-key trust and signed portable bundles.
- [ ] Key rotation and owner recovery workflow.

## P1 — Local node and realm
- [ ] Benchmark Rust and TypeScript libp2p implementations; record platform and mobile support.
- [ ] Implement node identity and secure peer handshake.
- [ ] Implement mDNS discovery and QR/manual fallback.
- [ ] Implement realm host/client and admission approval.
- [ ] Implement capability grant/revoke and short-lived authorization.
- [ ] Implement deterministic text-transform capability.
- [ ] Implement task timeout, quotas, cancellation and idempotency.

## P2 — Developer experience
- [x] CLI: doctor, init, entity create/list/show/export/import/sign/verify.
- [x] CLI: audit list/sign/verify (current PR; pending CI).
- [ ] Realm commands and local status dashboard.
- [ ] Explain/trace view for policy decisions and task provenance.
- [ ] Signed entity/skill bundle packer.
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
