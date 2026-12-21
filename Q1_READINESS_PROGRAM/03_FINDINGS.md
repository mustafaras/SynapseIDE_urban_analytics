# 03 · Finding register

P0 blocks the affected release or research claim. P1 requires correction or an explicit limitation before the affected capability can be promoted. P2 funds maintainability or broader validation. Priorities reflect impact and the ability of users to detect the problem. All entries remain open. Paths without a top-level directory are relative to src/. Line references refer to the audited commit. See [probe output](evidence/probes.json), [compiler inventory](evidence/compiler.csv) and [execution queue](06_BACKLOG.md).

## Release assurance

| ID | Priority and evidence | Observation and consequence | Work |
|---|---|---|---|
| F01 | P0 REPRODUCED | package.json calls tsc -p tsconfig.json --noEmit. The root has files [] and two references. Its list is empty while the app project fails. PR and RC share the blind spot. | T01 T02 T07 |
| F02 | P0 REPRODUCED | 366 diagnostics include 77 TS2375, 55 TS2322, 50 TS2379 and 38 TS2339. The concentration in controllers and map components includes missing discriminants and fields. Counts are diagnostics, not distinct malfunctions. | T03 T04 T05 T06 |
| F03 | P1 REPRODUCED | Coverage fails all four metrics for GeoAI runtime and WASM. Lines reach 57.71% and 71.97% respectively against 85%. Vitest warns about 4.1.9 with coverage-v8 4.1.4. Reproduce after aligning tools before measuring closure. | T08 T09 T10 |
| F04 | P0 SOURCE | .github/workflows/pages.yml responds to master independently of ci.yml and deploys after its own build. Post-deployment verification cannot prevent a bad promotion. The README uses a static passing badge. External protections were not inspected. | T11 T12 |
| F05 | P1 SOURCE | README points to LICENSE. No tracked LICENSE file was found. AGENTS ports and two library paths have drifted. Neither a public redistribution grant nor a working native environment can be inferred. | T12 T13 |

## Research integrity

| ID | Priority and evidence | Observation and consequence | Work |
|---|---|---|---|
| F06 | P0 REPRODUCED | centerpanel/Flows/workflowDemoRuntime.ts:593–641 uses text presence, a constraint count and a bounded formula involving monteCarloRuns. The report claims 800 Monte Carlo iterations. No such sampling loop drives that result. Changing non-empty paths leaves scores unchanged. Reported spread is between areas. | T14 T15 W01 |
| F07 | P0 REPRODUCED | AccessibilityFlow.tsx:141–162 sends defaults to a six-area demo and adds a derived layer. workflowDemoRuntime.ts:688–750 uses POI count, existing scores and an estimated duration. Equal-sized POI choices yield identical summaries. The accessibility validity preset alone yields ready. No route search was established for this path. | T14 T16 W02 |
| F08 | P0 SOURCE | EquityAuditFlow.tsx:127–154 transfers a facility ID and label. workflowDemoRuntime.ts:895–905 adds 0.05 when an ID exists. Vulnerability at lines 803–815 blends indicator completeness with fixed demo metrics. Neither path establishes observed local disparities or exposure. | T14 W03 W06 W14 |
| F09 | P0 REPRODUCED | workflowDemoRuntime.ts:435–467 and the captured run keys lack a typed mode. AutoNarrative.ts:74–106 creates an analysis section from text and references. An isolated download or section can lose teaching context. No end-to-end publication of an incorrect claim was attempted. | T14 T17 T18 |
| F10 | P0 REPRODUCED | features/urbanAnalytics/context/dataFitness.ts:602–624, 745–808 filters incomplete counts, permits absent mode on direct input and checks demo before unknown. One complete plus one uncounted layer scores 100. Demo plus unknown scores 65. Some map inputs are normalized earlier at lines 277–302. | T19 |
| F11 | P0 REPRODUCED | dataFitness.ts:465–470 recognizes EPSG digits as known and two strings as geographic. EPSG:99999999 received projected and 100. services/map/crs/CrsPreflight.ts:118–134 separately blocks unsuitable planar sources. Fitness must use the same authoritative decision. | T20 T21 |
| F12 | P1 REPRODUCED | indicators/catalog.ts:77–88 applies presets. validateUrbanMethodMetadata reports 48 missing and only modeSplit complete among 49 definitions. Even that entry lacks explicit requiredCrs. Registry has 32 additional keys. Legacy traceability notes can still exist. A missing envelope does not establish a wrong formula. | T22 T23 |
| F13 | P0 REPRODUCED | context/evidenceArtifacts.ts upsert replaces same-ID content, slice drops the oldest insertion at 201, and patch permits changing provenance.runId. The original object survives the pure patch. The logical record can still be replaced in useUrbanContextStore.ts:822–850. | T24 T25 |
| F14 | P0 REPRODUCED | engine/spatial-stats/autocorrelation/SpatialWeights.ts:110–171 closes an already closed ring again. Two corner-only squares are rook neighbors until one ring rotates. A common boundary split by a midpoint is missed. Topology can change solely with encoding. | T26 |
| F15 | P0 REPRODUCED | GlobalMoransI.ts:119, 170–203, 219–268 accepts a nonfinite value and reports NaN with p=0.01 for 99 permutations. A constant field returns I=0 and a nonzero z. A fractional 2.5 permutations is accepted. Downstream readers cannot rely on p alone. | T27 |
| F16 | P1 SOURCE | GlobalMoransI uses a time-derived default seed and absolute-value extremeness. The return omits the realized seed. indicators/shared.ts:34–48 uses zero for invalid ratios and empty means. Some callers add QA. Review each consumer before interpreting a zero or comparing p-values. | T23 T28 T29 |
| F17 | P1 SOURCE | engine/network/OSMNetworkBuilder.ts:136–171 creates endpoint nodes and second-based weights. Accessibility.ts:34–48 deduplicates POI nodes. A multi-vertex street and colocated services need explicit noding, direction, cost and counting rules. MapMeasurementTool.tsx:1039–1042 already distinguishes display geodesics. | T21 W02 |

