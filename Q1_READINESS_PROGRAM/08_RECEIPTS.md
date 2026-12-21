# 08 · Evidence templates and test scenarios

For edition 3 use [the agent guide](11_AGENT_GUIDE.md) as the canonical receipt schema. The forms below supply additional fields for new work outside the immutable baseline. Empty values indicate missing evidence. The examples are schemas for future records. Do not count them as completed checks.

## Engineering receipt

```json
{
  "ticket": null,
  "state": "PLANNED",
  "before_commit": null,
  "after_commit": null,
  "dependencies": [],
  "changed_paths": [],
  "environment": {"os": null, "node": null, "browser": null, "lock_sha256": null},
  "reproduction": {"fixture": null, "expected": null, "before": null, "after": null},
  "commands": [],
  "remaining_diagnostics": [],
  "artifacts": [],
  "limitations": [],
  "rollback": null,
  "reviewer": null,
  "reviewed_at_utc": null
}
```

Each command records exact arguments, exit status, duration, test scope and log digest. Each artifact records relative path, media type, SHA-256 and generating command. Store sensitive inputs privately under appropriate controls. A digest does not make personal data anonymous. Use PLANNED, IN_PROGRESS, BLOCKED, READY_FOR_REVIEW or CLOSED for delivery. Keep PASS, FAIL, SKIPPED, NOT_RUN and WAIVED for individual checks. A waiver documents a scope exception and cannot turn a failed scientific test into PASS.

## Reproducibility bundle

| Record | Required fields |
|---|---|
| Data card | Stable ID, publisher, release, permitted use, retriever, access date, digest, geometry type, CRS source and units, temporal extent, sampling procedure, transformation log, coverage and missingness by variable and group |
| Method card | Version, scientific question, assumptions, scales, typed inputs, units, formula, CRS requirement, eligibility conditions, limitations, references, known failure modes and capability status |
| Run manifest | ID and parent IDs, immutable source references, mode, fixture flag, actual input coverage, AOI, filters, transform parameters, seed, PRNG, backend, method and code revisions, start and stop, output hashes, warnings and QA event references |
| Claim entry | ID, exact bounded statement, result cell or figure panel, run ID, independent result, uncertainty, evidence path, limitations, decision, reviewer and revision |
| External capability | Provider, function, data class, location of consent, synthetic or live mode, observed status, time, recovery, attribution and expiry. Exclude tokens and raw requests |
| Visual receipt | Route and action sequence, mode, viewport, scale, theme, keyboard order, visible status text, contrast and focus results, screenshot IDs and manual reviewer |
| Independent replication | Clean environment, retrieval instructions, build ID, input and output digests, expected and observed differences, adjudication, corrections and remaining uncertainty |

## Required counterexamples

| Fixture | Expected future behavior | Scope |
|---|---|---|
| One complete and one uncounted required layer | Null fitness, named incomplete layer, no readiness badge | T19 |
| Demo plus unknown runtime in both orders | Unknown remains explicit, demo warning survives, no production score | T14 T19 |
| Invalid EPSG label and geographic metric request | No fabricated projected classification. Project to an appropriate CRS or block | T20 T21 |
| Conflicting evidence ID and a 201st insert | No silent replacement or loss. A user can recover all retained references | T24 T25 |
| Corner-only rings with rotated starts | Same rook adjacency in every representation, no edge | T26 |
| Constant, NaN, fractional permutations | Typed ineligible outcome, no inferential p-value | T27 |
| Two valid indexed FlatGeobuf records inside and one outside the extent | Two expected IDs, no false global count, no stale paint after cancellation | T30 |
| Multi-table GeoPackage with distinct CRSs | Select a table, verify per-table CRS, cancel safely and retry | T31 |
| Read-only imported project with dirty edits | Save-as or recovery choice. No success notification before acknowledgement | T32 |
| Map to workflow to review to export with a removed source | Preserve source identity, stale QA, reason and original mode in every output | T17 T18 T37 W17 |

## Manual design and access review

Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) as a review reference for keyboard use, focus visibility, focus obstruction, naming, contrast and reflow. Test the complete task with keyboard and a screen reader. Record OS, browser and assistive-technology versions. Evaluate non-map equivalents for spatial selections, QA warnings, values and legends. Record any essential two-dimensional layout exception narrowly. An axe result alone cannot certify conformance.

- **IDE** — Open, edit, save, deny access, recover and close. Verify that the cursor, tab title, dirty indicator, dialog focus and error announcement agree.
- **Map** — Import, choose layer, resolve CRS, inspect, filter, export and restore. At 1280×600, 768×1024 and a narrow viewport verify that the rail, dock, status, legend and pending action remain reachable. Check 200% zoom, reduced motion and forced colors.
- **Urban Analytics** — Select an AOI, switch between project and demo, run, cancel, retry and compare. Read mode, provenance, limitations and uncertainty without relying on color or hover. A stale result must remain visible as stale in all panels.
- **Reporting** — Compare exported table order, figure IDs, units, labels, decimal precision and caveats with the saved run. Inspect long labels and localized numbers. Verify screen-readable alternatives and that page breaks preserve legends and attributions.

## Generic brief for reference

Use the [individual prompts](prompts/README.md) for actual assignments.

```text
Execute only the assigned ID in Q1_READINESS_PROGRAM/queue.csv.
Read AGENTS.md, the linked finding, source work order and its acceptance criteria.
Recheck current Git state and dependency receipts. Leave unrelated changes untouched.
Reproduce the failure or define the failing contract test before editing.
Do not relax strictness, invent data, relabel demos or alter immutable evidence.
Make the smallest complete repair and run the applicable checks in 07_EXECUTION.md.
Use the version 3 template and required evidence in 11_AGENT_GUIDE.md. Keep unrun and failed checks explicit.
Stop after that receipt. Do not start the next ticket or publish anything.
```

[Program index](README.md)
