# 10 · Product milestones and research decisions

**Working goal.** A planner can bring a real dataset to a reviewable map without code. A GIS specialist can inspect every transformation. A researcher can reconstruct the same run in the IDE and defend its limitations. They share one project, one set of sources and one evidence history.

This is a proposed product qualification plan. Thresholds below are starting decisions for the team to ratify before evaluation. None are observed performance, publication rules or guarantees. Read [the research protocol](05_RESEARCH_PROTOCOL.md) alongside this document.

## Seven delivery decisions

Waves organize the main dependency graph. Earlier work can require later retesting on the frozen candidate. Use the [ordered prompts](prompts/README.md) for every direct dependency. Choose the next row whose actual predecessor receipts have been reviewed. The presence of a prompt does not mean it passed.

| Wave | Decision at the review | Show the reviewer | Hold if |
|---|---|---|---|
| 0 · Establish truth | Can we trust the baseline and distinguish demonstrations? | T01, T02, T14, T19, T20, T24, T26, T27, Q01 and Q02. Freeze the intended claim in R01 before seeing evaluation data | A false positive, untracked source or ambiguous mode can reach an authoritative output |
| 1 · Remove immediate hazards | Can someone start safely and understand the active project? | Start from a new profile, cancel an import, switch surfaces, choose a sample deliberately and verify destination-aware saving. Show the corrected import and sensitivity branches | A project silently adopts sample output, an edit is lost or a disabled action claims success |
| 2 · Establish spatial identity | Do project, layer, AOI and run refer to the same bytes? | Batch import, assign versus transform, select and filter, create an AOI and recover a project. Change one source byte and inspect stale descendants | Inconsistent IDs, silent projection guesses, source replacement or mutable provenance |
| 3 · Prove the first scientific workflow | Can a planner perform a complete calibrated operation and explain it? | Demonstrate the projected vector and raster cases, explicit modes, eligible indicator and global Moran study from U01 to A04. Show clean compiler checks and R03 reference evidence | A copied fixture drives project output, graph differs silently, or the visible result disagrees with the downloaded values |
| 4 · Reproduce and compare | Can another analyst reproduce the result and discover when it is sensitive? | Rerun G13, compare G14 pages, explain A05 reversals, cross-filter A07 and replay A08. Reconcile Q04 on the development benchmark | A chart changes a stored estimate, a map omits caveats or a reference disagreement remains unexplained |
| 5 · Test real use and transfer | Can target users finish unaided and can conclusions survive a held-out context? | Q03 task study, Q05 failure matrix, R04 evaluation, facility-to-equity joins. Include negative outcomes and who was unable to finish | Real participants were unavailable for a usability claim, privacy conditions are unmet or the evaluation cohort leaked into development |
| 6 · Decide what may be claimed | Can an independent reviewer rebuild the package and inspect every supported statement? | T45 release rehearsal, R05 independent replay and Q06 product and manuscript decisions with separate approvals | An essential artifact is missing, a P0 remains for the claim, or reviewers cannot reconstruct a primary value |

## Three acceptance journeys

### J1 · Planner creating a neighborhood brief

Begin with no account or provider credentials and a clean profile. Import a projected neighborhood layer and a table with stable IDs, then inspect join coverage, set the study area, calculate an indicator, choose a classification and export a map and accessible table. Close and reopen the project. The brief must name its geography, period, denominator, mode, excluded records, units and source. The user should be able to explain what was omitted.

**Perturbation** — Remove one denominator and reverse row order. Only the affected ID becomes ineligible. Display an exact reason and a way back to field mapping. The map and export agree. A restored layer with a different digest cannot silently revalidate the brief.

### J2 · GIS specialist comparing service coverage

Start from a road graph, POIs, facility assignments and district populations. Confirm projected units, directed movement and intersection topology. Create a catchment, compare two service thresholds, inspect unreachable origins, compare demand-weighted coverage and distribute a labeled atlas. Retain the graph version, speed assumptions, population vintage, model limitations and solver termination.

**Perturbation** — Close one directed link, duplicate two POIs on a single node and induce an infeasible assignment. Verify the count policy, unmet demand and comparison population. The earlier run must remain inspectable. A schedule-based claim requires actual schedule inputs.

### J3 · Researcher auditing a spatial inference

Freeze a licensed observed indicator, boundary vintage, eligible IDs and weights rule. Inspect excluded and isolated units. Compare the spatial weights graph before fitting. Run Moran’s I, examine a linked scatterplot, vary the prespecified weights and zoning, then generate a rerunnable recipe and reconstruct the reported table independently. The reviewer can follow each figure to its exact source and decision.

**Perturbation** — Rotate one ring, reorder input rows, introduce a shared split edge and remove one required value. Encoding changes cannot alter valid topology. An unsupported topology or invalid inference must fail visibly. Never swap an unavailable observation for a demo feature.

## Interaction and visual quality

- Preserve a large, stable canvas. Keep project, selection count, scale, analysis mode and blocking condition visible near the action they govern. Reveal detailed settings on demand. Avoid nested panels repeating the same state.
- Provide one command identity across menu, search, shortcut and tool panel. Each path must produce the same typed request. Escape should unwind a single level and return focus. Do not discard a draft parameter set when a user follows a repair action.
- Keep preview, compute, save, publish and export distinct. Explain what is persisted, who can see it and which source is used. Show real progress only when total work is known. Offer cancellation for lengthy operations.
- Use CSS Modules, existing shell components and semantic design tokens. Test English and Turkish strings, Unicode names, keyboard-only paths and assistive technology. Pair color with text, icons or patterns and maintain readable legends under reduced motion and high contrast.

