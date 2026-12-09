# Roadmap & Stage Gates

| Phase | Outcome | Exit gate |
|---|---|---|
| 0. Foundation | charter, terms, boundaries, architecture | baseline review |
| 1. Contract prototype | entity/device/capability/task schemas | schema tests |
| 2. Single-device runtime | create and run local entity | restart/identity tests |
| 3. LAN vertical slice | two peers collaborate | MVP acceptance suite |
| 4. Device alpha | simulator then low-risk MCU board | bench + firmware tests |
| 5. Creator toolkit | SDK, packaging, signatures, local catalog | extension tests |
| 6. Organization realm | policy, roles, audit, local deployment | pilot acceptance |
| 7. Federation | realm-to-realm trust and exchange | interoperability/security tests |
| 8. Commercial readiness | support, licensing, lifecycle, distribution | release review |

## Critical path
Stable contracts → entity runtime → peer identity/transport → realm admission → task execution → audit/recovery. Hardware and rich UX may proceed as research tracks but must not delay the LAN slice.

## Stop/go
No phase advances on presentation quality alone. Each requires measurable exit evidence. Failed security or data-integrity gates block release regardless of feature completeness.