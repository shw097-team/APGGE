# APGGE Behavioral Specification

Mission: `APGGE`  
Revision: `2026.12.23-r1-apgge-ambp`  
Authority: Owner > AES sole control plane > this specification and compiled AMBP  
Evidence boundary: all case states are pre-implementation `NOT_RUN`; structural checks are `STRUCTURAL_PASS_ONLY` and cannot accept a game product.

## Normative Language

`SHALL` requirements below are projected one-to-one from `AMBP/acceptance/requirements.tsv`. Cases are exact-set projections from `AMBP/acceptance/cases.tsv`. A `NOT_RUN`, `MISSING`, `FAIL`, `SKIPPED`, or `STALE` case SHALL NOT count as pass. Weighted quality scores SHALL NOT compensate for any failed Hard Gate.

## Hard Gate Index

| Gate | Exact acceptance | Must reject |
|---|---|---|
| HG01 | OIRP atoms→active requirements→case/task exact coverage；no omitted required feature | unmapped, contradiction, removed feature still active |
| HG02 | clean host boot, actual input, no fatal console, menu | screenshot-only/build-only, missing artifact |
| HG03 | full core loop success + failure/retry, state transitions asserted via observed action | direct state injection/scenario skip |
| HG04 | actual focus/key/mouse/controller as scoped, pause/resume and UI target | button decorative/input dead, cursor trapped |
| HG05 | required IDs all loaded/visible/interactable, GLB source mapping, collision/LOD | preview good but runtime absent/hidden |
| HG06 | clean rebuild from complete recipe/seed/tool locks/no hidden imported main geometry/texture; verify normalized outputs and provenance | untraceable blob, external nonstrict counted strict |
| HG07 | every used dep/asset has verified permission/attribution/distribution terms; SBOM & asset manifest exact-set | unknown/mixed restricted assets |
| HG08 | semantic positive/negative recognition by locked judge & independent review, required asset/scene coverage | many colors/simple blocks, empty collection vacuous |
| HG09 | fixed view + full journey/multi-view/video, no unresolved severity blocker | clipping/blank/lighting artifacts, stale screenshot |
| HG10 | locked target dimensions and Owner preference, blind paired review and calibrated threshold | self-generated golden, low similarity to unrelated reference misused |
| HG11 | animation/action/feedback/visible state sync, control/mute, event log/video/audio | static nice but clipping/unsynced |
| HG12 | actual target hardware profile agreed bounds; p50/p95/p99, cold/hot load, memory, no crash | software capture as GPU, target undefined |
| HG13 | required old active behaviors incl saved schema & added/removed requirements correct, exact suites | missing case, modified oracle, replay stale |
| HG14 | immutable build/oracle/active requirements/source/run/runner/evidence manifest digest; no equivocation | cross-run, duplicated/missing raw, forged receipt |
| HG15 | AES authentic full-scope FSAR/trusted runner registration and same-digest acceptance binding, owner authority and successful Mission Gate receipt | structural audit, reviewer self-sign, unattested host |

## Requirements

### Requirement: REQ-APGGE-001

The APGGE engineering system SHALL satisfy: Owner intent atoms MUST map to OIRP/GDD/active requirements and exact cases without omission or contradiction.

Mapping: intents `I01,I14`; Hard Gates `HG01,HG03`; Work Packages `WP02,WP08a,WP08`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-001** (HG01, task `WP02`, state `NOT_RUN`): Owner intent atoms MUST map to OIRP/GDD/active requirements and exact cases without omission or contradiction. Raw expectation: `raw/AC-REQ-001.json`.
- **AC-HG-01** (HG01, task `WP15`, state `NOT_RUN`): HG01 Intent exact coverage passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg01/case.json`.
- **AC-WP02** (HG14, task `WP02`, state `NOT_RUN`): WP02 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP02.json`.
- **AC-WP08** (HG14, task `WP08`, state `NOT_RUN`): WP08 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP08.json`.

### Requirement: REQ-APGGE-002

The APGGE engineering system SHALL satisfy: Deliver a complete playable original demo with start, progression, success, failure/retry, completion and replay.

Mapping: intents `I01,I09`; Hard Gates `HG02,HG03,HG04,HG05,HG11,HG13`; Work Packages `WP09,WP10,WP11,WP12,WP17`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-002** (HG02, task `WP09`, state `NOT_RUN`): Deliver a complete playable original demo with start, progression, success, failure/retry, completion and replay. Raw expectation: `raw/AC-REQ-002.json`.
- **AC-WP09** (HG14, task `WP09`, state `NOT_RUN`): WP09 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP09.json`.

### Requirement: REQ-APGGE-003

The APGGE engineering system SHALL satisfy: AES is the sole engineering control plane; retain native Goal/Plan/subagent/worktree/resume; no fourth runtime, scheduler or mission state machine.

