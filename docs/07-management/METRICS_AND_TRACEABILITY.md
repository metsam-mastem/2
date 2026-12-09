# Metrics & Requirements Traceability

## Product metrics
Time to first entity; LAN discovery success/latency; admission and handshake success; task completion/timeout/latency; resource overhead per idle peer/task; integrity after host loss; unauthorized task attempts denied; private-data leakage tests (target zero); adapter conformance; upgrade rollback success.

## Quality metrics
Automated coverage of critical contracts; open critical/high findings; dependency/license audit completeness; release reproducibility; documentation freshness; unresolved ADR count.

## Traceability
| Requirement | Design component | Test | Evidence | Status |
|---|---|---|---|---|
| FR-001 | Manifest/identity store | T-ENTITY-001 | pending | NOT RUN |
| FR-004 | Realm host | T-REALM-001 | pending | NOT RUN |
| FR-005 | LAN discovery | T-NET-001 | pending | NOT RUN |
| FR-006 | Admission/auth | T-SEC-001 | pending | NOT RUN |
| FR-008 | Task executor | T-TASK-001 | pending | NOT RUN |
| FR-010 | Memory boundary | T-PRIV-001 | pending | NOT RUN |

No baseline metric is claimed until measured on declared hardware and network conditions.