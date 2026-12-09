# ADR-0001: Local-first federation

- Status: Accepted baseline
- Context: Product must work as a LAN-hosted room while eventually supporting organization and global collaboration.
- Decision: Personal and LAN operation do not depend on a central service. Global connectivity is federation among independently administered realms.
- Consequences: More complex peer identity, trust, discovery, synchronization, and recovery; accepted to preserve user control and offline operation.