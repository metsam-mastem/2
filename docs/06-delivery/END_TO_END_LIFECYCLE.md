# End-to-End Lifecycle & Vertical Slice Map

## Full product lifecycle
Discover need → define realm/entity use case → design contracts → build entity → attach brain/skills/body → validate locally → create realm → discover peers → authenticate/admit → share scoped capabilities → execute task → record provenance → evaluate result → evolve/version → export or migrate → maintain/revoke/decommission.

## MVP vertical slice
The first implementation intentionally covers only:
- entity create/load;
- one local skill;
- local realm host/client;
- LAN discovery;
- peer authentication and explicit admission;
- signed public capability manifest;
- one bounded task request/result;
- audit event and safe disconnect.

## Cross-layer trace
| User action | UI | Service | Contract | Runtime/device | Evidence |
|---|---|---|---|---|---|
| Create entity | Creation Space | Identity service | Entity Manifest | Local store | restart test |
| Create realm | World Space | Realm host | Realm Invitation | Network adapter | LAN host test |
| Join realm | Join dialog | Peer client | Handshake | Secure transport | auth test |
| Offer skill | Creature Space | Capability registry | Capability Descriptor | Skill runtime | schema + allowlist |
| Run task | Project view | Scheduler | Task Envelope | Sandbox | result/provenance test |
| Leave/revoke | Realm view | Membership service | Revocation event | Session manager | denial test |

## Later full lifecycle
Hardware adapter, creator SDK, org policy, federated realms, marketplace, 3D presentation, and commercial support are later slices. Each must have its own requirements, security review, tests, and release gate.