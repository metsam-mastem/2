# ADR-0003: Prove LAN slice before custom silicon

- Status: Accepted baseline
- Context: Vision includes custom boards and accelerators, but product value and protocol are not proven.
- Decision: Prove two-device collaboration with existing hardware and a simulator. Add one low-risk MCU adapter only after software MVP acceptance.
- Consequences: Delays custom PCB work but reduces cost, safety risk, and premature optimization.