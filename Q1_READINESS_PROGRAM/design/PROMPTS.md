# Design assignments

[Design direction](README.md) · [Visual atlas](index.html) · [Agent guide](../11_AGENT_GUIDE.md). Sequence follows dependencies.

## 005 · D01 · Establish the shared surface hierarchy

```text
Synapse IDE / D01 / Interaction designer / Design
Establish the shared surface hierarchy

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D01. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  T01
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Tie editor, dock, popover and modal surfaces to semantic layers in the existing palette. Remove one-off panel fills in the first-open shell.

Start here
- src/theme/synapse.ts
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
Compare four computed background roles on the IDE and modal. Boundaries remain visible in forced colors without introducing duplicate theme roots. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D01. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D01/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 006 · D02 · Separate prose from code typography

```text
Synapse IDE / D02 / Interaction designer / Design
Separate prose from code typography

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D02. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  D01
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use a readable interface face for controls and instructions. Reserve monospace for code, IDs and aligned values.

Start here
- src/styles/fonts.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
Rendered Create New File and Open Project labels use the interface stack. A code sample remains monospaced. Test missing web fonts and Turkish glyphs. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D02. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D02/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 007 · D03 · Restore center width before visual polish

```text
Synapse IDE / D03 / Interaction designer / Design
Restore center width before visual polish

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D03. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  D02
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Replace default fixed 500 and 600 pixel tracks with a measured width budget and collapsible detail. Keep the open workflow as the primary pane.

Start here
- src/features/urbanAnalytics/UrbanAnalyticsModal.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
At 1440 the center has at least 640 CSS px and at 1280 at least 560. With both side controls requested the center remains operable. No clipped workflow title. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel. Use the exact measurements JSON fields in section 4 of 11_AGENT_GUIDE.md.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D03. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D03/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 008 · D24 · Return the tablet canvas to the user

```text
Synapse IDE / D24 / Interaction designer / Design
Return the tablet canvas to the user

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D24. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  D02
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use a dismissible sheet or a narrower dock below 900 and derive available canvas from actual rail and panel rectangles.

Start here
- src/centerpanel/components/map/shell/mapShellResponsive.ts
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/08-tablet.png

Acceptance
At 768×1024 with Layers open at least 420 px canvas width is exposed or the modal sheet explicitly replaces the canvas. No partly hidden canvas instruction. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel. Use the exact measurements JSON fields in section 4 of 11_AGENT_GUIDE.md.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D24. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D24/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 009 · D04 · Fit the primary task on short displays

```text
Synapse IDE / D04 / Interaction designer / Design
Fit the primary task on short displays

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D04. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  D03
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Budget the header, active step and persistent footer against available height. Give only long step content a vertical scroller.

Start here
- src/features/urbanAnalytics/UrbanAnalyticsModal.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/05-short.png

Acceptance
At 1280×600 tab through every required control to Next. No action is covered by the footer and document scroll width stays within one pixel. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D04. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D04/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 010 · D05 · Make closing details release the column

```text
Synapse IDE / D05 / Interaction designer / Design
Make closing details release the column

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D05. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  D03
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Trace clearSelection, fallback selection and open state separately. Closing detail must not immediately reselect a method or lose the workflow draft.

Start here
- src/features/urbanAnalytics/RightPanelFourBlock.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/05b-without-detail.png

Acceptance
Click close, wait for settling, reopen the same method and repeat via Escape. The center gains the former space and the focused field and draft survive. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D05. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D05/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 043 · D09 · Separate empty map from successful validation

```text
Synapse IDE / D09 / Interaction designer / Design
Separate empty map from successful validation

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D09. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  D01 T19
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Replace QA Ready for no inputs with an honest unevaluated state. Explain why a CRS cannot yet be verified.

Start here
- src/centerpanel/components/map/MapStartDialog.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/06-start.png

Acceptance
With zero layers show No data to check and one import action. After importing an invalid fixture show the actual blocker instead of inheriting the empty state. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D09. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D09/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 045 · D26 · Reconcile representative scale labels

```text
Synapse IDE / D26 / GIS engineer / Design
Reconcile representative scale labels

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D26. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  D01 T20
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Share one projection-aware viewport calculation with MapStatusBar. Document reference pixel size, tile convention and rounding. Label approximate screen scale distinctly from print.

Start here
- src/centerpanel/components/map/MapScaleIndicator.tsx
- src/centerpanel/components/map/MapStatusBar.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Compare both unrounded denominators at zoom 10 for latitudes 0 and 41 and after zoom. They agree within 0.5% and both match a separately derived renderer reference. Verify DPR 1 and 2. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel. Use the exact measurements JSON fields in section 4 of 11_AGENT_GUIDE.md.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D26. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D26/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 204 · D06 · Replace the decorative empty editor with a project launcher

