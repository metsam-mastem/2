# Protocol and Interoperability

## Contract-first rule
Every cross-component boundary has a versioned schema, compatibility policy, and conformance tests.

## Initial contracts
- Entity Manifest: identity and public capability declarations.
- Capability Descriptor: operation, version, inputs, outputs, permissions, resource budget, trust level.
- Realm Invitation: realm ID, host identity, expiry, nonce, protocol range.
- Peer Handshake: identity proof, negotiated protocol, ephemeral session keys.
- Task Envelope: task ID, issuer, capability, bounded input reference, deadline, quota, cancellation token.
- Task Result: task ID, status, output reference/hash, execution provenance, resource summary.
- Device Descriptor: hardware ID, firmware version, buses, power envelope, supported capability IDs.
- Evolution Record: parent version, changes, tests, signer, rollback reference.

## Compatibility
Use semantic versions. Unknown optional fields are ignored; unknown required features cause safe rejection. Breaking changes require major contract version and migration notes.

## Interoperability
Do not bind identity to one model vendor, agent framework, UI, database, or device family. Adapters translate to internal contracts; core domain types do not depend on vendor SDKs.