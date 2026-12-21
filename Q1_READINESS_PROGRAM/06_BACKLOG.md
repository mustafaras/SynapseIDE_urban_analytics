# 06 · Engineering work orders

These 46 bounded tasks join [17 workflow tickets](04_WORKFLOWS.md), [five study tickets](05_RESEARCH_PROTOCOL.md) and [36 product orders](09_PRODUCT_WORK_ORDERS.md) in the [execution queue](queue.csv). The queue specifies dependencies, accountable discipline, phase and priority. Each owner takes one independently testable change at a time. The four compiler groups use [compiler.csv](evidence/compiler.csv) to derive individual file and error-family assignments. Original IDs identify outcome reviews. Keep a residual list for every split. Shared gates and rollback instructions are in [execution rules](07_EXECUTION.md).

## A · Make the release checks trustworthy

| ID | Implementation boundary | Required result and falsification test |
|---|---|---|
| T01 | Freeze a reproducible baseline for package.json, lock, app and node projects | Capture diagnostics and both project file lists on the available supported platform. Explain deltas against the 366 Windows rows. Record absent Linux or Windows evidence as NOT_RUN for T07. Preserve strict settings |
| T02 | Add explicit app and node checks and a file-count guard to the scripts | A disposable fixture with an invalid assignment in included src code fails the actual PR command. Empty file lists fail. Keep the failing baseline visible until T07 |
| T03 | Repair 85 map controller diagnostics, starting with useMapDataOutputController and runtime props | Exhaust every import kind, preserve optional-property absence and test cancel and retry. No controller diagnostics remain. Coordinate the GeoPackage subset with T31 |
| T04 | Repair 145 remaining map component diagnostics, starting with MapToolbar and mapMenuModel | Split executable command descriptors from searchable fields. Enter and click each trigger one action. Disabled commands trigger none. Check styles and QA badges against declared tokens |
| T05 | Repair 86 map service, store and worker diagnostics | Prioritize streaming, null geometries, restore versions and missing fields. Round-trip known and partial payloads. No cast may hide an unsupported branch |
| T06 | Repair 50 other app diagnostics grouped by their paths | Begin at App.tsx:1121 with engine ID validation. Verify unknown IDs and missing options fail visibly. Compare every remaining file to its baseline |
| T07 | Make strict checks required in the PR, nightly and RC chains | App and node checks pass with nonempty file lists on Windows and Node 20 Linux. Reconcile platform differences from T01. No weakened tsconfig, exclusions, broad suppressions or ignored exit codes. Repeat the negative fixture |
| T08 | Align Vitest and coverage-v8 in the locked test toolchain | Fresh installation produces no version warning. Compare file inclusion and thresholds to the original policy, preserve both reports |
| T09 | Exercise engine/geoai/runtime using dependency-injected model and runtime fixtures | Test load, invalid metadata, missing backend, cancellation, disposal and concurrent requests. Meet statements 85%, branches 65%, functions 90%, lines 85% |
| T10 | Exercise engine/wasm index creation, fallback and disposal | Compare hit IDs and counts to the JS implementation including empty and malformed inputs. Meet statements 85%, branches 70%, functions 90%, lines 85% |
| T11 | Make coverage and strict build prerequisites of promotion. Bind Pages to the tested artifact | Simulate a failed prerequisite and mismatched revision in CI fixtures. Both deny promotion. Passing build digest must match the promoted Pages artifact. Preserve post-deploy verification |
| T12 | Align README, onboarding, capability matrix and RC notes with actual scripts and evidence | Generated or revision-linked build status, accurate 3000/4173/9231 roles, correct context paths, static restrictions and date-stamped test scopes. Exercise fresh startup without claiming a native shell |
| T13 | Inventory code, data, models and image redistribution rights | Owner records license decision and verifies notices and allowed uses for each distributed artifact. Withhold uncleared items. Do not invent a license |

## B · Prevent misleading outputs

