# LIVING DIGITAL UNIVERSE — MASTER PROJECT DOSSIER

**Version:** 0.1.1 · **Date:** 2026-12-09 · **Status:** discovery / documentation baseline  
**Canonical repository:** https://github.com/metsam-mastem/2

![LDU architecture](../assets/diagrams/ldu-architecture.svg)

> **A world you can build, own, connect, and evolve.**

## 1. Executive definition

Living Digital Universe (LDU) is a local-first, hardware-native, peer-to-peer ecosystem for creating, owning, connecting, and evolving portable intelligent entities. An entity may be software-only, embodied in one physical gadget, or distributed across multiple devices. People can create local realms like LAN game rooms, invite peers, connect their entities, and collaborate on shared projects. Independent realms may later federate globally without requiring a single central server.

The Digimon analogy describes the *experience*—distinctive intelligent companions that grow and combine—not a license to reproduce protected characters or story elements. LDU must create its own world, names, visual language, lore, and assets.

## 2. Origin and user intent

The originating idea combines five requirements:
1. Intelligent creatures are real software/hardware gadgets, not just avatars.
2. Each has its own agent/model capability, interface, identity, and potential body.
3. A user can create a local room like Counter-Strike LAN hosting; others discover and join.
4. Homes, game cafés, workshops, labs, and workplaces can host realms.
5. Every participant can contribute their own gadget, models, skills, compute, sensors, or hardware to shared projects.

The project must preserve the seriousness of the original request: this is a proposed computing ecosystem and protocol, not merely a game skin or chatbot gallery.

## 3. Philosophy and principles

- **Local-first:** basic personal and LAN operation must work without internet.
- **Federated, not centrally owned:** independent realms control their own membership and data.
- **Portable identity:** entity identity is independent of model, runtime, body, memory backend, and UI.
- **Hardware-native:** sensors, DSP, FPGA, MCU, accelerators, radios, and actuators are first-class capability providers.
- **Composable:** skills, models, memories, bodies, and tools connect through versioned contracts.
- **Evolution with evidence:** growth is a tested, signed, reversible capability change.
- **Fusion with lineage:** composition creates a new entity; source entities remain intact.
- **Consent and ownership:** no silent compute sharing, memory transfer, device control, or external action.
- **Open but secure:** interoperability is not arbitrary code execution.
- **Evidence-driven:** code presence and concept diagrams are not proof of runtime behavior.

## 4. What is an entity?

An entity is a stable logical identity that composes replaceable capabilities.

![Entity anatomy](../assets/diagrams/entity-anatomy.svg)

| Part | Role |
|---|---|
| Identity | Stable ID, owner/controller, keys, lineage |
| Persona | Name, visual identity, behavior, accessibility |
| Brain | One or more reasoning, perception, planning, or deterministic engines |
| Memory | Private local data and explicitly shared scopes |
| Skills | Versioned tools and workflows |
| Body | Physical or virtual device attachments |
| Senses | Camera, microphone, telemetry, user/environment inputs |
| Actuators | Approved outputs and physical actions |
| Runtime | Sandbox/process that executes capabilities |
| Network | Peer identity, realm membership, communication policy |
| Evolution record | Versions, parent lineage, tests, signatures, rollback |

**Invariant:** changing a model or device must not silently change entity identity. Private memory is not included in public manifests.

## 5. System architecture

![System architecture](../assets/diagrams/ldu-architecture.svg)

The architecture has eight layers:
1. Experience: Creature Space, World Space, Creation Space, Operator Console.
2. Realm control plane: identity, admission, policy, scheduling, discovery, audit.
3. Peer fabric: LAN discovery, secure transport, relay/federation adapters.
4. Entity runtime: manifest loader, capability registry, task executor, sandbox, lifecycle.
5. Intelligence adapters: local models, optional remote providers, deterministic engines.
6. Memory and provenance: local stores, encrypted private memory, project records, event log.
7. Device abstraction: device registry, firmware bridge, sensors, actuators, telemetry.
8. Physical/compute fabric: CPU/GPU/NPU, MCU, FPGA/DSP, radios, sensors, actuators, power.

