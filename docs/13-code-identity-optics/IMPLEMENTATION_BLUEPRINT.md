# CODEX Engineering Implementation Blueprint

## Product surfaces

1. Atlas: searchable taxonomy, glossary, standards index, source provenance and decisions.
2. Code Studio: generate/decode 1D/2D codes, payload templates, batch labels and SVG/PNG/PDF export.
3. Scan Studio: camera/reader capture, quality feedback, offline decode and safe preview.
4. Trust Studio: key references, issuer profiles, signature verification, expiry/revocation and audit.
5. Optical Studio: image comparison, watermark experiments, hologram inspection, calibration and measurement.
6. Issuer Console: serial allocation, object registration, signed issuance manifests and revocation.
7. Test Bench: sample corpus, damaged-code tests, scanner benchmarking, fuzzing and reproducible experiments.

## Layered architecture

- UI: responsive web/PWA, optional desktop wrapper, camera permissions and accessibility.
- Application: use cases, workflow orchestration, policy engine and safe-action gate.
- Domain: identifiers, symbology profiles, credentials, issuers, scan result and verification result.
- Ports/adapters: barcode libraries, camera APIs, physical scanner HID/serial adapters, crypto provider, storage and printer.
- Data: SQLite local catalog, content-addressed artifacts, encrypted secret references and append-only audit events.
- Runtime: offline-first local service; optional sync gateway and peer-to-peer transport.
- Security: capability authorization, process isolation, key provider, firewall policy, signed update and supply-chain controls.

LDU remains the host identity and capability system. CODEX artifacts refer to LDU entity IDs and use its authorization/audit boundaries.

## Proposed module layout

    codex/
      README.md
      atlas/ taxonomy/ glossary/ standards/ sources/
      contracts/ payloads/ signed-envelope/ issuer-profile/
      core/ identifiers/ canonicalization/ policy/
      adapters/ barcode/ camera/ scanner/ crypto/ storage/ printer/
      services/ encode/ decode/ verify/ issue/ revoke/
      optical/ watermark/ hologram/ imaging/ calibration/
      apps/ web/ desktop/
      data/ samples/ fixtures/
      tests/ unit/ integration/ conformance/ fuzz/ security/
      docs/ architecture/ threat-model/ operations/ lab-protocols/

This is a proposed module boundary, not a directive to restructure the existing repository. Begin under prototype/ or as a separately versioned package and integrate only through documented adapters.

## Candidate open-source components

Evaluate, pin and license-review before adoption:
- ZXing / zxing-cpp: broad barcode and QR encode/decode support.
- ZBar: barcode scanning library; confirm maintenance and platform suitability.
- OpenCV: image processing, camera capture and QR detection; not a trust system.
- BoofCV: Java computer vision and barcode-related capabilities.
- libdmtx: Data Matrix ecosystem; check maintenance and packaging.
- zint: barcode generation library and CLI supporting many symbologies.
- OpenSSL or libsodium: cryptographic primitives; use high-level APIs and audited usage.
- Python cryptography: high-level Python cryptographic APIs.
- OpenSC / PKCS#11: hardware key providers where required.
- Holovibes and HoloDoppler: candidate digital holography research software; evaluate hardware, scientific validity and license.
- OpenCV/PCL/Open3D: candidates for imaging, point clouds and 3D processing.

No dependency is approved merely by appearing here. Record release, license, security history, platform support, offline buildability, maintenance and test evidence in a dependency decision record.

## MVP vertical slice

Goal: issue and verify an offline signed QR credential without executing embedded content.

1. Define compact payload schema and canonical bytes.
2. Generate an issuer signing key in a development-only local keystore.
3. Issue a versioned credential with issuer, subject, audience, issue/expiry time, unique ID and key ID.
4. Sign canonical envelope using a maintained crypto library.
5. Encode envelope as QR.
6. Scan via uploaded image and phone camera.
7. Decode and parse with strict bounds.
8. Verify signature, issuer trust, expiry and audience.
9. Show decision and reasons; do not automatically navigate.
10. Write a minimal audit event and test tamper/replay/expiry.

Never ship development keys or use demo keys as production trust anchors.

## Quality metrics and test plan

Measure decode success by symbology, size, distance, angle, illumination and damage; false decode rate; time to detection and verification latency; module size/quiet-zone compliance; camera focus/exposure failures; signature rejection; offline freshness; memory, CPU, battery and storage; accessibility and non-camera fallback.

Tests: unit tests for canonicalization/parser/signature/policy/URI allowlist; conformance vectors; camera/image/HID/serial integration; malformed payloads, Unicode confusables, QR overlays, huge images, decompression bombs and fuzzing; invalid/expired/revoked signatures and replay; physical print/substrate/curvature/glare/abrasion/contamination tests; airplane mode, stale trust store, clock skew and interrupted sync; dependency lock, SBOM, signed artifacts and rollback.

## Operational lifecycle

Register issuer → provision key → allocate unique ID → construct canonical payload → sign → encode/print/mark → inspect quality → issue → scan → parse → verify → authorize action → audit → rotate/revoke/retire. Every transition needs an owner, evidence and failure path.
