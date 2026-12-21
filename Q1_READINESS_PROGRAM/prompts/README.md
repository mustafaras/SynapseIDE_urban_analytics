# Ordered agent prompts

Sort by filename ascending. The first three digits give the handoff order. Keep the task ID after the underscore for receipts. Give one prompt at a time and verify the prerequisites before proceeding.

Use [the operating guide](../11_AGENT_GUIDE.md) and verify direct dependencies. IDs without a suffix in the original seven workstreams now denote review gates. D IDs are individual design assignments.

[Offline browser](../index.html) · [Design atlas](../design/index.html) · [Outcome map](../outcomes.csv) · [All prompts](../ALL_PROMPTS.md)

## Wave 0

| Order | Prompt | Type | Owner | Priority | Requires | Outcome |
|---|---|---|---|---|---|---|
| 001 | [T01-01](001_T01-01.md) | Verify | Release | P0 | Start | Record the clean-checkout identity |
| 002 | [T01-02](002_T01-02.md) | Verify | Release | P0 | T01-01 | Prove actual TypeScript coverage |
| 003 | [T01-03](003_T01-03.md) | Verify | Release | P0 | T01-02 | Reconcile the diagnostic baseline |
| 004 | [T01](004_T01.md) | Review | Release reviewer | P0 | T01-01 T01-02 T01-03 | Review · Freeze a reproducible baseline for package.json, lock, app and node projects |
| 005 | [D01](005_D01.md) | Design | Interaction designer | P1 | T01 | Establish the shared surface hierarchy |
| 006 | [D02](006_D02.md) | Design | Interaction designer | P1 | D01 | Separate prose from code typography |
| 007 | [D03](007_D03.md) | Design | Interaction designer | P0 | D02 | Restore center width before visual polish |
| 008 | [D24](008_D24.md) | Design | Interaction designer | P0 | D02 | Return the tablet canvas to the user |
| 009 | [D04](009_D04.md) | Design | Interaction designer | P1 | D03 | Fit the primary task on short displays |
| 010 | [D05](010_D05.md) | Design | Interaction designer | P1 | D03 | Make closing details release the column |
| 011 | [T02-01](011_T02-01.md) | Build | Tooling | P0 | T01 | Wire an explicit app compiler check |
| 012 | [T02-02](012_T02-02.md) | Build | Tooling | P0 | T02-01 | Check the tooling project separately |
| 013 | [T02-03](013_T02-03.md) | Build | Tooling | P0 | T02-02 | Reject vacuous success in the public script |
| 014 | [T14-01](014_T14-01.md) | Build | Analytics | P0 | T01 | Require execution mode on new runs |
| 015 | [T14-02](015_T14-02.md) | Build | Analytics | P0 | T14-01 | Mark example map outputs |
| 016 | [T14-03](016_T14-03.md) | Build | Analytics | P0 | T14-02 | Carry mode through standalone downloads |
| 017 | [T19-01](017_T19-01.md) | Build | Analytics | P0 | T01 | Validate count completeness per layer |
| 018 | [T19-02](018_T19-02.md) | Build | Analytics | P0 | T19-01 | Enforce unknown runtime precedence |
| 019 | [T19-03](019_T19-03.md) | Build | Analytics | P0 | T19-02 | Reject impossible missingness |
| 020 | [T20-01](020_T20-01.md) | Build | GIS | P0 | T01 | Unify CRS recognition |
| 021 | [T20-02](021_T20-02.md) | Build | GIS | P0 | T20-01 | Separate declared and verified CRS |
| 022 | [T20-03](022_T20-03.md) | Build | GIS | P0 | T20-02 | Check operation-specific units |
| 023 | [T24-01](023_T24-01.md) | Build | Evidence | P0 | T01 | Protect same-ID registration |
| 024 | [T24-02](024_T24-02.md) | Build | Evidence | P0 | T24-01 | Protect source links |
| 025 | [T24-03](025_T24-03.md) | Build | Evidence | P0 | T24-02 | Separate QA events |
| 026 | [T26-01](026_T26-01.md) | Build | Statistics | P0 | T01 | Eliminate degenerate closing edges |
| 027 | [T26-02](027_T26-02.md) | Build | Statistics | P0 | T26-01 | Resolve split shared boundaries |
| 028 | [T26-03](028_T26-03.md) | Build | Statistics | P0 | T26-02 | Audit adjacency invariants |
| 029 | [T27-01](029_T27-01.md) | Build | Statistics | P0 | T01 | Reject nonfinite attributes |
| 030 | [T27-02](030_T27-02.md) | Build | Statistics | P0 | T27-01 | Reject degenerate distributions |
| 031 | [T27-03](031_T27-03.md) | Build | Statistics | P0 | T27-02 | Validate the permutation count |
| 032 | [T34-01](032_T34-01.md) | Build | Platform | P0 | T01 | Verify session policy before process creation |
| 033 | [T34-02](033_T34-02.md) | Build | Platform | P0 | T34-01 | Verify local shell lifecycle |
| 034 | [R01-01](034_R01-01.md) | Verify | Research | P0 | T01 | Name a falsifiable primary claim |
| 035 | [R01-02](035_R01-02.md) | Verify | Research | P0 | R01-01 | Lock the spatial evaluation design |
| 036 | [R01-03](036_R01-03.md) | Verify | Research | P0 | R01-02 | Seal the protocol |
| 037 | [Q01-01](037_Q01-01.md) | Verify | Research | P0 | T01 | Index the workflow surfaces |
| 038 | [Q01-02](038_Q01-02.md) | Verify | Research | P0 | Q01-01 | Index the calculator surfaces |
| 039 | [Q01-03](039_Q01-03.md) | Verify | Research | P0 | Q01-02 | Bind each promise to proof |
| 040 | [T02](040_T02.md) | Review | Tooling reviewer | P0 | T02-01 T02-02 T02-03 | Review · Add explicit app and node checks and a file-count guard to the scripts |
| 041 | [T14](041_T14.md) | Review | Analytics reviewer | P0 | T14-01 T14-02 T14-03 | Review · Introduce explicit mode and source fields in completed runs, map outputs and demo builders |
| 042 | [T19](042_T19.md) | Review | Analytics reviewer | P0 | T19-01 T19-02 T19-03 | Review · Fix multi-input completeness and runtime precedence in context/dataFitness.ts |
| 043 | [D09](043_D09.md) | Design | Interaction designer | P0 | D01 T19 | Separate empty map from successful validation |
| 044 | [T20](044_T20.md) | Review | GIS reviewer | P0 | T20-01 T20-02 T20-03 | Review · Share CRS registry and operation requirements across fitness, method validity and map preflight |
| 045 | [D26](045_D26.md) | Design | GIS engineer | P0 | D01 T20 | Reconcile representative scale labels |
| 046 | [T24](046_T24.md) | Review | Evidence reviewer | P0 | T24-01 T24-02 T24-03 | Review · Separate immutable evidence identity from mutable QA events |
| 047 | [T26](047_T26.md) | Review | Statistics reviewer | P0 | T26-01 T26-02 T26-03 | Review · Correct rook edge indexing and define noding policy in SpatialWeights.ts |
| 048 | [T27](048_T27.md) | Review | Statistics reviewer | P0 | T27-01 T27-02 T27-03 | Review · Add a finite-domain guard to moransI and pseudoPValue before iteration |
| 049 | [T34](049_T34.md) | Review | Platform reviewer | P0 | T34-01 T34-02 | Review · Introduce a defensive local terminal capability check before PTY creation |
| 050 | [R01](050_R01.md) | Review | Research reviewer | P0 | R01-01 R01-02 R01-03 | Review · Research lead freezes claim, comparator, hypotheses, outcomes, spatial design, tolerances and deviations policy |
| 051 | [Q02-01](051_Q02-01.md) | Verify | Statistics | P0 | T01 R01 | Freeze projected vector fixtures |
| 052 | [Q02-02](052_Q02-02.md) | Verify | Statistics | P0 | Q02-01 | Freeze network fixtures |
| 053 | [Q02-03](053_Q02-03.md) | Verify | Statistics | P0 | Q02-02 | Freeze raster fixtures |
| 054 | [Q02-04](054_Q02-04.md) | Verify | Statistics | P0 | Q02-03 | Freeze spatial-statistic fixtures |
| 055 | [Q01](055_Q01.md) | Review | Research reviewer | P0 | Q01-01 Q01-02 Q01-03 | Review · Freeze a capability and claim inventory |
| 056 | [Q02](056_Q02.md) | Review | Statistics reviewer | P0 | Q02-01 Q02-02 Q02-03 Q02-04 | Review · Establish benchmark fixtures with independent expected results |
| 057 | [T08-01](057_T08-01.md) | Build | Tooling | P1 | T01 | Reconcile the coverage-provider lock |
| 058 | [T08-02](058_T08-02.md) | Build | Tooling | P1 | T08-01 | Compare coverage denominators |
| 059 | [T08](059_T08.md) | Review | Tooling reviewer | P1 | T08-01 T08-02 | Review · Align Vitest and coverage-v8 in the locked test toolchain |

## Wave 1

