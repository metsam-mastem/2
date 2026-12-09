# ADR-0010: Detached signatures for local entity manifests

- Status: Accepted for the Python reference prototype.
- Context: Entity descriptors need a way to prove they have not changed since the owner signed them, without embedding a signature into the bytes being signed.
- Decision: Store a detached Ed25519 signature record beside the manifest. The signature covers the exact manifest file bytes; the sidecar records entity ID, signer key ID and SHA-256 digest. Verification checks workspace owner-key binding, digest and Ed25519 signature.
- Consequences: Formatting or newline changes invalidate the signature, which is intentional for this prototype and avoids a premature cross-language canonicalization implementation. Production protocol signatures must adopt the selected canonicalization profile and published cross-language test vectors.
- Limitations: The prototype verifies against the local workspace owner public key only. External trust stores, key rotation, multi-owner delegation and signed portable bundles remain future work.
