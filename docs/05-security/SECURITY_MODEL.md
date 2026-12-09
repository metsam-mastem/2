# Security Model & Threat Baseline

## Assets
Entity signing keys, private memory, user data, model/provider credentials, device credentials, realm membership, task inputs/results, firmware, update packages, compute resources.

## Threat actors
Malicious peer, compromised host, malicious skill publisher, supply-chain attacker, local network attacker, stolen device, curious administrator, unsafe automation by mistake.

## Required controls
- Cryptographic identity and signed manifests.
- Authenticated encrypted peer transport.
- Short-lived invitations/session credentials.
- Least-privilege capability permissions.
- Sandboxed execution and deny-by-default network/file access.
- Resource quotas, deadlines, cancellation, rate limits.
- Firmware signing, secure boot where supported, rollback protection where practical.
- Private memory local unless user explicitly shares selected scope.
- Secrets never embedded in manifests, logs, screenshots, or public repos.
- Audit for admission, grants, tasks, export, updates, revocation.
- Dependency inventory, SBOM, vulnerability response, reproducible releases.

## Dangerous patterns
Never execute code from a peer manifest; never trust host just because it created the realm; no arbitrary remote shell; no public exposure of LAN listeners by default; no direct LLM-to-hazardous-actuator control without deterministic interlocks; visual obfuscation is not encryption; never share model/provider secrets.

## Privacy defaults
Public: identity and approved public capabilities only. Private: conversation history, files, local memory, device serials, location, credentials, raw sensor streams.

## MVP security gate
Threat review, authenticated transport, authorization/revocation tests, input validation, resource exhaustion tests, dependency scan, documented incident response. Independent penetration test remains a later gate.