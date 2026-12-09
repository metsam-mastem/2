# ADR-0002: Portable entity identity

- Status: Accepted baseline
- Context: Model, device, or UI may be replaced without losing the logical entity.
- Decision: Entity identity is separate from model provider, runtime, memory backend, hardware body, and visual representation.
- Consequences: Requires versioned manifests, provenance, migration tools, and explicit memory portability controls. Identity continuity does not imply automatic transfer of private memory.