| State | Suggested English message | Action |
|---|---|---|
| No project data | Bring a layer into this project or explore an example. | Import data / Try a sample |
| Missing CRS | This layer has no verified coordinate system. Choose its source CRS before measuring. | Review source CRS |
| Invalid sample | 29 districts have usable values. This method requires 30. | Review excluded districts |
| Sample result | Example data. This result does not describe your study area. | Choose project data |
| Interrupted save | The file could not be written. Your edits remain open. | Retry / Save a copy |
| Stale input | The boundary changed after this run. The original result is still available. | Compare versions / Run again |
| Too large for this device | The full layer exceeds the current memory limit. A preview covers only part of it. | Review preview scope / Cancel |

Use actual counts and recovery states. Never write a reassurance the application cannot substantiate.

## Small fixture ledger for Q02

All values here describe test fixtures only. Store actual fixture files and checksums with future receipts. Derive expected results separately from the workbench. Freeze tolerances and output conventions before comparing.

| Fixture | Units and construction | Expected result |
|---|---|---|
| V1 | Projected metre coordinates. A spans x 0–10 and B spans x 5–15, both y 0–10 | Intersection 50 m², A minus B 50 m², union 150 m². Ring order and winding do not change area |
| V2 | A closed square and a second square touching at one corner. Add another sharing a full side with a midpoint vertex | First pair queen yes, rook no. Shared positive edge rook yes after noding. Report unsupported noding before inference if needed |
| R1 | Equal-area cells with values 1, 2, 3 and one masked cell | Three valid cells, mean 2, sum 6. All masked returns unknown |
| N1 | Directed A to B 300 s, B to C 301 s. Two service IDs at B and one at C | Distinct-service counts from A are 2 at 600 s and 3 at 601 s. Distinct-node counts are 1 and 2. No reverse link |
| D1 | Area A has 20 events and 1,000 residents. B has 30 and 3,000 | Rates 20 and 10 per thousand. Combined rate 12.5 per thousand. Missing denominator cannot be treated as zero |
| I1 | Four-node undirected chain, binary weights, ordered values 1 through 4 | Global I equals one third. This unit oracle is below the UI eligibility minimum. No study-level p-value claim |
| I2 | Six columns by six rows of 100 m projected squares, row-major IDs. Value equals twice the zero-based column plus row | 36 units, 60 undirected rook edges, total binary weight 120, no islands. Validate the statistic independently before using it as an oracle. Keep fixture mode visible |

## Evaluation matrix

| Dimension | Proposed target | Evidence and scope |
|---|---|---|
| Initial use | Import reachable within two deliberate actions. At least 90% unaided completion per declared core journey and target role | Predefine participant counts from required precision. Log exact numerator, denominator, interval, prompts, timeouts and excluded sessions. Treat small pilots as exploratory |
| Error understanding | Every participant in the qualification sample distinguishes a sample from project output and identifies the destination of a save | Ask neutral questions before revealing the label. Report each miss and retest after correction. Zero misses in a sample does not prove universal comprehension |
| Accessibility | No critical blocker in a complete keyboard journey. No serious or critical automated issue in tested states | Test 320 px reflow for controls, 768×1024, 1280×600, 1440×900, 200% zoom, reduced motion and high contrast. Include manual screen reader results. Document essential map exceptions |
| Responsiveness | Starting goals of p95 ≤200 ms for command feedback, ≤1 s for visible cancellation acknowledgement and zero late commits | Freeze hardware, power mode, browser and input size. Use at least 30 warm repetitions per case, report cold observations separately, retain raw times and failures. Acknowledgement differs from full resource disposal |
| Scale | Use 1k, 10k and 100k simple features for display and indexed query. Use smaller bounded sets for costly pairwise computations | Preflight memory and complexity, start small, stop at the safety budget. Report supported operations per tier, precision, backend, resource recovery and unsupported cases |
| Integrity | Exact agreement on eligible IDs, mode, QA, categorical decisions, source digests and counts. Method-specific frozen numeric tolerances | Include an independently computed positive and a failure fixture per promoted operation. Record any exception by output and downstream effect |
| Recovery | Zero silent loss across interrupted save, cancellation, offline restore and schema upgrade tests | Compare the reopened file or project to the acknowledged version. Include unsaved work, conflicts and stale references |

For Q03, predefine tasks and neutral success criteria before recruitment. Obtain the required review and permission for participant work. Use anonymous session IDs. Ask participants to work without coaching, record an assisted outcome separately, and ask them to explain the result in their own words. Counterbalance task order and keep observations separate from interpretations. If participants or lawful data are unavailable, deliver the protocol and record NOT_RUN. Never substitute automated tests for observed human use.

## Decision on a research contribution

Use Q04 for reference fixtures and development contexts. Reserve R04 for untouched evaluation contexts after the protocol is frozen. Compare common study support before comparing any effect. Report every exclusion, negative result, runtime limit and sensitivity reversal. A narrow successful replication supports a reproducibility claim for that scope. An original publication also requires a defensible contribution, relevant comparator, uncertainty, literature positioning and appropriate peer review. Keep novelty, product quality and release approval as separate decisions.

[Agent guide](11_AGENT_GUIDE.md) · [Original findings](03_FINDINGS.md)