```text
Synapse IDE / D06 / Interaction designer / Design
Replace the decorative empty editor with a project launcher

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D06. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U01-02 D02
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Reduce the orbital artwork to a brand mark. Prioritize resume, open, import and a clearly labeled sample with a short local-storage explanation.

Start here
- src/components/ide/EnhancedIDE.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
A clean session shows Open project and Import data above the fold at 1280×600. No unavailable session is suggested and no background animation distracts from actions. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D06. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D06/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 205 · D07 · Restore working space to the editor

```text
Synapse IDE / D07 / Interaction designer / Design
Restore working space to the editor

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D07. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U01-02 D02
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Choose initial widths from content priority. Offer collapsible files and assistant panels and preserve user-resized widths within safe limits.

Start here
- src/components/ide/styles/ideShell.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
At 1440×900 the unused assistant cannot leave a blank editor narrower than 680 px. Reopen a previous layout at 1280 without overlapping controls. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel. Use the exact measurements JSON fields in section 4 of 11_AGENT_GUIDE.md.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D07. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D07/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 206 · D08 · Quiet the unavailable terminal

```text
Synapse IDE / D08 / Interaction designer / Design
Quiet the unavailable terminal

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D08. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U01-02 D02
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use a compact unavailable indicator in the inactive shell. Show connection details only on explicit open. Do not start a shell from a design test.

Start here
- src/components/ide/BottomPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
With no server, no reconnecting panel consumes the default editor. A deliberate terminal action exposes the reason and recovery. No fake connected state. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D08. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D08/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 207 · D10 · Make the first map decision unambiguous

```text
Synapse IDE / D10 / Interaction designer / Design
Make the first map decision unambiguous

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D10. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U01-02 D02 D09
Outcome  U01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use one compact action list with Import data first and one clearly named way to continue empty. Move source detail behind disclosure.

Start here
- src/centerpanel/components/map/MapStartDialog.module.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/06-start.png

Acceptance
At 1280×600 and 1440×900 the main choice, escape and drafts are reachable. No duplicate continuation choices and no clipped focused row. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D10. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D10/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 210 · D11 · Show one persistent location in the project

```text
Synapse IDE / D11 / Interaction designer / Design
Show one persistent location in the project

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D11. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U02-02 D02
Outcome  U02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Order project, study area and run from broad to specific. Elide long names in the middle and expose complete text on focus.

Start here
- src/centerpanel/UrbanContextStrip.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
Use two projects with identical prefixes. Disambiguate the active one without widening the shell and announce a change once. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D11. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D11/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 211 · D12 · Remove duplicate search ambiguity

```text
Synapse IDE / D12 / Interaction designer / Design
Remove duplicate search ambiguity

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D12. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U02-02 D02 D04
Outcome  U02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Give global method search and local library filtering distinct scopes and keyboard targets. Keep only one global shortcut indicator.

Start here
- src/features/urbanAnalytics/UrbanAnalyticsModal.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
Enter a filter, invoke global search and cancel. Both scope and filter survive and Ctrl+K moves focus exactly once. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D12. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D12/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 212 · D13 · Compress the methods navigation hierarchy

```text
Synapse IDE / D13 / Interaction designer / Design
Compress the methods navigation hierarchy

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D13. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U02-02 D02
Outcome  U02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Make one expandable section tree with counts, a sticky scoped filter and a clear selection marker. Put secondary filters in a disclosure.

Start here
- src/features/urbanAnalytics/rail/RailContainer.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
At 1280 the selected method remains visible after filter changes. Clearing restores the previous selection and scroll position without duplicated counts. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D13. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D13/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 213 · D14 · Make center navigation resilient to crowding

```text
Synapse IDE / D14 / Interaction designer / Design
Make center navigation resilient to crowding

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D14. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U02-02 D02
Outcome  U02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Prioritize the active tab and send overflow to an accessible menu. Keep session controls in a separate row or disclosure.

Start here
- src/centerpanel/CenterPanelShell.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/03-workflows.png

Acceptance
At 560 px center width every tab is reachable. The active label is complete and no icon intersects project text. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D14. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D14/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 214 · D15 · Clarify the selected workflow

```text
Synapse IDE / D15 / Interaction designer / Design
Clarify the selected workflow

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D15. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U02-02 D02
Outcome  U02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Differentiate selected, keyboard focus and hover without using color alone. Label the domain and capability next to the action.

Start here
- src/centerpanel/Flows/FlowTile.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/04-suitability.png

Acceptance
Pointer hover on another tile cannot hide the current selection. Focus, selected mode and disabled reason remain readable in forced colors. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D15. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D15/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 215 · D16 · Reduce workflow catalog clutter

```text
Synapse IDE / D16 / Interaction designer / Design
Reduce workflow catalog clutter

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D16. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U02-02 D02
Outcome  U02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Replace repeated introductory copy and nested cards with a searchable list, one-line purpose and output summary.

Start here
- src/centerpanel/Flows/FlowLibraryCard.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/03-workflows.png

Acceptance
Find Site suitability and return to the same position after closing it. A no-match query has one clear reset action. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D16. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D16/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 216 · D17 · Resolve destructive header hierarchy

