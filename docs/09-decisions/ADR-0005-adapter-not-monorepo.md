# ADR-0005: Integrate repositories through adapters

- Status: Accepted baseline
- Context: Existing repositories cover graph knowledge, hardware catalog, local Git workspace, source acquisition, and 3D visualization.
- Decision: LDU owns product/protocol. Integrate selected capabilities through stable adapters and provenance-preserving import/export. Do not merge whole repositories merely because they are adjacent.
- Consequences: Adapter maintenance, but preserved project identity, release cadence, and license boundaries.