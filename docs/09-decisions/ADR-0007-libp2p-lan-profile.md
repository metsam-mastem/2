# ADR-0007: Native peer networking profile

- Status: Accepted for prototype direction; implementation choice remains subject to spike.
- Context: LDU needs local discovery, authenticated peer identity, secure channels, multiplexed streams and a future federation path. Earlier wording mixed a TLS handshake with a networking abstraction.
- Decision: Prefer libp2p for native peer networking; mDNS for LAN discovery where available; reviewed Noise/TLS secure handshakes; bounded multiplexed streams. Browser UI connects to its local node through an authenticated loopback gateway.
- Consequences: Avoids inventing discovery/transport primitives, but adds implementation-language and dependency choices. Audit maturity, license, mobile support and maintenance. No public relay or internet exposure in MVP.
- Revisit if the implementation spike shows unacceptable platform, performance or maintenance limitations.