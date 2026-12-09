# Project Management Plan

## Operating model
One accountable product owner controls scope and release decisions. Project management coordinates requirements, dependencies, schedule, risks, and evidence. Technical leads own runtime, networking, hardware, UX, security, and QA domains.

## Workstreams
1. Product/domain.
2. Core runtime/entity identity.
3. Networking/realm protocol.
4. Hardware/firmware.
5. UX/visual system.
6. Security/privacy/trust.
7. QA/release/docs.

## Cadence
Weekly planning: one measurable outcome and capped WIP. Continuous blocker/evidence updates. Each milestone: architecture review, risk review, acceptance demo, decision log. Every change: branch, tests, review, merge, status update.

## Required artifacts
Project brief, charter, PRD, WBS/backlog, milestone plan, dependency map, ADR log, risk register, requirements traceability, test plan, release checklist, changelog, status report, handoff note.

## RACI
| Activity | Product owner | PM | Tech lead | Security/QA |
|---|---|---|---|---|
| Product scope | A | R | C | C |
| Schedule and risks | C | A/R | C | C |
| Architecture | C | C | A/R | C |
| Security gates | C | C | R | A |
| Acceptance tests | A | R | R | R |
| Public release | A | R | C | C |

A=accountable, R=responsible, C=consulted. A named human remains accountable for public release and physical safety.

## Change control
Each scope change states reason, impact, cost, risk, and affected requirements. Architectural changes require ADR. Breaking protocol changes require migration path. Do not silently merge unrelated repositories or replace established components without evidence.