| Order | Prompt | Type | Owner | Priority | Requires | Outcome |
|---|---|---|---|---|---|---|
| 060 | [T15-01](060_T15-01.md) | Build | Analytics | P0 | T14 | Remove phantom iteration claims |
| 061 | [T15-02](061_T15-02.md) | Build | Analytics | P0 | T15-01 | Distinguish example constraints from masks |
| 062 | [T16-01](062_T16-01.md) | Build | GIS | P0 | T14 T20 | Stop unbacked map dispatch |
| 063 | [T16-02](063_T16-02.md) | Build | GIS | P0 | T16-01 | Isolate the deliberate sample action |
| 064 | [T16-03](064_T16-03.md) | Build | GIS | P0 | T16-02 | Correct accessibility readiness |
| 065 | [T17-01](065_T17-01.md) | Build | Evidence | P0 | T14 T24 | Freeze resolved inputs |
| 066 | [T17-02](066_T17-02.md) | Build | Evidence | P0 | T17-01 | Capture effective parameters |
| 067 | [T17-03](067_T17-03.md) | Build | Evidence | P0 | T17-02 | Bind outputs at worker completion |
| 068 | [T21-01](068_T21-01.md) | Build | GIS | P0 | T20 | Trace network costs to projected inputs |
| 069 | [T21-02](069_T21-02.md) | Build | GIS | P0 | T21-01 | Guard GWR distance inputs |
| 070 | [T21-03](070_T21-03.md) | Build | GIS | P0 | T21-02 | Guard distance weights |
| 071 | [T21-04](071_T21-04.md) | Build | GIS | P0 | T21-03 | Separate display from analytical area |
| 072 | [T25-01](072_T25-01.md) | Build | Evidence | P0 | T24 | Enforce the active cap |
| 073 | [T25-02](073_T25-02.md) | Build | Evidence | P0 | T25-01 | Interrupt persistence |
| 074 | [T25-03](074_T25-03.md) | Build | Evidence | P0 | T25-02 | Reconcile restored parents |
| 075 | [T04-01](075_T04-01.md) | Build | UI | P0 | T02 | MapCanvasControls.tsx · optional fields near line 832 |
| 076 | [T04-02](076_T04-02.md) | Build | UI | P0 | T02 | MapImportPreviewDialog.tsx · variant access near line 253 |
| 077 | [T04-03](077_T04-03.md) | Build | UI | P0 | T02 | MapLayerManager.tsx · spread precedence near line 567 |
| 078 | [T04-04](078_T04-04.md) | Build | UI | P0 | T04-03 | MapLayerManager.tsx · variant access near line 1384 |
| 079 | [T04-05](079_T04-05.md) | Build | UI | P0 | T02 | MapPanelErrorBoundary.tsx · contract mismatch near line 105 |
| 080 | [T04-06](080_T04-06.md) | Build | UI | P0 | T02 | MapReviewTimelinePanel.tsx · spread precedence near line 470 |
| 081 | [T04-07](081_T04-07.md) | Build | UI | P0 | T02 | MapRightDockHost.tsx · optional fields near line 301 |
| 082 | [T04-08](082_T04-08.md) | Build | UI | P0 | T02 | MapStartDialog.tsx · optional fields near line 325 |
| 083 | [T04-09](083_T04-09.md) | Build | UI | P0 | T02 | MapStatusBar.tsx · optional fields near line 832 |
| 084 | [T04-10](084_T04-10.md) | Build | UI | P0 | T02 | MapToolbar.tsx · contract mismatch near line 256 |
| 085 | [T04-11](085_T04-11.md) | Build | UI | P0 | T04-10 | MapToolbar.tsx · contract mismatch near line 3465 |
| 086 | [T04-12](086_T04-12.md) | Build | UI | P0 | T04-11 | MapToolbar.tsx · optional fields near line 2350 |
| 087 | [T04-13](087_T04-13.md) | Build | UI | P0 | T04-12 | MapToolbar.tsx · variant access near line 2420 |
| 088 | [T04-14](088_T04-14.md) | Build | UI | P0 | T04-13 | MapToolbar.tsx · variant access near line 2862 |
| 089 | [T04-15](089_T04-15.md) | Build | UI | P0 | T04-14 | MapToolbar.tsx · variant access near line 2895 |
| 090 | [T04-16](090_T04-16.md) | Build | UI | P0 | T02 | MapTopCommandSurface.tsx · optional fields near line 547 |
| 091 | [T04-17](091_T04-17.md) | Build | UI | P0 | T02 | MapUrbanMethodCompatibilityRail.tsx · variant access near line 77 |
| 092 | [T04-18](092_T04-18.md) | Build | UI | P0 | T02 | MapWorkflowDrawer.tsx · contract mismatch near line 1939 |
| 093 | [T04-19](093_T04-19.md) | Build | UI | P0 | T02 | MapWorkspaceShell.tsx · optional fields near line 164 |
| 094 | [T04-20](094_T04-20.md) | Build | UI | P0 | T02 | MapAnalyzeWorkspace.tsx · unused binding near line 107 |
| 095 | [T04-21](095_T04-21.md) | Build | UI | P0 | T02 | MapBottomPanel.tsx · spread precedence near line 103 |
| 096 | [T04-22](096_T04-22.md) | Build | UI | P0 | T02 | MapBottomPanelBodies.tsx · spread precedence near line 85 |
| 097 | [T04-23](097_T04-23.md) | Build | UI | P0 | T02 | MapCatalogPanel.tsx · variant access near line 200 |
| 098 | [T04-24](098_T04-24.md) | Build | UI | P0 | T02 | catalogModel.ts · contract mismatch near line 229 |
| 099 | [T04-25](099_T04-25.md) | Build | UI | P0 | T04-24 | catalogModel.ts · optional fields near line 258 |
| 100 | [T04-26](100_T04-26.md) | Build | UI | P0 | T04-25 | catalogModel.ts · variant access near line 164 |
| 101 | [T04-27](101_T04-27.md) | Build | UI | P0 | T02 | contentsModel.ts · optional fields near line 74 |
| 102 | [T04-28](102_T04-28.md) | Build | UI | P0 | T02 | legendContract.ts · optional fields near line 472 |
| 103 | [T04-29](103_T04-29.md) | Build | UI | P0 | T02 | MapLayoutDesignerPanel.tsx · variant access near line 450 |
| 104 | [T04-30](104_T04-30.md) | Build | UI | P0 | T02 | mapEvidenceArtifacts.ts · optional fields near line 947 |
| 105 | [T04-31](105_T04-31.md) | Build | UI | P0 | T04-30 | mapEvidenceArtifacts.ts · optional fields near line 1334 |
| 106 | [T04-32](106_T04-32.md) | Build | UI | P0 | T04-31 | mapEvidenceArtifacts.ts · optional fields near line 1673 |
| 107 | [T04-33](107_T04-33.md) | Build | UI | P0 | T04-32 | mapEvidenceArtifacts.ts · symbol resolution near line 1465 |
| 108 | [T04-34](108_T04-34.md) | Build | UI | P0 | T04-33 | mapEvidenceArtifacts.ts · variant access near line 1501 |
| 109 | [T04-35](109_T04-35.md) | Build | UI | P0 | T02 | mapLayerMetadata.ts · variant access near line 85 |
| 110 | [T04-36](110_T04-36.md) | Build | UI | P0 | T02 | MapPluginPanel.tsx · contract mismatch near line 300 |
| 111 | [T04-37](111_T04-37.md) | Build | UI | P0 | T02 | MapProblemsPanel.tsx · optional fields near line 285 |
| 112 | [T04-38](112_T04-38.md) | Build | UI | P0 | T02 | mapProblemsModel.ts · variant access near line 388 |
| 113 | [T04-39](113_T04-39.md) | Build | UI | P0 | T02 | MapPublicationMarksPanel.tsx · contract mismatch near line 191 |
| 114 | [T04-40](114_T04-40.md) | Build | UI | P0 | T02 | MapPublishOutputInventory.tsx · spread precedence near line 92 |
| 115 | [T04-41](115_T04-41.md) | Build | UI | P0 | T04-40 | MapPublishOutputInventory.tsx · spread precedence near line 256 |
| 116 | [T04-42](116_T04-42.md) | Build | UI | P0 | T02 | MapPublishWorkspace.tsx · spread precedence near line 163 |
| 117 | [T04-43](117_T04-43.md) | Build | UI | P0 | T04-42 | MapPublishWorkspace.tsx · variant access near line 319 |
| 118 | [T04-44](118_T04-44.md) | Build | UI | P0 | T02 | RasterLayerPanel.tsx · optional fields near line 394 |
| 119 | [T04-45](119_T04-45.md) | Build | UI | P0 | T02 | ScenarioComparisonStrip.tsx · optional fields near line 277 |
| 120 | [T04-46](120_T04-46.md) | Build | UI | P0 | T04-45 | ScenarioComparisonStrip.tsx · spread precedence near line 278 |
| 121 | [T04-47](121_T04-47.md) | Build | UI | P0 | T02 | Scene3DPanel.tsx · contract mismatch near line 798 |
| 122 | [T04-48](122_T04-48.md) | Build | UI | P0 | T02 | MapDockPanelFrame.tsx · spread precedence near line 81 |
| 123 | [T04-49](123_T04-49.md) | Build | UI | P0 | T02 | MapPremiumMenuBar.tsx · optional fields near line 80 |
| 124 | [T04-50](124_T04-50.md) | Build | UI | P0 | T04-49 | MapPremiumMenuBar.tsx · optional fields near line 208 |
| 125 | [T04-51](125_T04-51.md) | Build | UI | P0 | T02 | mapMenuModel.tsx · contract mismatch near line 534 |
| 126 | [T04-52](126_T04-52.md) | Build | UI | P0 | T04-51 | mapMenuModel.tsx · contract mismatch near line 579 |
| 127 | [T04-53](127_T04-53.md) | Build | UI | P0 | T04-52 | mapMenuModel.tsx · contract mismatch near line 680 |
| 128 | [T04-54](128_T04-54.md) | Build | UI | P0 | T04-53 | mapMenuModel.tsx · optional fields near line 112 |
| 129 | [T04-55](129_T04-55.md) | Build | UI | P0 | T04-54 | mapMenuModel.tsx · optional fields near line 412 |
| 130 | [T04-56](130_T04-56.md) | Build | UI | P0 | T02 | MapWorkbenchSidebar.tsx · optional fields near line 232 |
| 131 | [T04-57](131_T04-57.md) | Build | UI | P0 | T02 | MapAttributeWorkflowPanel.tsx · spread precedence near line 76 |
| 132 | [T04-58](132_T04-58.md) | Build | UI | P0 | T02 | fieldCalculator.ts · TS1294 near line 306 |
| 133 | [T04-59](133_T04-59.md) | Build | UI | P0 | T04-58 | fieldCalculator.ts · inference near line 577 |
| 134 | [T04-60](134_T04-60.md) | Build | UI | P0 | T02 | TemporalScenePanel.tsx · optional fields near line 278 |
| 135 | [T04-61](135_T04-61.md) | Build | UI | P0 | T02 | AppDropdownMenu.tsx · contract mismatch near line 347 |
| 136 | [T04-62](136_T04-62.md) | Build | UI | P0 | T04-61 | AppDropdownMenu.tsx · inference near line 345 |
| 137 | [T04-63](137_T04-63.md) | Build | UI | P0 | T04-62 | AppDropdownMenu.tsx · optional fields near line 362 |
| 138 | [T04-64](138_T04-64.md) | Build | UI | P0 | T04-63 | AppDropdownMenu.tsx · variant access near line 134 |
| 139 | [T04-65](139_T04-65.md) | Build | UI | P0 | T02 | GisPropertyGrid.tsx · spread precedence near line 151 |
| 140 | [T04-66](140_T04-66.md) | Build | UI | P0 | T02 | GisStatusChip.tsx · spread precedence near line 68 |
| 141 | [T04-67](141_T04-67.md) | Build | UI | P0 | T02 | GisTabs.tsx · spread precedence near line 74 |
| 142 | [T04-68](142_T04-68.md) | Build | UI | P0 | T02 | useLayerSync.ts · contract mismatch near line 156 |
| 143 | [T04-69](143_T04-69.md) | Build | UI | P0 | T02 | ZoningRulesPanel.tsx · unused binding near line 107 |
| 144 | [T06-01](144_T06-01.md) | Build | Tooling | P0 | T02 | App.tsx · contract mismatch near line 1121 |
| 145 | [T06-02](145_T06-02.md) | Build | Tooling | P0 | T02 | UrbanMorphologyFlow.tsx · contract mismatch near line 331 |
| 146 | [T06-03](146_T06-03.md) | Build | Tooling | P0 | T06-02 | UrbanMorphologyFlow.tsx · contract mismatch near line 480 |
| 147 | [T06-04](147_T06-04.md) | Build | Tooling | P0 | T02 | scenarioComparisonArtifacts.ts · optional fields near line 468 |
| 148 | [T06-05](148_T06-05.md) | Build | Tooling | P0 | T02 | MapDrawingManager.tsx · optional fields near line 1998 |
| 149 | [T06-06](149_T06-06.md) | Build | Tooling | P0 | T02 | AiSettingsModal.tsx · contract mismatch near line 52 |
| 150 | [T06-07](150_T06-07.md) | Build | Tooling | P0 | T02 | VoxelLayer.tsx · contract mismatch near line 147 |
| 151 | [T06-08](151_T06-08.md) | Build | Tooling | P0 | T02 | EducationLeftRail.tsx · variant access near line 261 |
| 152 | [T06-09](152_T06-09.md) | Build | Tooling | P0 | T02 | RightPanelFourBlock.tsx · contract mismatch near line 320 |
| 153 | [T06-10](153_T06-10.md) | Build | Tooling | P0 | T02 | StudyAreaPicker.tsx · optional fields near line 332 |
| 154 | [T06-11](154_T06-11.md) | Build | Tooling | P0 | T06-10 | StudyAreaPicker.tsx · unused binding near line 2 |
| 155 | [T06-12](155_T06-12.md) | Build | Tooling | P0 | T02 | UrbanAnalyticsModal.tsx · contract mismatch near line 57 |
| 156 | [T06-13](156_T06-13.md) | Build | Tooling | P0 | T02 | codeArtifactRequests.ts · optional fields near line 896 |
| 157 | [T06-14](157_T06-14.md) | Build | Tooling | P0 | T02 | dataFitness.ts · optional fields near line 308 |
| 158 | [T06-15](158_T06-15.md) | Build | Tooling | P0 | T02 | educationArtifactBuilder.ts · optional fields near line 176 |
| 159 | [T06-16](159_T06-16.md) | Build | Tooling | P0 | T02 | ideArtifactRecognition.ts · contract mismatch near line 685 |
| 160 | [T06-17](160_T06-17.md) | Build | Tooling | P0 | T02 | mapContextAdapter.ts · optional fields near line 485 |
| 161 | [T06-18](161_T06-18.md) | Build | Tooling | P0 | T02 | mapEvidencePublisher.ts · contract mismatch near line 278 |
| 162 | [T06-19](162_T06-19.md) | Build | Tooling | P0 | T02 | reportArtifactBuilder.ts · contract mismatch near line 505 |
| 163 | [T06-20](163_T06-20.md) | Build | Tooling | P0 | T06-19 | reportArtifactBuilder.ts · optional fields near line 601 |
| 164 | [T06-21](164_T06-21.md) | Build | Tooling | P0 | T02 | reproduciblePackageExport.ts · optional fields near line 653 |
| 165 | [T06-22](165_T06-22.md) | Build | Tooling | P0 | T02 | scenarioComparisonMetadata.ts · contract mismatch near line 36 |
| 166 | [T06-23](166_T06-23.md) | Build | Tooling | P0 | T02 | studyAreaSelection.ts · optional fields near line 421 |
| 167 | [T06-24](167_T06-24.md) | Build | Tooling | P0 | T02 | voxCityEvidenceBuilder.ts · contract mismatch near line 143 |
| 168 | [T06-25](168_T06-25.md) | Build | Tooling | P0 | T06-24 | voxCityEvidenceBuilder.ts · optional fields near line 114 |
| 169 | [T06-26](169_T06-26.md) | Build | Tooling | P0 | T02 | UrbanEvidenceTray.tsx · optional fields near line 558 |
| 170 | [T06-27](170_T06-27.md) | Build | Tooling | P0 | T06-26 | UrbanEvidenceTray.tsx · unused binding near line 1 |
| 171 | [T06-28](171_T06-28.md) | Build | Tooling | P0 | T02 | RailContainer.tsx · optional fields near line 1150 |
| 172 | [T06-29](172_T06-29.md) | Build | Tooling | P0 | T02 | BuildingViewer.tsx · contract mismatch near line 1197 |
| 173 | [T06-30](173_T06-30.md) | Build | Tooling | P0 | T02 | SunlightSimulatorPanel.tsx · contract mismatch near line 909 |
| 174 | [T15](174_T15.md) | Review | Analytics reviewer | P0 | T15-01 T15-02 | Review · Remove unsupported sensitivity claims from SiteSuitabilityFlow and the report builder |
| 175 | [T16](175_T16.md) | Review | GIS reviewer | P0 | T16-01 T16-02 T16-03 | Review · Restrict map-origin accessibility dispatch and validity presentation |
| 176 | [T17](176_T17.md) | Review | Evidence reviewer | P0 | T17-01 T17-02 T17-03 | Review · Add an immutable execution manifest at the flow and worker boundary |
| 177 | [T25](177_T25.md) | Review | Evidence reviewer | P0 | T25-01 T25-02 T25-03 | Review · Implement explicit capacity handling and restart recovery in the context registry |
| 178 | [T21](178_T21.md) | Review | GIS reviewer | P0 | T21-01 T21-02 T21-03 T21-04 | Review · Require projected analytical inputs and record transforms for network, area, GWR and weight paths |
| 179 | [T04](179_T04.md) | Review | UI reviewer | P0 | T04-01 T04-02 T04-03 T04-04 T04-05 T04-06 T04-07 T04-08 T04-09 T04-10 T04-11 T04-12 T04-13 T04-14 T04-15 T04-16 T04-17 T04-18 T04-19 T04-20 T04-21 T04-22 T04-23 T04-24 T04-25 T04-26 T04-27 T04-28 T04-29 T04-30 T04-31 T04-32 T04-33 T04-34 T04-35 T04-36 T04-37 T04-38 T04-39 T04-40 T04-41 T04-42 T04-43 T04-44 T04-45 T04-46 T04-47 T04-48 T04-49 T04-50 T04-51 T04-52 T04-53 T04-54 T04-55 T04-56 T04-57 T04-58 T04-59 T04-60 T04-61 T04-62 T04-63 T04-64 T04-65 T04-66 T04-67 T04-68 T04-69 | Review · Repair 145 remaining map component diagnostics, starting with MapToolbar and mapMenuModel |
| 180 | [T06](180_T06.md) | Review | Tooling reviewer | P0 | T06-01 T06-02 T06-03 T06-04 T06-05 T06-06 T06-07 T06-08 T06-09 T06-10 T06-11 T06-12 T06-13 T06-14 T06-15 T06-16 T06-17 T06-18 T06-19 T06-20 T06-21 T06-22 T06-23 T06-24 T06-25 T06-26 T06-27 T06-28 T06-29 T06-30 | Review · Repair 50 other app diagnostics grouped by their paths |
| 181 | [T09-01](181_T09-01.md) | Build | Compute | P1 | T08 | Test a malformed model manifest |
| 182 | [T09-02](182_T09-02.md) | Build | Compute | P1 | T09-01 | Test overlapping runtime starts |
| 183 | [T09-03](183_T09-03.md) | Build | Compute | P1 | T09-02 | Test runtime cancellation |
| 184 | [T10-01](184_T10-01.md) | Build | Compute | P1 | T08 | Compare spatial-index hits |
| 185 | [T10-02](185_T10-02.md) | Build | Compute | P1 | T10-01 | Verify fallback semantics |
| 186 | [T10-03](186_T10-03.md) | Build | Compute | P1 | T10-02 | Verify index lifetime |
| 187 | [T13-01](187_T13-01.md) | Build | Governance | P1 | T01 | Inventory distribution rights for code |
| 188 | [T13-02](188_T13-02.md) | Build | Governance | P1 | T13-01 | Review distributable data and media |
| 189 | [T22-01](189_T22-01.md) | Build | Methods | P1 | T20 Q01 | Reconcile calculator keys |
| 190 | [T22-02](190_T22-02.md) | Build | Methods | P1 | T22-01 | Define validity completeness |
| 191 | [T30-01](191_T30-01.md) | Build | GIS | P1 | T02 | Fix the first iterator step |
| 192 | [T30-02](192_T30-02.md) | Build | GIS | P1 | T30-01 | Handle range failure |
| 193 | [T30-03](193_T30-03.md) | Build | GIS | P1 | T30-02 | Discard expired viewport results |
| 194 | [T31-01](194_T31-01.md) | Build | GIS | P1 | T02 | Handle every GeoPackage discriminant |
| 195 | [T31-02](195_T31-02.md) | Build | GIS | P1 | T31-01 | Commit the chosen table |
| 196 | [T31-03](196_T31-03.md) | Build | GIS | P1 | T31-02 | Reset import sessions |
| 197 | [T32-01](197_T32-01.md) | Build | IDE | P1 | T01 | Acknowledge writes by revision |
| 198 | [T32-02](198_T32-02.md) | Build | IDE | P1 | T32-01 | Protect close on denial |
| 199 | [T32-03](199_T32-03.md) | Build | IDE | P1 | T32-02 | Report partial Save All |
| 200 | [T33-01](200_T33-01.md) | Build | Platform | P1 | T01 | Handle detached telemetry errors |
| 201 | [T33-02](201_T33-02.md) | Build | Platform | P1 | T33-01 | Bound queue recovery |
| 202 | [U01-01](202_U01-01.md) | Build | UX | P1 | Q01 T14 | Route the first import |
| 203 | [U01-02](203_U01-02.md) | Build | UX | P1 | U01-01 | Separate resume and sample actions |
| 204 | [D06](204_D06.md) | Design | Interaction designer | P1 | U01-02 D02 | Replace the decorative empty editor with a project launcher |
| 205 | [D07](205_D07.md) | Design | Interaction designer | P1 | U01-02 D02 | Restore working space to the editor |
| 206 | [D08](206_D08.md) | Design | Interaction designer | P1 | U01-02 D02 | Quiet the unavailable terminal |
| 207 | [D10](207_D10.md) | Design | Interaction designer | P1 | U01-02 D02 D09 | Make the first map decision unambiguous |
| 208 | [U02-01](208_U02-01.md) | Build | UX | P1 | Q01 T14 T24 | Bind project, study area and run IDs |
| 209 | [U02-02](209_U02-02.md) | Build | UX | P1 | U02-01 | Restore navigation positions |
| 210 | [D11](210_D11.md) | Design | Interaction designer | P1 | U02-02 D02 | Show one persistent location in the project |
| 211 | [D12](211_D12.md) | Design | Interaction designer | P1 | U02-02 D02 D04 | Remove duplicate search ambiguity |
| 212 | [D13](212_D13.md) | Design | Interaction designer | P1 | U02-02 D02 | Compress the methods navigation hierarchy |
| 213 | [D14](213_D14.md) | Design | Interaction designer | P1 | U02-02 D02 | Make center navigation resilient to crowding |
| 214 | [D15](214_D15.md) | Design | Interaction designer | P1 | U02-02 D02 | Clarify the selected workflow |
| 215 | [D16](215_D16.md) | Design | Interaction designer | P1 | U02-02 D02 | Reduce workflow catalog clutter |
| 216 | [D17](216_D17.md) | Design | Interaction designer | P1 | U02-02 D02 | Resolve destructive header hierarchy |
| 217 | [D18](217_D18.md) | Design | Interaction designer | P1 | U02-02 D02 D06 | Give bridge notices a nonblocking location |
| 218 | [D19](218_D19.md) | Design | Interaction designer | P1 | U02-02 D02 D07 | Keep the bottom status bar single-line |
| 219 | [U08-01](219_U08-01.md) | Build | UX | P1 | Q01 | Parse localized numeric input |
| 220 | [U08-02](220_U08-02.md) | Build | UX | P1 | U08-01 | Check locale-independent persistence |
| 221 | [D51](221_D51.md) | Design | Interaction designer | P1 | U08-02 D02 | Support long Turkish and English method names |
| 222 | [T22-03](222_T22-03.md) | Build | Methods | P1 | T22-02 | Review validity in transportMobility.ts |
| 223 | [T22-04](223_T22-04.md) | Build | Methods | P1 | T22-02 | Review validity in energyClimate.ts |
| 224 | [T22-05](224_T22-05.md) | Build | Methods | P1 | T22-02 | Review validity in urbanFormLandscape.ts |
| 225 | [T22-06](225_T22-06.md) | Build | Methods | P1 | T22-02 | Review validity in socialLiveability.ts |
| 226 | [T22-07](226_T22-07.md) | Build | Methods | P1 | T22-02 | Review validity in waterInfrastructure.ts |
| 227 | [T22-08](227_T22-08.md) | Build | Methods | P1 | T22-02 | Review validity in governanceInnovation.ts |
| 228 | [T22-09](228_T22-09.md) | Build | Methods | P1 | T22-02 | Review validity in heritageCulture.ts |
| 229 | [T22-10](229_T22-10.md) | Build | Methods | P1 | T22-02 | Review validity in pandemicResilience.ts |
| 230 | [T30](230_T30.md) | Review | GIS reviewer | P1 | T30-01 T30-02 T30-03 | Review · Fix VectorStreamingService.ts to use the installed GeoJSON iterator contract |
| 231 | [T31](231_T31.md) | Review | GIS reviewer | P1 | T31-01 T31-02 T31-03 | Review · Add a typed GeoPackage choice to the import controller, preview UI and reset path |
| 232 | [T32](232_T32.md) | Review | IDE reviewer | P1 | T32-01 T32-02 T32-03 | Review · Coordinate save, save-all and close with the actual IDE persistence adapter |
| 233 | [T33](233_T33.md) | Review | Platform reviewer | P1 | T33-01 T33-02 | Review · Handle asynchronous telemetry failures and protect the event schema |
| 234 | [T09](234_T09.md) | Review | Compute reviewer | P1 | T09-01 T09-02 T09-03 | Review · Exercise engine/geoai/runtime using dependency-injected model and runtime fixtures |
| 235 | [T10](235_T10.md) | Review | Compute reviewer | P1 | T10-01 T10-02 T10-03 | Review · Exercise engine/wasm index creation, fallback and disposal |
| 236 | [T22](236_T22.md) | Review | Methods reviewer | P1 | T22-01 T22-02 T22-03 T22-04 T22-05 T22-06 T22-07 T22-08 T22-09 T22-10 | Review · Reconcile catalog and calculator registry into an explicit scope table |
| 237 | [T13](237_T13.md) | Review | Governance reviewer | P1 | T13-01 T13-02 | Review · Inventory code, data, models and image redistribution rights |
| 238 | [U01](238_U01.md) | Review | UX reviewer | P1 | U01-01 U01-02 D01 D02 D03 D04 D05 D06 D07 D08 D09 D10 | Review · Give a first-time planner a safe path into a project |
| 239 | [U02](239_U02.md) | Review | UX reviewer | P1 | U02-01 U02-02 D11 D12 D13 D14 D15 D16 D17 D18 D19 | Review · Keep one spatial context across all three surfaces |
| 240 | [U08](240_U08.md) | Review | UX reviewer | P1 | U08-01 U08-02 D51 | Review · Localize data entry and error recovery without changing results |

