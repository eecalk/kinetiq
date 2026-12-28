# KinetIQ — controllable vibration bench (v0.2 design)

This is a concept and measurement plan for a repeatable low-voltage vibration test fixture, not a fabrication-ready mechanical drawing or validated wiring diagram. No pump is required.

```mermaid
flowchart TD
  P[Separate current-limited 5 V supply] --> D[DRV8833 motor driver]
  C[USB-powered ESP32 controller + potentiometer] -->|PWM command| D
  P --> I[INA219 average input power]
  D --> M[Guarded factory-eccentric motor]
  M --> F[Rigid test plate]
  F --> A[ADXL345 accelerometer]
  A --> S[USB-powered ESP32 node]
  S -->|CSV initially / ESP-NOW later| G[Powered ESP32 gateway / laptop]
  F --> H[Piezo transducer]
  H --> R[Protected harvesting and regulated charge stage]
  R --> E[Rated storage capacitor]
  E --> L[Known safe resistive test load]
  E -. measured and validated in later milestone .-> S
```

## Mechanical layout and electrical boundaries

Initial plate target roughly 200 × 150 × 3–5 mm aluminum, mounted stably on a fixed base with isolating feet. Secure the factory motor housing to the plate with a suitable clamp and guard the factory eccentric completely. Do not attach additional weights to the shaft or modify its rotor. Use a suitable robust enclosure, physical motor supply switch and strain relief. Sensor mount on plate and motor housing (stationary points), piezo sensing/harvesting mount separate; compare placements while disconnected. Motor mounting dimensions, guard clearance, structural strength and resonance must be checked against actual delivered parts. These dimensions are suggestions, not validated specifications.

ESP32 A controls duty cycle from a potentiometer/serial command via a verified DRV8833 module pinout. No direct GPIO motor drive. Separate motor supply, common control reference as required by the driver (do not tie together independent supply positive rails). ESP32 B records acceleration; ESP32 C is a future gateway. B initially logs over USB. Keep harvesting circuitry separated electrically from the motor drive/load until its own measurements pass. A motor-off physical supply switch must be accessible.

FC260 (3–6 V) is proposed as primary motor, FF-030 (3–6 V) optional comparison. Verify stall/start current and thermal limits from manufacturer's information before power-up, use current limits and never intentionally stall. PWM duty cycle is a command, not calibrated speed. Independently measure rotational frequency if a safe tachometer route exists; do not assert RPM solely from PWM or an unverified spectral peak.

## Experiment matrix

1. Confirm stationary sensor offset, part ID, sampling integrity, no powered source attached to the harvest circuit. Set sampling rate to 800 Hz for the motor trial (prefer data-ready/FIFO and SPI where appropriate); 200 Hz would alias frequencies above 100 Hz. Re-evaluate effective bandwidth and anti-aliasing from data; exact rates may require adjustment.
2. Start safely within motor limits with guard secured. Acquire five 10 s runs per stable stopped/low/medium/high command level. Avoid PWM values that do not sustain rotation; record actual supply voltage, duty cycle, motor current, effective sampling rate, mounting position and timestamp.
3. Compare RMS and dominant spectral peaks; use measured frequency rather than duty as a speed surrogate only when validated. Report repeatability across runs.
4. Use a scope/high-impedance probe with suitable voltage rating to characterize piezo, then a protected harvesting circuit per manufacturer guidance. Compare one transducer at a time, then multiple only after compatibility and safe rectification choice. Do not join raw out-of-phase piezos blindly.
5. Characterize regulated, current-limited charge of each capacitor separately. Observe limits, ESR, leakage, polarity and safe resistive discharge. 2.7 V capacitors cannot be placed across a 3.3 V rail. Track net capacitor energy change over time; a capacitor's rating is not a target charging voltage.
6. Determine whether a self-powered node is possible by measuring total wake/sample/transmit cycle energy, peak current and net harvest. Do not connect ESP32 directly to storage until a rated regulator/load switch and brownout protection are validated. If needed, switch to hybrid power or a lower-power controller.

## Key metrics

- Acceleration RMS by axis (g), dominant frequency (Hz), actual sample rate (Hz), repeatability.
- Motor average electrical input power (W); separate from harvested power.
- Storage net power from P = C × (V2² − V1²)/(2Δt) under suitable measurement conditions.
- Node energy per report (J), supply droop, successful packets, recharge interval.
- Temperature and mounting conditions.

An isolated experiment measuring stored energy from a motor powered by an external adapter is not self-sustaining; it uses externally supplied mechanical energy. The goal is to demonstrate recoverable energy from an already operating machine, not to run the motor from its own vibrations.

References: https://www.ti.com/product/DRV8833 ; https://www.analog.com/en/products/ltc3588-1.html ; https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/dc1459b-a.html
