# Development Guide

This guide covers contributor setup and validation. Product capabilities and scientific methods remain documented in the [README](README.md); detailed testing standards are in [`docs/implementation/testing-and-validation.md`](docs/implementation/testing-and-validation.md).

## Prerequisites

- Node.js 20 LTS (the repository `.nvmrc` is the canonical local version hint)
- npm with lockfile support
- Git
- A current Chromium-based browser for Playwright validation
- Optional: Python 3.11 and conda/mamba for the Scientific Computing environment

## Setup

```bash
git clone https://github.com/mustafaras/SynapseIDE_urban_analytics.git
cd SynapseIDE_urban_analytics
npm ci
cp .env.example .env
npm run dev
```

Provider credentials are optional. Keep `.env` local and never commit keys. The browser development server normally runs at `http://localhost:3000` through the full development command.

For the Python GIS environment:

```bash
conda env create -f environment.yml
conda activate urban-analytics
```

The pip requirements file is a fallback; `environment.yml` is preferred for reproducible geospatial dependency resolution.

## Repository Areas

| Area | Purpose |
| --- | --- |
| `src/centerpanel/` | Synapse IDE and Map Explorer interface surfaces |
| `src/features/urbanAnalytics/` | Urban Analytics methods, flows, indicators, and evidence contracts |
| `src/engine/` | Spatial compute, WebGPU/WASM, networks, spatial statistics, GeoAI, and streaming |
| `src/observability/` | Tracing, metrics, and AI-route telemetry |
| `e2e/` | Playwright smoke, accessibility, and functional journeys |
| `docs/architecture/` | Architecture Decision Records and scientific boundary contracts |
| `docs/release/` | Release evidence, risks, and validation records |

See [ARCHITECTURE.md](ARCHITECTURE.md) for the system map and canonical references.

## Validation Commands

| Command | Purpose |
| --- | --- |
| `npm run typecheck` | TypeScript validation |
| `npm run lint:errors` | Error-level lint checks |
| `npm run test` | Full Vitest suite |
| `npm run test:analytics` | Focused analytical test suite |
| `npm run test:e2e:smoke` | Critical user journeys |
| `npm run test:e2e:a11y` | Accessibility audit |
| `npm run build` | Production build |
| `npm run perf:budgets` | Bundle-budget enforcement |
| `npm run validate:pr` | Standard pull-request gate |
| `npm run validate:rc` | Full release-candidate gate |

Install Playwright browsers with `npx playwright install --with-deps chromium` when required. External-service and real-model tests remain capability-gated; do not treat a missing credential as a passing provider validation.

## Coding and Documentation

Use strict TypeScript, preserve established module boundaries, and avoid unrelated refactors. Report operational errors through the centralized error bus. Keep terminology consistent: **Synapse IDE**, **GIS**, **Urban Analytics**, **Scientific Computing**, **Spatial Intelligence**, and **Evidence-based Planning**.

Documentation should distinguish implemented behavior from design intent and link to evidence. Changes to analytical semantics require tests, method references, and updated limitations.


## Reproducibility Fixture

Run the credential-free, deterministic example check with:

```bash
python examples/urban-accessibility/run.py --check
```

The fixture verifies committed input hashes and expected results. It is an educational known-answer test, not evidence of external validity. See [`examples/urban-accessibility/`](examples/urban-accessibility/) for assumptions and limits.