Keep the control plane separate from the data plane. A host coordinates the realm; participating peers perform their own compute. The host must not automatically become the owner of private memory or the only compute node.

## 6. Local Realm — the LAN room

![Local Realm topology](../assets/diagrams/local-realm.svg)

A user selects **Create World**. The host creates a realm and advertises it on the local network. Other devices discover it, validate the host identity, request admission, and join. Users then approve specific capabilities and projects.

### Realm lifecycle
1. Create realm ID, owner key, policy, retention and invite rules.
2. Bind to a chosen network interface.
3. Advertise via mDNS/DNS-SD or a QR code with short-lived invitation.
4. Discover and validate host identity.
5. Authenticate and explicitly admit peer.
6. Exchange signed public capability manifests.
7. Propose and authorize bounded tasks.
8. Execute under quota, record provenance, return results.
9. Revoke or leave; expire tokens and sessions.

MVP host loss may end the session, but must not corrupt local entity identity or memory. Seamless failover is a later, separately tested capability.

### Realm profiles
- Personal Realm: one user and local entities.
- LAN Realm: home, game café, lab, classroom, maker space.
- Organization Realm: workplace, factory, municipality, university.
- Federated Realm: trusted exchange between independently managed realms.

## 7. Hardware family

| Class | Role | Example |
|---|---|---|
| S — Companion | low-power personal gadget | MCU/SoC, Wi-Fi/BLE, status LED/display, sensors |
| M — Specialist | dedicated edge device | SBC plus audio/vision/robotics/signal modules |
| X — Titan | high-performance node | workstation/server, CPU/GPU/NPU, optional FPGA/DSP |

### Modular building blocks
- CORE: boot, identity, control.
- BRAIN: inference and compute.
- MEMORY: flash, eMMC, NVMe, SD.
- SENSE: microphone, camera, IMU, environmental sensors.
- SIGNAL: DSP, MCU, FPGA.
- CONNECT: Ethernet, Wi-Fi, BLE, USB, CAN.
- ACTUATE: LED, motor driver, relay, servo.
- POWER: regulators, PMIC, battery management.

Every device declares hardware/firmware version, supported capabilities, power and thermal limits, communication contract, and conformance status. Start with off-the-shelf boards and simulators. Custom PCB work begins only after a measurable user task and build-vs-buy analysis. Custom CPU/GPU/DDR5/SSD-controller design is explicitly outside MVP.

## 8. Evolution and fusion

![Evolution lifecycle](../assets/diagrams/evolution-lifecycle.svg)

Evolution is a versioned change: add a skill, model, sensor, compute module, or tested workflow; validate compatibility and safety; sign and publish the new version; preserve rollback.

Fusion creates a new entity with multiple parents and declared inherited capabilities. It does not delete, overwrite, or silently merge the original entities. The new entity must have a clear permission model, provenance, and test report.

No unreviewed self-modification, permission escalation, or firmware replacement is allowed.

## 9. User experience

- **Creature Space:** the entity, its state, skills, memory controls, body, evolution and lineage.
- **World Space:** rooms, users, peers, projects, devices, permissions, compute and network status.
- **Creation Space:** build entity, attach components, compose capabilities, create workflows.
- **Operator Console:** health, audit, policy, deployment, update, incident and recovery.

The default UI should be minimal and expressive. Operational status and permission boundaries must remain visible. A rich animated 3D experience is optional and must not obscure the control plane.

## 10. Shared project and creator ecosystem

Participants can contribute entities, skills, models, hardware modules, documentation, project workflows, compute, storage, or sensors. Each contribution has an owner, license, version, provenance, capability declaration, resource cost, and revocation/maintenance policy.

Potential internal economies: entity catalog, skill catalog, hardware catalog, model catalog, collaborative project exchange. Marketplace and payments are later commercial decisions—not prerequisites for local operation.

## 11. Security and privacy

Threats include malicious peers, compromised hosts, malicious skills, supply-chain attacks, LAN attackers, stolen devices, and unsafe automation.

