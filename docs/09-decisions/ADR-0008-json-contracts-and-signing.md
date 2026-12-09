# ADR-0008: JSON Schema contracts and canonical signing

- Status: Accepted baseline.
- Context: Protocol needs human-debuggable contracts and deterministic signatures.
- Decision: Publish JSON Schema Draft 2020-12 contracts for v0.1; validate boundaries; canonicalize signed JSON with RFC 8785 JCS; keep signatures detached. Concrete key algorithms and envelope encoding require a separate ADR.
- Consequences: Broad tooling/language support; payloads must be bounded and binary media referenced by hash/content type rather than embedded without limit.