```text
Synapse IDE / D17 / Interaction designer / Design
Resolve destructive header hierarchy

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D17. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U02-02 D02
Outcome  U02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Move Clear away from Create and ordinary navigation into a deliberate project action with consequence text.

Start here
- src/components/ide/Header.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
Clear cannot be the adjacent default action to New. Escape cancels and keeps all tabs. Test keyboard-only invocation using disposable files. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D17. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D17/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 217 · D18 · Give bridge notices a nonblocking location

```text
Synapse IDE / D18 / Interaction designer / Design
Give bridge notices a nonblocking location

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D18. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U02-02 D02 D06
Outcome  U02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Suppress routine ready toasts when an equivalent status exists. Route actionable notices to a location clear of the active composer.

Start here
- src/components/ide/EnhancedIDE.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
With two startup events no notice covers provider controls, send or dismiss. A failed handoff remains discoverable in history. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D18. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D18/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 218 · D19 · Keep the bottom status bar single-line

```text
Synapse IDE / D19 / Interaction designer / Design
Keep the bottom status bar single-line

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D19. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U02-02 D02 D07
Outcome  U02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Prioritize dirty state, current file and diagnostics. Collapse lower-priority counters into a named overflow menu.

Start here
- src/components/ide/styles/ideShell.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
At 1280 and 1440 there is no second line or split unit. All hidden statuses are reachable in overflow. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D19. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D19/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 221 · D51 · Support long Turkish and English method names

```text
Synapse IDE / D51 / Interaction designer / Design
Support long Turkish and English method names

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D51. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U08-02 D02
Outcome  U08 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use flexible label columns and controlled wrapping. Retain the count and favorite control at enlarged text settings.

Start here
- src/features/urbanAnalytics/rail/rail.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
Test dotted and dotless I, a 60-character label and 200% zoom. The accessible full name remains available and icons never cover text. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D51. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D51/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 250 · D35 · Make assigning and transforming visually distinct

```text
Synapse IDE / D35 / Interaction designer / Design
Make assigning and transforming visually distinct

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D35. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G02-03 D02
Outcome  G02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F11 F17 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use two separate verbs with a coordinate-change preview. Include axis order, target unit and inference limits.

Start here
- src/centerpanel/components/map/DeclareCrsControl.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Assigning shows unchanged coordinates, transforming shows before and after. No unknown input gets a verified badge. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D35. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D35/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 356 · D20 · Make the map menu intelligible at intermediate widths

```text
Synapse IDE / D20 / Interaction designer / Design
Make the map menu intelligible at intermediate widths

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D20. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U03-02 D02
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Replace ambiguous truncations with full action names when room permits and accessible overflow groups otherwise.

Start here
- src/centerpanel/components/map/MapToolbar.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
At 899, 900, 1199, 1200, 1439 and 1440 px every resulting command has one name and is reachable without clipping. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D20. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D20/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 357 · D21 · Disambiguate location search from tool search

```text
Synapse IDE / D21 / Interaction designer / Design
Disambiguate location search from tool search

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D21. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U03-02 D02
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Identify the current search scope on focus, handle no result, pending and failure separately, and return to the original viewport on cancel.

Start here
- src/centerpanel/components/map/MapSearchBar.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Type an unknown place and simulate provider failure. The two states have different messages and neither pans the map. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D21. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D21/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 358 · D22 · Standardize small control targets

```text
Synapse IDE / D22 / Interaction designer / Design
Standardize small control targets

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D22. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U03-02 D02
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Give icon-only controls predictable hit areas and programmatic names. Retain compact icon artwork with larger interactive padding.

Start here
- src/centerpanel/components/map/ui/GisIconButton.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Audit adjacent buttons at desktop and coarse pointer settings. No control box below 24 by 24 CSS px without a reviewed spacing exception. Touch primary actions target 44 by 44. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D22. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D22/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 359 · D23 · Keep shortcut hints accessible

```text
Synapse IDE / D23 / Interaction designer / Design
Keep shortcut hints accessible

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D23. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U03-02 D02
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Tie hints to focused controls and position them within portal bounds. Allow dismissal without invoking the command.

Start here
- src/centerpanel/components/map/ui/GisTooltip.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Hover, focus and press Escape at all four canvas corners. Hint stays on screen and the underlying action never fires. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D23. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D23/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 360 · D25 · Anchor floating controls to the actual safe region

```text
Synapse IDE / D25 / Interaction designer / Design
Anchor floating controls to the actual safe region

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D25. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U03-02 D02 D24
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use measured open docks, drawer and status bar to position zoom, locate and fit controls. Collapse optional furniture first.

Start here
- src/centerpanel/components/map/shell/MapCanvasControlDock.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/08-tablet.png

Acceptance
At 768×1024 and 1280×600 open and close each dock. Zero intersection with active controls, attribution or scale at rest. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D25. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D25/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 361 · D27 · Reserve protected status slots

```text
Synapse IDE / D27 / Interaction designer / Design
Reserve protected status slots

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D27. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U03-02 D02 D26
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Keep project identity, active scale, mode and blocking QA intact. Hide optional status details in overflow before truncating names.

Start here
- src/centerpanel/components/map/MapStatusBar.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Reproduce the clipped project prefix at 1440 and 768. The project word or full accessible replacement is visible. Critical blockers never move into overflow. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D27. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D27/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 362 · D28 · Remove redundant empty-layer summaries

```text
Synapse IDE / D28 / Interaction designer / Design
Remove redundant empty-layer summaries

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D28. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U03-02 D02
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Consolidate repeated workspace, layer and source counts. Keep one primary Add data action in the open layer panel and subordinate cache controls.

