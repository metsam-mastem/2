# Hardware Platform & Device Family

## Philosophy
Build the hardware body as a modular capability platform. Start with existing boards/modules; design custom PCBs only after electrical, thermal, firmware, and user-value evidence.

## Device classes
- **Class S — Companion:** low-power MCU/SoC, connectivity, status display/LED, simple sensors, battery/power management.
- **Class M — Specialist:** SBC/embedded compute with audio, vision, robotics, gateway, or industrial I/O modules.
- **Class X — Titan:** workstation/server with CPU/GPU/NPU, optional FPGA/DSP, storage, high-speed networking.

## Modules
| Module | Responsibility | Candidate technology |
|---|---|---|
| CORE | identity, boot, control | ESP32-class MCU, ARM SBC |
| BRAIN | inference/compute | CPU, GPU, NPU, edge accelerator |
| MEMORY | local state/data | flash, eMMC, NVMe, SD |
| SENSE | inputs | mic, camera, IMU, environmental sensors |
| SIGNAL | real-time signal processing | DSP, MCU, FPGA |
| CONNECT | network and buses | Ethernet, Wi-Fi, BLE, USB, CAN |
| ACTUATE | physical outputs | LED, motor driver, relay, servo |
| POWER | energy and battery safety | PMIC, regulators, BMS |

## Device descriptor
Each module reports vendor/product/revision, serial policy, firmware version, protocols, power range, thermal envelope, permissions, and conformance status. Public IDs must not expose personal serials.

## Engineering gates
Define task and latency/energy target; benchmark off-the-shelf options; prototype with current-limited power and protected I/O; write firmware/protocol tests; validate thermal, EMI, power, watchdog, faults and recovery; only then design custom PCB. Preserve schematics, BOM, Gerbers, firmware, test reports, and revision history.

## Explicit non-goals
No custom CPU/GPU/DDR5/SSD controller or fabrication process in MVP. FPGA is an accelerator/prototyping option, not a shortcut to recreating modern processors or memory systems.