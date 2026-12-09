# LDU Protocol Profile v0.1

**Status:** prototype baseline proposal. This profile narrows earlier generic transport language.

## Transport profile
- Native peers: libp2p is the preferred networking abstraction.
- LAN discovery: mDNS where supported; QR/manual invitation is the deterministic fallback.
- Secure channel: a reviewed libp2p Noise or TLS 1.3 handshake, selected by the concrete implementation. Plaintext is forbidden in production realms.
- Streams: multiplex independent protocol streams over authenticated peer connections; enforce per-peer and per-stream quotas.
- Browser UI: a local client of its own LDU node through an authenticated loopback-only gateway. Do not assume browser pages can open arbitrary TCP/UDP sockets.
- NAT traversal, public relays, DHT and federation are deferred beyond LAN MVP.

This is an architecture direction, not a claim that libp2p has been integrated. A short implementation spike must compare Rust and TypeScript bindings, mobile support, maturity, license, testability and maintenance before pinning a dependency.

## Application protocol
Versioned JSON message envelopes validated at ingress and egress. Binary payloads require content type, declared size, hash and explicit authorization. Message families: realm lifecycle; entity manifests; capability descriptors/grants; task request/progress/result/cancel; append-only audit references.

## Signing
Signed JSON must have deterministic bytes. Canonicalize with RFC 8785 JSON Canonicalization Scheme before signing. Keep signature metadata detached from the payload. Select key algorithms and envelope encoding in a separate ADR; do not invent cryptographic primitives.

## Compatibility
Schema IDs and spec fields are immutable within a published version. Additive optional fields may be introduced compatibly. Unknown required features are rejected with stable error codes. Breaking semantic changes require a major schema version and migration notes. Publish positive and negative fixtures for every schema.

## Safety
Bound input/output size, execution time, memory, concurrency and queue depth. A task references a grant; it does not grant itself permission. Capability manifests are descriptive, never executable. No remote shell, arbitrary code upload, ambient credentials or implicit filesystem access. Duplicate task IDs must return prior state or conflict, never silently execute twice.

## Open decisions
Implementation language, libp2p binding, key custody, signature envelope, gateway authentication, event log and firmware attestation remain open ADRs.