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
    ldu entity sign <entity-id>
    ldu entity verify <entity-id>
    ldu audit list
    ldu audit sign
    ldu audit verify
    pytest prototype/python/tests -q

The Python Seed prototype is local-only. It creates an encrypted owner key, schema-valid entity descriptors, detached signatures and a hash-chained audit log. It does not yet create network peers or execute tasks.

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

## Definition of Done
Acceptance, tests, docs, provenance, compatibility, security impact and rollback must be addressed. Never claim a green check unless the workflow actually ran.

## Developer productivity backlog
- ldu doctor/init: environment and workspace bootstrap.
- ldu entity create/list/show/export/import/sign/verify: local entity lifecycle.
- ldu audit list/sign/verify: local provenance and tamper detection.
- ldu realm create/join/list/leave: future realm lifecycle.
- ldu task run/status/cancel: future bounded task operation.
- ldu dev validate/explain/trace: future contract and policy diagnostics.
- ldu pack: future reproducible signed entity/skill bundles.

Only the first three command groups exist in the Python reference prototype. Realm, task and advanced dev commands are requirements, not existing executables.
