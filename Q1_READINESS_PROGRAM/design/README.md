# Design direction · Give the work surface priority

[Visual atlas](index.html) · [76 design prompts](PROMPTS.md) · [First design assignment](../prompts/005_D01.md) · [Measurements](screens/observations.json) · [Agent guide](../11_AGENT_GUIDE.md)

**Decision.** Preserve the dark technical workspace. Give the current analysis, map or document the largest usable region. A planner should see the active dataset, the next action and any reason the result cannot be trusted without opening a second panel. The permanent controls should answer those questions. Move optional detail into a reversible inspector.

## What the captured build shows

These are local Chromium observations on the inventoried checkout. The [capture script](../tools/capture.mjs) uses an English clean profile, reduced motion and local HTTP assets. A disconnected terminal, unavailable external map imagery and transient notices are environment-specific. Inspect the same states with normal services separately. Images describe the original interface. No candidate has yet passed.

| Screen | Observation and consequence | First change to test |
|---|---|---|
| [01 · IDE](screens/01-ide.png) | A large empty assistant and terminal compete with the narrow editor. The decorative center leaves little room for the first project decision. The bottom line wraps. | [D06](../prompts/204_D06.md) Put Open project first. [D07](../prompts/205_D07.md) Resize panels around the document. [D08](../prompts/206_D08.md) Collapse unavailable terminal detail. |
| [02 · Urban Analytics](screens/02-urban.png) | Default 500 and 600 px side tracks leave at most 340 px of a 1440 px grid before padding. Critical context and navigation compete at the top. | [D03](../prompts/007_D03.md) Protect center width. [D11](../prompts/210_D11.md) Retain one project location. |
| [03 · Workflows](screens/03-workflows.png) | The catalog, tab row and inspector compete for attention. Reading the active task requires scanning across columns. | [D14](../prompts/213_D14.md) Protect the active tab. [D16](../prompts/215_D16.md) Lead with method, eligibility and one action. |
| [04 · Site suitability](screens/04-suitability.png) | The narrow center makes it hard to inspect a workflow and its parameters together. | [D40](../prompts/530_D40.md) Reveal the active step. [D41](../prompts/531_D41.md) Show weight total, direction and unmet constraints in place. |
| [05 · Short window](screens/05-short.png) | At 1280×600 only 180 horizontal pixels remain by track arithmetic. Internal clipping can exist even when root scroll width looks correct. | [D04](../prompts/009_D04.md) Keep the focused control and primary action visible at once. |
| [05b · After close](screens/05b-without-detail.png) | Detail space remains occupied after one close attempt. The filename identifies the attempt. Reproduce and distinguish selection reset from panel visibility. | [D05](../prompts/010_D05.md) Measure center growth and restore the draft and focus after reopening. |
| [06 · Map start](screens/06-start.png) | Ready, zero layers and unknown CRS appear together. Two ways to continue leave the destination ambiguous. | [D09](../prompts/043_D09.md) Distinguish a usable workspace from checked data. [D10](../prompts/207_D10.md) Give each action a distinct outcome. |
| [07 · Map](screens/07-map.png) | Add Data is repeated. The status line and overlay display approximately 1∶578k and 1∶440,000 at the same view. | [D26](../prompts/045_D26.md) Validate both against a separate viewport reference. [D27](../prompts/361_D27.md) Protect the project status. |
| [08 · Tablet](screens/08-tablet.png) | At 768 px the open panel reaches about x=477, leaving about 291 px. Part of the central guidance is behind the panel. | [D24](../prompts/008_D24.md) Use a compact dock or explicit sheet. [D25](../prompts/360_D25.md) Reposition controls by actual available space. |

**Code leads.** Inspect UrbanAnalyticsModal.tsx around the width variables and close callback, then the grid template in its stylesheet. Check the saved size, active selection and effective DOM rectangle independently. Compare MapStatusBar.tsx near 608–616 and MapScaleIndicator.tsx near 37–42 and 190–199. The first expression uses zoom alone and the other includes latitude. Choosing either label by appearance could preserve a numerical error. Derive the reference from the renderer convention, projected ground distance, pixel definition and chosen center latitude. Compare unrounded results before formatting.

The capture counts intersecting button rectangles below 24 CSS px on either axis. Examples include 29 of 95 in 02 and 16 of 47 in 08. This is a screening list. Inspect actual hit areas, spacing, exceptions, accessible names and keyboard operation before recording defects. A text-node count also cannot establish readability.

## Proposed spatial hierarchy

