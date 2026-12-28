# Bench experiment: no pump required

## Setup

Use an intact guarded low-voltage USB fan on a stable surface. If its vibration is too low to distinguish from background, use an enclosed rated vibration motor/module with a suitable separate low-voltage supply. Secure its stationary housing and sensor; do not modify the fan blades, attach weights to the rotor, obstruct rotation, open powered housings or use mains wiring. Separate the sensor mounting from the breadboard so the latter does not move. Power the ESP32 by USB; do not attach any harvesting circuit to it during initial measurements.

## Protocol

1. Confirm sensor ID, axis orientation, stationary readings and timestamp integrity.
2. Collect at least five 10-second stationary recordings, then five 10-second recordings for each available normal fan speed setting. Switch speed only using intended controls. Use the same mount and sampling settings every time. Log each run and actual effective sample rate.
3. Split into fixed two-second windows. Calculate per-axis mean-removed RMS, peak frequency and sampling completeness. Plot traces and compare medians and run-to-run variation.
4. Reserve entire recordings for held-out evaluation. A demo goal is that at least 4 of 5 held-out windows for each stationary vs running condition can be distinguished by a threshold chosen from training data, under repeatable bench conditions; report both failures and successes. No fault labels are inferred.
5. In a separate session use a properly rated protected harvesting measurement circuit and log voltage versus time across a known storage capacitor and/or load. Estimate net stored power from energy change divided by elapsed time. Document ambient noise, configuration, source frequency, measurement uncertainty and leakage.
6. Only after the energy measurement compare net harvest with measured MCU wake/measure/send energy and decide feasibility. If the energy budget fails, revise transducer/mount/MCU or use a hybrid power source.

Never connect unprotected piezo output to electronics, exceed component ratings or use a charged supercapacitor without protection. Disconnect power before wiring. A fan surrogate validates a data pipeline, not hydraulic behavior.

## Record template

| Run ID | Source state | Mount location | Target/actual sample rate | Duration | Notes |
|---|---|---|---|---|---|
| bench-001 | stationary | TBD | 200 Hz / TBD | 10 s | TBD |

## Controlled motor extension

For the proposed PWM-controlled vibration motor setup and its 800 Hz starting sampling plan, see [controllable vibration bench](bench-rig.md). This extension is a design, not a measured result.
