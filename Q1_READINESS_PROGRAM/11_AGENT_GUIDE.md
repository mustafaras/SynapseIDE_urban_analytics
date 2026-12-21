# 11 · Assign, verify and resume work

## 1. Start with one prompt

Open the [offline library](index.html) or [Markdown list](prompts/README.md). On a new ledger give one repository-aware agent the complete [T01-01 prompt](prompts/001_T01-01.md). A first session records identity without changing source. Follow T01-02 and T01-03 with independent T01 integration review. The next recommended route is D01 → D02 → D03. D24 also becomes available after D02. Use the [design atlas](design/index.html) to inspect the original screens.

Run these read-only commands from the repository root with Python 3.10 or later.

```powershell
python Q1_READINESS_PROGRAM/tools/plan.py
python Q1_READINESS_PROGRAM/tools/next.py --ready
python Q1_READINESS_PROGRAM/tools/next.py --prompt
python Q1_READINESS_PROGRAM/tools/next.py --show D03
python Q1_READINESS_PROGRAM/tools/next.py --template D03
```

The browser filters a static plan. Previous and Next only browse. Search G09 to see the whole raster outcome or G09-02 to isolate one prompt. The CLI reads current receipts. Preview and template bypass eligibility for inspection. With no options the selector proposes one task. Use --receipts PATH to inspect another ledger. The program never starts an agent or writes execution records.

## 2. Understand scope

The [queue](queue.csv) is the canonical schedule. [Outcome map](outcomes.csv) lists every member by integration review. The former 104 IDs are retained as read-only outcome reviews. Each has a specific acceptance decision from its source document. Original phase tables describe outcomes. Use the expanded queue for execution.

| Assignment | Quantity | Obligation | Required evidence roles |
|---|---:|---|---|
| Build | 508 | Trace one behavior, test it, repair only the assigned path or demonstrate existing correctness | change, regression |
| Design | 76 | Implement one interaction or visual state. Use the [design brief](design/README.md) and exercise a failure or stress state | before, after, measurements, keyboard |
| Verify | 43 | Collect independent observations or perform a defined evaluation. Keep application code unchanged | record, challenge |
| Review | 104 | Inspect member receipts and replay their combined outcome in the integrated product. Return failed work to its owner | audit, replay |

The letters T, U, G, A, W, Q and R identify engineering, usability, GIS, urban analysis, workflows, qualification and research. D identifies a design assignment. A priority reflects the consequence for a claim. It does not set a start date. Waves provide a serial delivery plan. Direct requirements determine eligibility. No fraction of completed tasks establishes readiness.

**Coordinate ownership.** Check the working tree before reserving an eligible ID. Record the assigned agent and file scope in a single coordinator-managed ledger. Avoid simultaneous changes to the same calculator, test file, theme, bridge, lockfile or store. In particular, T23 shares catalog and test files and the early D tasks share shell state. Serialize shared paths. A structurally eligible task can still conflict with ongoing work. Keep the frozen program, archived plans and other people's edits intact.

**Use evidence in context.** Source anchors indicate where to start. Reproduce from the visible control to the consumer. Check the shipped output and a failure path. A historical compiler row may have moved or vanished after a producer repair. A storage hit can be a comment or the approved adapter. Document this with code and regression proof. Avoid changes solely to make the file count match the audit. Consult [fixtures and thresholds](10_MILESTONES.md) and [study protocol](05_RESEARCH_PROTOCOL.md) before measuring.

## 3. Receipt lifecycle

Use a sibling directory Q1_EXECUTION/v3/ID/ only when undertaking an authorized assignment. Save the JSON printed by --template ID there as receipt.json. Use a fresh ledger for this edition. Keep previous attempts in separate versioned subdirectories, raw evidence byte-stable and private material outside the repository. No synthetic test receipt belongs in the working ledger.

