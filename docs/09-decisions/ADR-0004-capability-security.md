# ADR-0004: Capability-based hardware and task security

- Status: Accepted baseline
- Context: Entities may be offered compute, files, sensors, or actuators by peers.
- Decision: Capabilities are declared, versioned, permission-scoped, quota-limited, and revocable. Unknown or unsafe capabilities are denied by default.
- Consequences: More explicit approvals and contract work; smaller blast radius.