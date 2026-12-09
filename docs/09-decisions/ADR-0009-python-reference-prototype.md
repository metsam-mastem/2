# ADR-0009: Python Seed is a reference prototype, not runtime lock-in

- Status: Accepted.
- Context: LDU needs a working local entity bootstrap to validate identity, persistence and export boundaries, while production runtime language choice requires a measured Rust/TypeScript/platform spike.
- Decision: Implement a small Python Seed CLI as an isolated reference prototype. It may validate product contracts and developer workflows, but it does not select Python for the production peer runtime and must not be treated as production-ready.
- Consequences: Fast iteration and readable behavior; a later production runtime may reimplement the same contracts in another language. Contract fixtures and acceptance tests are the interoperability anchor, not language-specific internals.
- Security boundary: private owner key is encrypted at rest using a user passphrase; exports contain unsigned public descriptors only. No network listener, remote execution, model inference or hardware control is implemented.