1. Set IN_PROGRESS with a real agent, the current 40-character Git revision and intact prompt and predecessor identities. The template includes the required dependency order and raw predecessor receipt hashes. Keep worktree diff and changed-file hashes when the checkout is dirty. Attach a source trace for a justified no-change outcome.
2. Retain every check with its case, required boolean, exact command or manual procedure, expected and observed values, result and exit_code. The required positive and negative cases must both PASS for closure. Additional results may be PASS, FAIL, WAIVED, SKIPPED or NOT_RUN. Use null for a manual exit code. A failing compiler invoked to observe existing debt keeps its actual exit code and FAIL status. Use a separate passing assertion for the expected diagnostic delta. A required gate cannot be made optional after failing.
3. For each evidence role supply a distinct nonempty file inside the task folder. Record its relative path and lowercase raw SHA-256. Include the environment, source version, fixture, changed_paths, limitations and rollback. Use [supplementary forms](08_RECEIPTS.md) for domain-specific fields. Do not put API keys, restricted inputs or participant identities in a receipt.
4. Set BLOCKED for missing dependencies, evidence, environments or unresolved acceptance failures. Name the failed check, recovery owner and smallest retest. Resume the same ID with a preserved earlier attempt. Set READY_FOR_REVIEW only after demonstrating all scope requirements. Leave reviewer fields for the independent reviewer.
5. An independent reviewer verifies scope, Git identity, actual diff, evidence and compatibility. Only after successful replay set reviewer, reviewed_at_utc in ISO 8601 UTC, scope_result PASS and state CLOSED. A Review assignment additionally requires a reviewer independent of the original implementers. No agent may approve its own receipt.
6. Rerun the selector. Missing or open work cannot unlock descendants. An invalid receipt stops normal selection with exit 2. Preserve it, correct the evidence and re-review affected descendants. A changed predecessor hash invalidates the previous chain. Verify the evidence still applies to the current candidate even if the hashes match.

## 4. Design evidence

Record before and after as equal-length lists of PNG artifacts using repeated roles ordered by matching scenario. The selector checks signatures, paired dimensions and hashes. Record keyboard as a focus and action trace. Record measurements as a nonempty JSON object with viewport, host, DPR, browser, fixture, locale, zoom, observed values and pass criteria. Supply these additional keys where indicated.

| ID | Fields in measurements | Rejection rule |
|---|---|---|
| D03 | center_1440 and center_1280 as CSS px | Below 640 or 560 respectively |
| D07 | editor_1440 as CSS px | Below 680 |
| D24 | instruction_visible and modal_sheet as booleans, canvas_768 as CSS px for a dock | Hidden guidance in the relevant state or less than 420 px available with a dock. For a sheet test guidance after dismissal |
| D26 | samples array. Each entry has numeric zoom, latitude, dpr, reference, status and overlay. Use unrounded positive denominators | Missing any combination of zoom 10 and 11, latitude 0 and 41, DPR 1 and 2, or a pairwise difference above 0.5% of the independent reference |

The selector validates structure and a few thresholds. It cannot authenticate people, derive measurements from pixels, prove calculation independence, establish that a file supports a claim or determine the quality of a design. Inspect the actual screens and replay the workflow. D76 covers the visual system at its integration point. Q06-01 rechecks all design evidence on the final candidate. Q03 requires actual participant evidence.

## 5. Portable review prompt

```text
Independently review only the assigned Synapse IDE receipt. Read AGENTS.md, its complete prompt, the version 3 queue row, the outcome acceptance and predecessor receipts. Verify current Git state and artifact identities. Inspect the actual diff and replay the most consequential positive and negative cases through the shipped consumer. Compare expected and actual values. For visual work inspect the matched states, keyboard trace and raw dimensions. For analytical work verify projection, inputs, mode, unknowns, immutable lineage, independent references and exports. Report each mismatch with file, action, evidence and smallest retest. Keep missing evidence open. Record only the scoped decision you can substantiate. Do not modify implementation, approve your own work, publish, deploy or advance to another assignment.
```

## 6. Maintain this edition

The original outcome tables and tools/library.py feed tools/plan.py. The assignment sources are tools/engineering.psv, tools/workflows.psv, tools/research.psv, tools/indicator-tests.psv and design/orders.psv. The compiler inventory, source inventory and catalog snapshot drive the remaining splits in tools/focused.py. The browser templates live in tools. Preserve the exact historical inputs. Document any successor baseline separately.

```powershell
python Q1_READINESS_PROGRAM/tools/plan.py --build
python Q1_READINESS_PROGRAM/tools/plan.py
python Q1_READINESS_PROGRAM/tools/check_receipts.py
node Q1_READINESS_PROGRAM/tools/check_library.mjs
```

Use --build only after reviewing an intentional program change. The receipt test uses disposable files. The offline UI test uses installed Playwright Chromium and an isolated clipboard double. Add --source to plan.py for a comparison to the audited checkout only. Subsequent repairs should change source fingerprints. Program hashes normalize text to LF and preserve binary PNG bytes. Receipt hashes always use raw bytes.