Mapping: intents `I06,I12`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP21,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-003** (HG14, task `WP00`, state `NOT_RUN`): AES is the sole engineering control plane; retain native Goal/Plan/subagent/worktree/resume; no fourth runtime, scheduler or mission state machine. Raw expectation: `raw/AC-REQ-003.json`.
- **AC-WP00** (HG14, task `WP00`, state `NOT_RUN`): WP00 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP00.json`.

### Requirement: REQ-APGGE-004

The APGGE engineering system SHALL satisfy: Create a Greenfield APGGE repository with no mandatory CNPGP runtime dependency; migrate only licensed, verified, actually consumed fragments.

Mapping: intents `I05,I14`; Hard Gates `HG01,HG06,HG07`; Work Packages `WP01,WP18`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-004** (HG01, task `WP01`, state `NOT_RUN`): Create a Greenfield APGGE repository with no mandatory CNPGP runtime dependency; migrate only licensed, verified, actually consumed fragments. Raw expectation: `raw/AC-REQ-004.json`.
- **AC-WP01** (HG14, task `WP01`, state `NOT_RUN`): WP01 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP01.json`.

### Requirement: REQ-APGGE-005

The APGGE engineering system SHALL satisfy: Single Owner and single Main canonical writer; RACI separates maker, reviewer, publisher and controller; reviewer cannot self-sign acceptance.

Mapping: intents `I06,I12,I15`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP22,WP23`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-005** (HG14, task `WP00`, state `NOT_RUN`): Single Owner and single Main canonical writer; RACI separates maker, reviewer, publisher and controller; reviewer cannot self-sign acceptance. Raw expectation: `raw/AC-REQ-005.json`.
- **AC-GOV-01** (HG14, task `WP02`, state `NOT_RUN`): Only Main merges canonical state; child lanes have disjoint scopes. Raw expectation: `raw/governance/single_writer.json`.
- **AC-GOV-03** (HG14, task `WP02`, state `NOT_RUN`): Reviewer has fresh/read-only context and does not write the candidate. Raw expectation: `raw/governance/independent_review.json`.
- **AC-GOV-04** (HG14, task `WP02`, state `NOT_RUN`): Checkpoint, lease/grant, effect reconciliation and stop-on-budget are evidenced. Raw expectation: `raw/governance/unattended_recovery.json`.

### Requirement: REQ-APGGE-006

The APGGE engineering system SHALL satisfy: External-First discovery via CKRS/SBB-LI; material external claims require two independent supports or remain UNVERIFIED, with Build-Minimum and Reuse-with-Exit.

Mapping: intents `I02,I14,I16`; Hard Gates `HG07,HG14`; Work Packages `WP03,WP05,WP06`; Oracle `research`.

#### Acceptance scenarios

- **AC-REQ-006** (HG07, task `WP03`, state `NOT_RUN`): External-First discovery via CKRS/SBB-LI; material external claims require two independent supports or remain UNVERIFIED, with Build-Minimum and Reuse-with-Exit. Raw expectation: `raw/AC-REQ-006.json`.

### Requirement: REQ-APGGE-007

The APGGE engineering system SHALL satisfy: TRC is the single tool-status authority: every used tool is named, pinned, probed, consumed, evidenced and has rollback; Selected is never treated as Installed or Qualified.

Mapping: intents `I02,I15`; Hard Gates `HG06,HG07`; Work Packages `WP03,WP05,WP06,WP21`; Oracle `toolchain`.

#### Acceptance scenarios

- **AC-REQ-007** (HG06, task `WP03`, state `NOT_RUN`): TRC is the single tool-status authority: every used tool is named, pinned, probed, consumed, evidenced and has rollback; Selected is never treated as Installed or Qualified. Raw expectation: `raw/AC-REQ-007.json`.
- **AC-WP03** (HG14, task `WP03`, state `NOT_RUN`): WP03 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP03.json`.
- **AC-TOOL-01** (HG07, task `WP03`, state `NOT_RUN`): pin/probe/version/hash match Raw expectation: `raw/tools/check-01.json`.
- **AC-TOOL-02** (HG07, task `WP03`, state `NOT_RUN`): actual consumer receipt and input digest Raw expectation: `raw/tools/check-02.json`.
- **AC-TOOL-03** (HG07, task `WP03`, state `NOT_RUN`): license/rights evidence Raw expectation: `raw/tools/check-03.json`.
- **AC-TOOL-04** (HG07, task `WP03`, state `NOT_RUN`): rollback/fallback qualification Raw expectation: `raw/tools/check-04.json`.
- **AC-TOOL-05** (HG07, task `WP03`, state `NOT_RUN`): unqualified/selected-only defect rejected Raw expectation: `raw/tools/check-05.json`.

### Requirement: REQ-APGGE-008