Start here
- src/centerpanel/components/map/MapLayerManager.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
With no layers the focused region has one primary action. With one layer, the list starts above the fold and keyboard users reach it without traversing repeated count rows. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D28. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D28/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 363 · D29 · Center empty-state guidance in visible map space

```text
Synapse IDE / D29 / Interaction designer / Design
Center empty-state guidance in visible map space

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D29. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U03-02 D02 D24
Outcome  U03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F28 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Anchor instructions to the usable rectangle. Suppress duplicate canvas actions while the import panel owns the primary task.

Start here
- src/centerpanel/components/map/MapCanvas.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
At tablet width the entire instruction is visible or omitted intentionally. Closing the panel restores the empty-map action without moving the camera. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D29. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D29/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 366 · D30 · Show credible task progress

```text
Synapse IDE / D30 / Interaction designer / Design
Show credible task progress

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D30. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U04-02 D02
Outcome  U04 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F24 F25 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use per-job phase text and measured progress only when totals are known. Announce meaningful changes without repeating every frame.

Start here
- src/centerpanel/components/BackgroundTasksControl.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
A job without total shows no percentage. Two concurrent jobs retain separate labels and only the cancelled row changes state. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D30. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D30/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 367 · D31 · Differentiate cancellation from completion

```text
Synapse IDE / D31 / Interaction designer / Design
Differentiate cancellation from completion

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D31. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U04-02 D02
Outcome  U04 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F24 F25 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Provide separate visual and accessible states for running, cancelling, cancelled, failed and finished.

Start here
- src/centerpanel/components/map/ui/GisProgressBar.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Cancel at 95%. The bar never flashes Done. Retry returns to the pending state, and reduced motion removes shimmer. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D31. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D31/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 368 · D32 · Design a recoverable panel error

```text
Synapse IDE / D32 / Interaction designer / Design
Design a recoverable panel error

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D32. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U04-02 D02
Outcome  U04 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F24 F25 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Keep the canvas and unaffected tools usable. Show what failed and one safe retry, with technical details behind disclosure.

Start here
- src/centerpanel/components/map/MapPanelErrorBoundary.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Force a rendering error in a disposable panel. Retry preserves the last good selection and the active task is not submitted twice. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D32. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D32/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 372 · D33 · Prioritize the import decision

```text
Synapse IDE / D33 / Interaction designer / Design
Prioritize the import decision

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D33. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G01-03 D02
Outcome  G01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F19 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Place source, geometry, CRS, rejected rows and the primary action before optional metadata. Separate file issues from table issues.

Start here
- src/centerpanel/components/map/MapImportPreviewDialog.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/06-start.png

Acceptance
A malformed CSV shows the rejected line and a correction route. Commit is unreachable until required choices are valid. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D33. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D33/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 373 · D34 · Distinguish source availability visually

```text
Synapse IDE / D34 / Interaction designer / Design
Distinguish source availability visually

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D34. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G01-03 D02
Outcome  G01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F19 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Separate local files, remote connections and teaching layers. Pair each connection state with last checked time and one action.

Start here
- src/centerpanel/components/map/catalog/MapCatalogPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/06-start.png

Acceptance
An offline external source and a missing local file present different recovery actions. Both retain identity and attribution. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D34. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D34/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 477 · D36 · Keep table identity visible during scrolling

```text
Synapse IDE / D36 / Interaction designer / Design
Keep table identity visible during scrolling

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D36. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G03-03 D02
Outcome  G03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F24 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Freeze identity and selection columns, align numbers with tabular figures and visually distinguish zero from null.

Start here
- src/centerpanel/components/map/table/MapAttributeTable.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Scroll horizontally and vertically through 1,001 features. Header alignment remains within one CSS pixel and leading-zero IDs survive sorting. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D36. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D36/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 478 · D37 · Explain selection scope before export

```text
Synapse IDE / D37 / Interaction designer / Design
Explain selection scope before export

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D37. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G03-03 D02
Outcome  G03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F24 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Show visible and total selected counts near the tool. Use separate cues for hidden and excluded features.

Start here
- src/centerpanel/components/map/MapSelectionTools.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Filter one of two selected rows out of view. The text distinguishes one visible from two selected and announces the chosen export scope. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D37. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D37/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 482 · D38 · Make the study boundary reviewable

```text
Synapse IDE / D38 / Interaction designer / Design
Make the study boundary reviewable

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D38. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  A01-02 D02
Outcome  A01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F10 F11 F13 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Pair boundary preview with source, vintage, selection count and an explicit apply action. Warn how a change affects prior runs.

Start here
- src/features/urbanAnalytics/StudyAreaPicker.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
Switch from a district to a drawn polygon then cancel. The original outline, IDs and run status stay unchanged. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D38. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D38/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 483 · D39 · Keep evidence state intelligible in one line

```text
Synapse IDE / D39 / Interaction designer / Design
Keep evidence state intelligible in one line

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D39. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  A01-02 D02
Outcome  A01 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F10 F11 F13 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Present active, stale and capacity counts separately. Show provenance on demand and avoid obscuring the workflow footer.

