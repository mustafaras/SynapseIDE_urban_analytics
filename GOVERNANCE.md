# Governance

Synapse IDE uses a maintainer-led, contribution-friendly governance model appropriate to an early-stage research software project.

## Principles

- Scientific integrity and public-interest value take precedence over feature volume.
- Decisions affecting analytical validity, reproducibility, security, licensing, or compatibility are documented.
- Contributions are evaluated on technical and scientific merit, not affiliation.
- Maintainer authority is exercised transparently and consistently with the [Code of Conduct](CODE_OF_CONDUCT.md).

## Roles

### Users

Anyone using Synapse IDE for GIS, Urban Analytics, Scientific Computing, education, or Evidence-based Planning.

### Contributors

People who submit code, documentation, tests, datasets, methods, issue reports, or review feedback. Contributors must follow [CONTRIBUTING.md](CONTRIBUTING.md).

### Maintainers

Maintainers triage issues, review changes, manage releases, protect scientific contracts, and administer community standards. The current lead maintainer is `@mustafaras`. Ownership rules are recorded in [`.github/CODEOWNERS`](.github/CODEOWNERS).

## Decision Process

Routine decisions are made through issue and pull-request review. Substantial changes should begin with an issue or discussion and include:

1. the problem and affected users;
2. scientific and engineering trade-offs;
3. compatibility, security, and reproducibility impacts;
4. validation evidence; and
5. documentation or migration needs.

Architecture decisions that materially change module boundaries, evidence semantics, or analytical behavior require an Architecture Decision Record under `docs/architecture/`. The lead maintainer makes the final decision when consensus cannot be reached and records the rationale publicly unless security or privacy requires confidentiality.

## Becoming a Maintainer

Maintainer invitations are based on sustained, high-quality contributions; constructive review; sound scientific judgment; reliability; and adherence to community standards. There is no fixed contribution count. The lead maintainer may appoint or remove maintainers and should document material changes to project stewardship.

## Changes to Governance

Governance changes require a pull request, a public review period appropriate to the change, and approval from the lead maintainer. Security-sensitive operational details may be handled privately.
