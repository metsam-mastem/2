# Living Digital Universe — Project Home

> **A world you can build, own, connect, and evolve.**

Living Digital Universe (LDU) is a proposed local-first, hardware-native, peer-to-peer ecosystem in which people create portable intelligent entities. An entity may be software-only, embodied in a physical device, or distributed across several devices. Entities retain identity and authorized memory while moving between personal computers, local realms, workplaces, labs, and federated global worlds.

## Navigation
- [Project charter](CHARTER.md) · [Manifesto](MANIFESTO.md)
- [Conversation origin](../../archive/CHAT-ORIGIN.md)
- [Product vision](../01-product/PRODUCT_VISION.md) · [PRD](../01-product/PRD.md)
- [System architecture](../03-architecture/SYSTEM_ARCHITECTURE.md)
- [Entity specification](../02-domain/ENTITY_SPEC.md)
- [Local Realm](../03-architecture/LOCAL_REALM.md)
- [Hardware platform](../04-hardware/HARDWARE_PLATFORM.md)
- [Security model](../05-security/SECURITY_MODEL.md)
- [MVP vertical slice](../06-delivery/MVP_VERTICAL_SLICE.md)
- [Roadmap](../07-management/ROADMAP.md) · [Project management](../07-management/PROJECT_MANAGEMENT_PLAN.md)
- [Risk register](../07-management/RISK_REGISTER.md)
- [Repository integration](../08-research/REPOSITORY_INTEGRATION.md)
- [Decision records](../09-decisions/README.md)

## Status at inception
**Phase:** discovery / architecture baseline. **Implemented here:** documentation, project models, and original vector diagrams only. **Not implemented:** runtime, discovery daemon, SDK, firmware, PCB, local-world host, mobile client, federation, marketplace, or production security controls.

## Product thesis
An intelligent entity is not merely a prompt, chatbot, or model endpoint. It is a portable, permissioned identity whose brain, memory, skills, senses, body, runtime, and network adapters are separately replaceable.

## First proof
Create two entities on two devices; discover and authenticate them on one LAN; exchange signed capability manifests; delegate a bounded task; return a verifiable result; preserve local identity and private data when the host disappears.

## Decision principle
Build the smallest reliable substrate that can grow into the larger world. Do not start with a centralized platform, full game engine, token economy, or custom silicon.