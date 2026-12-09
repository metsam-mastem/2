# MVP 0.1 — End-to-End Vertical Slice

## Goal
Prove two independently controlled computers collaborate through a local realm without central cloud dependency or silent data/resource sharing.

## Slice
**Create entity → host realm → discover peer → authenticate → exchange capability manifest → delegate bounded task → return result → audit → disconnect safely.**

## Included
CLI or minimal local web UI; entity manifest loader; local keypair store; realm host and peer client; LAN discovery with QR/manual fallback; authenticated encrypted transport; capability registry; one deterministic skill (text transform or file hash); task/result contracts; audit and persistence; device simulator.

## Excluded
Creature animation system, global federation, marketplace, autonomous evolution, custom PCB, physical actuator, multi-node tensor-parallel inference, public relay, central cloud account.

## Acceptance tests
1. Fresh install creates entity and stable identity.
2. Two devices on one LAN discover realm.
3. Unknown peer cannot join or run task.
4. Approved peer exchanges signed manifest.
5. Only allowed skill can be invoked.
6. Task over time/resource quota is stopped.
7. Result includes task ID, status, output hash, provenance.
8. Revoked peer cannot start a task.
9. Host shutdown does not corrupt peer-local identity/memory.
10. Packet/log review confirms no private memory or secrets exported.

## Definition of Done
P0 requirements have automated tests; supported OS/device matrix documented; clean install/upgrade tested; no unresolved critical/high security findings; docs and limitations published; release has checksum and SBOM; upgrade/rollback tested; NOT RUN gates visible.