## Wave 2

| Order | Prompt | Type | Owner | Priority | Requires | Outcome |
|---|---|---|---|---|---|---|
| 241 | [T18-01](241_T18-01.md) | Build | Evidence | P0 | T17 T19 T25 | Gate narrative claims |
| 242 | [T18-02](242_T18-02.md) | Build | Evidence | P0 | T18-01 | Bind dashboard figures |
| 243 | [T18-03](243_T18-03.md) | Build | Evidence | P0 | T18-02 | Audit exported pages |
| 244 | [T28-01](244_T28-01.md) | Build | Statistics | P0 | T17 T26 T27 Q02 | Capture realized randomness |
| 245 | [T28-02](245_T28-02.md) | Build | Statistics | P0 | T28-01 | Verify tail and tie semantics |
| 246 | [T28-03](246_T28-03.md) | Build | Statistics | P0 | T28-02 | Attach weights identity |
| 247 | [G02-01](247_G02-01.md) | Build | GIS | P0 | T20 T21 Q02 | Distinguish metadata assignment |
| 248 | [G02-02](248_G02-02.md) | Build | GIS | P0 | G02-01 | Validate a true reprojection |
| 249 | [G02-03](249_G02-03.md) | Build | GIS | P0 | G02-02 | Enforce operation bounds |
| 250 | [D35](250_D35.md) | Design | Interaction designer | P0 | G02-03 D02 | Make assigning and transforming visually distinct |
| 251 | [R02-01](251_R02-01.md) | Verify | Governance | P0 | R01 T20 T13 | Record rights and access |
| 252 | [R02-02](252_R02-02.md) | Verify | Governance | P0 | R02-01 | Reconcile the inclusion ledger |
| 253 | [R02-03](253_R02-03.md) | Verify | Governance | P0 | R02-02 | Test partition isolation |
| 254 | [T03-01](254_T03-01.md) | Build | UI | P0 | T31 T16 | MapExplorerModalRuntimeCore.tsx · contract mismatch near line 1290 |
| 255 | [T03-02](255_T03-02.md) | Build | UI | P0 | T03-01 | MapExplorerModalRuntimeCore.tsx · contract mismatch near line 6756 |
| 256 | [T03-03](256_T03-03.md) | Build | UI | P0 | T03-02 | MapExplorerModalRuntimeCore.tsx · contract mismatch near line 7163 |
| 257 | [T03-04](257_T03-04.md) | Build | UI | P0 | T03-03 | MapExplorerModalRuntimeCore.tsx · nullable state near line 4849 |
| 258 | [T03-05](258_T03-05.md) | Build | UI | P0 | T03-04 | MapExplorerModalRuntimeCore.tsx · optional fields near line 6457 |
| 259 | [T03-06](259_T03-06.md) | Build | UI | P0 | T03-05 | MapExplorerModalRuntimeCore.tsx · symbol resolution near line 7163 |
| 260 | [T03-07](260_T03-07.md) | Build | UI | P0 | T31 T16 | MapExplorerModalRuntimeView.tsx · nullable state near line 887 |
| 261 | [T03-08](261_T03-08.md) | Build | UI | P0 | T03-07 | MapExplorerModalRuntimeView.tsx · optional fields near line 871 |
| 262 | [T03-09](262_T03-09.md) | Build | UI | P0 | T03-08 | MapExplorerModalRuntimeView.tsx · optional fields near line 1020 |
| 263 | [T03-10](263_T03-10.md) | Build | UI | P0 | T31 T16 | MapNavigatorStageView.tsx · optional fields near line 91 |
| 264 | [T03-11](264_T03-11.md) | Build | UI | P0 | T31 T16 | MapPointSymbologyFloatingPanel.tsx · contract mismatch near line 72 |
| 265 | [T03-12](265_T03-12.md) | Build | UI | P0 | T31 T16 | MapRightDockBodyContent.tsx · contract mismatch near line 192 |
| 266 | [T03-13](266_T03-13.md) | Build | UI | P0 | T03-12 | MapRightDockBodyContent.tsx · nullable state near line 941 |
| 267 | [T03-14](267_T03-14.md) | Build | UI | P0 | T03-13 | MapRightDockBodyContent.tsx · optional fields near line 598 |
| 268 | [T03-15](268_T03-15.md) | Build | UI | P0 | T31 T16 | mapExplorerControllerHelpers.ts · nullable state near line 40 |
| 269 | [T03-16](269_T03-16.md) | Build | UI | P0 | T03-15 | mapExplorerControllerHelpers.ts · nullable state near line 45 |
| 270 | [T03-17](270_T03-17.md) | Build | UI | P0 | T03-16 | mapExplorerControllerHelpers.ts · nullable state near line 50 |
| 271 | [T03-18](271_T03-18.md) | Build | UI | P0 | T31 T16 | mapExplorerPublishHelpers.ts · variant access near line 242 |
| 272 | [T03-19](272_T03-19.md) | Build | UI | P0 | T31 T16 | mapExplorerSpatialHelpers.ts · contract mismatch near line 144 |
| 273 | [T03-20](273_T03-20.md) | Build | UI | P0 | T03-19 | mapExplorerSpatialHelpers.ts · nullable state near line 116 |
| 274 | [T03-21](274_T03-21.md) | Build | UI | P0 | T03-20 | mapExplorerSpatialHelpers.ts · optional fields near line 595 |
| 275 | [T03-22](275_T03-22.md) | Build | UI | P0 | T31 T16 | mapPublishWorkspaceElements.tsx · optional fields near line 247 |
| 276 | [T03-23](276_T03-23.md) | Build | UI | P0 | T31 T16 | useMapActivityRailSelection.ts · symbol resolution near line 10 |
| 277 | [T03-24](277_T03-24.md) | Build | UI | P0 | T31 T16 | useMapDataOutputController.ts · inference near line 528 |
| 278 | [T03-25](278_T03-25.md) | Build | UI | P0 | T03-24 | useMapDataOutputController.ts · inference near line 1101 |
| 279 | [T03-26](279_T03-26.md) | Build | UI | P0 | T03-25 | useMapDataOutputController.ts · inference near line 1555 |
| 280 | [T03-27](280_T03-27.md) | Build | UI | P0 | T03-26 | useMapDataOutputController.ts · nullable state near line 361 |
| 281 | [T03-28](281_T03-28.md) | Build | UI | P0 | T03-27 | useMapDataOutputController.ts · symbol resolution near line 267 |
| 282 | [T03-29](282_T03-29.md) | Build | UI | P0 | T03-28 | useMapDataOutputController.ts · variant access near line 672 |
| 283 | [T03-30](283_T03-30.md) | Build | UI | P0 | T31 T16 | useMapProjectPersistenceController.ts · contract mismatch near line 182 |
| 284 | [T03-31](284_T03-31.md) | Build | UI | P0 | T31 T16 | useMapReportEvidenceActions.ts · contract mismatch near line 83 |
| 285 | [T03-32](285_T03-32.md) | Build | UI | P0 | T03-31 | useMapReportEvidenceActions.ts · variant access near line 31 |
| 286 | [T05-01](286_T05-01.md) | Build | Platform | P0 | T30 | ExternalServiceConnector.ts · contract mismatch near line 1573 |
| 287 | [T05-02](287_T05-02.md) | Build | Platform | P0 | T05-01 | ExternalServiceConnector.ts · optional fields near line 1997 |
| 288 | [T05-03](288_T05-03.md) | Build | Platform | P0 | T05-02 | ExternalServiceConnector.ts · variant access near line 1572 |
| 289 | [T05-04](289_T05-04.md) | Build | Platform | P0 | T30 | IdeToMapArtifactRecognitionService.ts · contract mismatch near line 316 |
| 290 | [T05-05](290_T05-05.md) | Build | Platform | P0 | T05-04 | IdeToMapArtifactRecognitionService.ts · optional fields near line 316 |
| 291 | [T05-06](291_T05-06.md) | Build | Platform | P0 | T30 | MapAnalysisDispatcher.ts · optional fields near line 561 |
| 292 | [T05-07](292_T05-07.md) | Build | Platform | P0 | T30 | MapAnalysisRecommender.ts · variant access near line 573 |
| 293 | [T05-08](293_T05-08.md) | Build | Platform | P0 | T30 | MapCartographyAdvisor.ts · contract mismatch near line 1095 |
| 294 | [T05-09](294_T05-09.md) | Build | Platform | P0 | T30 | MapCodeArtifactRequestService.ts · optional fields near line 644 |
| 295 | [T05-10](295_T05-10.md) | Build | Platform | P0 | T30 | MapDataImporter.ts · contract mismatch near line 1005 |
| 296 | [T05-11](296_T05-11.md) | Build | Platform | P0 | T05-10 | MapDataImporter.ts · nullable state near line 328 |
| 297 | [T05-12](297_T05-12.md) | Build | Platform | P0 | T05-11 | MapDataImporter.ts · optional fields near line 1539 |
| 298 | [T05-13](298_T05-13.md) | Build | Platform | P0 | T05-12 | MapDataImporter.ts · optional fields near line 2236 |
| 299 | [T05-14](299_T05-14.md) | Build | Platform | P0 | T05-13 | MapDataImporter.ts · symbol resolution near line 2791 |
| 300 | [T05-15](300_T05-15.md) | Build | Platform | P0 | T30 | MapEngineAdapter.ts · optional fields near line 1503 |
| 301 | [T05-16](301_T05-16.md) | Build | Platform | P0 | T05-15 | MapEngineAdapter.ts · unused binding near line 919 |
| 302 | [T05-17](302_T05-17.md) | Build | Platform | P0 | T30 | MapOfflinePackageService.ts · optional fields near line 408 |
| 303 | [T05-18](303_T05-18.md) | Build | Platform | P0 | T30 | MapPersistenceService.ts · contract mismatch near line 905 |
| 304 | [T05-19](304_T05-19.md) | Build | Platform | P0 | T05-18 | MapPersistenceService.ts · optional fields near line 919 |
| 305 | [T05-20](305_T05-20.md) | Build | Platform | P0 | T05-19 | MapPersistenceService.ts · optional fields near line 1313 |
| 306 | [T05-21](306_T05-21.md) | Build | Platform | P0 | T30 | MapPublicationOutputBindingService.ts · optional fields near line 256 |
| 307 | [T05-22](307_T05-22.md) | Build | Platform | P0 | T05-21 | MapPublicationOutputBindingService.ts · optional fields near line 586 |
| 308 | [T05-23](308_T05-23.md) | Build | Platform | P0 | T30 | MapReportHandoffService.ts · optional fields near line 966 |
| 309 | [T05-24](309_T05-24.md) | Build | Platform | P0 | T30 | MapWorkflowService.ts · unused binding near line 2061 |
| 310 | [T05-25](310_T05-25.md) | Build | Platform | P0 | T05-24 | MapWorkflowService.ts · variant access near line 742 |
| 311 | [T05-26](311_T05-26.md) | Build | Platform | P0 | T05-25 | MapWorkflowService.ts · variant access near line 760 |
| 312 | [T05-27](312_T05-27.md) | Build | Platform | P0 | T30 | MapActionExecutor.ts · optional fields near line 467 |
| 313 | [T05-28](313_T05-28.md) | Build | Platform | P0 | T30 | MapActionHistoryService.ts · optional fields near line 165 |
| 314 | [T05-29](314_T05-29.md) | Build | Platform | P0 | T30 | MapUrbanBridgeService.ts · contract mismatch near line 812 |
| 315 | [T05-30](315_T05-30.md) | Build | Platform | P0 | T30 | MapCommandPalette.ts · symbol resolution near line 245 |
| 316 | [T05-31](316_T05-31.md) | Build | Platform | P0 | T30 | CrsPreflight.ts · optional fields near line 60 |
| 317 | [T05-32](317_T05-32.md) | Build | Platform | P0 | T30 | GeometryWorkflowEngine.ts · inference near line 261 |
| 318 | [T05-33](318_T05-33.md) | Build | Platform | P0 | T30 | MapModelBuilder.ts · contract mismatch near line 414 |
| 319 | [T05-34](319_T05-34.md) | Build | Platform | P0 | T30 | MapExtensionRegistry.ts · variant access near line 166 |
| 320 | [T05-35](320_T05-35.md) | Build | Platform | P0 | T30 | GeoTiffParser.ts · optional fields near line 210 |
| 321 | [T05-36](321_T05-36.md) | Build | Platform | P0 | T30 | RasterQAService.ts · contract mismatch near line 52 |
| 322 | [T05-37](322_T05-37.md) | Build | Platform | P0 | T30 | MapTerrainCityModelService.ts · contract mismatch near line 523 |
| 323 | [T05-38](323_T05-38.md) | Build | Platform | P0 | T30 | MapSourceRegistry.ts · optional fields near line 210 |
| 324 | [T05-39](324_T05-39.md) | Build | Platform | P0 | T30 | VectorStreamingService.ts · optional fields near line 233 |
| 325 | [T05-40](325_T05-40.md) | Build | Platform | P0 | T05-39 | VectorStreamingService.ts · variant access near line 112 |
| 326 | [T05-41](326_T05-41.md) | Build | Platform | P0 | T30 | VectorTilePipelineService.ts · contract mismatch near line 167 |
| 327 | [T05-42](327_T05-42.md) | Build | Platform | P0 | T30 | fileExplorerStore.ts · contract mismatch near line 724 |
| 328 | [T05-43](328_T05-43.md) | Build | Platform | P0 | T30 | useMapExplorerStore.ts · variant access near line 1360 |
| 329 | [T05-44](329_T05-44.md) | Build | Platform | P0 | T30 | useMassingStore.ts · contract mismatch near line 144 |
| 330 | [T05-45](330_T05-45.md) | Build | Platform | P0 | T05-44 | useMassingStore.ts · contract mismatch near line 210 |
| 331 | [T05-46](331_T05-46.md) | Build | Platform | P0 | T05-45 | useMassingStore.ts · nullable state near line 192 |
| 332 | [T05-47](332_T05-47.md) | Build | Platform | P0 | T30 | BackgroundWorkerPool.ts · optional fields near line 93 |
| 333 | [T05-48](333_T05-48.md) | Build | Platform | P0 | T30 | topologyRepairWorker.ts · contract mismatch near line 509 |
| 334 | [T03](334_T03.md) | Review | UI reviewer | P0 | T03-01 T03-02 T03-03 T03-04 T03-05 T03-06 T03-07 T03-08 T03-09 T03-10 T03-11 T03-12 T03-13 T03-14 T03-15 T03-16 T03-17 T03-18 T03-19 T03-20 T03-21 T03-22 T03-23 T03-24 T03-25 T03-26 T03-27 T03-28 T03-29 T03-30 T03-31 T03-32 | Review · Repair 85 map controller diagnostics, starting with useMapDataOutputController and runtime props |
| 335 | [T05](335_T05.md) | Review | Platform reviewer | P0 | T05-01 T05-02 T05-03 T05-04 T05-05 T05-06 T05-07 T05-08 T05-09 T05-10 T05-11 T05-12 T05-13 T05-14 T05-15 T05-16 T05-17 T05-18 T05-19 T05-20 T05-21 T05-22 T05-23 T05-24 T05-25 T05-26 T05-27 T05-28 T05-29 T05-30 T05-31 T05-32 T05-33 T05-34 T05-35 T05-36 T05-37 T05-38 T05-39 T05-40 T05-41 T05-42 T05-43 T05-44 T05-45 T05-46 T05-47 T05-48 | Review · Repair 86 map service, store and worker diagnostics |
| 336 | [T18](336_T18.md) | Review | Evidence reviewer | P0 | T18-01 T18-02 T18-03 | Review · Gate AutoNarrative, dashboard binding, PDF and standalone exports using the same status projection |
| 337 | [T28](337_T28.md) | Review | Statistics reviewer | P0 | T28-01 T28-02 T28-03 | Review · Version the inference contract in spatial-stats and the run manifest |
| 338 | [R02](338_R02.md) | Review | Governance reviewer | P0 | R02-01 R02-02 R02-03 | Review · Data steward prepares lawful versioned inputs and partitions |
| 339 | [G02](339_G02.md) | Review | GIS reviewer | P0 | G02-01 G02-02 G02-03 D35 | Review · Make projection a reviewable operation |
| 340 | [T23-01](340_T23-01.md) | Build | Methods | P1 | T22 | Separate undefined ratios from measured zero |
| 341 | [T23-02](341_T23-02.md) | Build | Methods | P1 | T23-01 | Guard the dispatch boundary |
| 342 | [T35-01](342_T35-01.md) | Build | Platform | P1 | T25 T32 | Migrate workspace preferences |
| 343 | [T35-02](343_T35-02.md) | Build | Platform | P1 | T35-01 | Migrate analytics navigation |
| 344 | [T35-03](344_T35-03.md) | Build | Platform | P1 | T35-02 | Migrate review snapshots |
| 345 | [T37-01](345_T37-01.md) | Build | GIS | P1 | T17 T25 T31 | Test the inline-size boundary |
| 346 | [T37-02](346_T37-02.md) | Build | GIS | P1 | T37-01 | Revalidate changed handles |
| 347 | [T37-03](347_T37-03.md) | Build | GIS | P1 | T37-02 | Propagate stale state |
| 348 | [T43-01](348_T43-01.md) | Build | AI | P1 | T09 T14 T34 | Test pre-transmission redaction |
| 349 | [T43-02](349_T43-02.md) | Build | AI | P1 | T43-01 | Verify evidence grounding |
| 350 | [T43-03](350_T43-03.md) | Build | AI | P1 | T43-02 | Confirm operator approval |
| 351 | [T44-01](351_T44-01.md) | Build | Platform | P1 | T30 T33 | Qualify provider state |
| 352 | [T44-02](352_T44-02.md) | Build | Platform | P1 | T44-01 | Validate replay ordering |
| 353 | [T44-03](353_T44-03.md) | Build | Platform | P1 | T44-02 | Qualify reconnection |
| 354 | [U03-01](354_U03-01.md) | Build | UX | P1 | U02 T04 T20 | Unify command identities |
| 355 | [U03-02](355_U03-02.md) | Build | UX | P1 | U03-01 | Route a blocked command to repair |
| 356 | [D20](356_D20.md) | Design | Interaction designer | P1 | U03-02 D02 | Make the map menu intelligible at intermediate widths |
| 357 | [D21](357_D21.md) | Design | Interaction designer | P1 | U03-02 D02 | Disambiguate location search from tool search |
| 358 | [D22](358_D22.md) | Design | Interaction designer | P1 | U03-02 D02 | Standardize small control targets |
| 359 | [D23](359_D23.md) | Design | Interaction designer | P1 | U03-02 D02 | Keep shortcut hints accessible |
| 360 | [D25](360_D25.md) | Design | Interaction designer | P1 | U03-02 D02 D24 | Anchor floating controls to the actual safe region |
| 361 | [D27](361_D27.md) | Design | Interaction designer | P1 | U03-02 D02 D26 | Reserve protected status slots |
| 362 | [D28](362_D28.md) | Design | Interaction designer | P1 | U03-02 D02 | Remove redundant empty-layer summaries |
| 363 | [D29](363_D29.md) | Design | Interaction designer | P1 | U03-02 D02 D24 | Center empty-state guidance in visible map space |
| 364 | [U04-01](364_U04-01.md) | Build | Platform | P1 | U02 T17 | Connect task phases to their actual job |
| 365 | [U04-02](365_U04-02.md) | Build | Platform | P1 | U04-01 | Control cancellation and retry |
| 366 | [D30](366_D30.md) | Design | Interaction designer | P1 | U04-02 D02 | Show credible task progress |
| 367 | [D31](367_D31.md) | Design | Interaction designer | P1 | U04-02 D02 | Differentiate cancellation from completion |
| 368 | [D32](368_D32.md) | Design | Interaction designer | P1 | U04-02 D02 | Design a recoverable panel error |
| 369 | [G01-01](369_G01-01.md) | Build | GIS | P1 | U01 U08 T31 T20 | Queue multiple input sources |
| 370 | [G01-02](370_G01-02.md) | Build | GIS | P1 | G01-01 | Carry per-table QA into import |
| 371 | [G01-03](371_G01-03.md) | Build | GIS | P1 | G01-02 | Retry without duplication |
| 372 | [D33](372_D33.md) | Design | Interaction designer | P1 | G01-03 D02 | Prioritize the import decision |
| 373 | [D34](373_D34.md) | Design | Interaction designer | P1 | G01-03 D02 | Distinguish source availability visually |
| 374 | [T23-03](374_T23-03.md) | Build | Methods | P1 | T23-02 | Validate vehicleKmTravelled |
| 375 | [T23-04](375_T23-04.md) | Build | Methods | P1 | T23-03 | Validate modeSplit |
| 376 | [T23-05](376_T23-05.md) | Build | Methods | P1 | T23-04 | Validate transitServiceFrequency |
| 377 | [T23-06](377_T23-06.md) | Build | Methods | P1 | T23-05 | Validate cycleLaneConnectivity |
| 378 | [T23-07](378_T23-07.md) | Build | Methods | P1 | T23-06 | Validate parkingUtilisation |
| 379 | [T23-08](379_T23-08.md) | Build | Methods | P1 | T23-07 | Validate averageCommuteTime |
| 380 | [T23-09](380_T23-09.md) | Build | Methods | P1 | T23-08 | Validate roadSafetyIndex |
| 381 | [T23-10](381_T23-10.md) | Build | Methods | P1 | T23-09 | Validate lastMileAccess |
| 382 | [T23-11](382_T23-11.md) | Build | Methods | P1 | T23-02 | Validate buildingEnergyIntensity |
| 383 | [T23-12](383_T23-12.md) | Build | Methods | P1 | T23-11 | Validate renewableEnergyShare |
| 384 | [T23-13](384_T23-13.md) | Build | Methods | P1 | T23-12 | Validate carbonFootprintPerCapita |
| 385 | [T23-14](385_T23-14.md) | Build | Methods | P1 | T23-13 | Validate urbanAlbedo |
| 386 | [T23-15](386_T23-15.md) | Build | Methods | P1 | T23-14 | Validate coolingDegreeDays |
| 387 | [T23-16](387_T23-16.md) | Build | Methods | P1 | T23-15 | Validate evapotranspiration |
| 388 | [T23-17](388_T23-17.md) | Build | Methods | P1 | T23-16 | Validate embodiedCarbon |
| 389 | [T23-18](389_T23-18.md) | Build | Methods | P1 | T23-02 | Validate spacematrixPosition |
| 390 | [T23-19](390_T23-19.md) | Build | Methods | P1 | T23-18 | Validate blockDensityProfile |
| 391 | [T23-20](391_T23-20.md) | Build | Methods | P1 | T23-19 | Validate edgeDensity |
| 392 | [T23-21](392_T23-21.md) | Build | Methods | P1 | T23-20 | Validate patchRichness |
| 393 | [T23-22](393_T23-22.md) | Build | Methods | P1 | T23-21 | Validate fractalDimension |
| 394 | [T23-23](394_T23-23.md) | Build | Methods | P1 | T23-22 | Validate skyViewFactor |
| 395 | [T23-24](395_T23-24.md) | Build | Methods | P1 | T23-23 | Validate streetWallContinuity |
| 396 | [T23-25](396_T23-25.md) | Build | Methods | P1 | T23-24 | Validate buildingHeightVariance |
| 397 | [T23-26](397_T23-26.md) | Build | Methods | P1 | T23-02 | Validate socialCohesionIndex |
| 398 | [T23-27](398_T23-27.md) | Build | Methods | P1 | T23-26 | Validate culturalFacilityAccess |
| 399 | [T23-28](399_T23-28.md) | Build | Methods | P1 | T23-27 | Validate childFriendlyScore |
| 400 | [T23-29](400_T23-29.md) | Build | Methods | P1 | T23-28 | Validate ageFriendlyScore |
| 401 | [T23-30](401_T23-30.md) | Build | Methods | P1 | T23-29 | Validate foodDesertIndex |
| 402 | [T23-31](402_T23-31.md) | Build | Methods | P1 | T23-30 | Validate publicSpaceQuality |
| 403 | [T23-32](403_T23-32.md) | Build | Methods | P1 | T23-31 | Validate nighttimeEconomy |
| 404 | [T23-33](404_T23-33.md) | Build | Methods | P1 | T23-02 | Validate waterConsumptionPerCapita |
| 405 | [T23-34](405_T23-34.md) | Build | Methods | P1 | T23-33 | Validate stormwaterRunoffCoeff |
| 406 | [T23-35](406_T23-35.md) | Build | Methods | P1 | T23-34 | Validate sewerCapacityRatio |
| 407 | [T23-36](407_T23-36.md) | Build | Methods | P1 | T23-35 | Validate roadPavementCondition |
| 408 | [T23-37](408_T23-37.md) | Build | Methods | P1 | T23-36 | Validate utilityReliability |
| 409 | [T23-38](409_T23-38.md) | Build | Methods | P1 | T23-37 | Validate greenInfrastructureRatio |
| 410 | [T23-39](410_T23-39.md) | Build | Methods | P1 | T23-02 | Validate planningPermitEfficiency |
| 411 | [T23-40](411_T23-40.md) | Build | Methods | P1 | T23-39 | Validate openDataMaturity |
| 412 | [T23-41](412_T23-41.md) | Build | Methods | P1 | T23-40 | Validate smartCityReadiness |
| 413 | [T23-42](413_T23-42.md) | Build | Methods | P1 | T23-41 | Validate publicParticipationRate |
| 414 | [T23-43](414_T23-43.md) | Build | Methods | P1 | T23-42 | Validate intermodalIntegration |
| 415 | [T23-44](415_T23-44.md) | Build | Methods | P1 | T23-02 | Validate heritageDensity |
| 416 | [T23-45](416_T23-45.md) | Build | Methods | P1 | T23-44 | Validate facadeIntactness |
| 417 | [T23-46](417_T23-46.md) | Build | Methods | P1 | T23-45 | Validate culturalLandscapeDiversity |
| 418 | [T23-47](418_T23-47.md) | Build | Methods | P1 | T23-46 | Validate intangibleHeritageVitality |
| 419 | [T23-48](419_T23-48.md) | Build | Methods | P1 | T23-02 | Validate publicSpacePerCapita_adj |
| 420 | [T23-49](420_T23-49.md) | Build | Methods | P1 | T23-48 | Validate essentialServiceProximity |
| 421 | [T23-50](421_T23-50.md) | Build | Methods | P1 | T23-49 | Validate housingDensityRisk |
| 422 | [T23-51](422_T23-51.md) | Build | Methods | P1 | T23-50 | Validate digitalAccessEquity |
| 423 | [T35-04](423_T35-04.md) | Build | Platform | P1 | T35-01 | Check persistence in App.tsx |
| 424 | [T35-05](424_T35-05.md) | Build | Platform | P1 | T35-01 | Check persistence in ai/utils/resolveKey.ts |
| 425 | [T35-06](425_T35-06.md) | Build | Platform | P1 | T35-01 | Check persistence in centerpanel/Guide/featureFlags.ts |
| 426 | [T35-07](426_T35-07.md) | Build | Platform | P1 | T35-01 | Check persistence in centerpanel/Tools/ConsultonPanel.tsx |
| 427 | [T35-08](427_T35-08.md) | Build | Platform | P1 | T35-01 | Check persistence in centerpanel/Tools/ToolsActionPanel.tsx |
| 428 | [T35-09](428_T35-09.md) | Build | Platform | P1 | T35-01 | Check persistence in centerpanel/Tools/ToolsProjectList.tsx |
| 429 | [T35-10](429_T35-10.md) | Build | Platform | P1 | T35-01 | Check persistence in centerpanel/Tools/audit.ts |
| 430 | [T35-11](430_T35-11.md) | Build | Platform | P1 | T35-01 | Check persistence in centerpanel/config/flags.ts |
| 431 | [T35-12](431_T35-12.md) | Build | Platform | P1 | T35-01 | Check persistence in centerpanel/lib/persist.ts |
| 432 | [T35-13](432_T35-13.md) | Build | Platform | P1 | T35-01 | Check persistence in centerpanel/registry/storage.ts |
| 433 | [T35-14](433_T35-14.md) | Build | Platform | P1 | T35-01 | Check persistence in centerpanel/tabs/Note.tsx |
| 434 | [T35-15](434_T35-15.md) | Build | Platform | P1 | T35-01 | Check persistence in components/ai/panel/SynapseCoreAIPanel.tsx |
| 435 | [T35-16](435_T35-16.md) | Build | Platform | P1 | T35-01 | Check persistence in components/ai/persistence/settings-persistence.ts |
| 436 | [T35-17](436_T35-17.md) | Build | Platform | P1 | T35-01 | Check persistence in components/editor/MonacoEditor.tsx |
| 437 | [T35-18](437_T35-18.md) | Build | Platform | P1 | T35-01 | Check persistence in components/ide/CommandPalette.tsx |
| 438 | [T35-19](438_T35-19.md) | Build | Platform | P1 | T35-01 | Check persistence in components/ide/Header.tsx |
| 439 | [T35-20](439_T35-20.md) | Build | Platform | P1 | T35-01 | Check persistence in components/map/GeocoderSearch.tsx |
| 440 | [T35-21](440_T35-21.md) | Build | Platform | P1 | T35-01 | Check persistence in components/map/google/hooks/useGoogleMapsAPI.ts |
| 441 | [T35-22](441_T35-22.md) | Build | Platform | P1 | T35-01 | Check persistence in components/map/google/utils/apiKeyManager.ts |
| 442 | [T35-23](442_T35-23.md) | Build | Platform | P1 | T35-01 | Check persistence in components/terminal/components/Terminal.tsx |
| 443 | [T35-24](443_T35-24.md) | Build | Platform | P1 | T35-01 | Check persistence in config/flags.ts |
| 444 | [T35-25](444_T35-25.md) | Build | Platform | P1 | T35-01 | Check persistence in contexts/ThemeContext.tsx |
| 445 | [T35-26](445_T35-26.md) | Build | Platform | P1 | T35-01 | Check persistence in features/collaboration/CollaborationProvider.tsx |
| 446 | [T35-27](446_T35-27.md) | Build | Platform | P1 | T35-01 | Check persistence in features/dashboard/storage.ts |
| 447 | [T35-28](447_T35-28.md) | Build | Platform | P1 | T35-01 | Check persistence in features/education/storage.ts |
| 448 | [T35-29](448_T35-29.md) | Build | Platform | P1 | T35-01 | Check persistence in features/urbanAnalytics/rail/RailContainer.tsx |
| 449 | [T35-30](449_T35-30.md) | Build | Platform | P1 | T35-01 | Check persistence in features/urbanAnalytics/rightPanelUtils.ts |
| 450 | [T35-31](450_T35-31.md) | Build | Platform | P1 | T35-01 | Check persistence in hooks/useCommon.ts |
| 451 | [T35-32](451_T35-32.md) | Build | Platform | P1 | T35-01 | Check persistence in lib/settings/storage.adapter.ts |
| 452 | [T35-33](452_T35-33.md) | Build | Platform | P1 | T35-01 | Check persistence in services/data/GoogleMapsConnector.ts |
| 453 | [T35-34](453_T35-34.md) | Build | Platform | P1 | T35-01 | Check persistence in services/map/MapPersistenceService.ts |
| 454 | [T35-35](454_T35-35.md) | Build | Platform | P1 | T35-01 | Check persistence in services/reporting/storage.ts |
| 455 | [T35-36](455_T35-36.md) | Build | Platform | P1 | T35-01 | Check persistence in services/stream/snapshots.ts |
| 456 | [T35-37](456_T35-37.md) | Build | Platform | P1 | T35-01 | Check persistence in services/telemetry.ts |
| 457 | [T35-38](457_T35-38.md) | Build | Platform | P1 | T35-01 | Check persistence in store/useCollaborationStore.ts |
| 458 | [T35-39](458_T35-39.md) | Build | Platform | P1 | T35-01 | Check persistence in store/useSettingsStore.ts |
| 459 | [T35-40](459_T35-40.md) | Build | Platform | P1 | T35-01 | Check persistence in stores/fileExplorerStore.ts |
| 460 | [T35-41](460_T35-41.md) | Build | Platform | P1 | T35-01 | Check persistence in stores/useAiConfigStore.ts |
| 461 | [T35-42](461_T35-42.md) | Build | Platform | P1 | T35-01 | Check persistence in utils/crypto/localVault.ts |
| 462 | [T35-43](462_T35-43.md) | Build | Platform | P1 | T35-01 | Check persistence in utils/resilience/store.ts |
| 463 | [T35-44](463_T35-44.md) | Build | Platform | P1 | T35-01 | Check persistence in utils/sampleData.ts |
| 464 | [T35-45](464_T35-45.md) | Build | Platform | P1 | T35-01 | Check persistence in utils/storage.ts |
| 465 | [T35-46](465_T35-46.md) | Build | Platform | P1 | T35-01 | Check persistence in utils/synapseMemory.ts |
| 466 | [T23](466_T23.md) | Review | Methods reviewer | P1 | T23-01 T23-02 T23-03 T23-04 T23-05 T23-06 T23-07 T23-08 T23-09 T23-10 T23-11 T23-12 T23-13 T23-14 T23-15 T23-16 T23-17 T23-18 T23-19 T23-20 T23-21 T23-22 T23-23 T23-24 T23-25 T23-26 T23-27 T23-28 T23-29 T23-30 T23-31 T23-32 T23-33 T23-34 T23-35 T23-36 T23-37 T23-38 T23-39 T23-40 T23-41 T23-42 T23-43 T23-44 T23-45 T23-46 T23-47 T23-48 T23-49 T23-50 T23-51 | Review · Review calculator formulas, schema bounds and missing-value semantics by family |
| 467 | [T35](467_T35.md) | Review | Platform reviewer | P1 | T35-01 T35-02 T35-03 T35-04 T35-05 T35-06 T35-07 T35-08 T35-09 T35-10 T35-11 T35-12 T35-13 T35-14 T35-15 T35-16 T35-17 T35-18 T35-19 T35-20 T35-21 T35-22 T35-23 T35-24 T35-25 T35-26 T35-27 T35-28 T35-29 T35-30 T35-31 T35-32 T35-33 T35-34 T35-35 T35-36 T35-37 T35-38 T35-39 T35-40 T35-41 T35-42 T35-43 T35-44 T35-45 T35-46 | Review · Migrate direct storage access behind namespaced Zustand persistence or the project adapter |
| 468 | [T37](468_T37.md) | Review | GIS reviewer | P1 | T37-01 T37-02 T37-03 | Review · Verify map save, restore, stale propagation and recovery with source handles |
| 469 | [T43](469_T43.md) | Review | AI reviewer | P1 | T43-01 T43-02 T43-03 | Review · Qualify AI, RAG and GeoAI boundaries with deterministic provider doubles |
| 470 | [T44](470_T44.md) | Review | Platform reviewer | P1 | T44-01 T44-02 T44-03 | Review · Qualify map providers, replay, WebSocket and MQTT runtime modes |
| 471 | [U03](471_U03.md) | Review | UX reviewer | P1 | U03-01 U03-02 D20 D21 D22 D23 D24 D25 D26 D27 D28 D29 | Review · Make tools discoverable by intent and keyboard |
| 472 | [U04](472_U04.md) | Review | Platform reviewer | P1 | U04-01 U04-02 D30 D31 D32 | Review · Give long operations a reliable task monitor |
| 473 | [G01](473_G01.md) | Review | GIS reviewer | P1 | G01-01 G01-02 G01-03 D33 D34 | Review · Import a collection of layers with predictable outcomes |
| 474 | [G03-01](474_G03-01.md) | Build | GIS | P1 | U02 G01 | Preserve stable IDs under table operations |
| 475 | [G03-02](475_G03-02.md) | Build | GIS | P1 | G03-01 | Verify set operations |
| 476 | [G03-03](476_G03-03.md) | Build | GIS | P1 | G03-02 | Export hidden selection explicitly |
| 477 | [D36](477_D36.md) | Design | Interaction designer | P1 | G03-03 D02 | Keep table identity visible during scrolling |
| 478 | [D37](478_D37.md) | Design | Interaction designer | P1 | G03-03 D02 | Explain selection scope before export |
| 479 | [G03](479_G03.md) | Review | GIS reviewer | P1 | G03-01 G03-02 G03-03 D36 D37 | Review · Link attribute tables, selection and map navigation |
| 480 | [A01-01](480_A01-01.md) | Build | Analytics | P0 | U02 G02 G03 T17 | Resolve study area from selection |
| 481 | [A01-02](481_A01-02.md) | Build | Analytics | P0 | A01-01 | Version a changed boundary |
| 482 | [D38](482_D38.md) | Design | Interaction designer | P0 | A01-02 D02 | Make the study boundary reviewable |
| 483 | [D39](483_D39.md) | Design | Interaction designer | P0 | A01-02 D02 | Keep evidence state intelligible in one line |
| 484 | [A01](484_A01.md) | Review | Analytics reviewer | P0 | A01-01 A01-02 D38 D39 | Review · Carry a versioned study area into analysis |
| 485 | [T46-01](485_T46-01.md) | Build | Tooling | P2 | T22 T04 | Type the calculator dispatch |
| 486 | [T46-02](486_T46-02.md) | Build | Tooling | P2 | T46-01 | Verify bridge payload boundaries |
| 487 | [T46](487_T46.md) | Review | Tooling reviewer | P2 | T46-01 T46-02 | Review · Replace unsafe dispatch and generic bridge payloads incrementally |

