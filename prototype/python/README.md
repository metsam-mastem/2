# LDU Seed — Python Reference Prototype

This is an experimental, local-only bootstrap prototype. It is not the selected production runtime and does not implement networking, task execution, manifest signatures or firmware.

## Install

From the repository root:

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "prototype/python[dev]"

On Windows, activate with .venv\\Scripts\\activate.

## Quick start

    ldu doctor
    ldu init --name "My Workshop"
    ldu entity create --name "Volt" --capability text.transform
    ldu entity list
    ldu entity show urn:ldu:entity:my-workshop:<generated-uuid>
    ldu entity export urn:ldu:entity:my-workshop:<generated-uuid> --out ./volt.ldu.json

The workspace is created in the current directory under .ldu/. The owner Ed25519 private key is encrypted at rest using a passphrase supplied interactively or through LDU_OWNER_KEY_PASSWORD. Do not put a real passphrase in shell history, source control or shared CI configuration. The CI workflow uses a disposable test-only passphrase.

## Import trust boundary
Exported bundles contain only a public entity descriptor and a SHA-256 integrity digest. They are explicitly marked unsigned and untrusted. The digest detects accidental/tampered content but is not a signature and does not prove who created the descriptor. Import does not import private keys, memory, skills or executable code.

## Commands implemented
- doctor
- init
- entity create/list/show/export/import

## Not implemented
Peer identity/handshake, signed manifests, realm host/join, LAN discovery, authorization enforcement, task execution, sync, model inference, device adapters and hardware control.

## CI workflow\nThe Python prototype workflow runs unit tests and a CLI smoke test on pull requests.\n\n## Prototype status
The CLI is a reference implementation to exercise entity persistence and export boundaries while production runtime language selection remains open. Tests run in GitHub Actions; no production-readiness claim is made.