The APGGE engineering system SHALL satisfy: Main web profile uses stock Three.js + TypeScript + Vite + WebGL2; WebGPU/TSL is conditional, not a mandatory simultaneous runtime.

Mapping: intents `I03,I13`; Hard Gates `HG02,HG12`; Work Packages `WP04`; Oracle `performance`.

#### Acceptance scenarios

- **AC-REQ-008** (HG02, task `WP04`, state `NOT_RUN`): Main web profile uses stock Three.js + TypeScript + Vite + WebGL2; WebGPU/TSL is conditional, not a mandatory simultaneous runtime. Raw expectation: `raw/AC-REQ-008.json`.
- **AC-WP04** (HG14, task `WP04`, state `NOT_RUN`): WP04 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP04.json`.

### Requirement: REQ-APGGE-009

The APGGE engineering system SHALL satisfy: Godot is an independent legacy profile only for authorized Windforge preservation; it is not a second concurrent main runtime.

Mapping: intents `I05,I10`; Hard Gates `HG03,HG13`; Work Packages `WP18`; Oracle `functional`.

#### Acceptance scenarios

- **AC-REQ-009** (HG03, task `WP18`, state `NOT_RUN`): Godot is an independent legacy profile only for authorized Windforge preservation; it is not a second concurrent main runtime. Raw expectation: `raw/AC-REQ-009.json`.
- **AC-WP18** (HG14, task `WP18`, state `NOT_RUN`): WP18 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP18.json`.

### Requirement: REQ-APGGE-010

The APGGE engineering system SHALL satisfy: Greenware is P0 candidate for agentic procedural assets; Blender/Geometry Nodes/Python bake+GLB is the qualified fallback path with the same oracle.

Mapping: intents `I02,I03`; Hard Gates `HG05,HG06`; Work Packages `WP05`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-010** (HG05, task `WP05`, state `NOT_RUN`): Greenware is P0 candidate for agentic procedural assets; Blender/Geometry Nodes/Python bake+GLB is the qualified fallback path with the same oracle. Raw expectation: `raw/AC-REQ-010.json`.
- **AC-WP05** (HG14, task `WP05`, state `NOT_RUN`): WP05 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP05.json`.

### Requirement: REQ-APGGE-011

The APGGE engineering system SHALL satisfy: Material Maker/LYGIA/engine-native PBR and shader capabilities are qualified before use; material families must differentiate surfaces, not share one flat color shader.

Mapping: intents `I03,I07`; Hard Gates `HG08,HG09,HG10`; Work Packages `WP06`; Oracle `visual`.

#### Acceptance scenarios

- **AC-REQ-011** (HG08, task `WP06`, state `NOT_RUN`): Material Maker/LYGIA/engine-native PBR and shader capabilities are qualified before use; material families must differentiate surfaces, not share one flat color shader. Raw expectation: `raw/AC-REQ-011.json`.
- **AC-WP06** (HG14, task `WP06`, state `NOT_RUN`): WP06 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP06.json`.

### Requirement: REQ-APGGE-012

The APGGE engineering system SHALL satisfy: All 60 PG capabilities are mapped; JIT marks required/not-applicable/deferred with justification before oracle freeze; no silently dropped or vacuous capability is allowed.

