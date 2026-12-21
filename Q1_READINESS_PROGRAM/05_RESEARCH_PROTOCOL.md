# 05 · Scientific qualification and publication design

## Choose the claim before developing the paper

A journal quartile is not a software certificate. Treat the goal as a reproducible methods or research-software contribution that can withstand independent review. No venue, dataset, benchmark outcome or acceptance is assumed. A publishable question should survive a negative result.

**Proposed primary question.** Can a browser workbench reproduce a reference spatial analysis across independent urban contexts while preserving identical input scope, eligibility decisions and uncertainty disclosures across map, code and report?

**Proposed first study.** Start with spatial weights and global Moran’s I on a predeclared, non-sensitive, observed neighborhood indicator. This exercises the confirmed defects directly and has tractable independent checks. Add walking accessibility as a separate contribution only after a verified graph exists. The four-node counterexample tests the implementation. It cannot support a city-level inference.

**Alternative contribution.** If the first study demonstrates numerical parity but little methodological novelty, test whether an explicit provenance and eligibility design reduces analyst errors. Predefine a comparator UI, counterbalanced task order, comprehension and error outcomes, recruitment, accessibility accommodations, consent and appropriate review before involving participants. Keep this study separate from computational reproducibility.

## Protocol to freeze before looking at outcomes

| Decision | Required record | Disqualifying shortcut |
|---|---|---|
| Study population | Named city boundaries, period, analytical unit, sampling frame, exclusions and intended transfer population | Selecting only places with attractive clusters |
| Sources | Publisher, version, retrieval date, immutable snapshot or permitted retrieval script, rights, attribution, digest, denominator and missingness by unit | Replacing absent observations with built-in areas |
| Design | Primary outcome, effect scale, hypothesis, null, alternative, multiplicity family, practical margin, stopping rule and planned sensitivity analyses | Choosing the most favorable weights after inspecting p-values |
| Spatial support | Validated topology, projected analysis CRS and units, axis order, stable IDs, output order, extent, time alignment and boundary changes | Treating view coordinates or current viewport as a complete sample |
| Independence | Separate development, calibration and untouched evaluation partitions where relevant. Block by connected area and time, then audit duplicates and spillover | Random row splitting of neighboring or repeated observations to claim transfer |
| Reference | Pinned independent implementation and environment, exact conventions, fixed fixtures and independent reviewer | Comparing two wrappers over the same kernel |
| Evidence | Frozen run manifest, warnings, failed cases, scripts, figures and source-to-claim mapping | Citing a screenshot or passing browser test as a numerical validation |

Select contrasting urban contexts with documented reasons. Use one to develop the workflow and reserve at least one independent context for a transfer claim. This is a proposed minimum design, not a claim of statistical power. Determine the number of cities and spatial blocks from intended precision and dependence. Limit conclusions to the tested contexts when independent units are scarce. If data cannot be redistributed, publish permitted derivation code, metadata and clearly marked test fixtures. Record the resulting replication limitation.

## Reference suite

