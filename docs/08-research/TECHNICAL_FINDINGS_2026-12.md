# Technical Findings — December 2026

**Research status:** source-backed architecture leads; not yet a dependency audit or implementation benchmark.

## 1. libp2p is a substrate, not a complete product
The official specification set includes peer IDs/keys, connection upgrades, mDNS, Noise, TLS, QUIC, WebRTC, relay and pubsub. The specs repository explicitly describes its specifications as incomplete and evolving. Therefore LDU should depend on a pinned implementation and a small supported profile, not assume every transport/protocol is equally mature. Source: https://github.com/libp2p/specs

## 2. LAN discovery and global discovery are separate problems
mDNS is a strong fit for zero-configuration local discovery. Global peer routing, rendezvous, relays, hole punching and browser NAT traversal are different mechanisms with different operational/security assumptions. Keep LAN MVP independent from public infrastructure. Source: https://github.com/libp2p/specs

## 3. Browser peers have different network constraints
Browser runtimes cannot generally open arbitrary raw TCP/UDP sockets. WebRTC/WebTransport or a local native node/gateway is needed depending on the deployment. LDU's initial recommendation is a native node plus authenticated loopback UI gateway, then evaluate browser-native peer support separately. Sources: https://docs.libp2p.io and https://github.com/libp2p/docs

## 4. A peer can have multiple roles
An edge agent may simultaneously act as client, server or relay, and may exchange multiple independent streams over one authenticated transport. LDU's node role model should therefore be capability- and policy-based, not hard-coded as "client" versus "server". Source: https://datatracker.ietf.org/meeting/127/materials/slides-127-gaia-libp2p-agntcy-networking-the-internet-of-agents-00

## 5. Distinguish orchestration from distributed inference
Delegating a task to a peer that has a capability is much simpler than splitting one model's tensor execution across multiple machines. The MVP should prove task orchestration, not promise distributed model inference. Multi-node inference needs separate benchmarks, bandwidth models, fault handling and model-runtime integration.

## 6. New product opportunities worth validating
- **Capability passport:** a signed, machine-readable profile for what a gadget can do, under which permissions and resource limits.
- **Entity portability:** export a signed manifest plus selected skills/persona; memory export is separately opt-in and encrypted.
- **Explainable delegation:** show why a task was routed to a particular peer, what it may access, and why other peers were excluded.
- **Offline project capsules:** portable signed bundles containing project brief, source references, tasks, artifacts and provenance for USB/LAN handoff.
- **Device simulator parity:** simulator and physical device expose identical capability contracts, enabling development before hardware exists.
- **Realm observability:** task traces, peer health, queue depth, resource use, policy denials and network quality without collecting private memory.
- **Human-approved evolution:** capability changes create a diff, tests and rollback point before activation.

## Sources and caveats
The findings above support architectural choices, not a claim that these components are already integrated. Re-check implementation status, license, security advisories and platform support before pinning dependencies. The official libp2p specs repository itself states that the specification set is incomplete.
## 7. Canonical JSON is useful, but RFC 8785 is informational
RFC 8785 defines deterministic JSON canonicalization for repeatable hashing/signing, including property sorting and constrained JSON number/string handling. It is an Informational RFC, not an Internet Standards Track specification. LDU should use a tested implementation and publish cross-language test vectors before signing production artifacts. Source: https://www.rfc-editor.org/rfc/rfc8785.html

## 8. Important protocol refinement
The first contract set now includes entity, capability, invitation, task, result, device, authorization grant, audit event and evolution record schemas. These are the shared language between software agents and physical gadgets. A device advertises only a bounded capability contract; it does not expose raw GPIO, shell or unrestricted memory as a capability by default.

## Research references
- libp2p protocol specifications: https://github.com/libp2p/specs
- libp2p browser/WebRTC guide: https://github.com/libp2p/docs
- RFC 8785 (Informational): https://www.rfc-editor.org/rfc/rfc8785.html
- IETF Agentic Systems networking discussion: https://datatracker.ietf.org/meeting/127/materials/slides-127-gaia-libp2p-agntcy-networking-the-internet-of-agents-00
