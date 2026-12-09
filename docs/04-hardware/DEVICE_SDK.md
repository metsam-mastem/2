# Device SDK and Adapter Contract

## Purpose
Expose physical modules as typed, permissioned capabilities rather than raw unbounded hardware access.

## Adapter responsibilities
Detect device and firmware identity; publish signed descriptor; expose capability IDs and schema versions; validate command arguments/ranges; enforce rate, duty-cycle, current, temperature, and timeout limits; report telemetry/faults; support safe stop and firmware compatibility checks.

## Safety
Hardware commands are denied by default. Users grant per-device and per-capability access. Safety-critical actuators require local interlocks and cannot rely only on a language model decision. Emergency stop must be independent of AI runtime.

## First reference adapter
A simulator exposing LED/status, temperature, and mock sensor capability. Then implement one ESP32-class board adapter. No motor, mains relay, vehicle, or industrial actuator in the first hardware proof.