1. **Topology.** Use hand-enumerated point contacts, shared edges, repeated closing vertices, reversed winding, split edges, holes, multipart polygons and islands. Declare when boundaries are noded and how tolerances are chosen in projected units. Compare sorted ID pairs, degrees, diagonal, symmetry, components and total weights before any statistic. A second package can share the same defect, so retain the manual oracle.
2. **Moran’s I.** For the undirected binary chain 1–2–3–4, values 1,2,3,4 have centered sum of squares 5, ordered weighted cross-product 2.5 and total weight 6. The expected observed statistic is (4/6) × (2.5/5) = 1/3. Verify this analytically and with a pinned independent package. Do not apply the UI minimum of 30 observations to interpret this tiny unit fixture as research.
3. **Inference.** Declare binary versus row-standardized weights, island policy, moment assumptions, one- or two-sided alternatives, extremeness statistic, tie handling, randomization constraints, number of draws and seed. For small fixtures enumerate the permutation space. For larger comparisons exchange the same permutation index matrix or compare simulation uncertainty under a frozen rule. Never compare p-values solely because seed numbers match. The [PySAL inference guide](https://pysal.org/esda/stable/user-guide/global_morans_i.html) motivates specifying the alternative explicitly.
4. **Regression and local tests.** Check rank deficiency, collinearity, zero residual variance, residual dependence, influence, bandwidth selection, effective sample sizes and local multiple comparisons. For GWR compare to global OLS and spatially blocked out-of-sample predictions. Keep descriptive maps separate from tested associations.
5. **Accessibility.** Validate direction, barriers, intersections, disconnected components, speed units, duplicated destinations and a service-date policy. Compare reachable sets and travel costs to an independent shortest-path calculation. Then perturb thresholds, snapping tolerances and network completeness. Keep schedule-based transit disabled until it has a schedule-backed oracle.
6. **Models.** Compare change detection and growth to persistence, object detection to held-out labels, siting to exhaustive small-instance optima, and scenarios to a no-change path. Publish confusion matrices, error rates by context, denominators and missing cases. Calibrate on a different partition. Report uncertainty for observed data, model assumptions and Monte Carlo variation separately.

## Proposed gates for the first study

- Exact equality for fixture IDs, adjacency, integer counts, categorical QA and the set of consumed records. Any unexplained difference stops that claim.
- For deterministic, well-conditioned CPU float64 fixtures start with absolute tolerance 1e-10 plus 1e-8 times the absolute reference. Freeze justifications by method before comparison. Set distinct, reviewed tolerances for transformed coordinates, ill-conditioned cases and GPU precision. Do not enlarge a margin in response to a failure.
- Use the same ordered draws and test convention for exact permutation tail counts. Preserve the realized seed and PRNG version. Refuse nonfinite data, undefined variance and invalid draw counts rather than manufacturing inferential output.
- Report paired differences with dependence-aware uncertainty. Test zoning and scale sensitivity, alternative weights, missingness scenarios, boundary effects, urban heterogeneity and temporal drift. Report rank reversals and negative findings. Avoid causal, forecasting and citywide claims beyond the design.
- On the same frozen scenario run cold and warm trials on declared hardware. Retain raw traces, median, p95, peak memory, long tasks, failures and recovery. Publish sample counts and uncertainty. A smaller bundle cannot substitute for interaction measurements.

## Research delivery tickets

| ID | Work and owner | Requires | Exit evidence |
|---|---|---|---|
| R01 | Research lead freezes claim, comparator, hypotheses, outcomes, spatial design, tolerances and deviations policy | T01 | Timestamped protocol, claim inventory and independent sign-off before evaluation |
| R02 | Data steward prepares lawful versioned inputs and partitions | R01 T20 | Data cards, rights record, digest, exclusion table, leakage audit and untouched evaluation IDs |
| R03 | Independent analyst implements reference computation outside the workbench | R02 T26 T27 T28 | Pinned environment, weights, permutation schedule and expected tables with discrepancy log |
| R04 | Methods lead evaluates the frozen build and reports uncertainty | R03 T17 T19 T23 T29 T41 | Paired tables by city and scale, failed runs, baselines, sensitivity and bounded claims |
| R05 | Independent reproducer rebuilds the selected findings in a fresh environment | R04 T18 W17 T45 | Signed reproduction receipt, code and data access route, regenerated figures and explicit residual limits |

## Submission package

Deliver a manuscript with one main contribution, a methods appendix, environment locks, input cards, data-access instructions, figure scripts, machine-readable claim table, negative-results appendix and independent reproduction log. For anonymous review, inspect metadata, usernames, paths, repository links, document properties and screenshots. Archive only material cleared for release. Resolve software and source licensing before distribution. If deployment or a live service is claimed, supply separate version-matched runtime evidence.

For provenance, map datasets, code and results to entities, computation to activities and responsible actors to agents using [W3C PROV-DM](https://www.w3.org/TR/prov-dm/). Use the [FAIR principles](https://pubmed.ncbi.nlm.nih.gov/26978244/) to review discoverability, access conditions and reuse. Neither framework establishes analytical validity.

[Program index](README.md) · [Receipt templates](08_RECEIPTS.md)
