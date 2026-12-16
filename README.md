# LIVING DIGITAL UNIVERSE

A local-first, peer-to-peer ecosystem of portable intelligent entities with software brains, hardware bodies, evolvable capabilities and collaborative local/global worlds.

> **Build a world. Create an entity. Give it a body, a mind, skills and a place to collaborate.**

![LDU architecture](assets/diagrams/ldu-architecture.svg)

## Start here
- [Master project dossier](docs/LDU_MASTER_DOSSIER.md)
- [Project charter](docs/00-project/CHARTER.md)
- [System architecture](docs/03-architecture/SYSTEM_ARCHITECTURE.md)
- [Protocol profile](docs/03-architecture/PROTOCOL_PROFILE_V0.1.md)
- [MVP vertical slice](docs/06-delivery/MVP_VERTICAL_SLICE.md)
- [Developer workflow](docs/11-developer/DEVELOPER_WORKFLOW.md)
- [Python Seed prototype](prototype/python/README.md)
- [Implementation backlog](docs/11-developer/IMPLEMENTATION_BACKLOG.md)
- [Documentation index](docs/README.md)

## Machine-readable contracts
Twelve core JSON Schema contracts and reference fixtures live in schemas/v0.1 and examples/v0.1. The Knowledge Realm adds four v0.2 contracts (source, topic node, claim and graph edge) with fixtures. Run npm install followed by npm run validate:contracts. GitHub Actions validates contracts on pull requests and pushes to main.

## Knowledge Realm
The EKTA-derived Knowledge Atlas is integrated as a local-first subsystem: [Knowledge Realm specification](docs/12-knowledge-atlas/README.md), [Knowledge Forest](docs/12-knowledge-atlas/KNOWLEDGE_FOREST.md), [six initial thematic volumes](docs/12-knowledge-atlas/books/), [provenance model](docs/12-knowledge-atlas/PROVENANCE_AND_CLAIM_MODEL.md), [full-corpus indexing evidence](docs/12-knowledge-atlas/INDEXING_RUN_2026-12-16.md), and [integration backlog](docs/12-knowledge-atlas/INTEGRATION_BACKLOG.md). Build a local SQLite index using [the offline CLI](tools/README-KNOWLEDGE-ATLAS.md). The raw archives and extracted corpus remain in the separate offline package; do not commit private logs or unlicensed source files.

## Try the local prototype

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "prototype/python[dev]"
    ldu init --name "My Workshop"
    ldu entity create --name "Volt" --capability text.transform
    ldu entity list
    ldu entity sign <entity-id>
    ldu entity verify <entity-id>
    ldu audit list
    ldu audit sign
    ldu audit verify

The Python Seed prototype is experimental and local-only. It supports local entity identity, detached signatures and signed audit checkpoints, but not networking, task execution or hardware control.

## Current status
**Contract and local-bootstrap prototype.** The repository contains machine-readable contracts, a validator, CI and a Python reference CLI for local entity identity, signatures and audit. It does not yet contain a working peer runtime, LAN discovery, firmware, custom PCB or verified physical hardware.

## Principles
Local-first, hardware-native, capability-secured, adapter-based and evidence-driven. Related repositories are mapped for future adapter integration; no external source code was copied into this baseline.

## License
Not yet selected. Do not assume reuse rights until a license is added.

## CODEX — Identity, Encoding, Cryptography & Optical Systems
The CODEX knowledge and engineering realm covers AIDC, 1D/2D/3D symbologies, QR/Data Matrix, cryptography, steganography, watermarking, holography, scanners, optical inspection, anti-counterfeit design and secure offline verification. Start with [the CODEX Atlas](docs/13-code-identity-optics/README.md), [security architecture](docs/13-code-identity-optics/SECURITY_ARCHITECTURE.md) and [implementation blueprint](docs/13-code-identity-optics/IMPLEMENTATION_BLUEPRINT.md). This is an additive domain capability; existing LDU identity, authorization and audit contracts remain authoritative.