| ID | Implementation boundary | Required result and falsification test |
|---|---|---|
| T14 | Introduce explicit mode and source fields in completed runs, map outputs and demo builders | All four workflowDemoRuntime builders persist demo, fixture ID and limitations. Legacy records without proof become unknown. Map, CSV, JSON and report round-trips cannot upgrade mode |
| T15 | Remove unsupported sensitivity claims from SiteSuitabilityFlow and the report builder | Demo controls describe a heuristic. Remove iteration and masking claims from the demo report and CSV. Real sensitivity requires W01 with saved draws |
| T16 | Restrict map-origin accessibility dispatch and validity presentation | A request lacking a graph cannot publish a project isochrone. Offer an explicit sample action. Verify the sample overlay and saved run are labeled even with a real AOI selected |
| T17 | Add an immutable execution manifest at the flow and worker boundary | Record actual source and output digests, code version, AOI, method, seed, backend, timestamps, warnings and exclusions. Modify one input byte and verify identity changes |
| T18 | Gate AutoNarrative, dashboard binding, PDF and standalone exports using the same status projection | Parse exported artifacts for mode, method version, source IDs and reasons. Reject a formal claim with missing citation support, unknown origin, stale parent or demo data |
| T19 | Fix multi-input completeness and runtime precedence in context/dataFitness.ts | For partial counts, unknown mixed modes or absent source proof return null score with per-layer reasons. Reverse layer order. Negative counts and missing greater than total fail validation. A proved complete control remains eligible |
| T20 | Share CRS registry and operation requirements across fitness, method validity and map preflight | Unknown codes stay unknown. A user declaration retains its caveat. Geographic and incompatible units cannot enter planar kernels. Test geographic aliases, unknown IDs and mixed sources |
| T21 | Require projected analytical inputs and record transforms for network, area, GWR and weight paths | A geographic analytical request must project first or stop. Verify control points, coordinate order, units, extent suitability and round trip. Isolate and clearly label any display-only spherical estimates |
| T22 | Reconcile catalog and calculator registry into an explicit scope table | Classify all 81 keys, including the 32 registry-only keys, as supported, legacy, internal or deferred. Every exposed item declares scale, CRS applicability, fields, limitations, capability and reviewed references |
| T23 | Review calculator formulas, schema bounds and missing-value semantics by family | Author one independent valid, boundary and invalid case per promoted indicator. Distinguish true zero from missing or undefined denominators. Run an automated completeness check across all 49 definitions |
| T24 | Separate immutable evidence identity from mutable QA events | Identical repeat inserts are idempotent. Conflicting same-ID writes reject or version. Link edits create a revision. Review transitions preserve the original provenance digest |
| T25 | Implement explicit capacity handling and restart recovery in the context registry | At 199, 200 and 201 records test rejection or verified checkpoint before replacement. Simulate quota denial and interrupted restore. Never discard the only copy or silently detach a report |

## C · Repair analytical and GIS operations

