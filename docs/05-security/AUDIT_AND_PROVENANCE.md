# Local Audit & Provenance Model

## Purpose
The audit log records security- and lifecycle-relevant local events without copying private memory, prompts or raw sensor content. It supports troubleshooting, accountability and later multi-peer provenance.

## Event chain
Each event contains a sequence, timestamp, actor ID, event type, outcome, subject reference, optional bounded details and SHA-256 hash. Each event after the first includes the previous event hash. Reordering, deletion, insertion or content edits break the chain.

## Signed checkpoints
A user may sign the current chain head with the workspace owner Ed25519 key. The detached checkpoint signs the sequence and head hash. Later events do not invalidate an earlier checkpoint; verification reports whether the checkpoint covers the latest event.

## Trust boundaries
- Hash chain alone is tamper-evident only within the current local file; an attacker able to rewrite the entire file can recompute hashes.
- Owner-signed checkpoint anchors a particular chain prefix to the owner's key.
- Checkpoint verification currently trusts only the public key in the same workspace.
- No external trust store, key rotation, remote append protocol or immutable external timestamp exists yet.
- This prototype uses deterministic sorted-key JSON serialization for its local checkpoint message; it is not the production cross-language canonicalization profile.

## Privacy
Do not place passwords, API keys, prompts, private memory, raw sensor content, personal data or unrestricted file paths in event details. Prefer IDs, hashes and bounded operational metadata.

## Recovery
Back up the audit log and checkpoint together. A valid older checkpoint may still authenticate a prefix after newer events are appended. If verification fails, preserve the original files for investigation; do not silently regenerate or truncate the log.
