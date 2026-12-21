# 02 · System review and target architecture

## What the workbench does

A planner can open an IDE project, bring spatial layers into Map Explorer, select a study area, move into Urban Analytics, run a guided workflow and send results to a map, review surface or report. These actions exercise different data paths. A visually convincing result can be generated without any dataset being consumed. The main design priority is to make the data actually used by a computation visible and verifiable at every destination.

| Surface and code under src/ | What to keep | Where to intervene |
|---|---|---|
| App.tsx, main.tsx, components/ide, components/editor, stores/editorStore.ts | Multi-tab editing, preview promotion, history and recovery | Separate buffer edits, recovery snapshots, project saves and disk writes. Confirm durable writes before closing |
| services/editorBridge.ts, services/synapseBus.ts, stores/usePanelBridgeStore.ts, stores/useFlowStore.ts | IDs, explicit handoffs, selective subscriptions | Attach a versioned run reference. Make repeat dispatch idempotent, reject late responses |
| stores/useMapExplorerStore.ts, centerpanel/components/map, services/map/MapEngineAdapter.ts | Dedicated layer and viewport ownership, QA panels and provider controls | Separate import state, commands, rendering and lifecycle. Fix the missing GeoPackage case and streaming reader first |
| services/map/crs, MapScientificQA.ts, MapPersistenceService.ts under services/map | CRS preflight, QA reasons and metadata-only restore | Share CRS classification with fitness. Prevent missing source bytes from becoming a rerunnable input |
| features/urbanAnalytics/store.ts, useUrbanContextStore.ts and context/ | Domain-specific navigation, evidence registry, QA, validity, source summaries | Move immutable facts and changing review state apart. Reject incomplete coverage before grading |
| features/urbanAnalytics/calculators and indicators, centerpanel/Flows | Calculator library, catalog schemas and teaching examples | Align 81 dispatch keys, 49 catalog entries and the 17 flow IDs without equating them |
| engine/spatial-stats, network, simulation, carto and digital-twin | Separately testable kernels | Scope every kernel to a versioned input policy. Document units, topology, statistical conventions and failure states |
| workers/pool, workers/gwr.worker.ts, engine/gpu, wasm, spatial-db | Worker lifecycle and explicit fallback routes | Track cancellation, memory, selected backend, precision and replay parity. Separate preview from full computation |
| engine/geoai, engine/streaming, services/data | Explicit demo detection, runtime adapters and external source choices | Record model, input coverage, stream watermark, service health and live versus replay mode |
| ai, services/ai, services/rag, centerpanel/state/consultonKey.ts | Provider abstraction and session-only key option | Test redaction, cancellation, operator confirmation and source attribution end to end |
| features/dashboard, features/education, features/collaboration | Review, teaching and presentation surfaces | Resolve evidence IDs by version. Keep illustrative chart data, teaching samples, local-only sync and live review distinguishable |
| services/reporting, services/PDFExportService.ts, services/telemetry.ts, lib/error-bus.ts | Structured figure references, report assembly and centralized errors | Require evidence links per claim, export warnings and bounded retry with redaction |
| server/terminal-server.cjs, scripts/run-dev-full.mjs, vite.config.ts, .github/workflows | Separate local terminal and static hosting paths | Treat local shell access as an explicit capability. Verify static limitations, CI identity and rollback separately |

## Trace three high-consequence journeys

**1. Map to accessibility.** AccessibilityFlow reads a queued request, initializes walking and four POI categories, passes form values to runAccessibilityDemo, builds a derived overlay, saves a completed run and reopens the map. The runtime uses fixed polygons. The layer includes a human-readable demo note. The generic run and map output builders omit a typed execution mode. A user seeing “Isochrone” cannot infer which network, departure date or graph was consumed. First preserve the demo as an explicitly named example. Then bind an actual network adapter to a versioned graph and reject a request with no source.

**2. Layer to evidence to paper.** MapUrbanBridgeService passes summaries. extractUrbanDataFitnessLayersFromMapContext preserves some unknown states for derived inputs. Direct fitness inputs have fewer protections. The evidence store upserts by ID, and its patch path can change linked sources. The compatibility run conversion starts unvalidated. AutoNarrative constructs an analysis section with a source run ID and an initially empty citation list. A section needs an independent publish check before it becomes a claim. Reopening a stale map source must also mark dependent runs and derived sections stale.

**3. IDE to reproducibility.** An open tab may contain edits, a project node may carry another version and external files may be read-only. Editor-store save actions change dirty flags. A run should identify the exact code snapshot it used, including unsaved status. A project save must specify its destination. Restore should show original run identity even when disk permissions expire. The static build cannot itself provide the separate Node terminal.

## Proposed typed boundary

1. Map Explorer owns geometry, source handles, table versions and selection hashes. It returns small descriptors with source ID, digest, CRS origin, extent, count coverage, license and time interval. A worker receives transferable data through the existing compute layer.
2. Urban Analytics owns the method version, eligibility decision, analysis scale and mode. Produce a reason list and per-input assessment before execution. A missing required field blocks that operation. Preserve unknown inputs as unknown. Never silently fill a missing source with an example.
3. A run includes immutable input descriptors, parameters, code identity, selected backend, seed, start and end time, warnings and output digests. Model capability and run mode are separate fields. Use the existing vocabulary for each. A live-capable method can produce a demo run.
4. Store QA and review events separately from immutable content. New revisions link to parents. Cap active records at 200 and require an explicit checkpoint or a rejected insertion at capacity. Keep older references resolvable.
5. Map, IDE, education, dashboard, collaboration and reports receive typed IDs. On stale, missing, revoked or incompatible input, readers preserve the original record and show the reason. Generation of a new claim requires successful revalidation.

## Refactoring sequence

Start with observable handler behavior. Counted sizes include comments and blanks. MapExplorerModalRuntimeCore.tsx has 7,263 lines, MapLayerManager.tsx 4,124, MapToolbar.tsx 3,583, MapDataImporter.ts 3,284, MonacoEditor.tsx 3,257 and MapEngineAdapter.ts 3,233. Size is a prioritization signal. Characterize an import, cancellation, restore, command and close first. Move the import state machine, then command execution, then effect subscriptions behind narrow hooks. Keep each extraction reversible and compare focus, layer order, listeners and first interaction after each change.

The repository instructions refer to lib/dataFitness.ts and lib/methodValidity.ts. Both implementations reside under context/. The Vite configuration specifies 127.0.0.1 port 3000, the terminal defaults to 9231 and Playwright starts Vite on 4173. Reconcile the 5173 instruction before onboarding. The predev script invokes kill-port.cjs. Keep routine review runs isolated from ports owned by users.

[Program index](README.md) · [Workflow matrix](04_WORKFLOWS.md)
