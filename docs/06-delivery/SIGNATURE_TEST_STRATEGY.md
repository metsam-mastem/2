# Manifest Signature Test Strategy

## Positive cases
- Owner signs a schema-valid manifest.
- Detached signature sidecar contains matching entity ID, key ID and SHA-256 digest.
- Owner public key verifies the exact original manifest bytes.
- Verification succeeds after a fresh process reload.

## Negative cases
- Manifest changed after signing.
- Signature sidecar changed or malformed.
- Sidecar belongs to a different entity.
- Workspace owner key ID does not match the manifest owner key ID.
- Wrong key or corrupted signature.
- Signature record absent.

## Scope
The Python reference prototype signs exact file bytes. This is not yet the production cross-language signing profile. Production signing requires canonicalization test vectors, key rotation, external trust-store support and signed export bundles.