## Wave 3

| Order | Prompt | Type | Owner | Priority | Requires | Outcome |
|---|---|---|---|---|---|---|
| 488 | [T07-01](488_T07-01.md) | Build | Release | P0 | T03 T04 T05 T06 T46 | Prove PR canary propagation |
| 489 | [T07-02](489_T07-02.md) | Build | Release | P0 | T07-01 | Check RC and nightly propagation |
| 490 | [T07-03](490_T07-03.md) | Build | Release | P0 | T07-02 | Verify cross-platform parity |
| 491 | [W17-01](491_W17-01.md) | Build | Evidence | P0 | T18 T37 | Preserve immutable review provenance |
| 492 | [W17-02](492_W17-02.md) | Build | Evidence | P0 | W17-01 | Recover and export review status |
| 493 | [D75](493_D75.md) | Design | Interaction designer | P0 | W17-02 D02 | Design a review trail that preserves history |
| 494 | [G06-01](494_G06-01.md) | Build | GIS | P0 | G02 G03 U04 Q02 | Verify projected buffer execution |
| 495 | [G06-02](495_G06-02.md) | Build | GIS | P0 | G06-01 | Check positive area intersection |
| 496 | [G06-03](496_G06-03.md) | Build | GIS | P0 | G06-02 | Check difference direction |
| 497 | [G06-04](497_G06-04.md) | Build | GIS | P0 | G06-03 | Check union and job cancellation |
| 498 | [D54](498_D54.md) | Design | Interaction designer | P0 | G06-04 D02 | Guide the operator through an overlay |
| 499 | [R03-01](499_R03-01.md) | Verify | Research | P0 | R02 T26 T27 T28 | Rebuild study support independently |
| 500 | [R03-02](500_R03-02.md) | Verify | Research | P0 | R03-01 | Compute an independent reference table |
| 501 | [R03-03](501_R03-03.md) | Verify | Research | P0 | R03-02 | Seal the reference outputs |
| 502 | [T07](502_T07.md) | Review | Release reviewer | P0 | T07-01 T07-02 T07-03 | Review · Make strict checks required in the PR, nightly and RC chains |
| 503 | [W17](503_W17.md) | Review | Evidence reviewer | P0 | W17-01 W17-02 D75 | Review · review / Version review notes, QA decisions and references. Block certification of unsupported runs |
| 504 | [R03](504_R03.md) | Review | Research reviewer | P0 | R03-01 R03-02 R03-03 | Review · Independent analyst implements reference computation outside the workbench |
| 505 | [G06](505_G06.md) | Review | GIS reviewer | P0 | G06-01 G06-02 G06-03 G06-04 D54 | Review · Deliver trusted vector processing from selection to output |
| 506 | [T29-01](506_T29-01.md) | Build | Statistics | P1 | T28 T21 | Qualify regression rank handling |
| 507 | [T29-02](507_T29-02.md) | Build | Statistics | P1 | T29-01 | Qualify multiple local tests |
| 508 | [T29-03](508_T29-03.md) | Build | Statistics | P1 | T29-02 | Check interpolation support |
| 509 | [T29-04](509_T29-04.md) | Build | Statistics | P1 | T29-03 | Check simulation uncertainty |
| 510 | [T36-01](510_T36-01.md) | Build | UI | P1 | T18 T35 | Keep chart samples isolated |
| 511 | [T36-02](511_T36-02.md) | Build | UI | P1 | T36-01 | Preserve collaborative conflicts |
| 512 | [T36-03](512_T36-03.md) | Build | UI | P1 | T36-02 | Protect educational references |
| 513 | [T38-01](513_T38-01.md) | Build | Compute | P1 | T09 T10 T21 | Measure worker cancellation |
| 514 | [T38-02](514_T38-02.md) | Build | Compute | P1 | T38-01 | Compare accelerated and fallback output |
| 515 | [T38-03](515_T38-03.md) | Build | Compute | P1 | T38-02 | Profile database queries |
| 516 | [W02-01](516_W02-01.md) | Build | GIS | P1 | T16 T17 T19 T21 A01 G02 | Build a directed projected graph |
| 517 | [W02-02](517_W02-02.md) | Build | GIS | P1 | W02-01 | Validate threshold and POI counting |
| 518 | [W02-03](518_W02-03.md) | Build | GIS | P1 | W02-02 | Publish the actual catchment |
| 519 | [W10-01](519_W10-01.md) | Build | AI | P1 | T17 T21 T43 | Bind image and model versions |
| 520 | [W10-02](520_W10-02.md) | Build | AI | P1 | W10-01 | Test box georeferencing |
| 521 | [W10-03](521_W10-03.md) | Build | AI | P1 | W10-02 | Evaluate independent labels |
| 522 | [D72](522_D72.md) | Design | Interaction designer | P1 | W10-03 D02 | Separate detector previews from validated output |
| 523 | [W11-01](523_W11-01.md) | Build | GIS | P1 | T17 T21 T37 | Validate building height provenance |
| 524 | [W11-02](524_W11-02.md) | Build | GIS | P1 | W11-01 | Check extrusion dimensions |
| 525 | [D73](525_D73.md) | Design | Interaction designer | P1 | W11-02 D02 | Expose 3D assumptions in the scene |
| 526 | [W12-01](526_W12-01.md) | Build | GIS | P1 | T17 T21 T37 | Decode object transform and hierarchy |
| 527 | [W12-02](527_W12-02.md) | Build | GIS | P1 | W12-01 | Handle invalid geometry references |
| 528 | [U05-01](528_U05-01.md) | Build | UX | P1 | U03 G02 T22 | Share a typed parameter model |
| 529 | [U05-02](529_U05-02.md) | Build | UX | P1 | U05-01 | Explain unsupported parameters |
| 530 | [D40](530_D40.md) | Design | Interaction designer | P1 | U05-02 D02 | Bring an opened task into view |
| 531 | [D41](531_D41.md) | Design | Interaction designer | P1 | U05-02 D02 D40 | Design an unambiguous weight editor |
| 532 | [D42](532_D42.md) | Design | Interaction designer | P1 | U05-02 D02 | Use one parameter hierarchy |
| 533 | [D43](533_D43.md) | Design | Interaction designer | P1 | U05-02 D02 | Keep mode limitations next to travel controls |
| 534 | [U06-01](534_U06-01.md) | Build | UX | P1 | U03 G03 | Expose a keyboard selection path |
| 535 | [U06-02](535_U06-02.md) | Build | UX | P1 | U06-01 | Verify the nonvisual workflow |
| 536 | [D44](536_D44.md) | Design | Interaction designer | P1 | U06-02 D02 | Make motion support orientation |
| 537 | [D45](537_D45.md) | Design | Interaction designer | P1 | U06-02 D02 | Unify keyboard tabs |
| 538 | [D46](538_D46.md) | Design | Interaction designer | P1 | U06-02 D02 | Manage layered modal focus |
| 539 | [D47](539_D47.md) | Design | Interaction designer | P1 | U06-02 D02 | Give critical warnings sufficient contrast |
| 540 | [D48](540_D48.md) | Design | Interaction designer | P1 | U06-02 D02 | Make camera navigation possible without dragging |
| 541 | [U07-01](541_U07-01.md) | Build | IDE | P1 | T32 T35 T37 | Reconcile save status with acknowledged state |
| 542 | [U07-02](542_U07-02.md) | Build | IDE | P1 | U07-01 | Recover interrupted work |
| 543 | [D49](543_D49.md) | Design | Interaction designer | P1 | U07-02 D02 | Show where unsaved edits will go |
| 544 | [D50](544_D50.md) | Design | Interaction designer | P1 | U07-02 D02 | Clarify editor focus and read-only status |
| 545 | [G04-01](545_G04-01.md) | Build | GIS | P1 | G02 G03 | Validate projected snapping |
| 546 | [G04-02](546_G04-02.md) | Build | GIS | P1 | G04-01 | Guard invalid commits |
| 547 | [G04-03](547_G04-03.md) | Build | GIS | P1 | G04-02 | Make one gesture one transaction |
| 548 | [D52](548_D52.md) | Design | Interaction designer | P1 | G04-03 D02 | Give editing gestures a visible mode |
| 549 | [G07-01](549_G07-01.md) | Build | GIS | P1 | G03 Q02 | Profile join cardinality |
| 550 | [G07-02](550_G07-02.md) | Build | GIS | P1 | G07-01 | Apply an explicit aggregation rule |
| 551 | [G07-03](551_G07-03.md) | Build | GIS | P1 | G07-02 | Verify boundary predicates |
| 552 | [D55](552_D55.md) | Design | Interaction designer | P1 | G07-03 D02 | Make join cardinality visible before commit |
| 553 | [G08-01](553_G08-01.md) | Build | GIS | P1 | G03 U04 T30 | Restrict the query scope |
| 554 | [G08-02](554_G08-02.md) | Build | GIS | P1 | G08-01 | Prove full aggregation |
| 555 | [G08-03](555_G08-03.md) | Build | GIS | P1 | G08-02 | Cancel an obsolete query |
| 556 | [D56](556_D56.md) | Design | Interaction designer | P1 | G08-03 D02 | Separate SQL preview from complete results |
| 557 | [G09-01](557_G09-01.md) | Build | GIS | P1 | G02 U04 Q02 | Read band metadata |
| 558 | [G09-02](558_G09-02.md) | Build | GIS | P1 | G09-01 | Compute mask-aware zonal means |
| 559 | [G09-03](559_G09-03.md) | Build | GIS | P1 | G09-02 | Declare sampling and alignment |
| 560 | [D57](560_D57.md) | Design | Interaction designer | P1 | G09-03 D02 | Expose raster sampling honestly |
| 561 | [G11-01](561_G11-01.md) | Build | GIS | P1 | G03 U08 T17 | Normalize interval boundaries |
| 562 | [G11-02](562_G11-02.md) | Build | GIS | P1 | G11-01 | Synchronize missing frames |
| 563 | [G11-03](563_G11-03.md) | Build | GIS | P1 | G11-02 | Bind the exported time window |
| 564 | [D60](564_D60.md) | Design | Interaction designer | P1 | G11-03 D02 | Represent unavailable time periods explicitly |
| 565 | [G12-01](565_G12-01.md) | Build | GIS | P1 | T13 T37 T44 | Evaluate provider and cache policy |
| 566 | [G12-02](566_G12-02.md) | Build | GIS | P1 | G12-01 | Restore permitted offline content |
| 567 | [G12-03](567_G12-03.md) | Build | GIS | P1 | G12-02 | Reconnect without rewriting history |
| 568 | [D61](568_D61.md) | Design | Interaction designer | P1 | G12-03 D02 | Present offline state without blocking the map |
| 569 | [T29](569_T29.md) | Review | Statistics reviewer | P1 | T29-01 T29-02 T29-03 T29-04 | Review · Qualify regression, local patterns, interpolation and simulation diagnostics |
| 570 | [T36](570_T36.md) | Review | UI reviewer | P1 | T36-01 T36-02 T36-03 | Review · Align dashboard, education and collaboration with versioned references |
| 571 | [T38](571_T38.md) | Review | Compute reviewer | P1 | T38-01 T38-02 T38-03 | Review · Benchmark worker, GPU, DuckDB and WASM paths on bounded workloads |
| 572 | [W02](572_W02.md) | Review | GIS reviewer | P1 | W02-01 W02-02 W02-03 | Review · accessibility / Resolve a noded graph, snapped POIs, origin population and seconds. Disable transit without a dated schedule |
| 573 | [W10](573_W10.md) | Review | AI reviewer | P1 | W10-01 W10-02 W10-03 D72 | Review · object_detection / Bind model and image digests, pixel transform, confidence, suppression and backend |
| 574 | [W11](574_W11.md) | Review | GIS reviewer | P1 | W11-01 W11-02 D73 | Review · voxcity_3d / Preserve height source, vertical datum, extrusion assumptions and LOD |
| 575 | [W12](575_W12.md) | Review | GIS reviewer | P1 | W12-01 W12-02 | Review · cityjson_loader / Preserve transform, hierarchy, unsupported geometry and units |
| 576 | [U05](576_U05.md) | Review | UX reviewer | P1 | U05-01 U05-02 D40 D41 D42 D43 | Review · Let novices and specialists share the same tool |
| 577 | [A02-01](577_A02-01.md) | Build | Methods | P1 | A01 U05 T19 T22 | Enforce minimum sample size |
| 578 | [A02-02](578_A02-02.md) | Build | Methods | P1 | A02-01 | Connect a recommendation to remedies |
| 579 | [D65](579_D65.md) | Design | Interaction designer | P1 | A02-02 D02 D05 | Replace internal metadata keys with recovery language |
| 580 | [U06](580_U06.md) | Review | UX reviewer | P1 | U06-01 U06-02 D44 D45 D46 D47 D48 | Review · Make maps understandable without relying on color or a mouse |
| 581 | [G10-01](581_G10-01.md) | Build | Cartography | P1 | G03 U06 | Verify classification endpoints |
| 582 | [G10-02](582_G10-02.md) | Build | Cartography | P1 | G10-01 | Preserve label priority |
| 583 | [G10-03](583_G10-03.md) | Build | Cartography | P1 | G10-02 | Round-trip a saved style |
| 584 | [D58](584_D58.md) | Design | Interaction designer | P1 | G10-03 D02 | Preview a class change without overwriting style |
| 585 | [D59](585_D59.md) | Design | Interaction designer | P1 | G10-03 D02 | Keep legends interpretable without hue |
| 586 | [U07](586_U07.md) | Review | IDE reviewer | P1 | U07-01 U07-02 D49 D50 | Review · Make project state and recovery explicit |
| 587 | [G04](587_G04.md) | Review | GIS reviewer | P1 | G04-01 G04-02 G04-03 D52 | Review · Support reversible digitizing and geometry edits |
| 588 | [G05-01](588_G05-01.md) | Build | GIS | P1 | G04 T17 | Locate invalid topology |
| 589 | [G05-02](589_G05-02.md) | Build | GIS | P1 | G05-01 | Preview repair impact |
| 590 | [G05-03](590_G05-03.md) | Build | GIS | P1 | G05-02 | Persist approved repair separately |
| 591 | [D53](591_D53.md) | Design | Interaction designer | P1 | G05-03 D02 | Turn topology findings into repair actions |
| 592 | [G05](592_G05.md) | Review | GIS reviewer | P1 | G05-01 G05-02 G05-03 D53 | Review · Repair topology without destroying the original |
| 593 | [G07](593_G07.md) | Review | GIS reviewer | P1 | G07-01 G07-02 G07-03 D55 | Review · Prevent silent record multiplication in joins |
| 594 | [A03-01](594_A03-01.md) | Build | Methods | P0 | G07 A01 T23 | Map roles and rate denominators |
| 595 | [A03-02](595_A03-02.md) | Build | Methods | P0 | A03-01 | Aggregate rates correctly |
| 596 | [A03-03](596_A03-03.md) | Build | Methods | P0 | A03-02 | Verify geographic crosswalk |
| 597 | [D66](597_D66.md) | Design | Interaction designer | P0 | A03-03 D02 | Make units and denominators visible at entry |
| 598 | [A03](598_A03.md) | Review | Methods reviewer | P0 | A03-01 A03-02 A03-03 D66 | Review · Prepare comparable indicators with explicit denominators |
| 599 | [W03-01](599_W03-01.md) | Build | Methods | P1 | T14 T17 T19 T21 A03 | Join measured exposure roles |
| 600 | [W03-02](600_W03-02.md) | Build | Methods | P1 | W03-01 | Check sign and weight behavior |
| 601 | [W04-01](601_W04-01.md) | Build | Methods | P1 | T17 T19 T23 A03 | Normalize a comparable population |
| 602 | [W04-02](602_W04-02.md) | Build | Methods | P1 | W04-01 | Verify composite ranks |
| 603 | [W09-01](603_W09-01.md) | Build | Statistics | P1 | T17 T19 T23 A03 | Bind project features for clustering |
| 604 | [W09-02](604_W09-02.md) | Build | Statistics | P1 | W09-01 | Check membership stability |
| 605 | [G08](605_G08.md) | Review | GIS reviewer | P1 | G08-01 G08-02 G08-03 D56 | Review · Make SQL and large-table queries auditable |
| 606 | [G09](606_G09.md) | Review | GIS reviewer | P1 | G09-01 G09-02 G09-03 D57 | Review · Qualify raster inspection and zonal summaries |
| 607 | [W01-01](607_W01-01.md) | Build | Analytics | P1 | T15 T17 T19 T21 G09 | Bind real criteria and normalize direction |
| 608 | [W01-02](608_W01-02.md) | Build | Analytics | P1 | W01-01 | Apply an actual constraint mask |
| 609 | [W01-03](609_W01-03.md) | Build | Analytics | P1 | W01-02 | Run and report genuine sensitivity |
| 610 | [W07-01](610_W07-01.md) | Build | GIS | P1 | T17 T19 T21 G09 | Align the two observations |
| 611 | [W07-02](611_W07-02.md) | Build | GIS | P1 | W07-01 | Measure valid transitions |
| 612 | [W07-03](612_W07-03.md) | Build | GIS | P1 | W07-02 | Keep validation independent |
| 613 | [W01](613_W01.md) | Review | Analytics reviewer | P1 | W01-01 W01-02 W01-03 | Review · site_suitability / Bind projected rasters or keyed units, enforce direction and true masks, store normalized weights |
| 614 | [W07](614_W07.md) | Review | GIS reviewer | P1 | W07-01 W07-02 W07-03 | Review · change_detection / Align observed T0 and T1 grids, dates, class codebook, valid mask and independent reference sample |
| 615 | [G10](615_G10.md) | Review | Cartography reviewer | P1 | G10-01 G10-02 G10-03 D58 D59 | Review · Build reproducible styles, labels and legends |
| 616 | [G11](616_G11.md) | Review | GIS reviewer | P1 | G11-01 G11-02 G11-03 D60 | Review · Make temporal comparisons honest |
| 617 | [G12](617_G12.md) | Review | GIS reviewer | P1 | G12-01 G12-02 G12-03 D61 | Review · Connect external layers and keep offline projects useful |
| 618 | [A02](618_A02.md) | Review | Methods reviewer | P1 | A02-01 A02-02 D65 | Review · Recommend methods from user intent and actual data |
| 619 | [A04-01](619_A04-01.md) | Build | Statistics | P0 | A02 A03 T28 Q02 | Build the eligible study cohort |
| 620 | [A04-02](620_A04-02.md) | Build | Statistics | P0 | A04-01 | Bind weights diagnostics |
| 621 | [A04-03](621_A04-03.md) | Build | Statistics | P0 | A04-02 | Expose results and replay metadata |
| 622 | [D67](622_D67.md) | Design | Interaction designer | P0 | A04-03 D02 D65 | Show inference status before significance |
| 623 | [A04](623_A04.md) | Review | Statistics reviewer | P0 | A04-01 A04-02 A04-03 D67 | Review · Expose a complete global spatial autocorrelation study |
| 624 | [W03](624_W03.md) | Review | Methods reviewer | P1 | W03-01 W03-02 | Review · vulnerability / Resolve hazard grid, exposure denominators, direction and capacity by keyed unit |
| 625 | [W04](625_W04.md) | Review | Methods reviewer | P1 | W04-01 W04-02 | Review · indicator_composite / Bind normalized observed indicators and freeze the comparison population |
| 626 | [W09](626_W09.md) | Review | Statistics reviewer | P1 | W09-01 W09-02 | Review · urban_morphology / Reuse its visible mode handling. Add a project table path with scale, standardization and seed |
| 627 | [T40-01](627_T40-01.md) | Build | UI | P2 | T03 T04 T37 | Characterize modal side effects |
| 628 | [T40-02](628_T40-02.md) | Build | UI | P2 | T40-01 | Extract import state |
| 629 | [T40-03](629_T40-03.md) | Build | UI | P2 | T40-02 | Extract shell commands |
| 630 | [W16-01](630_W16-01.md) | Build | Methods | P2 | T17 T19 | Check conservation and dimensions |
| 631 | [W16-02](631_W16-02.md) | Build | Methods | P2 | W16-01 | Report numerical sensitivity |
| 632 | [T40](632_T40.md) | Review | UI reviewer | P2 | T40-01 T40-02 T40-03 | Review · Extract one behavior at a time from MapExplorerModalRuntimeCore |
| 633 | [W16](633_W16.md) | Review | Methods reviewer | P2 | W16-01 W16-02 | Review · system_dynamics / Publish equations, stock units, time step and calibration status |

