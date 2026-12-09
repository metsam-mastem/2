# Network Stack Spike — December 2026

**Decision class:** prototype direction, not production lock-in.  
**Product target:** native local realm first; browser/mobile clients later.

## Findings from primary sources

### Rust libp2p
- The Rust implementation is an actively maintained modular networking stack. Its repository separates core transport/multiplexer, swarm, application protocols and transport implementations.
- The current docs.rs listing surfaced libp2p 0.57.1, while the repository manifest on master reports 0.58.0. Do not copy master versions blindly; select a released version and commit Cargo.lock during the spike.
- Recent releases moved to explicit feature selection; the feature set must be intentionally declared rather than relying on a broad default.
- The Tokio mDNS behavior discovers other libp2p peers on the local network and integrates with the swarm.
- The Rust request-response implementation exposes configurable concurrent stream limits; the application must set conservative payload, stream and queue limits.

Sources:
- https://github.com/libp2p/rust-libp2p
- https://docs.rs/crate/libp2p/latest
- https://libp2p.github.io/rust-libp2p/libp2p/mdns/index.html
- https://github.com/libp2p/rust-libp2p/blob/master/protocols/request-response/CHANGELOG.md

### Browser connectivity
- Browser networking has a different transport envelope from native peers. js-libp2p documents browser transports such as WebSocket, WebTransport and WebRTC; raw TCP is not available in browsers.
- The browser-connectivity guide notes that a WebTransport session still needs peer identity authentication (Noise handshake) to bind the peer identity and certificate/session.
- Current documentation shows browser support is evolving across implementations. Do not assume feature parity between native Rust, Rust/Wasm, Node.js and browser runtimes.

Sources:
- https://libp2p.io/docs/browser-connectivity/
- https://libp2p.io/docs/webtransport/
- https://github.com/libp2p/js-libp2p/blob/main/doc/CONFIGURATION.md

### Global NAT traversal is not an MVP requirement
Hole punching is a multi-stage system involving reachability checks, relay reservations and coordinated direct connection attempts. It increases operational and abuse surface. LDU should prove local discovery and authenticated LAN sessions first; relay and NAT traversal remain later federation work.

Source:
- https://docs.libp2p.io/concepts/hole-punching/

## Recommended native LAN profile
Prototype a Rust native node with:
- Tokio runtime.
- TCP + Noise + Yamux as the conservative baseline.
- mDNS discovery.
- Identify and Ping for peer metadata/health.
- Request-Response for the first bounded task envelope/result.
- Explicit connection, stream, queue, payload and timeout limits.
- JSON Schema validation at protocol ingress/egress.
- A small authenticated loopback gateway for local browser UI.

QUIC may be benchmarked as an additional transport after the TCP profile works. Do not turn on relay, DHT, AutoNAT, hole punching or public listeners in the first LAN build.

## Why Rust is the leading native candidate
It gives a native runtime with low-level resource control, modular transport features and a path to desktop/embedded adapters. The existing Python Seed remains the local product-contract prototype; the browser UI remains a separate client. Rust is a candidate for the native node, not yet a permanent production language commitment.

## Spike acceptance matrix
| Dimension | Test | Pass criterion |
|---|---|---|
| Build reproducibility | pinned toolchain + Cargo.lock | clean CI build |
| LAN discovery | two hosts on same subnet | discover within 5 seconds on supported LAN |
| Identity | persistent peer key | same Peer ID after restart |
| Secure channel | authenticated encrypted connection | reject invalid/unknown peer identity |
| Request/response | bounded test task | correct response and provenance |
| Resource control | flood/oversize tests | enforce stream, size, queue and timeout caps |
| Recovery | restart/disconnect | clean reconnect without identity loss |
| Platform | Linux, Windows, macOS; Android feasibility | documented support matrix |
| Browser gateway | local UI client | loopback-only, authenticated, origin-checked |

## Explicit unknowns
Android mDNS permissions and background execution; iOS local-network entitlement and lifecycle; Windows multicast/firewall behavior; corporate Wi-Fi client isolation; multi-interface discovery; battery and thermal budgets. These require device tests, not assumptions.

## Next implementation slice
A headless native node that prints its Peer ID, listens only on a configured LAN interface, discovers peers with mDNS, reports peer connect/disconnect and answers a harmless Ping. Only after this passes should request-response tasks be added.
