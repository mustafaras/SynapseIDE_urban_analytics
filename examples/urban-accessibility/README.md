# Reproducible Urban Accessibility Example

This deterministic example calculates nearest-stop distance and 500-metre coverage for four synthetic demand points. It is a compact teaching fixture for GIS, Urban Analytics, Scientific Computing, Spatial Intelligence, and Evidence-based Planning workflows.

## Research Question

What share of the synthetic demand points lies within 500 metres of the nearest service stop?

## Inputs and Assumptions

- `data/demand_points.csv` contains four equally weighted synthetic demand points.
- `data/service_stops.csv` contains two synthetic service stops.
- Coordinates are metres in EPSG:32635 (WGS 84 / UTM zone 35N).
- Straight-line distance is used. This is not walking-network distance, travel time, or service-frequency analysis.
- The coverage threshold is inclusive: a distance of exactly 500 metres is covered.
- Ties are resolved by the lexicographically smallest stop identifier.

The coordinates are fabricated and do not represent people, facilities, or observed urban conditions.

## Run

From the repository root:

```bash
python examples/urban-accessibility/run.py --check
```

The command recalculates the result, verifies the committed input hashes, and compares the calculation with `expected-results.json`. A zero exit status means the fixture is reproducible in the current Python environment.

To print a fresh result without comparison:

```bash
python examples/urban-accessibility/run.py
```

## Expected Result

Two of four demand points are covered, for a coverage rate of `0.5`. See [`expected-results.json`](expected-results.json) for the complete machine-readable record.

## Scientific Limits

This example validates deterministic calculation and evidence packaging only. It does not establish external validity, policy fitness, accessibility equity, network impedance, capacity, temporal service, uncertainty, or population-weighted coverage. A real study must document source provenance, licensing, CRS transformation, network assumptions, validation evidence, uncertainty, and ethical or privacy constraints.
