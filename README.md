# KinetIQ

**Experimental retrofit condition monitoring for pumps and rotating machinery.**

KinetIQ explores whether machine vibration can both provide useful condition-monitoring data and supply enough harvested energy for intermittent wireless reporting. The sensing node is intended to attach externally, without modifying the machine or its fluid circuit.

## Status — v0.1 (bench research)

No pump is available for initial development. A guarded low-voltage USB fan or a guarded factory-eccentric DC vibration motor is the initial mechanical surrogate. A controllable test bench is planned in [the v0.2 bench design](docs/bench-rig.md). This is **not** a validated pump fault-detection product. Cavitation, dry running and bearing damage cannot yet be identified or prevented reliably.

## Development architecture

```mermaid
flowchart LR
    M[Guarded bench vibration source] --> A[3-axis accelerometer]
    A --> N[ESP32 sensor node]
    U[USB power - v0.1] --> N
    N -->|USB serial initially| P[Mac: CSV and analysis]
    N -. future ESP-NOW .-> G[Powered gateway ESP32]
    G -. future .-> D[Dashboard]
    M --> H[Separate energy harvesting experiment]
    H -. measured energy and validated power stage .-> N
```

## Getting started without hardware

Requires Python 3.10 or later; no external dependencies.

```sh
python3 -m unittest discover -s tests -v
python3 tools/vibration_demo.py --output demo.csv
```

This generates labeled **synthetic** acceleration data and computes window-level RMS and dominant frequency. It is an illustration, not measured sensor data or a fault classifier.

## Roadmap

- [x] Initial design, bench test plan and synthetic analysis demo
- [ ] USB-powered sensor acquisition and baseline measurements
- [ ] Repeatability tests and analysis of real bench data
- [ ] Low-voltage vibration energy harvesting and charge-rate measurements
- [ ] Measure actual sensor + radio cycle energy; design storage and regulated load switching
- [ ] Multi-node wireless gateway with packet IDs, retry handling and outage monitoring
- [ ] Manufacturer-supervised pump validation with labeled operating states
- [ ] Robust enclosure, environmental testing and deployment review

## Documentation

- [Architecture and engineering decisions](docs/architecture.md)
- [Bench test protocol](docs/bench-test.md)
- [Controllable vibration bench v0.2 design](docs/bench-rig.md)
- [Bill of materials (Turkish)](docs/bom.md)

No credentials, customer data, real machine recordings or proprietary manufacturer documents belong in this public repository. The project is a research prototype, not a safety interlock. 
