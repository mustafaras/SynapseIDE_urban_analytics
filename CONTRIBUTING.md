# Contributing to Synapse IDE

Thank you for helping improve open research software for GIS, Urban Analytics, Scientific Computing, Spatial Intelligence, and Evidence-based Planning.

## Before You Start

Read the [Code of Conduct](CODE_OF_CONDUCT.md), [governance model](GOVERNANCE.md), [architecture guide](ARCHITECTURE.md), and [development guide](DEVELOPMENT.md). Search existing issues before proposing work. For a substantial feature, analytical method, dependency, or architectural change, open an issue first so scope and validation can be agreed before implementation.

## Contribution Types

Contributions may include code, tests, documentation, accessibility improvements, reproducible examples, method validation, datasets that are legally redistributable, and careful issue reports. Contributions must not include secrets, restricted data, unlicensed assets, or personal data without a documented lawful basis.

## Development Workflow

1. Fork the repository and create a focused branch from `master`.
2. Install dependencies and run the baseline checks described in [DEVELOPMENT.md](DEVELOPMENT.md).
3. Make the smallest coherent change. Do not mix unrelated refactors with a scientific or functional change.
4. Add or update tests and documentation.
5. Run `npm run validate:pr`; run the relevant Playwright suites for user-interface changes.
6. Open a pull request using the repository template.

Use descriptive conventional-style commits such as `docs: clarify CRS validation` or `test: add known-answer Moran's I case`.

## Scientific Contributions

Analytical changes must state the method, assumptions, units, coordinate-reference-system requirements, provenance, known limitations, and validation evidence. Prefer primary literature or authoritative standards. Add known-answer, edge-case, and degenerate-input tests. Seed stochastic procedures and document acceptable tolerances.

Claims must distinguish `implemented`, `demo_mode`, `residual_gap`, `environment_dependent`, and `deferred`. Do not present synthetic, sampled, provider-dependent, or AI-generated outputs as field-validated truth.

## Pull Request Expectations

A reviewable pull request:

- explains the problem and why the change is needed;
- identifies user, scientific, security, and compatibility impacts;
- includes test and validation results;
- updates affected documentation and change notes;
- avoids generated artifacts unless they are required release evidence;
- preserves accessibility and keyboard operation; and
- confirms that no secrets or restricted data are included.

Maintainers may request changes, split an oversized contribution, or decline work that is unvalidated, out of scope, legally unclear, or inconsistent with the project's scientific integrity contract.

## Licensing

By submitting a contribution, you agree that it is your original work or that you have the right to submit it, and that it is licensed under the [Apache License 2.0](LICENSE). Third-party content must retain compatible licensing and attribution.


## Third-Party Material

Before submitting data, models, images, fonts, WebAssembly binaries, or other third-party material, review the [licensing and provenance policy](docs/governance/licensing-and-provenance.md). Identify the source, version or retrieval date, license, required attribution, transformation history, and redistribution permission in the pull request.