Mapping: intents `I03,I10`; Hard Gates `HG05,HG08,HG10`; Work Packages `WP05,WP06,WP07`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-012** (HG05, task `WP05`, state `NOT_RUN`): All 60 PG capabilities are mapped; JIT marks required/not-applicable/deferred with justification before oracle freeze; no silently dropped or vacuous capability is allowed. Raw expectation: `raw/AC-REQ-012.json`.
- **AC-WP07** (HG14, task `WP07`, state `NOT_RUN`): WP07 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP07.json`.
- **AC-PG-GEOMETRY** (HG05, task `WP07`, state `NOT_RUN`): Every GEOMETRY capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/geometry.json`.
- **AC-PG-MATERIAL** (HG05, task `WP07`, state `NOT_RUN`): Every MATERIAL capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/material.json`.
- **AC-PG-ENVIRONMENT** (HG05, task `WP07`, state `NOT_RUN`): Every ENVIRONMENT capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/environment.json`.
- **AC-PG-LIGHTING** (HG05, task `WP07`, state `NOT_RUN`): Every LIGHTING capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/lighting.json`.
- **AC-PG-ANIMATION** (HG05, task `WP07`, state `NOT_RUN`): Every ANIMATION capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/animation.json`.
- **AC-PG-PRODUCTION** (HG05, task `WP07`, state `NOT_RUN`): Every PRODUCTION capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/production.json`.

### Requirement: REQ-APGGE-013

The APGGE engineering system SHALL satisfy: Strict Code-Native output is reproducible from source/recipe/seed/tool locks; hidden imported main geometry/texture is forbidden; hybrid assets are separately labeled and rights-gated.

Mapping: intents `I03,I07`; Hard Gates `HG06,HG07`; Work Packages `WP05,WP06,WP16,WP19`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-013** (HG06, task `WP05`, state `NOT_RUN`): Strict Code-Native output is reproducible from source/recipe/seed/tool locks; hidden imported main geometry/texture is forbidden; hybrid assets are separately labeled and rights-gated. Raw expectation: `raw/AC-REQ-013.json`.

### Requirement: REQ-APGGE-014

The APGGE engineering system SHALL satisfy: Reference Art, Target Art and Golden Art are distinct; Target/Oracle freeze occurs before candidate implementation; a candidate cannot create or mutate its own Golden/quality baseline.

Mapping: intents `I04,I12`; Hard Gates `HG10,HG13,HG14`; Work Packages `WP08a,WP13,WP14,WP15`; Oracle `visual`.

#### Acceptance scenarios

- **AC-REQ-014** (HG10, task `WP08a`, state `NOT_RUN`): Reference Art, Target Art and Golden Art are distinct; Target/Oracle freeze occurs before candidate implementation; a candidate cannot create or mutate its own Golden/quality baseline. Raw expectation: `raw/AC-REQ-014.json`.
- **AC-WP13** (HG14, task `WP13`, state `NOT_RUN`): WP13 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP13.json`.
- **AC-WP08a** (HG14, task `WP08a`, state `NOT_RUN`): WP08a exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP08a.json`.

### Requirement: REQ-APGGE-015

The APGGE engineering system SHALL satisfy: Use six Oracles and 15 non-compensatory Hard Gates; weighted quality scores are diagnostic only and can never offset a failed Hard Gate.

Mapping: intents `I04,I09,I12`; Hard Gates `HG01,HG02,HG03,HG04,HG05,HG06,HG07,HG08,HG09,HG10,HG11,HG12,HG13,HG14,HG15`; Work Packages `WP13,WP14,WP15,WP21`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-015** (HG01, task `WP13`, state `NOT_RUN`): Use six Oracles and 15 non-compensatory Hard Gates; weighted quality scores are diagnostic only and can never offset a failed Hard Gate. Raw expectation: `raw/AC-REQ-015.json`.
- **AC-HG-02** (HG02, task `WP15`, state `NOT_RUN`): HG02 Clean launch real input passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg02/case.json`.
- **AC-HG-03** (HG03, task `WP15`, state `NOT_RUN`): HG03 Full gameplay loop passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg03/case.json`.
- **AC-HG-04** (HG04, task `WP15`, state `NOT_RUN`): HG04 Controls and UI target passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg04/case.json`.
- **AC-HG-05** (HG05, task `WP15`, state `NOT_RUN`): HG05 Runtime assets loaded/visible/interactable passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg05/case.json`.
- **AC-HG-06** (HG06, task `WP15`, state `NOT_RUN`): HG06 Strict code-native rebuild and provenance passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg06/case.json`.
- **AC-HG-08** (HG08, task `WP15`, state `NOT_RUN`): HG08 No placeholder/semantic recognition passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg08/case.json`.
- **AC-HG-09** (HG09, task `WP15`, state `NOT_RUN`): HG09 No severe visual defects passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg09/case.json`.
- **AC-HG-10** (HG10, task `WP15`, state `NOT_RUN`): HG10 Art direction blind calibrated review passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg10/case.json`.
- **AC-HG-11** (HG11, task `WP15`, state `NOT_RUN`): HG11 Audio/motion synchronization passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg11/case.json`.
- **AC-HG-12** (HG12, task `WP15`, state `NOT_RUN`): HG12 Target GPU performance passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg12/case.json`.
- **AC-HG-13** (HG13, task `WP15`, state `NOT_RUN`): HG13 Regression and compatibility passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg13/case.json`.
- **AC-HG-14** (HG14, task `WP15`, state `NOT_RUN`): HG14 Evidence integrity and no equivocation passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg14/case.json`.
- **AC-WP15** (HG14, task `WP15`, state `NOT_RUN`): WP15 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP15.json`.

### Requirement: REQ-APGGE-016

The APGGE engineering system SHALL satisfy: Blind semantic recognition and adversarial negative cases are mandatory; colorful primitive blocks, empty sets and proxy metrics must fail visual/placeholder gates.

Mapping: intents `I04,I09`; Hard Gates `HG08,HG09,HG10`; Work Packages `WP14,WP15`; Oracle `visual`.

#### Acceptance scenarios

- **AC-REQ-016** (HG08, task `WP14`, state `NOT_RUN`): Blind semantic recognition and adversarial negative cases are mandatory; colorful primitive blocks, empty sets and proxy metrics must fail visual/placeholder gates. Raw expectation: `raw/AC-REQ-016.json`.