Start here
- src/features/urbanAnalytics/evidence/UrbanEvidenceTray.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
At 199 and 200 entries the capacity message is complete and cannot cover Next. Stale items have a text label. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D39. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D39/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 493 · D75 · Design a review trail that preserves history

```text
Synapse IDE / D75 / Interaction designer / Design
Design a review trail that preserves history

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D75. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  W17-02 D02
Outcome  W17 in Q1_READINESS_PROGRAM/04_WORKFLOWS.md · Related audit context  F26 F29 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Separate immutable source facts from annotations and new review decisions. Expose prior versions without competing primary buttons.

Start here
- src/centerpanel/Flows/AnalyticalRunReviewFlow.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/04-suitability.png

Acceptance
Mark a run stale and reopen it. Original mode, authoring context and reason remain visible. Approval never promotes the original evidence. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D75. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D75/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 498 · D54 · Guide the operator through an overlay

```text
Synapse IDE / D54 / Interaction designer / Design
Guide the operator through an overlay

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D54. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G06-04 D02
Outcome  G06 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F11 F17 F25 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Keep input A, input B, operation, units and output name in a stable reading order with a visible preview extent.

Start here
- src/centerpanel/components/map/processing/MapProcessingToolboxPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Reverse difference operands and verify the preview label changes. The run action clearly states its current selection scope. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D54. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D54/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 522 · D72 · Separate detector previews from validated output

```text
Synapse IDE / D72 / Interaction designer / Design
Separate detector previews from validated output

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D72. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  W10-03 D02
Outcome  W10 in Q1_READINESS_PROGRAM/04_WORKFLOWS.md · Related audit context  F26 F29 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Keep model name, input source, threshold, mode and backend beside results. Avoid presenting confidence as observed accuracy.

Start here
- src/centerpanel/components/ObjectDetectorPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/04-suitability.png

Acceptance
An absent model cannot silently display live-looking boxes. Synthetic labels survive resizing and map publication. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D72. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D72/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 525 · D73 · Expose 3D assumptions in the scene

```text
Synapse IDE / D73 / Interaction designer / Design
Expose 3D assumptions in the scene

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D73. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  W11-02 D02
Outcome  W11 in Q1_READINESS_PROGRAM/04_WORKFLOWS.md · Related audit context  F26 F29 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Keep height source, vertical unit, terrain availability and reset camera reachable beside the scene.

Start here
- src/centerpanel/components/map/scene3d/Scene3DPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
With assumed heights and unavailable terrain the scene has persistent caveats. Keyboard reset restores the original framing. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D73. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D73/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 530 · D40 · Bring an opened task into view

```text
Synapse IDE / D40 / Interaction designer / Design
Bring an opened task into view

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D40. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U05-02 D02
Outcome  U05 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F12 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
After choosing a workflow, put its current step and heading in the primary region. Keep the library available as a return action.

Start here
- src/centerpanel/Flows/FlowHost.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/04-suitability.png

Acceptance
From the library select Site suitability at 1280×600. The active step receives focus and its first field is visible without scrolling through catalog choices. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D40. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D40/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 531 · D41 · Design an unambiguous weight editor

```text
Synapse IDE / D41 / Interaction designer / Design
Design an unambiguous weight editor

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D41. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U05-02 D02 D40
Outcome  U05 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F12 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Align numeric inputs, criterion direction, units and total in a single grid. Explain normalization and preview errors adjacent to the field.

Start here
- src/centerpanel/Flows/SiteSuitabilityFlow.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/04-suitability.png

Acceptance
A 60 plus 50 percent entry visibly shows its policy and total. Correcting it retains the other values. Text expansion does not hide the error. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D41. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D41/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 532 · D42 · Use one parameter hierarchy

```text
Synapse IDE / D42 / Interaction designer / Design
Use one parameter hierarchy

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D42. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U05-02 D02
Outcome  U05 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F12 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Group required inputs first and keep rarely used parameters in a named expandable section. Label the destination of the output.

Start here
- src/centerpanel/components/map/processing/ToolParameterForm.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
A required field error inside a collapsed region opens it and receives focus. Toggling advanced retains values and units. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D42. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D42/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 533 · D43 · Keep mode limitations next to travel controls

```text
Synapse IDE / D43 / Interaction designer / Design
Keep mode limitations next to travel controls

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D43. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U05-02 D02
Outcome  U05 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F12 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Separate walking, driving and transit prerequisites. Explain missing schedules and show the actual threshold units.

Start here
- src/centerpanel/Flows/AccessibilityFlow.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/04-suitability.png

Acceptance
Switch from minutes to a computed second-based request. UI still reads minutes. No schedule leaves transit visibly unavailable with an alternative. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D43. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D43/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 536 · D44 · Make motion support orientation

