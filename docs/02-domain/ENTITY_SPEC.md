# Intelligent Entity Specification

## Definition
An Entity is a stable logical identity that declares and composes capabilities. It is not synonymous with an LLM, process, device, avatar or agent framework.

## Composition
- Identity: immutable entity ID, owner/controller, key references, creation and lineage.
- Persona: display name, visual profile, interaction style, language and accessibility.
- Brain: reasoning, perception, planning or deterministic control engines.
- Memory: private local stores and explicitly scoped shared memory.
- Capabilities: versioned operations with input/output contracts, permissions and resource limits.
- Body: hardware or virtual device attachments.
- Senses and actuators: declared inputs and approved outputs.
- Runtime: process/container/sandbox executing an authorized capability.
- Network: peer identity, realm membership and communication policy.
- Evolution record: parent versions, changes, tests, signer and rollback target.

## Invariants
1. Entity ID persists when model, hardware or persona changes.
2. Private memory is not part of a public manifest.
3. Every capability is versioned and permission-scoped.
4. Hardware claims require conformance evidence.
5. Composition is inspectable and exportable.
6. Fork/fusion creates lineage events; source entities are never silently overwritten.
7. Deactivation, deletion and key rotation are owner-controlled.
8. An entity ID, peer ID, owner key, device identity and session key are distinct.

## Canonical v0.1 manifest
The machine-readable contract is at ../../schemas/v0.1/entity-manifest.schema.json. The validated example is ../../examples/v0.1/entity-volt.json. The schema deliberately excludes private memory content, credentials and executable code.

## Important scope distinction
The manifest declares identity and public capability IDs. Detailed capability contracts live in Capability Descriptors. A body reference is not proof that a physical device is safe or certified; conformance evidence is a separate artifact.