Required baseline: signed manifests; authenticated encrypted transport; short-lived invitations; least privilege; sandboxing; resource quotas; deadlines and cancellation; private memory local by default; audit logs; firmware signing; dependency inventory/SBOM; revocation; secure update and rollback.

Never execute code from a manifest. Never expose LAN services to the internet by default. Never let an LLM directly operate hazardous actuators without independent deterministic interlocks and emergency stop.

## 12. MVP and end-to-end vertical slice

**MVP 0.1:** Create entity → host realm → discover peer → authenticate → exchange signed capability manifest → delegate one bounded deterministic task → return verifiable result → audit → disconnect safely.

Included: minimal CLI/web UI, entity manifest, local identity keys, realm host/client, LAN discovery, authenticated transport, capability registry, one deterministic skill, task/result contracts, audit, persistence, and device simulator.

Excluded: global federation, marketplace, autonomous evolution, creature animation, custom PCB, physical actuator, multi-node tensor-parallel inference, public relay, and central cloud account.

### Acceptance
- Two devices discover and authenticate.
- Unknown peer cannot join or execute.
- Only approved skill runs.
- Quotas and timeout stop excessive work.
- Result includes task ID, status, output hash, provenance.
- Revocation blocks subsequent tasks.
- Host shutdown does not corrupt peer-local identity/memory.
- Network/log inspection confirms no private memory or secrets were exported.

## 13. Roadmap

0. Foundation and charter.  
1. Entity/device/capability/task schemas.  
2. Single-device entity runtime and CLI.  
3. Two-device LAN vertical slice.  
4. Simulator and one low-risk MCU adapter.  
5. Creator SDK, signing, packaging and local catalog.  
6. Organization Realm with roles, audit and deployment.  
7. Federated realms and trust exchange.  
8. Commercial readiness, support, licensing, distribution.

Each stage has a measurable exit gate. Security and data-integrity failures block release.

## 14. Project management and control

Workstreams: product/domain; runtime; network/realm; hardware/firmware; UX; security/privacy; QA/release/docs.

Required controls: WBS/backlog, milestone plan, dependency map, ADRs, risk register, requirements traceability, test plan, release checklist, changelog, status report, handoff note. Weekly planning chooses one measurable outcome and limits work in progress. Every code change uses branch, tests, review, merge, and evidence update.

Evidence labels: PASS, FAIL, NOT RUN, BLOCKED, ASSUMED. Human product owner remains accountable for scope, legal terms, physical safety, and public release.

## 15. Commercial hypotheses

Possible revenue: certified hardware kits; enterprise self-hosted realm deployment; integration and support; lifecycle/security maintenance; optional hosted relay; optional creator marketplace. Basic local operation should not require subscription. Do not monetize by taking private memory or selling user data. Validate demand and willingness to pay before pricing.

## 16. Related repositories and composition

The target repository was empty before project initialization. Related repositories have complementary roles:

