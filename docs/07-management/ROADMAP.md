# Roadmap & Stage Gates

| Phase | Outcome | Exit gate | Current |
|---|---|---|---|
| 0. Foundation | charter, terms, boundaries, architecture | baseline reviewed | complete |
| 1. Contract prototype | schemas, fixtures, validation and compatibility | CI contract suite passes | in progress |
| 2. Single-device runtime | create/load/export entity and deterministic capability | restart, identity and audit tests | pending |
| 3. LAN vertical slice | two peers collaborate | MVP acceptance and security suite | pending |
| 4. Device alpha | simulator then low-risk MCU adapter | bench, firmware and safety tests | pending |
| 5. Creator toolkit | SDK, packaging, signatures, local catalog | extension conformance | pending |
| 6. Organization realm | policy, roles, audit and local deployment | pilot acceptance | pending |
| 7. Federation | realm-to-realm trust and exchange | interoperability/security tests | pending |
| 8. Commercial readiness | support, licensing, lifecycle and distribution | release review | pending |

## Critical path
Published contracts → local entity identity → node identity and secure transport → realm admission → task authorization/execution → audit and recovery. Hardware and rich UX are parallel research tracks but must not delay the LAN slice.

## Stop/go
No phase advances on presentation quality alone. Each requires measurable evidence. Failed security, privacy or data-integrity gates block release regardless of feature completeness.
