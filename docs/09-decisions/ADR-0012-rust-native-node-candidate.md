# ADR-0012: Rust as the leading native-node prototype candidate

- Status: Accepted for a measured prototype spike; not a permanent production-language lock.
- Context: LDU needs a native peer node for LAN discovery, secure identity, bounded streams and future hardware adapters. Browser runtimes have different network constraints and should not force the native node into a browser-only architecture.
- Decision: Prototype the native LDU node in Rust using rust-libp2p. Keep the Python Seed as a contract/product reference and keep browser UI as a client of the local node through an authenticated loopback gateway.
- Initial profile: Tokio, TCP, Noise, Yamux, mDNS, Identify, Ping and Request-Response. QUIC is an optional benchmark after the conservative TCP profile passes.
- Consequences: Native resource control and modular transports; Rust toolchain and Android/iOS integration add complexity. Version must be pinned to a released crate and Cargo.lock, not copied from repository master.
- Revisit after desktop LAN tests and Android/iOS feasibility spike. If mobile support or maintenance cost is unacceptable, compare Go and TypeScript alternatives against the same acceptance matrix.
