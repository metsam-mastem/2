# Local Realm — LAN Room Specification

## User experience
A user selects **Create World** on a computer. The host advertises a realm on the LAN. Others discover it, inspect its public description, authenticate, request admission, and join with one or more entities.

## Lifecycle
1. Create realm ID, owner key, policy, and retention rules.
2. Bind to an explicitly selected network interface.
3. Advertise through mDNS/DNS-SD or QR invitation with short-lived rendezvous token.
4. Client discovers host and validates its identity.
5. User approves peer and scopes permissions.
6. Peers exchange signed manifests and negotiate protocol versions.
7. Task is proposed, policy-checked, accepted, executed under quota, and audited.
8. Peer leaves or is revoked; sessions and tokens are invalidated.

## MVP topology
A coordinator manages admission and task assignment. Compute stays on participating peers. Host is not trusted with private entity memory by default.

## Network choices
LAN discovery: mDNS/DNS-SD with QR/manual fallback. Transport: TLS 1.3 or reviewed libp2p secure transport. NAT traversal/relays deferred; never silently expose LAN service to internet. Cross-subnet discovery uses managed configuration, not broad scanning.

## Controls
Explicit interface selection, invitation expiry, peer authentication, per-capability authorization, quotas, rate limits, timeouts, cancellation, audit, revocation, safe shutdown.

## Host loss
MVP may terminate active sessions clearly and preserve peer-local state. Automatic leader election and seamless failover are not MVP promises.

## Acceptance
Two devices discover, authenticate, join, publish public manifests, run a bounded task, receive result, and leave. An unauthorized device cannot execute. Host shutdown does not corrupt peer-local identity or private memory.