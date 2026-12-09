# Project Status — Contract & Developer Tooling Increment

**Date:** 2026-12-09  
**Phase:** 1 — contract prototype  
**Repository:** metsam-mastem/2  
**Status:** schemas, fixtures, validator and CI workflow added; runtime implementation not started.

## Completed
- Phase 0 documentation foundation merged.
- Five JSON Schema Draft 2020-12 contracts added: entity manifest, capability descriptor, realm invitation, task envelope and task result.
- Two reference fixtures added for entity and capability.
- Node-based contract validator added with positive fixture checks and negative security checks.
- GitHub Actions workflow added to run contract validation on pull requests and pushes to main.
- Developer workflow, implementation backlog, trust/identity guidance, protocol profile and contract-test strategy added.
- Protocol ambiguity narrowed: libp2p is the preferred native peer abstraction; transport binding remains subject to implementation spike; browser UI uses a local gateway.
- Technical research findings recorded with source links.

## Not yet verified
- The workflow has been committed on a feature branch but has not yet run on GitHub Actions.
- Schema/fixture validation has not yet been executed in a real runner.
- No runtime, CLI, local node, LAN discovery, peer authentication, task executor, simulator, firmware or PCB exists yet.
- No independent security review or hardware bench test has run.

## Next actions
1. Observe CI result and fix any schema or validator defects.
2. Add negative fixtures for invitation/task/result and compatibility tests.
3. Decide and prototype a concrete libp2p binding.
4. Implement local entity create/load/export with stable identity and append-only audit.
5. Implement the two-peer LAN slice with admission, grants, deterministic task and revocation.

## Evidence vocabulary
PASS, FAIL, NOT RUN, BLOCKED, ASSUMED. A workflow that has not run is NOT RUN. Documentation and diagrams do not count as implementation evidence.
