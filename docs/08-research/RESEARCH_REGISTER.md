# Research Register

## Candidate projects mentioned in the originating discussion
These are leads, not validated dependencies. Verify repository existence, maintenance, license, security posture, API behavior, and fit before adoption.

| Candidate | URL | Potential use | Status |
|---|---|---|---|
| NIBIA Fabric | https://github.com/nibia-ai/fabric | distributed compute experiments | lead; not audited here |
| NVIDIA Personal AI Router | https://github.com/NVIDIA/Personal-AI-Router | routing AI work across devices | lead; inspect scope/platform limits |
| PHOS | https://phosairobot.github.io/phos/ | physical agent and sensor patterns | lead; inspect hardware support/license |
| libp2p | https://libp2p.io/ | peer discovery and transport building blocks | candidate; protocol choice open |
| LocalCrew | https://github.com/benmcnulty/localcrew | multi-device agent coordination | lead; verify activity and code |
| llama.cpp RPC | https://github.com/ggml-org/llama.cpp | experimental remote inference/compute | high caution; never expose unauthenticated RPC on untrusted networks |

## Standards to evaluate
mDNS/DNS-SD; TLS 1.3; reviewed libp2p transports; WebRTC where justified; gRPC/Protocol Buffers or typed WebSocket; WASM and OS sandbox; JSON Schema; SPDX/CycloneDX; Git Bundle for offline exchange.

## Research protocol
Record canonical URL, owner, license, latest release/commit, platforms, dependencies, advisories, tests, integration boundary, and decision. Search snippets and AI summaries are not proof of fitness.