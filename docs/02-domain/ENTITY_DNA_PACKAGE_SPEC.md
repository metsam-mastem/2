# Entity DNA Package Specification — Proposal v0.1

**Status:** design proposal; not implemented.  
**Scope:** portable, inspectable, verifiable packaging for an LDU entity and explicitly selected components.

## 1. Purpose

An LDU entity is a stable logical identity whose brain, skills, memory backend, body, runtime and UI can change independently. Entity DNA is the portable package that records a selected, versioned composition of those parts so an entity can be backed up, moved, cloned under policy, installed on another node, or restored without confusing package contents with live identity.

Entity DNA is not a biological claim, an executable binary format, or a promise that every component can run on every device. A package describes components and their compatibility; the receiving runtime decides what it can safely install.

## 2. Package invariants

1. Identity continuity: package installation does not silently mint a new entity identity. Fork/clone is explicit and creates a new entity ID and lineage record.
2. No implicit memory export: private memory is excluded by default. Memory export requires explicit scope selection, encryption to named recipients, and a visible export summary.
3. No implicit authority: package signatures establish publisher integrity, not permission to execute skills, join a Realm, access a device or control an actuator.
4. No manifest execution: descriptors, schemas and metadata are data. Import must never execute scripts, hooks, model code or firmware.
5. Reproducibility: every included artifact has a digest, size, media type and immutable package-relative path.
6. Compatibility before activation: installation is staged; runtime, platform, dependency and capability requirements are checked before activation.
7. Reversibility: activation creates a versioned revision and rollback point. Existing entities and parent packages remain unchanged.
8. Least privilege: permissions are declared separately from component metadata and must be granted by the receiving owner.

## 3. Conceptual layers

| Layer | Contents | Default export |
|---|---|---|
| Identity | entity ID, owner-key reference, revision, lineage | public metadata only |
| Persona | display name, visual and behavior references | selected |
| Brain | model/runtime adapter descriptors, model digests or external references | descriptors only; weights opt-in |
| Skills | capability IDs, versions, dependency declarations, permission requirements | selected and allowlisted |
| Body | device descriptor, firmware identity, hardware requirements | descriptor only |
| Memory | store format, schema, retention and scope metadata | excluded |
| Provenance | source digests, signatures, build metadata, evolution history | selected, redacted |
| Resource profile | CPU, RAM, storage, accelerator, power/thermal constraints | selected |
| Compatibility | runtime/API/OS/architecture/device version ranges | required |

## 4. Proposed archive layout

The archive is a deterministic container; format choice remains open until implementation benchmarks. A provisional .ldudna suffix may be used for local experiments only; it is not a registered media type.

    entity.ldudna/
      package.json
      entity/manifest.json
      components.lock.json
      compatibility.json
      permissions/requirements.json
      provenance/source-records.json
      artifacts/persona/
      artifacts/skills/
      artifacts/brains/
      artifacts/bodies/
      artifacts/firmware-metadata/
      memory/EXPORT-OMITTED.txt
      signatures/publisher.dsse.json
      checksums/sha256.txt

The archive must reject path traversal, duplicate normalized paths, symlinks, undeclared files, oversized entries, decompression bombs and unsupported media types. The receiver verifies the complete file inventory before parsing component metadata.

## 5. Package manifest fields (conceptual)

The package manifest should carry package spec/version and stable package ID; entity ID and source revision; export profile and creation timestamp; component inventory with type, ID, version, path, digest and byte size; dependency inventory with version constraints and source; compatibility requirements; permission requirements (never grants); memory export declaration (default none); provenance references and signer identity; and package-level digest/signature references.

The package manifest is distinct from the existing Entity Manifest. The latter describes a live entity's public identity and policies; the package manifest describes a particular portable snapshot.

## 6. Signature and trust model

Use a standard envelope such as DSSE/in-toto only after a source and license review. The signature must bind the exact canonical package-manifest bytes and the complete artifact digest inventory. Verification reports separately:
- Integrity: all bytes match declared digests.
- Signature: envelope cryptographically verifies.
- Signer trust: receiving owner trusts the key through a configured trust store.
- Policy: requested components and permissions are acceptable.
- Compatibility: target runtime can satisfy declared constraints.

A valid signature does not make an untrusted signer trusted. A trusted signature does not authorize dangerous capabilities. Key rotation and revocation require a separately defined trust service and must not be inferred from package metadata.

## 7. Export profiles

- Public shell: identity, persona and public capability descriptors; no private memory, secrets, keys or model weights.
- Portable build: public shell plus selected skill artifacts and model/body adapters explicitly approved by the owner.
- Encrypted continuity backup: selected memory scopes encrypted to explicitly named recipients; never plaintext in a normal export.
- Developer source bundle: source references, license inventory, build instructions and provenance; import remains inert until separately reviewed and built.

Every export produces a human-readable report listing included, omitted and externally referenced components, permissions requested, total size and recipient encryption details.

## 8. Import lifecycle

1. Receive into a quarantine/staging directory.
2. Enforce archive size, entry count, path and media-type limits.
3. Verify checksums and package signature.
4. Resolve signer trust independently of signature validity.
5. Parse against a versioned package schema.
6. Evaluate platform/runtime compatibility and dependency availability.
7. Display a permission and data-import diff to the owner.
8. Require explicit approval for each privileged capability and any memory import.
9. Install inert artifacts into content-addressed storage.
10. Run conformance checks in a sandbox with no network or device authority by default.
11. Activate as a new entity revision or explicit fork; preserve rollback and provenance.

## 9. Clone, fork, migration and evolution

- Backup/restore: same entity ID and owner continuity, subject to key availability and policy.
- Migration: same logical entity, new runtime/body bindings, signed migration record and compatibility test.
- Fork/clone: new entity ID, explicit parent reference and separately assigned owner/controller.
- Evolution: new revision, test evidence, permission diff and rollback pointer.
- Fusion: new entity with multiple parent IDs; source entities and their memory remain untouched unless each owner explicitly contributes selected data.

These operations must never be conflated into a generic import action.

## 10. Threat model and required tests

Threats: malicious package publisher, compromised signing key, archive path traversal, decompression bomb, dependency substitution, stale/revoked signer, incompatible firmware, hidden permission escalation, memory leakage and downgrade attack.

Minimum test suite:
- Byte tampering and signature failure.
- Valid signature from an untrusted signer.
- Duplicate/path traversal/absolute path archive entries.
- Oversized and deeply nested archives.
- Missing, extra and digest-mismatched artifacts.
- Dependency conflict and unsupported platform.
- Private-memory omission by default.
- Encrypted memory recipient mismatch.
- Permission diff and denied capability.
- Rollback after failed activation.
- Deterministic rebuild and package round-trip.

## 11. Implementation sequence

1. Freeze the conceptual package manifest and threat model.
2. Choose archive and signature envelope after dependency/license review.
3. Add schema and fixtures without changing the existing v0.1 Entity Manifest.
4. Build a deterministic pack/inspect/verify CLI with no install capability.
5. Add import to quarantine and compatibility reports.
6. Add owner-approved staged install and rollback.
7. Add migration/fork operations and cross-runtime conformance tests.

## 12. Explicit non-goals

This proposal does not define a universal executable image, model-weight redistribution rights, automatic firmware flashing, cross-device trust bootstrap, a marketplace, or autonomous self-modification. Each requires separate security, licensing and product decisions.