```text
Synapse IDE / D44 / Interaction designer / Design
Make motion support orientation

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D44. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U06-02 D02
Outcome  U06 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Remove ornamental loops and layout-shifting entrances. Retain functional state changes without motion when requested.

Start here
- src/centerpanel/components/map/design/motion.module.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
With reduced motion on, panel opening causes no transitional displacement or delayed focus. Default animation ends within 200 ms and leaves no invisible hitbox. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D44. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D44/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 537 · D45 · Unify keyboard tabs

```text
Synapse IDE / D45 / Interaction designer / Design
Unify keyboard tabs

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D45. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U06-02 D02
Outcome  U06 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use clear selected and focus indicators and a single tab stop for the group. Preserve disabled semantics.

Start here
- src/centerpanel/components/map/ui/GisTabs.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Arrow navigation, Home, End and Enter operate in order. Tab leaves the group and returns to the selected item without a focus trap. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D45. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D45/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 538 · D46 · Manage layered modal focus

```text
Synapse IDE / D46 / Interaction designer / Design
Manage layered modal focus

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D46. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U06-02 D02
Outcome  U06 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Keep a visible modal title, close control and focus boundary. Return focus to the invoking command once.

Start here
- src/centerpanel/components/map/MapDialogShell.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Open a dialog and nested picker. First Escape closes the picker only, second closes the parent. No background button accepts input while blocked. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D46. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D46/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 539 · D47 · Give critical warnings sufficient contrast

```text
Synapse IDE / D47 / Interaction designer / Design
Give critical warnings sufficient contrast

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D47. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U06-02 D02
Outcome  U06 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Check computed foreground against composited surfaces for caveat, stale, missing and blocked states. Pair color with text.

Start here
- src/features/urbanAnalytics/rightPanelFourBlock.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
Record measured pairs for normal and focused states. Target 4.5 to 1 for ordinary warning text and 3 to 1 for essential control boundaries. Forced colors retain meaning. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D47. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D47/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 540 · D48 · Make camera navigation possible without dragging

```text
Synapse IDE / D48 / Interaction designer / Design
Make camera navigation possible without dragging

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D48. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U06-02 D02
Outcome  U06 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Expose directional, zoom and fit actions with meaningful labels and an escape path back to the layer tree.

Start here
- src/centerpanel/components/map/MapCanvasKeyboardFallbackControls.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/08-tablet.png

Acceptance
Keyboard-only navigation changes the expected camera values. Tab exits the map and reaches an equivalent feature list. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D48. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D48/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 543 · D49 · Show where unsaved edits will go

```text
Synapse IDE / D49 / Interaction designer / Design
Show where unsaved edits will go

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D49. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U07-02 D02
Outcome  U07 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F20 F23 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Name the specific destination and differentiate Save a copy, Discard and Cancel. Make cancellation the safe exit.

Start here
- src/components/ide/UnsavedChangesDialog.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
Deny write permission and verify the dialog keeps edits and describes recovery. An untitled buffer never claims a disk destination. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D49. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D49/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 544 · D50 · Clarify editor focus and read-only status

```text
Synapse IDE / D50 / Interaction designer / Design
Clarify editor focus and read-only status

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D50. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  U07-02 D02
Outcome  U07 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F20 F23 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Separate selection, diagnostics and caret with theme tokens. Give a read-only buffer a persistent non-color label.

Start here
- src/components/editor/monacoSurface.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
With text selected on an error line, selection and problem remain distinct. An unavailable save command explains why. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D50. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D50/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 548 · D52 · Give editing gestures a visible mode

```text
Synapse IDE / D52 / Interaction designer / Design
Give editing gestures a visible mode

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D52. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G04-03 D02
Outcome  G04 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F11 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Show editing tool, snapping status, finish and cancel adjacent to the selected geometry. Keep pan visually distinct.

Start here
- src/centerpanel/components/map/MapCanvasControls.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Start an edit, pan and undo. The current mode remains identifiable throughout. Escape never silently commits a vertex. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D52. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D52/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 552 · D55 · Make join cardinality visible before commit

```text
Synapse IDE / D55 / Interaction designer / Design
Make join cardinality visible before commit

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D55. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G07-03 D02
Outcome  G07 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F10 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Show input row counts, unmatched keys and proposed output count beside the join type. Use a warning for expansion.

Start here
- src/centerpanel/components/map/table/MapAttributeWorkflowPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
A one-to-many example cannot be mistaken for a unique lookup. The impact of aggregation is visible before accepting it. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D55. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D55/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 556 · D56 · Separate SQL preview from complete results

```text
Synapse IDE / D56 / Interaction designer / Design
Separate SQL preview from complete results

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D56. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G08-03 D02
Outcome  G08 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F18 F25 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Give schema, query and rows resizable regions. Show preview size and total source scope independently of LIMIT.

Start here
- src/engine/spatial-db/SQLEditor.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
On a 100-row preview of 1,001 rows a full COUNT displays 1,001. Changing a query invalidates the old count without flashing false zero. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D56. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D56/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 560 · D57 · Expose raster sampling honestly