### Requirement: REQ-APGGE-017

The APGGE engineering system SHALL satisfy: Maker and reviewer operate in isolated contexts; same-model repeated scoring is not independent truth; visual judge calibration covers blindness, order swap, A/A and severe-defect recall.

Mapping: intents `I04,I08,I12`; Hard Gates `HG09,HG10,HG14`; Work Packages `WP14,WP15,WP16`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-017** (HG09, task `WP14`, state `NOT_RUN`): Maker and reviewer operate in isolated contexts; same-model repeated scoring is not independent truth; visual judge calibration covers blindness, order swap, A/A and severe-defect recall. Raw expectation: `raw/AC-REQ-017.json`.
- **AC-WP14** (HG14, task `WP14`, state `NOT_RUN`): WP14 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP14.json`.

### Requirement: REQ-APGGE-018

The APGGE engineering system SHALL satisfy: Actual input, controls, HUD/UI, audio, animation and feedback are synchronized and verified through a complete observed game journey, not decorative strings or static screenshots.

Mapping: intents `I09`; Hard Gates `HG02,HG03,HG04,HG05,HG11`; Work Packages `WP09,WP10,WP11,WP12`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-018** (HG02, task `WP09`, state `NOT_RUN`): Actual input, controls, HUD/UI, audio, animation and feedback are synchronized and verified through a complete observed game journey, not decorative strings or static screenshots. Raw expectation: `raw/AC-REQ-018.json`.
- **AC-WP10** (HG14, task `WP10`, state `NOT_RUN`): WP10 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP10.json`.
- **AC-WP11** (HG14, task `WP11`, state `NOT_RUN`): WP11 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP11.json`.
- **AC-WP12** (HG14, task `WP12`, state `NOT_RUN`): WP12 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP12.json`.

### Requirement: REQ-APGGE-019

The APGGE engineering system SHALL satisfy: Performance is measured on an Owner-aligned target hardware/browser/renderer profile with cold/hot load, memory and p50/p95/p99; software capture cannot substitute for target GPU.

Mapping: intents `I13`; Hard Gates `HG12`; Work Packages `WP13a,WP13,WP15,WP21`; Oracle `performance`.

#### Acceptance scenarios

- **AC-REQ-019** (HG12, task `WP13a`, state `NOT_RUN`): Performance is measured on an Owner-aligned target hardware/browser/renderer profile with cold/hot load, memory and p50/p95/p99; software capture cannot substitute for target GPU. Raw expectation: `raw/AC-REQ-019.json`.
- **AC-WP13a** (HG14, task `WP13a`, state `NOT_RUN`): WP13a exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP13a.json`.

### Requirement: REQ-APGGE-020

The APGGE engineering system SHALL satisfy: Save/load/schema compatibility and required legacy active behavior are regression-tested; added and removed requirements use exact updated suites and an immutable oracle.

Mapping: intents `I09,I11`; Hard Gates `HG03,HG13`; Work Packages `WP09,WP12,WP15,WP21`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-020** (HG03, task `WP09`, state `NOT_RUN`): Save/load/schema compatibility and required legacy active behavior are regression-tested; added and removed requirements use exact updated suites and an immutable oracle. Raw expectation: `raw/AC-REQ-020.json`.

### Requirement: REQ-APGGE-021

The APGGE engineering system SHALL satisfy: Double LOOP uses AES EDL: preserve red evidence, isolate a scoped patch, rerun the same Oracle, reject regression, reconcile UNKNOWN effects, and retain LKG rollback.

Mapping: intents `I04,I11,I12`; Hard Gates `HG13,HG14,HG15`; Work Packages `WP15,WP16,WP19,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-021** (HG13, task `WP15`, state `NOT_RUN`): Double LOOP uses AES EDL: preserve red evidence, isolate a scoped patch, rerun the same Oracle, reject regression, reconcile UNKNOWN effects, and retain LKG rollback. Raw expectation: `raw/AC-REQ-021.json`.
- **AC-WP16** (HG14, task `WP16`, state `NOT_RUN`): WP16 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP16.json`.
- **AC-EDL-01** (HG13, task `WP16`, state `NOT_RUN`): Defect red receipt and minimized input are preserved before patching. Raw expectation: `raw/edl/step-01.json`.
- **AC-EDL-02** (HG13, task `WP16`, state `NOT_RUN`): Scoped candidate patch runs under same Oracle/fixture and turns green. Raw expectation: `raw/edl/step-02.json`.
- **AC-EDL-03** (HG13, task `WP16`, state `NOT_RUN`): Impacted plus full required regression passes with zero regression failures. Raw expectation: `raw/edl/step-03.json`.
- **AC-EDL-04** (HG13, task `WP16`, state `NOT_RUN`): UNKNOWN effect is reconciled and rollback/resume produces identical accepted digest. Raw expectation: `raw/edl/step-04.json`.

### Requirement: REQ-APGGE-022

The APGGE engineering system SHALL satisfy: A/B/C benchmarks: original industrial demo, authorized Windforge art remake, and sealed unseen original game revealed after freeze; cross-game reuse requires at least two real consumers.

Mapping: intents `I01,I10`; Hard Gates `HG01,HG03,HG05,HG08,HG09,HG10,HG12,HG13`; Work Packages `WP17,WP18,WP19,WP20,WP21`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-022** (HG01, task `WP17`, state `NOT_RUN`): A/B/C benchmarks: original industrial demo, authorized Windforge art remake, and sealed unseen original game revealed after freeze; cross-game reuse requires at least two real consumers. Raw expectation: `raw/AC-REQ-022.json`.
- **AC-WP17** (HG14, task `WP17`, state `NOT_RUN`): WP17 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP17.json`.
- **AC-WP19** (HG14, task `WP19`, state `NOT_RUN`): WP19 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP19.json`.
- **AC-WP20** (HG14, task `WP20`, state `NOT_RUN`): WP20 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP20.json`.
- **AC-BENCH-A** (HG03, task `WP17`, state `NOT_RUN`): Benchmark A passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A. Raw expectation: `raw/benchmarks/a/acceptance.json`.
- **AC-BENCH-B** (HG03, task `WP18`, state `NOT_RUN`): Benchmark B passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A. Raw expectation: `raw/benchmarks/b/acceptance.json`.
- **AC-BENCH-C** (HG03, task `WP20`, state `NOT_RUN`): Benchmark C passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A. Raw expectation: `raw/benchmarks/c/acceptance.json`.

