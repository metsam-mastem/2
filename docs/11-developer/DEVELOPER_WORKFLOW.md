# Developer Workflow & Productivity System

## Goal
Move from idea → reproducible issue → branch → tested change → review → merged release without reconstructing hidden chat context.

## Repository map
- schemas/: machine-readable public contracts.
- examples/: valid reference fixtures.
- prototype/python/: experimental local entity bootstrap CLI.
- docs/: product, architecture, security and governance.
- src/: future production runtime packages after language decision.
- tests/: contract, integration and security tests.
- tools/: generators, validators and release automation.

## Run the current prototype
From repository root:

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "prototype/python[dev]"
    ldu doctor
    ldu init --name "My Workshop"
    ldu entity create --name "Volt" --capability text.transform
    ldu entity list
    pytest prototype/python/tests -q

The Python Seed prototype is local-only. It creates an encrypted owner key and validated entity descriptor; it does not yet create signed manifests or network peers.

## Contributor path
1. Read root README and master dossier.
2. Read the relevant ADR and protocol profile.
3. Select one issue with explicit acceptance criteria.
4. Create a focused branch.
5. Change the smallest contract/code surface.
6. Run formatting, schema, unit, integration and security checks relevant to the change.
7. Update docs, fixtures, compatibility notes and traceability.
8. Open a PR with evidence and risk notes.
9. Resolve review comments; merge only after checks.
10. Update status and changelog.

## Issue contract
Problem; observable outcome; scope and exclusions; Given/When/Then acceptance; contracts touched; security/privacy boundary; resource envelope; evidence commands.

## PR contract
Purpose and linked issue; ADR impact; schema/API/event changes; tests actually executed; security/privacy impact; migration notes; rollback plan.

## Definition of Done
A change is not done because it compiles on one machine. Acceptance, tests, docs, provenance, compatibility, security impact and rollback must be addressed. Never claim a green check unless the workflow actually ran.

## Developer productivity backlog
- ldu doctor: runtime versions, ports, storage, adapters and network permissions.
- ldu init: local owner identity and first entity.
- ldu realm create/join/list/leave: room lifecycle.
- ldu entity inspect/export/import: portable entity lifecycle.
- ldu task run/status/cancel: bounded task operation.
- ldu dev validate: schema and fixture validation.
- ldu dev explain: explain which contract, capability and policy allowed/denied an action.
- ldu dev trace: correlate task, peer, capability and audit events.
- ldu pack: reproducible signed entity/skill bundles.

Only doctor, init and local entity create/list/show/export/import exist in the prototype. Other commands are requirements, not existing executables.
