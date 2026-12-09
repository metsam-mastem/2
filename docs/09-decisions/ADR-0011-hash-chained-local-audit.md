# ADR-0011: Hash-chained local audit with signed checkpoints

- Status: Accepted for the local prototype.
- Context: Entity lifecycle and security decisions need a verifiable local history without central infrastructure or private-memory collection.
- Decision: Append JSONL events with sequence numbers, previous-event hash and event hash. Owner can sign the current head using a detached Ed25519 checkpoint.
- Consequences: Simple offline audit and corruption detection; a local attacker who can rewrite the whole log can recompute hashes unless a signed checkpoint is preserved elsewhere.
- Limitations: Checkpoint currently verifies against the same workspace's owner public key. External trust anchors, key rotation, remote replication, tamper-resistant hardware and cross-language canonicalization are future work.
