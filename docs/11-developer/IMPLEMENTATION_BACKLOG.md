# Implementation Backlog — First Executable Milestones

## P0 — Contract and local identity
- [x] Validate published schemas and fixtures in CI.
- [x] Local entity create/list/inspect/export/import prototype with stable entity ID.
- [x] Encrypted local Ed25519 owner key.
- [x] Detached Ed25519 manifest sign/verify prototype.
- [x] Append-only local audit chain and signed checkpoints.
- [ ] Cross-device public-key trust and signed portable bundles.
- [ ] Key rotation and owner recovery workflow.

## P1 — Native LAN node
- [x] Research Rust and JS libp2p transport/browser constraints; define acceptance matrix.
- [ ] Build headless Rust node with persistent peer identity.
- [ ] Add Tokio mDNS discovery and manual address fallback.
- [ ] Add authenticated encrypted connection and peer status events.
- [ ] Test on two physical computers on the same LAN.
- [ ] Add conservative connection, stream, queue and payload limits.
- [ ] Evaluate Android and iOS platform feasibility.
- [ ] Implement Realm host/client and admission approval.
- [ ] Implement capability grants and bounded request/response task.

## P2 — Developer experience
- [x] CLI: doctor, init, entity create/list/show/export/import/sign/verify.
- [x] CLI: audit list/sign/verify.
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


## P0.5 — Portable Entity DNA package (design approved for prototyping; not implemented)
- [x] Define the first versioned package-manifest schema and fixture separate from the live Entity Manifest.
- [ ] Define deterministic package layout, component lockfile and content digests.
- [ ] Define signature envelope and trust/verification policy for package publishers.
- [ ] Define export profiles: public identity, selected skills/models/bodies, and explicitly opted-in encrypted memory.
- [ ] Define compatibility checks for runtime, OS/architecture, device firmware and capability versions.
- [ ] Define safe install staging, permission diff, migration preview and rollback.
- [x] Add the initial package fixture and schema-level security regression checks (recipient requirement, no permission grants, path traversal, public-shell memory exclusion).\n- [ ] Add archive-level tamper tests, missing-dependency tests and round-trip import/export tests.
- [ ] Ensure package import never executes arbitrary code or silently imports private memory.

## P1 — LAN node implementation gate
- [ ] Create a reproducible Rust workspace with pinned released dependencies and Cargo.lock.
- [ ] Persist peer identity independently from entity and owner identity.
- [ ] Implement LAN-only listener configuration and mDNS discovery.
- [ ] Implement authenticated encrypted session and explicit unknown-peer handling.
- [ ] Add bounded resource settings and adversarial size/stream/queue tests.
- [ ] Pass two-physical-computer discovery, handshake and reconnect acceptance before Realm/task work.
