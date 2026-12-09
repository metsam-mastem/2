# LDU Seed — Python Reference Prototype

This is an experimental, local-only bootstrap prototype. It is not the selected production runtime and does not implement networking, task execution or firmware.

## Install

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "prototype/python[dev]"

## Quick start

    ldu doctor
    ldu init --name "My Workshop"
    ldu entity create --name "Volt" --capability text.transform
    ldu entity list
    ldu entity sign <entity-id>
    ldu entity verify <entity-id>
    ldu entity export <entity-id> --out ./volt.ldu.json

The workspace is created in the current directory under .ldu/. The owner Ed25519 private key is encrypted at rest using a passphrase supplied interactively or through LDU_OWNER_KEY_PASSWORD. Never store a real passphrase in source control or shell history.

## Signatures
A detached Ed25519 sidecar signs the exact bytes of the local manifest file. Any content or formatting change invalidates the signature. Verification currently trusts only the owner public key in the same workspace. This is a reference prototype, not yet the production cross-language signing profile.

## Import trust boundary
Exported bundles contain only a public entity descriptor and a SHA-256 integrity digest. They are explicitly marked unsigned and untrusted. The digest detects tampering but is not a signature and does not prove who created the descriptor. Import does not import private keys, memory, skills or executable code.

## Commands implemented
- doctor
- init
- entity create/list/show/export/import/sign/verify\n- audit list/verify/sign

## Audit and provenance\nEntity create/import/export/sign operations append local JSONL events. The audit chain uses sequence numbers and previous-event hashes; ldu audit sign signs a checkpoint of the current chain head, and ldu audit verify checks both the chain and any owner-signed checkpoint. An older valid checkpoint may cover only a prefix after later events are appended.\n\n## Not implemented
Peer identity/handshake, realm host/join, LAN discovery, authorization enforcement, task execution, sync, model inference, device adapters and hardware control.

## CI workflow
GitHub Actions runs Python unit tests, contract validation and a CLI smoke test on pull requests.

## Prototype status
The CLI exercises local entity persistence, owner-key custody, detached manifest signatures and a signed local audit chain while production runtime language selection remains open. No production-readiness claim is made.
