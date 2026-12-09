# Product Requirements Document

**Target:** MVP 0.1 — LAN entity collaboration. P0 = essential; P1 = next; P2 = later.

| ID | Requirement | Priority | Acceptance evidence |
|---|---|---|---|
| FR-001 | Create/import entity with stable identity | P0 | manifest validates; identity survives restart |
| FR-002 | Separate persona and capability refs | P0 | update independently |
| FR-003 | Run one local deterministic or model skill | P0 | task test passes |
| FR-004 | Host a local realm | P0 | host advertises on LAN |
| FR-005 | Discover peers on same subnet | P0 | two clients discover within timeout |
| FR-006 | Authenticate and admit peer explicitly | P0 | unknown peer cannot execute |
| FR-007 | Exchange signed capability manifests | P0 | signature/schema validation |
| FR-008 | Delegate bounded task | P0 | result has ID, status, provenance |
| FR-009 | Revoke peer and terminate sessions | P0 | revoked peer denied |
| FR-010 | Keep private memory local by default | P0 | no memory export in network test |
| FR-011 | Entity package export/import | P1 | identity/public manifest round-trip |
| FR-012 | Hardware adapter interface | P1 | simulator conformance tests |
| FR-013 | Host recovery/failover | P1 | recovery test |
| FR-014 | Visual entity/world interface | P1 | accessible status and controls |
| FR-015 | Cross-realm federation | P2 | signed trust and policy |
| FR-016 | Creator marketplace | P2 | licensing, signing, moderation, revocation |

## Non-functional
Offline P0 operation; authenticated encrypted peer links; no arbitrary code from manifests; task quotas/timeouts/cancellation; export/deletion controls; redacted logs; visible resource use; safe protocol-version negotiation; accessible UI.

## MVP exclusions
Custom PCB, global account system, marketplace, autonomous self-modification, multi-node tensor parallelism, public internet peer discovery.