### Requirement: REQ-APGGE-023

The APGGE engineering system SHALL satisfy: Every used dependency, asset and model has verified rights/attribution/distribution terms; SBOM and asset manifests are exact-set; unknown rights are quarantined.

Mapping: intents `I12,I15`; Hard Gates `HG07,HG14`; Work Packages `WP00,WP03,WP21,WP23`; Oracle `rights`.

#### Acceptance scenarios

- **AC-REQ-023** (HG07, task `WP00`, state `NOT_RUN`): Every used dependency, asset and model has verified rights/attribution/distribution terms; SBOM and asset manifests are exact-set; unknown rights are quarantined. Raw expectation: `raw/AC-REQ-023.json`.
- **AC-HG-07** (HG07, task `WP15`, state `NOT_RUN`): HG07 Rights/SBOM exact set passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg07/case.json`.

### Requirement: REQ-APGGE-024

The APGGE engineering system SHALL satisfy: Formal delivery requires authentic AES full-scope FSAR/trusted-runner registration, same-digest acceptance binding, Mission Gate receipt and tested LKG/rollback.

Mapping: intents `I12,I13`; Hard Gates `HG14,HG15`; Work Packages `WP21,WP22,WP23`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-024** (HG14, task `WP21`, state `NOT_RUN`): Formal delivery requires authentic AES full-scope FSAR/trusted-runner registration, same-digest acceptance binding, Mission Gate receipt and tested LKG/rollback. Raw expectation: `raw/AC-REQ-024.json`.
- **AC-HG-15** (HG15, task `WP15`, state `NOT_RUN`): HG15 Formal AES FSAR/Mission binding passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg15/case.json`.
- **AC-WP21** (HG14, task `WP21`, state `NOT_RUN`): WP21 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP21.json`.
- **AC-WP22** (HG15, task `WP22`, state `NOT_RUN`): WP22 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP22.json`.

### Requirement: REQ-APGGE-025

The APGGE engineering system SHALL satisfy: CI is least privilege with pinned actions, no secrets on untrusted PRs, aggregate no-skip/no-neutral gate, same-SHA merge_group coverage and protected required checks.

Mapping: intents `I15`; Hard Gates `HG14`; Work Packages `WP21,WP22,WP23`; Oracle `ci`.

#### Acceptance scenarios

- **AC-REQ-025** (HG14, task `WP21`, state `NOT_RUN`): CI is least privilege with pinned actions, no secrets on untrusted PRs, aggregate no-skip/no-neutral gate, same-SHA merge_group coverage and protected required checks. Raw expectation: `raw/AC-REQ-025.json`.

### Requirement: REQ-APGGE-026

The APGGE engineering system SHALL satisfy: JIT orchestration + HARNESS + LOOP + dynamic DAG: exact capability triggers, scoped write ownership, resumable checkpoint/lease/effect reconciliation, deterministic stop on exhaustion and no blind UNKNOWN retry.

