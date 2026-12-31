# Orbital Mechanics Calculator

## Purpose
Calculates circular orbital speed and period for an object orbiting Earth using the ideal two-body model.

## Formulae
- Orbital radius: `r = R_E + h`
- Circular speed: `v = sqrt(mu / r)`
- Period: `T = 2 pi sqrt(r^3 / mu)`

`mu` is Earth's standard gravitational parameter, `R_E` is mean Earth radius and `h` is altitude.

## Run
```bash
python orbital_calculator.py
```
Example input: `400`

Approximate output:
```text
Orbital radius : 6771.00 km
Orbital speed  : 7.673 km/s
Orbital period : 92.41 minutes
```

## Limitations
This is an educational circular-orbit estimate. It does not model atmospheric drag, Earth's oblateness, third-body effects, eccentricity or propulsion.
