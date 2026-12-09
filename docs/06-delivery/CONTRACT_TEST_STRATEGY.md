# Contract Test Strategy

## Test layers
1. Schema validation: valid fixtures accepted; invalid fixtures rejected.
2. Compatibility: older minor clients ignore bounded optional fields; unknown required features rejected.
3. Signature: tamper, wrong signer, replay and canonicalization mismatch rejected.
4. Authorization: authenticated but ungranted capability denied.
5. Resource limits: oversized payloads, concurrency and timeout enforced.
6. Lifecycle: task idempotency, cancellation, revocation and reconnect.
7. Privacy: manifests/logs/network traces contain no private memory or credentials.
8. Interoperability: independent implementations pass the same fixtures.

## Negative fixtures
Malformed IDs; expired invitations; invalid signatures; unknown required capability; missing/expired grant; wrong target entity; revoked peer; oversized payload; expired deadline; duplicate task ID with conflicting payload; forbidden filesystem/network access.

## Evidence record
Every test records commit SHA, runtime, OS, hardware, command, result, duration and artifact reference. A matrix row without a run record is NOT RUN.

## MVP gates
No critical/high security findings; all P0 contract and authorization tests pass; no known data-loss bug; host restart and peer-local persistence pass; reproducible build and dependency inventory available.