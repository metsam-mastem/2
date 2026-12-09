# LIVING DIGITAL UNIVERSE

A local-first, peer-to-peer ecosystem of portable intelligent entities with software brains, hardware bodies, evolvable capabilities and collaborative local/global worlds.

> **Build a world. Create an entity. Give it a body, a mind, skills and a place to collaborate.**

![LDU architecture](assets/diagrams/ldu-architecture.svg)

## Start here
- [Master project dossier](docs/LDU_MASTER_DOSSIER.md)
- [Project charter](docs/00-project/CHARTER.md)
- [Manifesto](docs/00-project/MANIFESTO.md)
- [System architecture](docs/03-architecture/SYSTEM_ARCHITECTURE.md)
- [Protocol profile](docs/03-architecture/PROTOCOL_PROFILE_V0.1.md)
- [MVP vertical slice](docs/06-delivery/MVP_VERTICAL_SLICE.md)
- [Developer workflow](docs/11-developer/DEVELOPER_WORKFLOW.md)
- [Implementation backlog](docs/11-developer/IMPLEMENTATION_BACKLOG.md)
- [Documentation index](docs/README.md)
- [Conversation origin archive](archive/CHAT-ORIGIN.md)

## Machine-readable contracts
JSON Schema contracts live in schemas/v0.1 and examples in examples/v0.1. Run npm install followed by npm run validate:contracts to validate the current fixtures. GitHub Actions runs the same check on pull requests and pushes to main.

## Product premise
Portable intelligent entities are durable identities whose brain, memory, skills, body, runtime and network adapters can evolve independently. Users can host local realms like LAN game rooms, collaborate over authenticated peer networks and optionally connect independent realms globally.

## Current status
**Contract/tooling foundation — pre-runtime.** This repository now contains specifications, governance artifacts, JSON Schemas, reference fixtures, a validator and a CI workflow. It does not yet contain a working peer runtime, LAN discovery, firmware, custom PCB, production service or verified LAN implementation. Check [Project Status](docs/07-management/PROJECT_STATUS.md).

## Principles
Local-first, hardware-native, capability-secured, adapter-based and evidence-driven. Related repositories are mapped for future adapter integration; no external source code was copied into this baseline.

## License
Not yet selected. Do not assume reuse rights until a license is added.
