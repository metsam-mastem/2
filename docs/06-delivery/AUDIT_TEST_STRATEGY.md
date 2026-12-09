# Audit Log Test Strategy

## Positive cases
- Entity creation appends a valid event.
- Event sequence and previous-hash links are monotonic.
- Owner signs the current audit head.
- Checkpoint verifies against the local owner public key.
- Appending later events preserves validity of the earlier signed prefix.
- Re-signing advances the checkpoint to the latest event.

## Negative cases
- Event content changed without updating hash.
- Event removed, reordered, duplicated or inserted.
- Previous hash mismatch.
- Sequence gap.
- Checkpoint head hash mismatch.
- Wrong signer key or invalid checkpoint signature.
- Malformed JSONL line.

## Privacy tests
Audit details must not include private memory, credentials, prompts, raw sensor data or unrestricted local paths. Test fixtures should use synthetic values only.

## Limitations
The local file can be fully rewritten by an attacker with filesystem control until an external checkpoint/trust anchor exists. The current checkpoint is local-owner signed, not a remote timestamp or immutable ledger.
