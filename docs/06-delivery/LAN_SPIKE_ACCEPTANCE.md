# LAN Native Node Spike — Acceptance

## Scope
A headless native node; no model inference, remote execution, public relay or physical actuator.

## User story
As a user on a private LAN, I can start a node, discover another LDU node, see its stable peer identity, establish an authenticated encrypted session and observe clean connect/disconnect events.

## Acceptance criteria
- Peer ID is generated once and persists across restart.
- Node binds only to configured LAN interfaces.
- mDNS discovers supported peers on the same LAN; manual address is a fallback.
- Unknown or identity-mismatched peers are not treated as trusted.
- Transport is encrypted and authenticated.
- Connection, stream, queue, payload and timeout limits are explicit.
- Peer discovery does not automatically admit the peer to a realm.
- No network listener is exposed to public interfaces unless explicitly configured.
- Logs contain peer IDs and operational status, not prompts, private memory or secrets.
- Disconnect/restart leaves local entity and owner identity intact.

## Test topology
Two physical computers on the same Wi-Fi/Ethernet network; later add a third node, guest network/client isolation, multiple interfaces and Android device.

## Out of scope
NAT traversal, relay, DHT, global federation, task execution, distributed inference, browser direct peer mode and hardware control.
