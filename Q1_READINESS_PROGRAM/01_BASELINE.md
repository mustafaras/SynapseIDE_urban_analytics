# 01 · Evidence and scope

**Audit of 9e45894e548c528689b044ae06fd73f429b60f86 on 21 December 2026, Istanbul time.** The checkout started clean on master at v0.9.0. The head subject says “finish MFP-19 and green RC”. That is historical context. This assessment used the checked-out code, local tests and offline counterexamples. No archived prompt sequence was resumed.

## Reproduction envelope

Windows, Node 24.15.0, npm 11.4.1, TypeScript 5.8.3, React 19.1.0, Zustand 5.0.5, Vite 8.0.8, deck.gl 9.3.2, Vitest 4.1.9, Playwright 1.59.1. The normalized LF SHA-256 of package-lock.json was `b421619cffb92f74dcb2fd3ef20d2506113e598dd9dc3ffd604e40d715e53a24`. Local packages were initially absent. Installation used the lock, the repository's legacy peer resolution and disabled lifecycle scripts. The terminal and native PTY were never started. Node 20 on Ubuntu in the workflows is a separate environment.

| Check | Local observation | What it establishes |
|---|---|---|
| npm run typecheck | Exit 0, zero files listed with --listFilesOnly | The solution config alone gives no application assurance |
| Explicit app project | **Exit 2, 366 diagnostics in 115 files** | [Every primary diagnostic](evidence/compiler.csv) has a work item |
| Explicit node project | Exit 0 | Scope is vite.config.ts, excludes scripts and terminal |
| npm run lint:errors and lint:no-tailwind-centerpanel | Both exit 0 | Quiet lint excludes warnings and the utility check covers centerpanel |
| [Focused Vitest](evidence/focused.txt) | 66 files, 1,138 passed | A subset of the full suite |
| [Full Vitest](evidence/all.txt) | 301 files, 3,165 passed, 2 skipped | Two canvas-context warnings. Live WMS and XYZ checks are opt-in in ExternalServiceConnector.test.ts |
| [Coverage](evidence/coverage.txt) | **Exit 1**, 1,138 tests passed, eight threshold failures | The configured subset reports 88.47% lines overall. This is not repository coverage |
| Production build and [bundle budgets](evidence/perf.txt) | Both exit 0 | Initial 5.73 MiB raw, 1.65 MiB gzip. Map host 4.20 MiB against 4.30 allowed |
| [Browser selection](evidence/browser.txt) | 31 passed, exit 0, three specifications selected from 175 tests in 67 files | 12 accessibility, eight journey and 11 visual checks. Chromium headless shell 1217, one worker, local Vite |
| [Counterexamples](evidence/probes.json) | In-memory calls into checked-out modules | Demonstrates specific return values without live user inputs |
| Aggregate validate:rc, full browser suite, remote CI, Pages, live providers, native terminal, hardware matrix | NOT_RUN | No deployment, certification or service availability conclusion |

The result of the aggregate release command cannot be inferred by composing these checks. Its current definition also omits the coverage gate. Parallel local jobs shared resources, so their durations are diagnostic only. A Vitest snapshot was returned to Windows line endings after verifying its content exactly matched the Git blob. No application edits are part of this program.

## Local reproduction

Use a disposable clean checkout for installation. The audit ran these commands independently. An expected nonzero exit in one check should not suppress the others. The probe uses Node 24 native TypeScript loading and records the current behavior, including defects. It is not a passing test oracle.

```powershell
npm.cmd ci --ignore-scripts --no-audit --no-fund --prefer-offline --fetch-retries=0 --fetch-timeout=15000
npm.cmd run typecheck
node node_modules/typescript/bin/tsc -p tsconfig.json --noEmit --listFilesOnly
node --max-old-space-size=8192 node_modules/typescript/bin/tsc -p tsconfig.app.json --noEmit --pretty false
node node_modules/typescript/bin/tsc -p tsconfig.node.json --noEmit --pretty false
npm.cmd run lint:errors
npm.cmd run lint:no-tailwind-centerpanel
npm.cmd run test:analytics -- --maxWorkers=3
npm.cmd run test -- --maxWorkers=3
npm.cmd run test:coverage -- --maxWorkers=3 --coverage.reportsDirectory="$env:TEMP/synapse-coverage"
npm.cmd run build
npm.cmd run perf:budgets
node node_modules/playwright/cli.js test --list
node node_modules/playwright/cli.js install chromium --only-shell
node node_modules/playwright/cli.js test e2e/analytical-journeys.spec.ts e2e/accessibility-audit.spec.ts e2e/map-visual-qa-p40.spec.ts --max-failures=2 --output="$env:TEMP/synapse-browser"
node Q1_READINESS_PROGRAM/tools/probe.mjs
```

## Scope and confidence

Git listed 2,186 paths. [Surface inventory](evidence/surface.csv) enumerates 1,577 tracked TS, TSX, JS, MJS, CJS, CSS and JSON files in src, e2e, scripts and server, including 1,496 in src. [Module summary](evidence/modules.csv) partitions them into 76 path groups. Hashes normalize CRLF to LF. Test classification uses the e2e tree, __tests__ and .test. filenames. Counts for direct storage calls and explicit any syntax are lexical leads, possibly including strings and comments. They do not count defects. Docs, binary assets, ignored dependencies and other extensions are outside this inventory. Selected root configs, workflows and current documentation were read separately.

Manual work followed user actions into handlers, adapters, stores, engines and export builders. It sampled the largest controllers and examined high-consequence boundaries in detail. File enumeration does not imply manual line review of every branch. No real city dataset was validated. The inputs in the probe are artificial unit fixtures. No positive scientific result rests on them.

**Evidence terms** — REPRODUCED means a local command or probe produced the recorded outcome. SOURCE means a specific path was inspected with no full runtime proof. RISK identifies a failure mode to test. GAP identifies missing evidence for a proposed claim. PASS always names its scope. BLOCKED means a requirement is unsatisfied. NOT_RUN and SKIPPED preserve absence of evidence. A future WAIVED decision needs a named reviewer, scope, rationale and expiry and cannot count as scientific validation.

[Program index](README.md) · [Finding register](03_FINDINGS.md)