Mapping: intents `I11,I12`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP16,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-026** (HG14, task `WP00`, state `NOT_RUN`): JIT orchestration + HARNESS + LOOP + dynamic DAG: exact capability triggers, scoped write ownership, resumable checkpoint/lease/effect reconciliation, deterministic stop on exhaustion and no blind UNKNOWN retry. Raw expectation: `raw/AC-REQ-026.json`.

### Requirement: REQ-APGGE-027

The APGGE engineering system SHALL satisfy: Domain contracts for game brief, art direction, recipe, visual defect and evidence use JSON Schema 2020-12 and reference AES authority fields without creating a parallel authority schema.

Mapping: intents `I07,I12`; Hard Gates `HG06,HG07,HG14`; Work Packages `WP02,WP03,WP05,WP06,WP15`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-027** (HG06, task `WP02`, state `NOT_RUN`): Domain contracts for game brief, art direction, recipe, visual defect and evidence use JSON Schema 2020-12 and reference AES authority fields without creating a parallel authority schema. Raw expectation: `raw/AC-REQ-027.json`.

### Requirement: REQ-APGGE-028

The APGGE engineering system SHALL satisfy: Clean repository build/install/run is reproducible and offline for normal play; the shipped game does not require Codex/AES/CKRS/DeepSeek API at runtime.

Mapping: intents `I13`; Hard Gates `HG02,HG06,HG12,HG13`; Work Packages `WP01,WP04,WP21,WP23`; Oracle `functional`.

#### Acceptance scenarios

- **AC-REQ-028** (HG02, task `WP01`, state `NOT_RUN`): Clean repository build/install/run is reproducible and offline for normal play; the shipped game does not require Codex/AES/CKRS/DeepSeek API at runtime. Raw expectation: `raw/AC-REQ-028.json`.

### Requirement: REQ-APGGE-029

The APGGE engineering system SHALL satisfy: Risk register CR01-CR20 records owner role, trigger, closure evidence and fail-closed degradation; no CR closes from prose alone.

Mapping: intents `I12,I14`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP03,WP21,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-029** (HG14, task `WP00`, state `NOT_RUN`): Risk register CR01-CR20 records owner role, trigger, closure evidence and fail-closed degradation; no CR closes from prose alone. Raw expectation: `raw/AC-REQ-029.json`.

### Requirement: REQ-APGGE-030

The APGGE engineering system SHALL satisfy: No duplicate scheduler, daemon, task store, mission state machine, canonical writer or fourth AES runtime is introduced by APGGE.

Mapping: intents `I06,I15`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-030** (HG14, task `WP00`, state `NOT_RUN`): No duplicate scheduler, daemon, task store, mission state machine, canonical writer or fourth AES runtime is introduced by APGGE. Raw expectation: `raw/AC-REQ-030.json`.
- **AC-GOV-02** (HG14, task `WP02`, state `NOT_RUN`): No additional scheduler, daemon, task store or mission state machine exists. Raw expectation: `raw/governance/no_fourth_runtime.json`.

### Requirement: REQ-APGGE-031

The APGGE engineering system SHALL satisfy: All tools, technologies, selections, workflows and open-source projects are named with owner, disposition, trigger, qualification evidence, fallback and anti-degradation rule.

Mapping: intents `I02,I15`; Hard Gates `HG07,HG14`; Work Packages `WP03,WP21`; Oracle `toolchain`.

#### Acceptance scenarios

- **AC-REQ-031** (HG07, task `WP03`, state `NOT_RUN`): All tools, technologies, selections, workflows and open-source projects are named with owner, disposition, trigger, qualification evidence, fallback and anti-degradation rule. Raw expectation: `raw/AC-REQ-031.json`.

### Requirement: REQ-APGGE-032

The APGGE engineering system SHALL satisfy: Structural verifiers return STRUCTURAL_PASS_ONLY and cannot manufacture Mission acceptance, host attestation, product release or semantic visual PASS.