## Wave 4

| Order | Prompt | Type | Owner | Priority | Requires | Outcome |
|---|---|---|---|---|---|---|
| 634 | [T11-01](634_T11-01.md) | Build | Release | P0 | T07 T09 T10 | Require coverage before promotion |
| 635 | [T11-02](635_T11-02.md) | Build | Release | P0 | T11-01 | Bind the exact Pages artifact |
| 636 | [T11-03](636_T11-03.md) | Build | Release | P0 | T11-02 | Check cancellation and replay |
| 637 | [T41-01](637_T41-01.md) | Build | QA | P0 | W01 W02 W17 T28 T37 A04 | Prove actual file consumption |
| 638 | [T41-02](638_T41-02.md) | Build | QA | P0 | T41-01 | Parse saved artifacts |
| 639 | [T41-03](639_T41-03.md) | Build | QA | P0 | T41-02 | Exercise missing source recovery |
| 640 | [A05-01](640_A05-01.md) | Build | Statistics | P0 | A04 R03 T29 | Freeze alternative specifications |
| 641 | [A05-02](641_A05-02.md) | Build | Statistics | P0 | A05-01 | Compare signs and ranks |
| 642 | [D68](642_D68.md) | Design | Interaction designer | P0 | A05-02 D02 | Make sensitivity reversals conspicuous |
| 643 | [T11](643_T11.md) | Review | Release reviewer | P0 | T11-01 T11-02 T11-03 | Review · Make coverage and strict build prerequisites of promotion. Bind Pages to the tested artifact |
| 644 | [T41](644_T41.md) | Review | QA reviewer | P0 | T41-01 T41-02 T41-03 | Review · Expand browser journeys to parse outputs against independent values |
| 645 | [A05](645_A05.md) | Review | Statistics reviewer | P0 | A05-01 A05-02 D68 | Review · Make sensitivity to geography and assumptions visible |
| 646 | [T42-01](646_T42-01.md) | Verify | UX | P1 | T32 T40 W17 U06 U07 | Run keyboard-only task audits |
| 647 | [T42-02](647_T42-02.md) | Verify | UX | P1 | T42-01 | Perform assistive technology review |
| 648 | [T42-03](648_T42-03.md) | Verify | UX | P1 | T42-02 | Review the visual matrix |
| 649 | [D76](649_D76.md) | Design | Interaction designer | P1 | T42-03 D02 D03 D04 D05 D24 D26 D46 | Review the integrated visual system |
| 650 | [W05-01](650_W05-01.md) | Build | Methods | P1 | W04 W16 | Bind comparable scenario baselines |
| 651 | [W05-02](651_W05-02.md) | Build | Methods | P1 | W05-01 | Compare scenario deltas |
| 652 | [W08-01](652_W08-01.md) | Build | Statistics | P1 | T29 T37 G11 | Validate temporal ordering |
| 653 | [W08-02](653_W08-02.md) | Build | Statistics | P1 | W08-01 | Test emerging hotspot classification |
| 654 | [W13-01](654_W13-01.md) | Build | GIS | P1 | W11 W12 | Verify the solar clock |
| 655 | [W13-02](655_W13-02.md) | Build | GIS | P1 | W13-01 | Check shadow geometry |
| 656 | [W13-03](656_W13-03.md) | Build | GIS | P1 | W13-02 | Measure exposure convergence |
| 657 | [D74](657_D74.md) | Design | Interaction designer | P1 | W13-03 D02 | Separate instant shadow from accumulated exposure |
| 658 | [W14-01](658_W14-01.md) | Build | GIS | P1 | W02 | Prepare eligible sites and impedance |
| 659 | [W14-02](659_W14-02.md) | Build | GIS | P1 | W14-01 | Prove solver status |
| 660 | [W14-03](660_W14-03.md) | Build | GIS | P1 | W14-02 | Export assignments |
| 661 | [W15-01](661_W15-01.md) | Build | Methods | P1 | W07 G09 | Freeze growth masks and calibration |
| 662 | [W15-02](662_W15-02.md) | Build | Methods | P1 | W15-01 | Evaluate spatial allocation |
| 663 | [W15-03](663_W15-03.md) | Build | Methods | P1 | W15-02 | Expose stochastic uncertainty |
| 664 | [G13-01](664_G13-01.md) | Build | GIS | P1 | G06 G07 G08 T17 | Validate the typed model graph |
| 665 | [G13-02](665_G13-02.md) | Build | GIS | P1 | G13-01 | Replay a three-stage model |
| 666 | [G13-03](666_G13-03.md) | Build | GIS | P1 | G13-02 | Invalidate only affected descendants |
| 667 | [D62](667_D62.md) | Design | Interaction designer | P1 | G13-03 D02 | Make model dependencies readable |
| 668 | [G14-01](668_G14-01.md) | Build | Cartography | P1 | G10 G11 T18 W17 | Freeze atlas page inputs |
| 669 | [G14-02](669_G14-02.md) | Build | Cartography | P1 | G14-01 | Check printed layout |
| 670 | [G14-03](670_G14-03.md) | Build | Cartography | P1 | G14-02 | Reconcile the accessible companion |
| 671 | [D63](671_D63.md) | Design | Interaction designer | P1 | G14-03 D02 | Design a reviewable print sheet |
| 672 | [D64](672_D64.md) | Design | Interaction designer | P1 | G14-03 D02 D63 | Preserve scientific captions in figure export |
| 673 | [A07-01](673_A07-01.md) | Build | Analytics | P1 | T36 A04 G03 W17 | Bind widgets to one evidence version |
| 674 | [A07-02](674_A07-02.md) | Build | Analytics | P1 | A07-01 | Synchronize brushed selection |
| 675 | [D70](675_D70.md) | Design | Interaction designer | P1 | A07-02 D02 | Clarify linked chart filters |
| 676 | [A08-01](676_A08-01.md) | Build | IDE | P1 | T32 A04 U07 W17 | Generate an inspectable recipe |
| 677 | [A08-02](677_A08-02.md) | Build | IDE | P1 | A08-01 | Replay outside the original session |
| 678 | [A08-03](678_A08-03.md) | Build | IDE | P1 | A08-02 | Verify the return bridge |
| 679 | [D71](679_D71.md) | Design | Interaction designer | P1 | A08-03 D02 | Preview a reproducible handoff |
| 680 | [T42](680_T42.md) | Review | UX reviewer | P1 | T42-01 T42-02 T42-03 D76 | Review · Complete manual accessibility and visual checks for all three surfaces |
| 681 | [W05](681_W05.md) | Review | Methods reviewer | P1 | W05-01 W05-02 | Review · scenario_comparison / Store baseline version, common units, response assumptions and scenario differences |
| 682 | [W08](682_W08.md) | Review | Statistics reviewer | P1 | W08-01 W08-02 | Review · emerging_hot_spot / Freeze polygon IDs, adjacency, ordered time bins and multiplicity policy |
| 683 | [W13](683_W13.md) | Review | GIS reviewer | P1 | W13-01 W13-02 W13-03 D74 | Review · sunlight_sim / Freeze date, time zone, sun model, terrain assumptions and sampling step |
| 684 | [W14](684_W14.md) | Review | GIS reviewer | P1 | W14-01 W14-02 W14-03 | Review · facility_optimisation / Bind demand, eligible locations, network costs, capacity and solver status |
| 685 | [W15](685_W15.md) | Review | Methods reviewer | P1 | W15-01 W15-02 W15-03 | Review · urban_growth_ca / Bind observed dates, transition constraints, seeds and independent holdout |
| 686 | [G13](686_G13.md) | Review | GIS reviewer | P1 | G13-01 G13-02 G13-03 D62 | Review · Turn recurring operations into replayable models |
| 687 | [G14](687_G14.md) | Review | Cartography reviewer | P1 | G14-01 G14-02 G14-03 D63 D64 | Review · Export maps and atlas pages fit for review |
| 688 | [A07](688_A07.md) | Review | Analytics reviewer | P1 | A07-01 A07-02 D70 | Review · Link a dashboard to evidence and the map |
| 689 | [A08](689_A08.md) | Review | IDE reviewer | P1 | A08-01 A08-02 A08-03 D71 | Review · Recreate a run from the IDE and hand results back safely |
| 690 | [Q04-01](690_Q04-01.md) | Verify | Research | P0 | R03 A05 A08 G06 G09 T41 | Align comparison units |
| 691 | [Q04-02](691_Q04-02.md) | Verify | Research | P0 | Q04-01 | Reconcile numerical differences |
| 692 | [Q04-03](692_Q04-03.md) | Verify | Research | P0 | Q04-02 | Trace exported values |
| 693 | [Q04](693_Q04.md) | Review | Research reviewer | P0 | Q04-01 Q04-02 Q04-03 | Review · Compare the same spatial question across independent implementations |
| 694 | [T39-01](694_T39-01.md) | Build | UI | P2 | T38 T40 | Establish a loading trace |
| 695 | [T39-02](695_T39-02.md) | Build | UI | P2 | T39-01 | Split one expensive dependency |
| 696 | [T39](696_T39.md) | Review | UI reviewer | P2 | T39-01 T39-02 | Review · Reduce initial and map loading costs through measured import changes |