- [SSG / repo 4](https://github.com/metsam-mastem/4): graph-first knowledge, provenance, visual projections; strongest fit for graph/provenance adapter.
- [SOVEREIGN Workbench / repo 1](https://github.com/metsam-mastem/1): local-first Git infrastructure and offline development workspace; creator/workbench and Git Bundle exchange.
- [GTC](https://github.com/metsam-mastem/GTC): hardware/device knowledge atlas and evidence registry.
- [Project Harvester](https://github.com/metsam-mastem/Project-Harvester-): optional source discovery and provenance-aware import.
- [Atomic-Z](https://github.com/metsam-mastem/Atomic-Z-Customi-Z): optional 3D customization and visual prototyping.
- [HAA-D-3](https://github.com/metsam-mastem/HAA-D-3): isolated graph/render/numerical patterns only after review; its current domain stays separate.
- [CORE-ON](https://github.com/metsam-mastem/CORE-ON): generic integrity/provenance patterns only; no domain merge.

**Decision:** keep LDU Core as the owner of entity identity, capability contracts, realm protocol, policy and runtime interfaces. Connect related projects through adapters, schemas and provenance-preserving import/export. No external source code was copied or merged in the documentation baseline.

## 17. Research leads

The conversation mentioned NIBIA Fabric, NVIDIA Personal AI Router, PHOS, libp2p, LocalCrew, and llama.cpp RPC. They are leads, not approved dependencies. Verify source, license, maintenance, security, supported platforms, and actual behavior before adoption. Distributed task collaboration is not the same as pooling devices to run one model via tensor parallelism; prove these as separate capabilities.

## 18. Delivered capabilities and implementation truth

### Delivered and present in the repository
- Project charter, product and architecture documentation, roadmap, risk register, ADRs and original SVG diagrams.
- Twelve JSON Schema contracts and twelve reference fixtures, validated by the Node/Ajv contract workflow.
- Python Seed CLI with local workspace initialization, encrypted-at-rest Ed25519 owner key, entity create/list/show/export/import.
- Detached Ed25519 manifest sign/verify with workspace-owner binding.
- JSONL audit events with sequence numbers, previous-event hashes and per-event hashes; owner-signed audit checkpoints and verification.
- Contract validation, Python tests and CLI smoke-test workflows.

### Not yet implemented or physically verified
- Rust native node, persistent network peer identity, mDNS discovery and authenticated peer sessions.
- Realm host/join/admission enforcement and cross-peer task execution.
- Cross-device trust store, key rotation/recovery and signed portable entity packages.
- Device simulator, firmware, PCB, hardware bench test and independent security review.
- Browser/mobile client, production runtime, global federation and commercial release.

**Evidence rule:** CI PASS verifies the checks executed by the workflows; it does not prove LAN, mobile, hardware or production behavior. Network and hardware acceptance remain NOT RUN.

## 19. Complete documentation package
See [documentation index](README.md) and [project home](00-project/PROJECT_HOME.md). The [conversation archive](../archive/CHAT-ORIGIN.md) preserves the user's prompts verbatim and the assistant's substantive design decisions as a normalized reconstruction. The exact rendered image-search thumbnails from the earlier chat were not available as transferable source files; the SVGs in this repository are original diagrams.


---

# Development Addendum v0.2 — From concept to buildable platform

## A. Machine-readable protocol contracts
The repository now contains JSON Schema Draft 2020-12 definitions for:
- Entity Manifest
- Capability Descriptor
- Realm Invitation
- Task Envelope and Task Result
- Device Descriptor
- Authorization Grant
- Audit Event
- Evolution Record

All nine v0.1 contracts now have reference fixtures and are included in the validation script.

Reference fixtures are under examples/v0.1. These contracts are the interoperability boundary for future Rust, TypeScript, Python, MCU and browser adapters. A schema is a contract, not proof of a running feature.

## B. Protocol profile refinement
Native peer networking prefers libp2p, with mDNS for LAN discovery and reviewed secure handshakes. The concrete language binding remains open pending a prototype spike. Browser UI talks to its local native node through an authenticated loopback gateway. Global relay/federation is deferred. JSON signing is planned around RFC 8785 JCS, noting that RFC 8785 is Informational rather than Internet Standards Track.

## C. Trust and permission refinement
Entity ID, peer ID, owner key, device identity and session key are separate. Authentication does not imply authorization. A task must reference a separately issued, scoped, expiring, quota-limited grant. Private memory is never part of a public manifest.

## D. Developer productivity
A Node-based contract validator and GitHub Actions workflow have been added. Run npm install and npm run validate:contracts. The workflow must be observed passing before this toolchain is considered verified. Developer workflow, PR template, feature issue template and a staged implementation backlog are included.

## E. New product opportunities
1. **Capability Passport:** signed capability and resource profile for every gadget.
2. **Explainable Delegation:** show why a peer received a task, what it can access, and why alternatives were rejected.
3. **Offline Project Capsule:** portable signed bundle of project brief, tasks, artifacts, source references and provenance for USB/LAN exchange.
4. **Simulator/Hardware Parity:** simulator and real device implement identical capability contracts.
5. **Realm Observability:** peer health, task traces, queue depth, resource use, policy denials and link quality without collecting private memory.
6. **Human-approved Evolution:** show a diff, test report and rollback point before a new entity revision becomes active.

## F. Current implementation truth
The repository now has schemas, fixtures, validation tooling and CI configuration. It still does not have a running entity runtime, peer networking, LAN room, firmware or custom hardware. CI and schema tests are pending observation on GitHub Actions. The next build target is local entity create/load/export, then the two-peer LAN vertical slice.


## G. Local entity bootstrap reference prototype
An isolated Python Seed CLI now exercises the first single-device lifecycle: initialize a workspace, generate a locally encrypted Ed25519 owner key, create a schema-validated entity descriptor, list/inspect it, and export/import an unsigned public descriptor bundle with SHA-256 integrity checking. It deliberately does not claim authenticity for an unsigned bundle. The prototype is not the production runtime language decision and has no networking, task execution, model inference, firmware or hardware control. See prototype/python/README.md and ADR-0009.

The next implementation increment is manifest signing/verification, append-only local audit, then a measured libp2p runtime spike and the first two-device LAN room.


## H. Owner-signed local manifests
The Seed prototype now has a detached Ed25519 signature sidecar for local entity manifests. Signing checks that the workspace owner key matches the entity owner key. Verification checks the sidecar identity, SHA-256 digest and Ed25519 signature over the exact manifest file bytes. Any byte-level change invalidates verification.

This is deliberately a local prototype profile. It does not yet establish cross-device trust, key rotation, multi-owner delegation or signed portable bundles. Production protocol signing must use the canonicalization profile and cross-language test vectors, not assume that the prototype's exact-file-byte approach is the final wire format.


## I. Signed local audit and provenance
Entity lifecycle operations now append JSONL audit events with monotonically increasing sequence numbers, previous-event hashes and per-event SHA-256 hashes. The owner can sign a checkpoint of the current chain head using the workspace Ed25519 key. Verification checks the full chain and the checkpoint signature, and reports whether the signed checkpoint covers the latest event.

The audit log is local and avoids private memory, prompts and credentials. A hash chain alone cannot stop an attacker who can rewrite the entire local file; a preserved owner-signed checkpoint anchors a specific prefix. External trust anchors, remote replication, immutable timestamping and key rotation remain future work.


## J. Native LAN networking direction
A source-backed spike now recommends a Rust native node as the leading prototype candidate, while retaining Python Seed for local identity/product contracts and browser UI as a local client. Initial transport profile: Tokio, TCP, Noise, Yamux, mDNS, Identify, Ping and Request-Response. QUIC is an optional benchmark. The Rust version must be a released pinned crate with Cargo.lock; do not use master versions without release validation.

Browser transport constraints, mobile local-network permissions, and global NAT traversal are treated as separate problems. The first network deliverable is a headless two-computer LAN node with persistent peer identity, authenticated encrypted connection, mDNS discovery and bounded resource controls. Realm admission and task execution follow only after the transport spike passes.


## K. Authoritative status and next build boundary (2026-12-10)

This section supersedes older status sentences in the historical addenda above. The repository currently has twelve schema/fixture pairs and a working local-only Python Seed reference prototype with local signing and audit checkpoints. The native LAN node is still a planned spike: no Rust runtime, mDNS discovery, authenticated peer handshake, Realm admission or cross-peer task execution is present yet. No physical hardware or firmware has been tested.

The next implementation target is intentionally narrow: a reproducible headless native node with persistent peer identity, LAN-only binding, discovery, authenticated encrypted peer session, bounded resources, and clean reconnect behavior. Only after that transport slice passes on two physical computers should task execution and Realm admission be layered on.

The product's portable packaging concept is specified separately in [Entity DNA Package Specification](02-domain/ENTITY_DNA_PACKAGE_SPEC.md). The package model now has a first machine-readable v0.1 manifest schema and fixture; archive packaging, signing, trust verification and import remain unimplemented.
