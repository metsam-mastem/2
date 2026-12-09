# System Architecture Baseline

## Architecture rule
Identity, brain, memory, skills, body, runtime, UI, and network are independently replaceable. Every boundary uses an explicit versioned contract.

## Layers
1. **Experience:** Creature Space, World Space, Creation Space, operator console.
2. **Realm control plane:** membership, admission, policy, task scheduling, discovery, audit.
3. **Peer fabric:** local discovery, encrypted sessions, relay/federation adapters.
4. **Entity runtime:** manifest loader, capability registry, task executor, sandbox, lifecycle.
5. **Intelligence adapters:** local models, explicitly configured remote providers, deterministic engines.
6. **Memory and provenance:** local database/files, encrypted private stores, shared project records, event log.
7. **Device abstraction:** registry, firmware bridge, sensors, actuators, telemetry.
8. **Physical/compute fabric:** CPU/GPU/NPU, MCU, FPGA/DSP, radios, sensors, actuators, power.

## Deployment profiles
Personal (single machine); LAN realm (coordinator + peer nodes); organization (managed realm, roles, audit); federated (independent realms exchange signed public manifests and approved messages).

## Control plane vs data plane
Control plane handles discovery, membership, authorization, scheduling, and policy. Data plane carries task payloads and results. A host may coordinate without becoming the only compute engine or private-memory repository.

## Resilience
Entities continue locally if a host disappears. Realm state is checkpointed/exportable. Tasks have deadlines, idempotency keys, cancellation, and retry rules. Automatic failover is a later feature and must be tested before advertised.

## Technology candidates — not locked
Rust/Python for services; TypeScript/React for UI; SQLite for metadata; encrypted files for private payloads; libp2p/WebRTC for peer transport; mDNS for LAN discovery; gRPC or typed WebSocket APIs; WASM/OS sandbox for extensions. Choose after prototype benchmarks and threat review.