## Wave 5

| Order | Prompt | Type | Owner | Priority | Requires | Outcome |
|---|---|---|---|---|---|---|
| 697 | [R04-01](697_R04-01.md) | Verify | Research | P0 | R03 T17 T19 T23 T29 T41 Q04 | Execute locked comparisons |
| 698 | [R04-02](698_R04-02.md) | Verify | Research | P0 | R04-01 | Quantify uncertainty |
| 699 | [R04-03](699_R04-03.md) | Verify | Research | P0 | R04-02 | Stress the claim boundary |
| 700 | [R04](700_R04.md) | Review | Research reviewer | P0 | R04-01 R04-02 R04-03 | Review · Methods lead evaluates the frozen build and reports uncertainty |
| 701 | [T12-01](701_T12-01.md) | Build | Governance | P1 | T11 T13 T42 T44 Q01 | Correct local startup instructions |
| 702 | [T12-02](702_T12-02.md) | Build | Governance | P1 | T12-01 | Update product claims |
| 703 | [W06-01](703_W06-01.md) | Build | Methods | P1 | W14 T19 T17 G07 | Consume actual assignment rows |
| 704 | [W06-02](704_W06-02.md) | Build | Methods | P1 | W06-01 | Validate the equity measure |
| 705 | [W06-03](705_W06-03.md) | Build | Methods | P1 | W06-02 | Protect small groups |
| 706 | [Q03-01](706_Q03-01.md) | Verify | UX | P1 | U01 U05 U06 U07 U08 A02 A07 G14 T42 | Pilot the moderation script |
| 707 | [Q03-02](707_Q03-02.md) | Verify | UX | P1 | Q03-01 | Observe representative operators |
| 708 | [Q03-03](708_Q03-03.md) | Verify | UX | P1 | Q03-02 | Judge and retest usability |
| 709 | [W06](709_W06.md) | Review | Methods reviewer | P1 | W06-01 W06-02 W06-03 | Review · equity_audit / Join real facility assignments and group denominators by stable IDs. State weighting and suppression rules |
| 710 | [A06-01](710_A06-01.md) | Build | Analytics | P1 | W06 W14 W02 A03 | Connect network service to equity denominators |
| 711 | [A06-02](711_A06-02.md) | Build | Analytics | P1 | A06-01 | Verify privacy in linked views |
| 712 | [D69](712_D69.md) | Design | Interaction designer | P1 | A06-02 D02 | Protect suppressed groups in comparison views |
| 713 | [T12](713_T12.md) | Review | Governance reviewer | P1 | T12-01 T12-02 | Review · Align README, onboarding, capability matrix and RC notes with actual scripts and evidence |
| 714 | [A06](714_A06.md) | Review | Analytics reviewer | P1 | A06-01 A06-02 D69 | Review · Compare equity and service access responsibly |
| 715 | [Q03](715_Q03.md) | Review | UX reviewer | P1 | Q03-01 Q03-02 Q03-03 | Review · Test whether real users can complete the core journeys |
| 716 | [Q05-01](716_Q05-01.md) | Verify | QA | P0 | Q03 G05 G12 G13 G14 A06 A07 A08 T39 T41 T42 T43 T44 | Interrupt a live project operation |
| 717 | [Q05-02](717_Q05-02.md) | Verify | QA | P0 | Q05-01 | Exercise unavailable services |
| 718 | [Q05-03](718_Q05-03.md) | Verify | QA | P0 | Q05-02 | Recover a failed save |
| 719 | [Q05](719_Q05.md) | Review | QA reviewer | P0 | Q05-01 Q05-02 Q05-03 | Review · Test the integrated product under adverse conditions |

