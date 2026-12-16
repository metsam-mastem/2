# CODEX Security Architecture and Threat Model

## Objectives
Confidentiality, integrity, issuer authenticity, verifier authenticity, availability, privacy, traceability, replay resistance, anti-counterfeit assurance and safe failure. Select objectives per use case; no single QR, hologram, hash or firewall provides all of them.

## Threats and controls

| Threat | Example | Controls |
|---|---|---|
| Quishing | QR redirects to credential theft or malware | Inert preview, domain display, policy, user confirmation |
| Code replacement | Sticker overlays genuine code | Signed payload, tamper-evident placement, physical inspection |
| Payload alteration | Change amount, item or destination | Signature/MAC over canonical payload |
| Replay | Reuse an old pass/token | Nonce, expiry, audience, one-time state |
| Cloning | Copy static code or hologram | Per-item serials, verifier policy, PUF/physical feature |
| Decoder exploit | Malformed image/payload attacks parser | Sandboxed decoder, strict bounds, fuzzing |
| Key compromise | Issuer private key stolen | Hardware-backed key, rotation, revocation |
| Supply-chain compromise | Dependency/build tampering | Pinned dependencies, SBOM, signatures, reproducible builds |
| Privacy leakage | QR contains name, phone or medical data | Data minimization, opaque IDs, controlled lookup |
| Offline staleness | Revoked credential accepted offline | Short validity, signed revocation snapshot, freshness status |

## Signed QR envelope

Use a compact, versioned, non-secret envelope or opaque reference. Logical fields: version, issuer, subject/object, audience, issue/expiry time, unique token ID, credential type, key ID, minimal claims or opaque lookup token, signature.

Use documented canonical serialization (e.g. deterministic CBOR or a rigorously defined JSON canonicalization profile). Define algorithm identifiers and reject unknown/weak algorithms. Never allow payloads to select arbitrary cryptographic providers or URLs.

For confidential claims, use vetted AEAD encryption; authenticate the required envelope fields. A signature is not encryption. A QR should not contain a long-lived bearer secret.

## Cryptographic policy

- Prefer maintained, vetted libraries and high-level APIs.
- For symmetric authenticated encryption, use AEAD such as AES-GCM or ChaCha20-Poly1305; never reuse a nonce with the same key.
- Use cryptographically secure randomness.
- Use modern hashes such as SHA-256 or SHA-3 for integrity identifiers; do not use MD5 or SHA-1 for new security designs.
- Use dedicated password hashing (Argon2id or policy-approved alternative), not fast hashes.
- Verify signatures against trusted issuer keys and explicit trust policy.
- Keep private keys outside QR payloads and source code; prefer OS keystore, TPM, secure element or HSM.
- Define key generation, activation, backup/recovery, rotation, revocation, compromise response and destruction.
- Plan post-quantum migration: NIST FIPS 203 ML-KEM for key encapsulation and FIPS 204 ML-DSA for signatures; assess FIPS 205 SLH-DSA and hybrid profiles for interoperability and policy.

## Scanner hardening

- Decode in a restricted process with memory/time/input-size limits.
- Treat every decoded string as untrusted.
- Never auto-open URLs, execute deep links, install files, run scripts or trigger payment/authorization.
- Display Unicode/domain spoofing warnings; show a safe registrable domain and punycode when appropriate.
- Allow only approved URI schemes; reject javascript:, file:, intent: and unknown schemes by default.
- Disable automatic downloads and external intents until explicit user action.
- Validate length, character set, nesting, canonicalization and parser depth.
- Fuzz decoders/parsers; test malformed, oversized, rotated, blurred and adversarial symbols.
- Keep decoder, OS and camera dependencies patched.

## Firewall and network posture

A firewall is one control, not an “anti-hack” guarantee. For an offline-first local service:
- Bind to loopback by default; expose LAN only after explicit configuration.
- Deny inbound by default; allow named interfaces, ports and peer identities only.
- Use mutual TLS or authenticated Noise/libp2p channels for networked peers; do not trust LAN membership.
- Separate decoder workers from key-management and privileged issuer processes.
- Apply least privilege, egress allowlists, DNS controls and rate limits.
- Keep management endpoints off public interfaces.
- Log security events without raw secrets or unnecessary scanned personal data.
- Show offline mode and trust/revocation freshness.

## Physical anti-counterfeit layers

1. Overt: visible design, serial number and QR/GS1 identifier.
2. Covert: UV/IR response, microtext, latent image or covert mark.
3. Forensic: spectral/material signature, microscopy, microstructure or PUF.
4. Digital: signed manifest, issuer registry, audit trail and revocation.
5. Operational: controlled issuance, stock reconciliation, inspection training and incident handling.

A copied static QR and static hologram remain copyable. Security comes from a verification process and independent features, not decorative complexity.

## Privacy and verification gates

Prefer opaque references over direct personal data. Define purpose, lawful basis, retention, deletion, access logging and data-subject workflows. Avoid embedding health, identity, financial or location data in public labels.

Release gates: threat model review; independent crypto design review; negative tests for invalid signature/unknown issuer/expiry/replay/revocation/tampering; parser fuzzing; SBOM and vulnerability scans; firewall/egress tests; privacy review; signed artifacts and recovery procedure.