| ID | Implementation boundary | Required result and falsification test |
|---|---|---|
| T26 | Correct rook edge indexing and define noding policy in SpatialWeights.ts | Ignore repeated and zero-length edges. Corner contact stays false under ring rotation. Split positive-length shared edges match after documented noding or return unsupported before inference |
| T27 | Add a finite-domain guard to moransI and pseudoPValue before iteration | Reject constant fields, NaN, invalid total weight and non-positive or non-integer draws. No p-value is emitted on invalid inputs. Preserve I=1/3 on the control chain |
| T28 | Version the inference contract in spatial-stats and the run manifest | Record effective seed, PRNG, weights digest, islands, tails, centering, ties and draw count. Reproduce an exact small reference and a fixed permutation schedule |
| T29 | Qualify regression, local patterns, interpolation and simulation diagnostics | A singular design, isolated unit and out-of-support prediction each produce an explicit status. Check held-out residuals, calibration, multiplicity and sensitivity against frozen references |
| T30 | Fix VectorStreamingService.ts to use the installed GeoJSON iterator contract | Offline indexed fixture returns only expected IDs with unknown total count. Verify empty result, cancellation, rejected range request and two out-of-order viewport changes |
| T31 | Add a typed GeoPackage choice to the import controller, preview UI and reset path | Zero tables gives an actionable error, one imports, two require choice. Assert selected table CRS and feature count survive commit. Cancel leaves no partial layer |
| T32 | Coordinate save, save-all and close with the actual IDE persistence adapter | Edit a disposable file, save, close and reopen from the declared destination. Deny permission and verify the dirty tab survives. Partial save-all identifies each failure |
| T33 | Handle asynchronous telemetry failures and protect the event schema | Simulate rejected fetch, HTTP 500, accepted beacon and retry exhaustion. No unhandled rejection, unbounded retry, duplicate accepted batch or sensitive payload |
| T34 | Introduce a defensive local terminal capability check before PTY creation | Isolated mocked spawn count stays zero for unauthorized, expired and unsupported sessions. A valid local session disposes its resources on close. Static hosting offers no shell |

## D · Product hardening and evaluation

| ID | Implementation boundary | Required result and falsification test |
|---|---|---|
| T35 | Migrate direct storage access behind namespaced Zustand persistence or the project adapter | Inventory every match, migrate one namespace per patch and preserve old reads until verified. Test unavailable storage, quota, malformed state and version downgrade |
| T36 | Align dashboard, education and collaboration with versioned references | A two-client review preserves note identity and conflicts. Offline indicators stay visible. Sample chart values never replace missing evidence. No raw geometry or secrets cross review events |
| T37 | Verify map save, restore, stale propagation and recovery with source handles | Test below and above inline size limit, removed file, replaced source, expired endpoint and restored identical bytes. Only a matching digest may clear missing-source status |
| T38 | Benchmark worker, GPU, DuckDB and WASM paths on bounded workloads | Record setup, queries, cancellation, fallback reason, numerical agreement, memory and cleanup. Stale jobs cannot update the map. Reject unsupported workloads before UI lockup |
| T39 | Reduce initial and map loading costs through measured import changes | Attach before and after chunk graphs, interaction traces and cold/warm results. Retain or tighten existing ceilings. Verify splitting preserves keyboard focus and fallback states |
| T40 | Extract one behavior at a time from MapExplorerModalRuntimeCore | Characterize import, layer selection, overlay, close and reopen. After each extraction compare state transitions, listener counts, focus restoration and screenshot evidence |
| T41 | Expand browser journeys to parse outputs against independent values | Real fixture, missing input, stale restore and explicit demo variants each assert mode and numbers through map, review and downloaded file. No synthetic fixture is described as a city study |
| T42 | Complete manual accessibility and visual checks for all three surfaces | Keyboard, focus return, screen reader, high contrast, reduced motion, zoom and small viewport tests. Inspect errors, legends, tables, disabled reasons and long localized labels |
| T43 | Qualify AI, RAG and GeoAI boundaries with deterministic provider doubles | Test key opt-in and revocation, redaction before transmission, cancellation, unsupported citation rejection and explicit operator confirmation. Separate offline checks from live results |
| T44 | Qualify map providers, replay, WebSocket and MQTT runtime modes | Test duplicate, late, disconnected and reordered messages with watermarks. Display degraded status and attribution. Require a receipt per live provider or retain environment-dependent status |
| T45 | Execute release rehearsal, rollback and reproducibility handoff | Clean checkout, full RC, coverage, independent recovery, asset manifest and reviewer disposition on the same revision. Dry-run rollback using an isolated build. No publishing implied |
| T46 | Replace unsafe dispatch and generic bridge payloads incrementally | Introduce discriminated method inputs and narrowed unknown values. Invalid payloads fail at the adapter. No new unreviewed any or dataset-bearing UI events |

[Program index](README.md) · [Interactive work list](index.html)