## Wave 6

| Order | Prompt | Type | Owner | Priority | Requires | Outcome |
|---|---|---|---|---|---|---|
| 720 | [T45-01](720_T45-01.md) | Verify | Release | P0 | T11 T12 T18 T34 T36 T39 T41 T42 T43 T44 W03 W05 W06 W08 W09 W10 W13 W15 R04 Q05 | Rehearse clean release validation |
| 721 | [T45-02](721_T45-02.md) | Verify | Release | P0 | T45-01 | Verify candidate identity |
| 722 | [T45-03](722_T45-03.md) | Verify | Release | P0 | T45-02 | Rehearse restoration |
| 723 | [T45](723_T45.md) | Review | Release reviewer | P0 | T45-01 T45-02 T45-03 | Review · Execute release rehearsal, rollback and reproducibility handoff |
| 724 | [R05-01](724_R05-01.md) | Verify | Research | P0 | R04 T18 W17 T45 | Rebuild in a fresh environment |
| 725 | [R05-02](725_R05-02.md) | Verify | Research | P0 | R05-01 | Regenerate a selected result |
| 726 | [R05-03](726_R05-03.md) | Verify | Research | P0 | R05-02 | Record the independent verdict |
| 727 | [R05](727_R05.md) | Review | Research reviewer | P0 | R05-01 R05-02 R05-03 | Review · Independent reproducer rebuilds the selected findings in a fresh environment |
| 728 | [Q06-01](728_Q06-01.md) | Verify | Research | P0 | R05 Q04 Q05 T13 | Audit the claim-to-artifact chain |
| 729 | [Q06-02](729_Q06-02.md) | Verify | Research | P0 | Q06-01 | Prepare an anonymous review copy |
| 730 | [Q06-03](730_Q06-03.md) | Verify | Research | P0 | Q06-02 | Issue separate decision records |
| 731 | [Q06](731_Q06.md) | Review | Research reviewer | P0 | Q06-01 Q06-02 Q06-03 | Review · Assemble a submission and product decision packet |
