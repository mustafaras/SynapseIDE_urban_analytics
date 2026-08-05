# Architecture

Synapse IDE is a browser-first Spatial Intelligence platform that connects three bounded workspaces through typed contracts:

1. **Synapse IDE** — reproducible workflow authoring, file navigation, editor, terminal, and command surfaces;
2. **Map Explorer** — GIS rendering, source management, cartography, CRS review, and scientific QA; and
3. **Urban Analytics** — indicators, analytical flows, validity envelopes, and immutable evidence artifacts.

The application is built with React and strict TypeScript. Spatial rendering uses deck.gl with map-provider adapters. Browser-local Scientific Computing uses WebGPU, workers, DuckDB-WASM, GEOS-WASM, GDAL tooling, spatial indexes, and explicit CPU fallbacks. AI-assisted research routes across configured providers through guarded, auditable interfaces; no provider is required for core local operation.

## Architectural Boundaries

- Cross-workspace exchanges use typed event and reference contracts rather than hidden shared payloads.
- Analytical state, user-interface state, and immutable evidence records remain distinct.
- Metric distance and area work require a documented suitable CRS; EPSG:4326 display coordinates are not silently treated as planar units.
- External providers, demo modes, sampled analysis, and environment-dependent paths remain visibly labeled.
- AI suggestions require human review and do not become authoritative planning evidence automatically.

## Canonical References

This file is an entry point, not a duplicate specification. Detailed architecture is maintained in:

- [README system architecture](README.md#3-system-architecture)
- [Architecture Decision Record index](docs/architecture/README.md)
- [Map Explorer state and actions](docs/architecture/map-explorer-state-and-actions.md)
- [Canonical Map Explorer surface](docs/architecture/map-explorer-canonical-surface.md)
- [CRS and QA method note](docs/architecture/map-crs-and-qa-method-note.md)
- [Map–Urban bridge contract](docs/architecture/map-urban-bridge-contract.md)
- [Public API](docs/api/public-api.md)
- [Known risks and limitations](docs/release/known-risks-and-limitations.md)

Material changes to module boundaries, evidence semantics, CRS policy, or analytical behavior should be proposed through an issue and recorded as an ADR.