```text
Synapse IDE / D57 / Interaction designer / Design
Expose raster sampling honestly

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D57. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G09-03 D02
Outcome  G09 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F06 F10 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Label units, bins, sample count, NoData and selected band next to the histogram. Provide an equivalent numeric list.

Start here
- src/centerpanel/components/map/raster/RasterHistogramChart.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Change band and inspect the keyboard-readable bin values. A fully masked raster presents no fabricated mean or bars. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D57. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D57/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 564 · D60 · Represent unavailable time periods explicitly

```text
Synapse IDE / D60 / Interaction designer / Design
Represent unavailable time periods explicitly

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D60. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G11-03 D02
Outcome  G11 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Keep current time, zone and playback state readable. Show gaps in the sequence with a distinct tick style and an accessible description.

Start here
- src/centerpanel/components/map/temporal/TemporalPlayerPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Step through a missing February. It cannot appear as a measured zero or silently inherit January. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D60. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D60/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 568 · D61 · Present offline state without blocking the map

```text
Synapse IDE / D61 / Interaction designer / Design
Present offline state without blocking the map

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D61. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G12-03 D02
Outcome  G12 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F24 F27 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Use a compact connection status adjacent to its source. Avoid viewport-wide repeated notices. Preserve provider attribution.

Start here
- src/centerpanel/components/map/catalog/MapCatalogPanel.module.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Disconnect two simulated services. Each layer indicates freshness and available recovery without covering controls. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D61. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D61/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 579 · D65 · Replace internal metadata keys with recovery language

```text
Synapse IDE / D65 / Interaction designer / Design
Replace internal metadata keys with recovery language

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D65. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  A02-02 D02 D05
Outcome  A02 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F07 F10 F12 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Summarize why a method is unavailable. Show the missing field or validity decision in plain language with one relevant action.

Start here
- src/features/urbanAnalytics/RightPanelFourBlock.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
A missing validityEnvelope shows an understandable limitation and no raw key in the main message. Details still expose the diagnostic for experts. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D65. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D65/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 584 · D58 · Preview a class change without overwriting style

```text
Synapse IDE / D58 / Interaction designer / Design
Preview a class change without overwriting style

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D58. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G10-03 D02
Outcome  G10 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Link class break, swatch, feature count and legend text. Distinguish pending and committed style.

Start here
- src/centerpanel/components/map/style/MapStyleWorkspace.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Changing a break updates the preview and legend together. Cancelling restores the exact prior classifications and colors. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D58. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D58/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 585 · D59 · Keep legends interpretable without hue

```text
Synapse IDE / D59 / Interaction designer / Design
Keep legends interpretable without hue

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D59. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G10-03 D02
Outcome  G10 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Show units and explicit end values. Use distinct markers for masked, zero and out-of-range data.

Start here
- src/centerpanel/components/map/raster/RasterLegend.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
A grayscale capture preserves the meaning of zero and NoData. Long labels do not overlap the map attribution. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D59. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D59/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 591 · D53 · Turn topology findings into repair actions

```text
Synapse IDE / D53 / Interaction designer / Design
Turn topology findings into repair actions

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D53. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G05-03 D02
Outcome  G05 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F13 F14 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Prioritize blockers, feature ID, visible location and repair preview. Group repeated warnings without hiding counts.

Start here
- src/centerpanel/components/map/problems/MapProblemsPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Select a self-intersection and zoom to it. Dismiss preview and return to that row. Repair history stays visible after rerender. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D53. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D53/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 597 · D66 · Make units and denominators visible at entry

```text
Synapse IDE / D66 / Interaction designer / Design
Make units and denominators visible at entry

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D66. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  A03-03 D02
Outcome  A03 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F10 F12 F16 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Pair each metric field with a persistent unit. Show the numerator, denominator and time support before accepting the value.

Start here
- src/features/urbanAnalytics/indicators/IndicatorCatalogPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
Zero, blank and suppressed denominators have distinct messages. The formula and input value remain visible after an error. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D66. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D66/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 622 · D67 · Show inference status before significance

```text
Synapse IDE / D67 / Interaction designer / Design
Show inference status before significance

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D67. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  A04-03 D02 D65
Outcome  A04 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F14 F15 F16 F29 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Order eligibility, sample, statistic, uncertainty and interpretation. Keep the seed and weights available in an expandable methods section.

Start here
- src/features/urbanAnalytics/RightPanelFourBlock.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/02-urban.png

Acceptance
For invalid data no numeric p-value is visible or announced. Eligible output includes effective sample size and a non-causal interpretation. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D67. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D67/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 642 · D68 · Make sensitivity reversals conspicuous

```text
Synapse IDE / D68 / Interaction designer / Design
Make sensitivity reversals conspicuous

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D68. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  A05-02 D02
Outcome  A05 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F14 F16 F29 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Align comparable scales and denominators. Pair highlighted reversals with text and a table of alternative specifications.

Start here
- src/features/dashboard/ScenarioComparisonDashboard.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/04-suitability.png

Acceptance
A sign reversal remains legible in monochrome and keyboard order. A failed scenario retains its row with the reason. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D68. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D68/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 649 · D76 · Review the integrated visual system

