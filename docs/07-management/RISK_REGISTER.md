# Risk Register

| ID | Risk | Likelihood / impact | Mitigation |
|---|---|---|---|
| R-01 | Scope balloons into game + OS + hardware + cloud | High / High | protect LAN slice; phase gates |
| R-02 | Peer execution creates remote-code exposure | High / Critical | allowlist, sandbox, auth, threat tests |
| R-03 | Host becomes single point of failure | Medium / High | peer-local persistence; later recovery |
| R-04 | Model/runtime incompatibility | High / Medium | provider-neutral contracts and adapters |
| R-05 | Private memory leaks between realms | Medium / Critical | private-by-default; scoped export |
| R-06 | Custom hardware before user value is proven | High / High | off-the-shelf first; build-vs-buy gate |
| R-07 | Power/thermal/EMI issues | Medium / High | bench validation and safe power design |
| R-08 | Licensing uncertainty in reused code/assets | Medium / High | license/provenance audit |
| R-09 | Distributed inference assumptions fail | High / Medium | distinguish task collaboration from tensor parallelism |
| R-10 | Visual UX hides operational state | Medium / Medium | status-first UI and operator view |
| R-11 | Federation expands attack surface | High / Critical | defer until LAN trust model is proven |
| R-12 | AI docs overstate implementation | Medium / High | evidence vocabulary and verification ledger |

Critical security, data-loss, safety, license, or release risks block release. Architecture-affecting assumptions must be recorded and validated.