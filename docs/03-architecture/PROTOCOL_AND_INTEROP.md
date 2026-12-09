# Protocol and Interoperability

## Contract-first rule
Every cross-component boundary has a versioned machine-readable schema, compatibility policy, positive/negative fixtures and conformance tests.

## Published v0.1 contracts
- Entity Manifest — schemas/v0.1/entity-manifest.schema.json
- Capability Descriptor — schemas/v0.1/capability-descriptor.schema.json
- Realm Invitation — schemas/v0.1/realm-invitation.schema.json
- Task Envelope — schemas/v0.1/task-envelope.schema.json
- Task Result — schemas/v0.1/task-result.schema.json

Peer Handshake, Device Descriptor, Evolution Record, authorization grants and audit events remain specified concepts but are not yet published machine-readable schemas. Do not treat them as implemented.

## Compatibility
Use semantic versions. Schema IDs and spec identifiers are immutable after publication. Additive optional fields may be added compatibly; unknown required features are rejected; breaking semantic changes require a major contract version and migration notes. Security-sensitive v0.1 objects reject unknown fields except within an explicitly bounded extensions object.

## Transport profile
See PROTOCOL_PROFILE_V0.1.md. libp2p is the preferred native peer abstraction; the actual implementation and language remain subject to a measured spike. Browser UI connects through a local authenticated gateway.

## Interoperability
Do not bind entity identity to one model vendor, agent framework, UI, database or device family. Adapters translate vendor/device APIs to stable LDU contracts. Never execute code from a manifest. A task request is not an authorization grant.
