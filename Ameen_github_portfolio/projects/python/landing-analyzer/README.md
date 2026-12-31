# Rocket Landing Data Analyzer

## Purpose
Reads a small CSV telemetry file and summarizes altitude and vertical speed. It applies a simple final-sample touchdown check.

## Run
```bash
python landing_analyzer.py
```
The included `sample_telemetry.csv` is synthetic demonstration data, not flight data.

## Sample output
```text
VERTICAL LANDING TELEMETRY REPORT
Samples: 13
Maximum altitude: 120.0 m
Maximum descent speed: 18.00 m/s
Final altitude: 0.20 m
Final vertical speed: -0.30 m/s
Touchdown check: PASS
```

## Limitations
This is a data-analysis exercise, not a rocket guidance or control system. It does not simulate thrust, mass, sensors, wind, stability or real vehicle dynamics.