| Window in CSS px | Proposed layout budget | Failure and recovery |
|---|---|---|
| 1440×900 | 280 navigation + 800 task + 360 inspector. Minimum task width 640. Include borders and handles inside these budgets. | Enforce the minimum during drag. Offer Reset panels and persist only a validated layout. |
| 1280×600 | 240 navigation + 720 task + 320 inspector. Minimum task width 560. | Collapse the secondary panel before reducing the task below its floor. Preserve scroll position and the draft. |
| 1024×768 | 224 navigation + 800 task. Details open on demand. | Closing the inspector restores the same trigger and selection. No invisible focus inside the hidden region. |
| 768×1024 | 48 rail + 280 layers + 440 canvas, or a named modal sheet. | At least 420 px of useful map when docked. A modal sheet must fully own focus, provide dismissal and restore camera state. |
| 390×844 and 320 CSS px equivalent | One primary pane with a labeled switcher and explicit Back. Preserve a usable list or table route for spatial inspection. | No document-level sideways drift. Give essential two-dimensional content its own named scrolling region. |

These are proposed targets. Measure the actual host content box at default zoom and repeat with enlarged text. Prioritize task visibility over maintaining a specific track ratio. A narrower embedded host should select its own layout. Test resizing in both directions across each switch.

## Visual decisions to implement and test

- **Surfaces.** Extend src/theme/synapse.ts. Use a charcoal canvas, slightly raised working panel, a distinct transient layer and a modal scrim. Separate panes with a one-pixel rule. Keep the map or editor edge to edge. Eliminate nested decorative cards, gradients behind labels and idle banners.
- **Type.** Start with 14/20 px for forms and instructions, 13/18 for compact rows, 12/16 for secondary metadata and 18/24 for the active task. Use the interface font for actions, tabular figures for measured columns and monospace for code and IDs. Test “İlçe”, “Ölçüm”, long names, missing font files and 200% zoom. Keep values next to their units.
- **Spacing and control states.** Use a 4 px base, 8 px control gaps, 12 px group spacing and 16 px pane insets. Start with 32 px desktop control height and 44 px for coarse pointers. Specify resting, hover, focus-visible, selected, disabled with a reason, busy, error and recovery. Aim for 4.5∶1 normal text and 3∶1 essential control boundaries as internal minimums. Test focus against both map and chrome. Pair every state color with text or shape.
- **Hierarchy.** Reserve amber for decisions and cautions. Use the existing focus family consistently. Avoid using a basemap color alone to convey selection. One primary action per step, next to the state it changes. Let experts reach the same action through the command palette without introducing a second implementation.
- **Maps and charts.** Separate selection, hover and analytical classification. Show units, period, source, breaks, sample count and NoData in a synchronized legend. Use ordered lightness for magnitude, a justified center for divergence and distinct shapes or patterns for missing and suppressed values. Preserve the same domain and legend in export and comparison. Provide the underlying table and keyboard selection.
- **Motion.** Retain orientation through stable positions and focus. Try 120–180 ms transitions only for reversible panel changes. With reduced motion, update immediately. Show actual progress or an indeterminate label. Never animate to a fictitious completion percentage.

## Interaction copy and state tests

| State | Proposed message | User action and invariant |
|---|---|---|
| Empty project | “No layers yet. Add a dataset to start.” | Add data opens a source chooser. Cancel returns to the original view. |
| Declared CRS | “CRS assigned. Coordinates have not been transformed.” | Review source shows the declaration and original bytes. |
| Incomplete counts | “Fitness unknown. Two layers lack feature counts.” | Review layers selects the actual affected records. Interpolate the real count. |
| Demo | “Sample data · Unsuitable for project conclusions” | Switch to project requests a real binding. Keep the sample label in exports. |
| Stale | “Source changed since this run.” | Compare versions preserves the original artifact and adds a new run only after confirmation. |
| Save denied | “Changes remain open. Choose another destination.” | Retry or Save as retains unsaved edits. No success toast until persistence is verified. |

## Review protocol

1. Start from the relevant screenshot and a fresh capture of the exact failing state. For tasks such as joins or 3D, the linked screenshot is only a route reference. Open and capture the actual component before editing.
2. Record browser, OS, revision, fixture digest, viewport, host size, DPR, zoom, locale and theme. Record the triggering actions and the DOM rectangles of focus, pane, sticky footer and active control. Exercise keyboard, pointer and backtracking.
3. Keep matched PNG pairs, numerical measurements and a keyboard trace under the assigned evidence directory. For each pair compare title, relevant data, primary action, focus ring, scroll position and preserved state. Identify every changed region. Do not mask warnings, labels, focus, totals or legends. Explain any excluded clock or live tile.
4. Reject a prettier view that loses a control, converts unknown to zero, drops attribution, reorders data, obscures a warning or requires a pointer. At D76 repeat the three principal routes with real assistive technology evidence from T42 and fresh matching pairs. Q03 separately requires observed participant outcomes.
5. To replay the baseline navigation use `node Q1_READINESS_PROGRAM/tools/capture.mjs NEW_DIRECTORY` from the repository root with installed dependencies and port 43817 free. Use a fresh path outside the program. A renamed selector or missing dialog requires explicit reconciliation and a new versioned capture route.

[Design prompts](PROMPTS.md) · [Full product decisions](../10_MILESTONES.md) · [Verification rules](../07_EXECUTION.md)
