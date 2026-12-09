# Documentation Index

## Primary entry points
- [LDU Master Project Dossier](LDU_MASTER_DOSSIER.md) — consolidated product and architecture.
- [Project home](00-project/PROJECT_HOME.md)
- [Charter](00-project/CHARTER.md)
- [Manifesto](00-project/MANIFESTO.md)
- [Product vision](01-product/PRODUCT_VISION.md)
- [PRD](01-product/PRD.md)

## Architecture and contracts
- [System architecture](03-architecture/SYSTEM_ARCHITECTURE.md)
- [Local Realm](03-architecture/LOCAL_REALM.md)
- [Protocol interoperability](03-architecture/PROTOCOL_AND_INTEROP.md)
- [Protocol profile v0.1](03-architecture/PROTOCOL_PROFILE_V0.1.md)
- [Entity specification](02-domain/ENTITY_SPEC.md)
- [Trust and identity](05-security/TRUST_AND_IDENTITY.md)
- [Contract test strategy](06-delivery/CONTRACT_TEST_STRATEGY.md)

## Developer and delivery
- [Developer workflow](11-developer/DEVELOPER_WORKFLOW.md)
- [Implementation backlog](11-developer/IMPLEMENTATION_BACKLOG.md)
- [MVP vertical slice](06-delivery/MVP_VERTICAL_SLICE.md)
- [End-to-end lifecycle](06-delivery/END_TO_END_LIFECYCLE.md)
- [Roadmap](07-management/ROADMAP.md)
- [Project status](07-management/PROJECT_STATUS.md)

## Machine-readable artifacts
- schemas/v0.1 — JSON Schema contracts.
- examples/v0.1 — valid reference fixtures.
- tools/validate-contracts.mjs — validator.
- npm run validate:contracts — local validation command.
- .github/workflows/contracts.yml — pull request and main-branch CI.

## Research and governance
- [Technical findings](08-research/TECHNICAL_FINDINGS_2026-12.md)
- [Repository integration](08-research/REPOSITORY_INTEGRATION.md)
- [Architecture decision records](09-decisions/README.md)
- [Image and asset register](10-reference/IMAGE_AND_ASSET_REGISTER.md)
- [Conversation origin archive](../archive/CHAT-ORIGIN.md)

## Visual map
![LDU architecture](../assets/diagrams/ldu-architecture.svg)
![Local Realm](../assets/diagrams/local-realm.svg)
![Entity anatomy](../assets/diagrams/entity-anatomy.svg)
![Evolution lifecycle](../assets/diagrams/evolution-lifecycle.svg)

**Status:** contract validation tooling has been added; CI has not yet been observed running. Runtime, firmware and physical hardware remain NOT RUN.
