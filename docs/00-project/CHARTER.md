# Project Charter

**Project:** Living Digital Universe (working title: LDU) · **Repository:** `metsam-mastem/2` · **Version:** 0.1.0 foundation draft  
**Sponsor/product owner:** repository owner · **Project manager:** AI-assisted coordination; accountable human approval remains with the owner.

## Purpose and vision
Create an open, modular ecosystem for building, owning, connecting, and evolving intelligent entities that run locally, inhabit dedicated hardware, collaborate over LANs, and federate across independently operated worlds.

## Objectives
- Define portable entity identity and manifest.
- Separate identity from runtime, model, memory store, body, and UI.
- Support offline-first operation and LAN discovery.
- Enable authenticated, least-privilege collaboration.
- Make hardware capabilities discoverable through contracts.
- Provide versioned evolution, rollback, export, and migration.
- Establish safe contribution, licensing, provenance, and release practices.
- Prove the concept with a small end-to-end vertical slice.

## Non-goals for MVP
- Reproducing Digimon characters, names, art, or story elements.
- Building a full 3D game or MMO.
- Training a foundation model from scratch.
- Designing a custom CPU/GPU/DDR5/SSD controller.
- Unrestricted remote code execution or autonomous use of others' hardware.
- Cryptocurrency or a mandatory marketplace.
- Central cloud dependency for basic local operation.

## MVP success
Two separately owned devices discover a local realm, authenticate, publish capability manifests, execute a bounded collaboration task, and recover cleanly after host disconnect—without private-memory leakage or unapproved compute access.

## Constraints
Local-first; internet optional for core LAN use; open protocols; hardware prototypes begin with off-the-shelf modules; standard cryptography only; consent required for resource sharing, memory transfer, firmware changes, and external actions.

## Governance
Repository is source of truth. Architectural changes require ADRs. Runtime changes require tests and verification records. External repositories require license, scope, provenance, and security review. Use PASS / FAIL / NOT RUN / BLOCKED. Human owner approves scope, public releases, legal terms, and irreversible changes.

## Deliverables
Charter, manifesto, PRD, architecture, entity/network contracts, hardware reference, threat model, MVP specification, roadmap, risk register, verification plan, source register, decision log, then prototypes, firmware, reference boards, and releases.