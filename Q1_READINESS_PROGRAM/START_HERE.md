# Start here · One assignment per session

[Open the prompt browser](index.html) · [Explore the design atlas](design/index.html) · [Inspect the first assignment](prompts/001_T01-01.md) · [Operating guide](11_AGENT_GUIDE.md)

**For an empty ledger**, copy [T01-01](prompts/001_T01-01.md) or use the dispatcher below. For a specific task, check eligibility and copy its full block from the library. Give the agent access to this repository. The same handoff works across tools and models.

Sort the prompts folder by name in ascending order. Start at 001_T01-01.md and follow the three-digit prefix. Use the original task ID for receipts. Check eligibility before every handoff.

## Copy this dispatcher for an authorized work session

```text
You are responsible for exactly one authorized assignment in the Synapse IDE Urban Analytics Workbench. Work from the repository root. Read AGENTS.md, Q1_READINESS_PROGRAM/README.md and Q1_READINESS_PROGRAM/11_AGENT_GUIDE.md. Preserve all unrelated changes and the frozen program. Do not resume archived plans.

Inspect Git identity, branch, working tree and worktree ownership. Run python Q1_READINESS_PROGRAM/tools/plan.py and python Q1_READINESS_PROGRAM/tools/next.py --ready. If the program fails validation, the ledger is invalid or no task is eligible, report the exact obstacle and stop without changing implementation. If a specific task was assigned, require it to be eligible. Otherwise select only the first listed eligible assignment. Confirm the file scope is unclaimed and the predecessor receipts still apply to this revision.

Read the selected row in queue.csv and the complete numbered Markdown file listed in its prompt column. Follow that assignment, including its scope limits, acceptance criteria, negative control, checks and evidence roles. Do not implement the whole parent outcome. For Design, inspect the linked screen and recreate the actual state. For Verify and Review, leave application code unchanged. For Build, prove the issue before editing. Preserve explicit demo mode, unknowns, limitations and source provenance.

Use the version 3 template for that ID. Keep evidence outside the program. Report the ID, tested revision, changed paths, actual versus expected observations, failed or unavailable checks, evidence location, rollback and scoped verdict. Submit READY_FOR_REVIEW only when the proof is complete. Otherwise record BLOCKED and the smallest recovery step. Never self-approve, commit, push, deploy, contact participants or start a second assignment. Stop after the handoff.
```

## First design checkpoint

| Prompt | Concrete result to inspect |
|---|---|
| [D01](prompts/005_D01.md) | Semantic surfaces remain distinguishable in the IDE and Analytics, including forced colors |
| [D02](prompts/006_D02.md) | Controls, values, source code and Turkish glyphs remain legible when a preferred font fails |
| [D03](prompts/007_D03.md) | The central pane reaches the declared floors at 1440 and 1280 CSS pixels |
| [D24](prompts/008_D24.md) | The tablet state exposes enough map or an explicit sheet with a recoverable return route |
| [D04](prompts/009_D04.md) · [D05](prompts/010_D05.md) | The short viewport keeps the next action reachable. Closing details returns the space and preserves the draft |

The first three baseline assignments and their independent T01 review come first. D09 and D26 also depend on scientific and spatial checks. Consult [the queue](queue.csv) for actual prerequisites. Use [the independent review prompt](11_AGENT_GUIDE.md#5-portable-review-prompt) for a submitted receipt.

## What a successful checkpoint means

A working layout is the first visible result. Continue through the [product milestones](10_MILESTONES.md) to test project-backed analysis, accessible operation, independently checked values, recovery and export. Withhold claims when a required study, participant review, platform or provider remains untested. A completed prompt, a green local check and an independent product decision each describe a different scope.
