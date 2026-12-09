# Intelligent Entity Specification

## Definition
An **Entity** is a stable logical identity that declares and composes capabilities. It is not synonymous with an LLM, process, device, avatar, or agent framework.

## Composition
- Identity: immutable entity ID, owner/controller, key refs, creation and lineage.
- Persona: display name, visual profile, interaction style, language, accessibility.
- Brain: reasoning, perception, planning, or deterministic control engines.
- Memory: private local stores, scoped shared memory, retention/export policy.
- Skills: versioned tools/workflows with declared inputs, outputs, permissions, resource needs.
- Body: hardware or virtual device attachments.
- Senses: camera, microphone, telemetry, environment and user inputs.
- Actuators: approved outputs (LED, audio, motor, relay, software action).
- Runtime: process/container/sandbox executing a capability.
- Network: peer identity, realm membership, communication policy.
- Evolution record: parent versions, changes, tests, signer, rollback target.

## Invariants
1. Entity ID persists when model, hardware, or persona changes.
2. Private memory is not in a public manifest.
3. Every capability is versioned and permission-scoped.
4. Hardware claims require conformance evidence.
5. Composition is inspectable and exportable.
6. Fork/fusion creates lineage events; never silently overwrites sources.
7. Deactivation, deletion, and key rotation are owner-controlled.

## Illustrative manifest
```json
{
  "spec": "ldu.entity/v0.1",
  "entity_id": "urn:ldu:entity:example:01",
  "display_name": "Volt",
  "owner_key_id": "key:owner-local",
  "persona_ref": "persona://volt/1",
  "brain_profiles": [{"kind": "signal", "runtime": "local", "ref": "brain://dsp-rule-engine/1"}],
  "skills": [{"id": "audio.classify", "version": "0.1.0", "permissions": ["audio.read"]}],
  "body": [{"device_id": "device:board-001", "adapter": "ldu.device/0.1"}],
  "memory_policy": {"private_by_default": true, "shared_scopes": []},
  "network_policy": {"realm_join": "approval-required"},
  "resource_budget": {"cpu_percent": 20, "memory_mb": 256, "task_timeout_s": 30},
  "provenance": {"created_by": "owner-key", "parent_entities": []}
}
```

Illustrative only; a machine-checked schema is required before implementation.