```text
Synapse IDE / D76 / Interaction designer / Design
Review the integrated visual system

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D76. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  T42-03 D02 D03 D04 D05 D24 D26 D46
Outcome  T42 in Q1_READINESS_PROGRAM/06_BACKLOG.md · Related audit context  F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Compare the baseline capture set to the candidate at matching breakpoints and document accepted differences by screen and state. Record every residual blocker.

Start here
- src/centerpanel/components/map/shell/MapPremiumShell.module.css
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/08-tablet.png

Acceptance
Supply reviewed pairs for IDE, Urban Analytics and Map Explorer, including keyboard and high-contrast states. No clipping waiver can conceal a missing action or scientific warning. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel. Follow the human review procedure in 10_MILESTONES.md. Automated checks cannot substitute for human observation.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D76. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D76/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 657 · D74 · Separate instant shadow from accumulated exposure

```text
Synapse IDE / D74 / Interaction designer / Design
Separate instant shadow from accumulated exposure

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D74. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  W13-03 D02
Outcome  W13 in Q1_READINESS_PROGRAM/04_WORKFLOWS.md · Related audit context  F26 F29 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Make date, time zone, range and aggregation visually explicit. Use a legend specific to the current measure.

Start here
- src/centerpanel/components/map/scene3d/SunShadowPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
A single frame never carries an hours-of-exposure legend. Switching modes updates keyboard output and exported captions. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D74. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D74/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 667 · D62 · Make model dependencies readable

```text
Synapse IDE / D62 / Interaction designer / Design
Make model dependencies readable

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D62. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G13-03 D02
Outcome  G13 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Label ports with data types, show active and failed nodes separately and provide a keyboard-readable ordered step list.

Start here
- src/centerpanel/components/map/modelBuilder/MapModelBuilderPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
A cycle highlights the offending edge and names the nodes in text. A keyboard user can reach the invalid input and repair it. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D62. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D62/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 671 · D63 · Design a reviewable print sheet

```text
Synapse IDE / D63 / Interaction designer / Design
Design a reviewable print sheet

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D63. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G14-03 D02
Outcome  G14 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Separate printable extent, trim guides and application chrome. Keep legend, attribution, scale and page number inside controlled margins.

Start here
- src/centerpanel/components/map/layout/MapLayoutDesignerPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Render portrait and landscape sheets at declared output size. No legend, source line or scale label clips or collides. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D63. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D63/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 672 · D64 · Preserve scientific captions in figure export

```text
Synapse IDE / D64 / Interaction designer / Design
Preserve scientific captions in figure export

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D64. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  G14-03 D02 D63
Outcome  G14 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F26 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Bind title, source, period, execution mode and limitations to figure identity. Distinguish on-screen controls from print content.

Start here
- src/centerpanel/components/map/layout/MapFigureComposerPanel.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/07-map.png

Acceptance
Export a long Turkish title and a stale demo. Render the output and confirm both labels and full source remain on the same page. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D64. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D64/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 675 · D70 · Clarify linked chart filters

```text
Synapse IDE / D70 / Interaction designer / Design
Clarify linked chart filters

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D70. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  A07-02 D02
Outcome  A07 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F09 F24 F27 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Show a single active filter summary, affected widgets and reset. Retain baseline quantities and run-version identity.

Start here
- src/features/dashboard/DashboardBuilder.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/04-suitability.png

Acceptance
Brush two districts, inspect matching highlights, then clear. Stored citywide totals never acquire a subset label. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D70. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D70/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 679 · D71 · Preview a reproducible handoff

```text
Synapse IDE / D71 / Interaction designer / Design
Preview a reproducible handoff

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D71. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  A08-03 D02
Outcome  A08 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F13 F20 F29 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Display destination, input digest, read-only preview and a separate explicit execution decision. Protect unsaved code.

Start here
- src/components/editor/EditorPreviewToolbar.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/01-ide.png

Acceptance
Generating a recipe opens a reviewable buffer. No code runs. Closing preview returns to the originating evidence item. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D71. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D71/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```

## 712 · D69 · Protect suppressed groups in comparison views

```text
Synapse IDE / D69 / Interaction designer / Design
Protect suppressed groups in comparison views

Read AGENTS.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Work only on D69. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  A06-02 D02
Outcome  A06 in Q1_READINESS_PROGRAM/09_PRODUCT_WORK_ORDERS.md · Related audit context  F08 F29 in Q1_READINESS_PROGRAM/03_FINDINGS.md

Scope
Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.
Explain suppression and unreachable demand separately. Remove implicit disclosure through tooltips and visible totals.

Start here
- src/centerpanel/Flows/EquityAuditFlow.tsx
- Q1_READINESS_PROGRAM/design/README.md
- Q1_READINESS_PROGRAM/design/screens/04-suitability.png

Acceptance
A withheld group reveals no hidden count in accessible names, labels or exported chart annotations. Zero coverage remains a genuine visible zero. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case. Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.

Handoff
Use python Q1_READINESS_PROGRAM/tools/next.py --template D69. Keep receipt.json and hashed evidence for before, after, measurements, keyboard in Q1_EXECUTION/v3/D69/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment.
```
