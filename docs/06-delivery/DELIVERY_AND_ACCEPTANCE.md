# Deliverables, Verification & Release Gates

## Documentation baseline
Charter, manifesto, vision, PRD, architecture, domain glossary, hardware model, security model, MVP slice, roadmap, PM plan, risk register, repository integration review, ADRs, diagrams, and conversation-origin archive.

## Product deliverables
| Stage | Deliverable | Evidence |
|---|---|---|
| Discovery | journeys, constraints, source register | reviewed docs |
| Architecture | contracts, threat model, ADRs | schemas/review |
| Prototype | entity CLI/runtime, simulator | automated tests |
| LAN MVP | host/client, discovery, auth, task flow | two-device acceptance |
| Hardware alpha | one safe board adapter | bench report/firmware tests |
| Organization pilot | deployment, roles, audit, recovery | pilot sign-off |
| Federation beta | cross-realm handshake | interoperability test |
| Commercial v1 | support, upgrade, license, release process | release checklist |

## Evidence vocabulary
PASS = executed and passed; FAIL = executed and failed; NOT RUN = no evidence; BLOCKED = dependency/environment unavailable; ASSUMED = planning assumption not validated.

## Release checklist
Requirements traced to tests; protocol compatibility reviewed; threat model updated; dependency/license audit complete; SBOM generated; build reproducible; checksum verified; upgrade/rollback tested; user/admin docs and limitations published; no secrets/private data; owner approves.