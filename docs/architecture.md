# Architecture and design decisions

## A. Measurement first

An ESP32-WROOM-32 development board is USB-powered for v0.1. An ADXL345 breakout provides three axes of acceleration. Start at 200 Hz output data rate in a low-frequency bench experiment, log sample index/time and acceleration in g. Configure the actual breakout at 3.3 V and confirm the part ID and pinout. Prefer FIFO or data-ready synchronized sampling, and report missed samples; do not infer frequency from an assumed sampling rate alone. For higher-frequency pump studies, revisit sensor bandwidth, dynamic range, mounting and anti-aliasing.

Subtract each axis mean before RMS and frequency calculations. Keep a fixed mounting position, orientation, sampling rate and window length. Compare statistically repeatable measurements, not arbitrary alarm thresholds. CSV schema: sample_index,time_s,ax_g,ay_g,az_g,condition,run_id.

## B. Energy-harvesting experiment (independent)

A piezoelectric element is only a cheap proof-of-principle transducer. Its output is AC, high impedance, frequency and mounting dependent; open-circuit voltage does not establish available power. Measure open-circuit and loaded output with appropriate instruments and safe voltage limits; measure capacitor voltage change over time via a suitable rated rectifier and protection stage.

The final experimental power chain is transducer -> protected rectification/harvesting PMIC -> rated storage -> hysteretic voltage supervisor/load switch -> regulated low-voltage supply -> sensor/radio. A candidate PMIC is LTC3588-1 (integrated rectification and buck conversion). Its operating limits and output current must be checked against the transducer and radio bursts; do not connect a raw piezo to a GPIO or directly to an ESP32. Use only the manufacturer's circuit guidance and appropriately rated components. A supercapacitor must not be charged above its rating; observe polarity, leakage, ESR and inrush. Never short a charged capacitor. A fixed choice of storage capacitance or regulator cannot be justified until measured data is available.

Available ideal storage energy: E = C/2 * (V_high^2 - V_low^2). Actual deliverable energy is lower due to efficiency, leakage and ESR. Example (not a design recommendation): 1 F between 3.3 V and 2.5 V stores ideally 2.32 J; an assumed 0.5 mW net charging rate would require ~77 min to replenish this. Measure the full wake/sample/transmit cycle with a suitable current profiler before selecting thresholds. A USB development board may have excessive standby draw; final hardware may need a lower-power MCU/board.

## C. Wireless aggregation (future)

Sensor nodes send compact feature records to a separately powered ESP32 gateway over ESP-NOW, using a shared supported Wi-Fi channel. Each record includes device_id, sequence, sample timestamp/uptime, window length, sample rate, per-axis RMS and peak frequency, storage voltage and validity flags. Add sequence deduplication, acknowledgement/retries and gateway timestamps; flag missing data as unknown/offline, not as healthy. Evaluate radio reliability, encryption/key provisioning, interference and range on site. Gateway forwards batched observations to a local host/dashboard over a suitable network. No internet upload or cloud credentials in v0.1.

## D. Field validation

At a manufacturer-approved test rig, use labeled healthy states and documented speed/load regimes. Real fault signatures require controlled labeled data, expert review and independent validation. Do not deliberately induce dry running, cavitation or failures on customer machinery. This device must not replace certified pump protection or emergency shutdowns. A lack of harvested energy may hide a fault or shutdown, so missing heartbeat must remain distinct from normal state.

## References

- ADXL345 datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/ADXL345.pdf
- LTC3588-1 product documentation: https://www.analog.com/en/products/ltc3588-1.html
- ESP-NOW API: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/network/esp_now.html

## v0.2 bench extension

See [controllable vibration bench](bench-rig.md) for the motor controller, separate powered gateway, proposed 800 Hz sampling for motor trials, and isolated harvesting experiments. The 200 Hz fan demonstration settings do not automatically apply to faster motors.