Mapping: intents `I12,I16`; Hard Gates `HG14,HG15`; Work Packages `WP15,WP21,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-032** (HG14, task `WP15`, state `NOT_RUN`): Structural verifiers return STRUCTURAL_PASS_ONLY and cannot manufacture Mission acceptance, host attestation, product release or semantic visual PASS. Raw expectation: `raw/AC-REQ-032.json`.
- **AC-T01** (HG01, task `WP15`, state `NOT_RUN`): Regression negative T01 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T01.json`.
- **AC-T02** (HG02, task `WP15`, state `NOT_RUN`): Regression negative T02 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T02.json`.
- **AC-T03** (HG03, task `WP15`, state `NOT_RUN`): Regression negative T03 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T03.json`.
- **AC-T04** (HG05, task `WP15`, state `NOT_RUN`): Regression negative T04 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T04.json`.
- **AC-T05** (HG05, task `WP15`, state `NOT_RUN`): Regression negative T05 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T05.json`.
- **AC-T06** (HG06, task `WP15`, state `NOT_RUN`): Regression negative T06 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T06.json`.
- **AC-T07** (HG07, task `WP15`, state `NOT_RUN`): Regression negative T07 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T07.json`.
- **AC-T08** (HG08, task `WP15`, state `NOT_RUN`): Regression negative T08 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T08.json`.
- **AC-T09** (HG09, task `WP15`, state `NOT_RUN`): Regression negative T09 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T09.json`.
- **AC-T10** (HG11, task `WP15`, state `NOT_RUN`): Regression negative T10 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T10.json`.
- **AC-T11** (HG12, task `WP15`, state `NOT_RUN`): Regression negative T11 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T11.json`.
- **AC-T12** (HG10, task `WP15`, state `NOT_RUN`): Regression negative T12 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T12.json`.
- **AC-T13** (HG13, task `WP15`, state `NOT_RUN`): Regression negative T13 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T13.json`.
- **AC-T14** (HG14, task `WP15`, state `NOT_RUN`): Regression negative T14 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T14.json`.
- **AC-T15** (HG13, task `WP15`, state `NOT_RUN`): Regression negative T15 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T15.json`.
- **AC-T16** (HG13, task `WP15`, state `NOT_RUN`): Regression negative T16 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T16.json`.
- **AC-T17** (HG06, task `WP15`, state `NOT_RUN`): Regression negative T17 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T17.json`.
- **AC-T18** (HG14, task `WP15`, state `NOT_RUN`): Regression negative T18 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T18.json`.
- **AC-T19** (HG14, task `WP15`, state `NOT_RUN`): Regression negative T19 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T19.json`.
- **AC-T20** (HG10, task `WP15`, state `NOT_RUN`): Regression negative T20 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T20.json`.
- **AC-T21** (HG15, task `WP15`, state `NOT_RUN`): Regression negative T21 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T21.json`.
- **AC-T22** (HG07, task `WP15`, state `NOT_RUN`): Regression negative T22 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T22.json`.
- **AC-T23** (HG14, task `WP15`, state `NOT_RUN`): Regression negative T23 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T23.json`.
- **AC-T24** (HG13, task `WP15`, state `NOT_RUN`): Regression negative T24 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T24.json`.

### Requirement: REQ-APGGE-033

The APGGE engineering system SHALL satisfy: Reverse source audit maps every Owner intent/decision to requirements/cases and records locale, SHA-256, conflicts, rejected proposals and unresolved external claims.

Mapping: intents `I14,I16`; Hard Gates `HG01,HG14`; Work Packages `WP02,WP21`; Oracle `research`.

#### Acceptance scenarios

- **AC-REQ-033** (HG01, task `WP02`, state `NOT_RUN`): Reverse source audit maps every Owner intent/decision to requirements/cases and records locale, SHA-256, conflicts, rejected proposals and unresolved external claims. Raw expectation: `raw/AC-REQ-033.json`.

### Requirement: REQ-APGGE-034

The APGGE engineering system SHALL satisfy: Full-scope non-shrinking final construction: staged execution is allowed, but all 24 WPs, dependency splits, applicable PG capabilities, A/B/C works, and hard gates remain mandatory for final acceptance; optional/deferred cannot silently remove core scope.

Mapping: intents `I01,I05,I12`; Hard Gates `HG01,HG14,HG15`; Work Packages `WP00,WP01,WP02,WP03,WP04,WP05,WP06,WP07,WP08,WP09,WP10,WP11,WP12,WP13,WP14,WP15,WP16,WP17,WP18,WP19,WP20,WP21,WP22,WP23`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-034** (HG01, task `WP00`, state `NOT_RUN`): Full-scope non-shrinking final construction: staged execution is allowed, but all 24 WPs, dependency splits, applicable PG capabilities, A/B/C works, and hard gates remain mandatory for final acceptance; optional/deferred cannot silently remove core scope. Raw expectation: `raw/AC-REQ-034.json`.

### Requirement: REQ-APGGE-035

The APGGE engineering system SHALL satisfy: Delivery pack contains playable build, complete source, recipes, provenance, GDD/art direction, controls/user guide, quality evidence, reproduction instructions and LKG.

Mapping: intents `I01,I12`; Hard Gates `HG02,HG06,HG07,HG14,HG15`; Work Packages `WP17,WP18,WP20,WP21,WP22,WP23`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-035** (HG02, task `WP17`, state `NOT_RUN`): Delivery pack contains playable build, complete source, recipes, provenance, GDD/art direction, controls/user guide, quality evidence, reproduction instructions and LKG. Raw expectation: `raw/AC-REQ-035.json`.
- **AC-WP23** (HG14, task `WP23`, state `NOT_RUN`): WP23 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP23.json`.
