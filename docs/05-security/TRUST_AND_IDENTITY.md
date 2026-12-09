# Trust, Identity & Key Lifecycle

## Separate identities
- Entity ID: durable product identity.
- Peer ID: cryptographic identity of a running node.
- Owner key: authority to control an entity.
- Device identity: physical device or secure-element identity.
- Session key: short-lived transport protection.

One entity may appear on multiple peers; one peer may host multiple entities. Do not collapse these identifiers.

## Admission
Discovery is not trust. A discovered peer is untrusted until it proves possession of its peer key, completes a secure handshake and is admitted by realm policy. Invitations are expiring hints, not permanent credentials.

## Authorization
Authorization follows authentication. A task references a grant scoped to issuer, target entity, capability, data scope, expiry, quotas and revocation epoch. A signature proves who sent a request, not that it is allowed.

## Key lifecycle
Generate owner keys locally using a vetted platform crypto provider. Keep private keys out of manifests, logs, shared backups and source control. Encrypted backup/export requires explicit user action. Rotation creates a signed transition from old key to new key. Lost-key recovery follows an owner-defined policy; no hidden central reset authority. Device-key compromise revokes the device identity without automatically destroying entity identity.

## Privacy
Public manifests expose minimum identity and approved capability metadata. Private memory, prompts, files, credentials, raw sensor data, device serials and location are never broadcast by default.