## Functional reliability and product quality

| ID | Priority and evidence | Observation and consequence | Work |
|---|---|---|---|
| F18 | P1 REPRODUCED | services/map/streaming/VectorStreamingService.ts:112–119 destructures a missing flatgeobuf export. First iterator step throws reading deserialize before fetch. The installed package exposes geojson.deserialize. The scope is the extent iterator. | T30 |
| F19 | P1 SOURCE | MapDataImporter.ts:3258–3271 returns a geopackage session for multiple tables. useMapDataOutputController.ts:635–675 handles CSV, columnar, profile and raster then reads prepared.result. A multi-table session has no result. The single-table ready branch differs. | T31 |
| F20 | P1 SOURCE | components/ide/EnhancedIDE.tsx:1118–1149 announces a save or closes a tab. stores/editorStore.ts:285–291, 435–442 clears dirty flags. No durable write acknowledgement is required there. Recovery persistence of open buffers is distinct from writing a source file. Disk loss was not reproduced. | T32 |
| F21 | P1 SOURCE | services/telemetry.ts:104–145 clears the queue before delivery. The detached fetch rethrows asynchronously outside the surrounding catch and does not check response.ok. Batch loss on rejection or HTTP errors is possible. | T33 |
| F22 | P1 SOURCE | server/terminal-server.cjs:62–93 binds to loopback and starts a PTY on connection. This path does not show an origin and session authorization decision before spawn. Keep local shell disabled in untrusted contexts pending defensive review. No connection test was made. | T34 |
| F23 | P1 SOURCE | 163 direct storage call matches across 46 non-test src files. Examples include usePanelBridgeStore.ts:49–67, urbanAnalytics/store.ts:124–133 and collaboration/engine.ts:523–555. Inconsistent quota, deletion and namespace behavior complicates recovery. | T35 T36 |
| F24 | P1 RISK | MapPersistenceService.ts:1271–1286 intentionally downgrades oversized inline layers to stale metadata. Rehydration, external handle expiry and cross-panel invalidation need joint tests. Unavailable data is a valid state. | T25 T37 |
| F25 | P1 RISK | Map host is within approximately 0.10 MiB of its approved raw limit. A 7,263-line runtime component coordinates multiple effects. Pairwise weight searches and GPU fallbacks need production latency and memory measurements. Bundle size alone cannot diagnose lag. | T38 T39 T40 |
| F26 | P1 GAP | 31 browser cases cover 12 accessibility checks, eight journeys and 11 map visual checks. analytical-journeys.spec.ts:25–54 enters names and observes downloads and save status. This cannot establish raster consumption, numerical correctness or complete assistive-technology support. | T41 T42 |
| F27 | P1 GAP | Provider calls, broker recovery, hardware inference, project collaboration, offline recovery, PDF lineage and field-data replication remain unqualified. Object detection deliberately separates synthetic and weight-backed execution. Preserve that distinction when extending tests. | T18 T36 T43 T44 T45 |
| F28 | P2 SOURCE | The inventory flags 854 possible explicit any uses in 123 non-test src files. calculators/index.ts:367 erases dispatch input types. MapToolbar.tsx:2729, 2862 invokes onClick beyond the palette search type. Actual command objects might retain callbacks. Test keyboard execution before declaring a broken menu. | T04 T46 |
| F29 | P0 GAP | There is no independent reproduction receipt in this audit tying a named study claim to licensed city inputs, method, reference computation, uncertainty, figure and exact build. Study generalization and policy suitability remain unestablished. | R01 R02 R03 R04 R05 |

[Program index](README.md) · [Research protocol](05_RESEARCH_PROTOCOL.md)
