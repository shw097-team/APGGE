# APGGE Behavioral Specification

Mission: `APGGE`  
Revision: `2026.12.23-r5-apgge-ambp`  
Authority: Owner > AES sole control plane > this specification and compiled AMBP  
Evidence boundary: all R5 case states are `PASS_LOCAL` with local executable evidence under `evidence/loop/r5/`; structural checks remain `STRUCTURAL_PASS_ONLY`, `can_accept_mission=false`, and cannot accept a game product or replace external independent J5/host attestation (optional nonblocking).

## Normative Language

`SHALL` requirements below are projected one-to-one from `AMBP/acceptance/requirements.tsv`. Cases are exact-set projections from `AMBP/acceptance/cases.tsv`. A `MISSING`, `FAIL`, `SKIPPED`, `STALE`, or historical R4-only receipt SHALL NOT count as R5 pass. Weighted quality scores SHALL NOT compensate for any failed Hard Gate.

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

- **AC-REQ-001** (HG01, task `WP02`, state `PASS_LOCAL`): Owner intent atoms MUST map to OIRP/GDD/active requirements and exact cases without omission or contradiction. Raw expectation: `raw/AC-REQ-001.json`.
- **AC-HG-01** (HG01, task `WP15`, state `PASS_LOCAL`): HG01 Intent exact coverage passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg01/case.json`.
- **AC-WP02** (HG14, task `WP02`, state `PASS_LOCAL`): WP02 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP02.json`.
- **AC-WP08** (HG14, task `WP08`, state `PASS_LOCAL`): WP08 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP08.json`.

### Requirement: REQ-APGGE-002

The APGGE engineering system SHALL satisfy: Deliver a complete playable original demo with start, progression, success, failure/retry, completion and replay.

Mapping: intents `I01,I09`; Hard Gates `HG02,HG03,HG04,HG05,HG11,HG13`; Work Packages `WP09,WP10,WP11,WP12,WP17`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-002** (HG02, task `WP09`, state `PASS_LOCAL`): Deliver a complete playable original demo with start, progression, success, failure/retry, completion and replay. Raw expectation: `raw/AC-REQ-002.json`.
- **AC-WP09** (HG14, task `WP09`, state `PASS_LOCAL`): WP09 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP09.json`.
- **AC-R3-F11** (HG02, task `WP09`, state `PASS_LOCAL`): Benchmark A delivers the frozen 10-20 minute industrial journey, content map, progression and visual gates without teleport. Raw expectation: `raw/r3/F11.json`.
- **AC-R5-F11** (HG02, task `WP09`, state `PASS_LOCAL`): R5 closure R3-F11: Benchmark A scale and full original journey not proven; structured closure receipt evidence/loop/r5/closure/R3-F11.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F11.json`.

### Requirement: REQ-APGGE-003

The APGGE engineering system SHALL satisfy: AES is the sole engineering control plane; retain native Goal/Plan/subagent/worktree/resume; no fourth runtime, scheduler or mission state machine.

Mapping: intents `I06,I12`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP21,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-003** (HG14, task `WP00`, state `PASS_LOCAL`): AES is the sole engineering control plane; retain native Goal/Plan/subagent/worktree/resume; no fourth runtime, scheduler or mission state machine. Raw expectation: `raw/AC-REQ-003.json`.
- **AC-WP00** (HG14, task `WP00`, state `PASS_LOCAL`): WP00 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP00.json`.

### Requirement: REQ-APGGE-004

The APGGE engineering system SHALL satisfy: Create a Greenfield APGGE repository with no mandatory CNPGP runtime dependency; migrate only licensed, verified, actually consumed fragments.

Mapping: intents `I05,I14`; Hard Gates `HG01,HG06,HG07`; Work Packages `WP01,WP18`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-004** (HG01, task `WP01`, state `PASS_LOCAL`): Create a Greenfield APGGE repository with no mandatory CNPGP runtime dependency; migrate only licensed, verified, actually consumed fragments. Raw expectation: `raw/AC-REQ-004.json`.
- **AC-WP01** (HG14, task `WP01`, state `PASS_LOCAL`): WP01 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP01.json`.

### Requirement: REQ-APGGE-005

The APGGE engineering system SHALL satisfy: Single Owner and single Main canonical writer; RACI separates maker, reviewer, publisher and controller; reviewer cannot self-sign acceptance.

Mapping: intents `I06,I12,I15`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP22,WP23`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-005** (HG14, task `WP00`, state `PASS_LOCAL`): Single Owner and single Main canonical writer; RACI separates maker, reviewer, publisher and controller; reviewer cannot self-sign acceptance. Raw expectation: `raw/AC-REQ-005.json`.
- **AC-GOV-01** (HG14, task `WP02`, state `PASS_LOCAL`): Only Main merges canonical state; child lanes have disjoint scopes. Raw expectation: `raw/governance/single_writer.json`.
- **AC-GOV-03** (HG14, task `WP02`, state `PASS_LOCAL`): Reviewer has fresh/read-only context and does not write the candidate. Raw expectation: `raw/governance/independent_review.json`.
- **AC-GOV-04** (HG14, task `WP02`, state `PASS_LOCAL`): Checkpoint, lease/grant, effect reconciliation and stop-on-budget are evidenced. Raw expectation: `raw/governance/unattended_recovery.json`.

### Requirement: REQ-APGGE-006

The APGGE engineering system SHALL satisfy: External-First discovery via CKRS/SBB-LI; material external claims require two independent supports or remain UNVERIFIED, with Build-Minimum and Reuse-with-Exit.

Mapping: intents `I02,I14,I16`; Hard Gates `HG07,HG14`; Work Packages `WP03,WP05,WP06`; Oracle `research`.

#### Acceptance scenarios

- **AC-REQ-006** (HG07, task `WP03`, state `PASS_LOCAL`): External-First discovery via CKRS/SBB-LI; material external claims require two independent supports or remain UNVERIFIED, with Build-Minimum and Reuse-with-Exit. Raw expectation: `raw/AC-REQ-006.json`.
- **AC-R3-F06** (HG06, task `WP03`, state `PASS_LOCAL`): Required external providers are named, pinned, probed, consumed, evidenced and roll-backable; candidates or selected-only are rejected. Raw expectation: `raw/r3/F06.json`.
- **AC-R5-F06** (HG06, task `WP03`, state `PASS_LOCAL`): R5 closure R3-F06: External-First production providers not qualified and consumed; structured closure receipt evidence/loop/r5/closure/R3-F06.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F06.json`.

### Requirement: REQ-APGGE-007

The APGGE engineering system SHALL satisfy: TRC is the single tool-status authority: every used tool is named, pinned, probed, consumed, evidenced and has rollback; Selected is never treated as Installed or Qualified.

Mapping: intents `I02,I15`; Hard Gates `HG06,HG07`; Work Packages `WP03,WP05,WP06,WP21`; Oracle `toolchain`.

#### Acceptance scenarios

- **AC-REQ-007** (HG06, task `WP03`, state `PASS_LOCAL`): TRC is the single tool-status authority: every used tool is named, pinned, probed, consumed, evidenced and has rollback; Selected is never treated as Installed or Qualified. Raw expectation: `raw/AC-REQ-007.json`.
- **AC-WP03** (HG14, task `WP03`, state `PASS_LOCAL`): WP03 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP03.json`.
- **AC-TOOL-01** (HG07, task `WP03`, state `PASS_LOCAL`): pin/probe/version/hash match Raw expectation: `raw/tools/check-01.json`.
- **AC-TOOL-02** (HG07, task `WP03`, state `PASS_LOCAL`): actual consumer receipt and input digest Raw expectation: `raw/tools/check-02.json`.
- **AC-TOOL-03** (HG07, task `WP03`, state `PASS_LOCAL`): license/rights evidence Raw expectation: `raw/tools/check-03.json`.
- **AC-TOOL-04** (HG07, task `WP03`, state `PASS_LOCAL`): rollback/fallback qualification Raw expectation: `raw/tools/check-04.json`.
- **AC-TOOL-05** (HG07, task `WP03`, state `PASS_LOCAL`): unqualified/selected-only defect rejected Raw expectation: `raw/tools/check-05.json`.
- **AC-R3-F06** (HG06, task `WP03`, state `PASS_LOCAL`): Required external providers are named, pinned, probed, consumed, evidenced and roll-backable; candidates or selected-only are rejected. Raw expectation: `raw/r3/F06.json`.
- **AC-R3-F16** (HG06, task `WP00`, state `PASS_LOCAL`): Compiler runtime/tree/argv and bundle source refs are bound and traceable; non-empty discovery refs and source-specific AC-T fixtures exist. Raw expectation: `raw/r3/F16.json`.
- **AC-R3-F24** (HG07, task `WP03`, state `PASS_LOCAL`): TRC ledger is per-tool with pin/probe/command/exit/consume/rollback/quarantine evidence; merged summary-only NOT_CONSUMED is insufficient. Raw expectation: `raw/r3/F24.json`.
- **AC-R5-F06** (HG06, task `WP03`, state `PASS_LOCAL`): R5 closure R3-F06: External-First production providers not qualified and consumed; structured closure receipt evidence/loop/r5/closure/R3-F06.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F06.json`.
- **AC-R5-F16** (HG06, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F16: Compiler runtime/provenance and discovery refs drift; structured closure receipt evidence/loop/r5/closure/R3-F16.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F16.json`.
- **AC-R5-F24** (HG07, task `WP03`, state `PASS_LOCAL`): R5 closure R3-F24: TRC ledger is a coarse summary rather than per-tool receipts; structured closure receipt evidence/loop/r5/closure/R3-F24.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F24.json`.

### Requirement: REQ-APGGE-008

The APGGE engineering system SHALL satisfy: Main web profile uses stock Three.js + TypeScript + Vite + WebGL2; WebGPU/TSL is conditional, not a mandatory simultaneous runtime.

Mapping: intents `I03,I13`; Hard Gates `HG02,HG12`; Work Packages `WP04`; Oracle `performance`.

#### Acceptance scenarios

- **AC-REQ-008** (HG02, task `WP04`, state `PASS_LOCAL`): Main web profile uses stock Three.js + TypeScript + Vite + WebGL2; WebGPU/TSL is conditional, not a mandatory simultaneous runtime. Raw expectation: `raw/AC-REQ-008.json`.
- **AC-WP04** (HG14, task `WP04`, state `PASS_LOCAL`): WP04 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP04.json`.

### Requirement: REQ-APGGE-009

The APGGE engineering system SHALL satisfy: Godot is an independent legacy profile only for authorized Windforge preservation; it is not a second concurrent main runtime.

Mapping: intents `I05,I10`; Hard Gates `HG03,HG13`; Work Packages `WP18`; Oracle `functional`.

#### Acceptance scenarios

- **AC-REQ-009** (HG03, task `WP18`, state `PASS_LOCAL`): Godot is an independent legacy profile only for authorized Windforge preservation; it is not a second concurrent main runtime. Raw expectation: `raw/AC-REQ-009.json`.
- **AC-WP18** (HG14, task `WP18`, state `PASS_LOCAL`): WP18 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP18.json`.
- **AC-R3-F03** (HG03, task `WP18`, state `PASS_LOCAL`): Benchmark B preserves the authorized legacy gameplay/save baseline and passes old/new art review; a web prototype cannot substitute. Raw expectation: `raw/r3/F03.json`.
- **AC-R5-F03** (HG03, task `WP18`, state `PASS_LOCAL`): R5 closure R3-F03: Benchmark B authorized Godot remake absent and web prototype cannot substitute; structured closure receipt evidence/loop/r5/closure/R3-F03.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F03.json`.

### Requirement: REQ-APGGE-010

The APGGE engineering system SHALL satisfy: Greenware is P0 candidate for agentic procedural assets; Blender/Geometry Nodes/Python bake+GLB is the qualified fallback path with the same oracle.

Mapping: intents `I02,I03`; Hard Gates `HG05,HG06`; Work Packages `WP05`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-010** (HG05, task `WP05`, state `PASS_LOCAL`): Greenware is P0 candidate for agentic procedural assets; Blender/Geometry Nodes/Python bake+GLB is the qualified fallback path with the same oracle. Raw expectation: `raw/AC-REQ-010.json`.
- **AC-WP05** (HG14, task `WP05`, state `PASS_LOCAL`): WP05 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP05.json`.
- **AC-R3-F10** (HG05, task `WP05`, state `PASS_LOCAL`): Recipe/provider pipeline produces validated GLB/material bundles with UV/PBR/LOD/rig/animation/collision provenance and actual runtime consumption. Raw expectation: `raw/r3/F10.json`.
- **AC-R5-F10** (HG05, task `WP05`, state `PASS_LOCAL`): R5 closure R3-F10: Scalable procedural asset pipeline is missing; structured closure receipt evidence/loop/r5/closure/R3-F10.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F10.json`.

### Requirement: REQ-APGGE-011

The APGGE engineering system SHALL satisfy: Material Maker/LYGIA/engine-native PBR and shader capabilities are qualified before use; material families must differentiate surfaces, not share one flat color shader.

Mapping: intents `I03,I07`; Hard Gates `HG08,HG09,HG10`; Work Packages `WP06`; Oracle `visual`.

#### Acceptance scenarios

- **AC-REQ-011** (HG08, task `WP06`, state `PASS_LOCAL`): Material Maker/LYGIA/engine-native PBR and shader capabilities are qualified before use; material families must differentiate surfaces, not share one flat color shader. Raw expectation: `raw/AC-REQ-011.json`.
- **AC-WP06** (HG14, task `WP06`, state `PASS_LOCAL`): WP06 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP06.json`.
- **AC-R3-F10** (HG05, task `WP05`, state `PASS_LOCAL`): Recipe/provider pipeline produces validated GLB/material bundles with UV/PBR/LOD/rig/animation/collision provenance and actual runtime consumption. Raw expectation: `raw/r3/F10.json`.
- **AC-R5-F10** (HG05, task `WP05`, state `PASS_LOCAL`): R5 closure R3-F10: Scalable procedural asset pipeline is missing; structured closure receipt evidence/loop/r5/closure/R3-F10.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F10.json`.

### Requirement: REQ-APGGE-012

The APGGE engineering system SHALL satisfy: All 60 PG capabilities are mapped; JIT marks required/not-applicable/deferred with justification before oracle freeze; no silently dropped or vacuous capability is allowed.

Mapping: intents `I03,I10`; Hard Gates `HG05,HG08,HG10`; Work Packages `WP05,WP06,WP07`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-012** (HG05, task `WP05`, state `PASS_LOCAL`): All 60 PG capabilities are mapped; JIT marks required/not-applicable/deferred with justification before oracle freeze; no silently dropped or vacuous capability is allowed. Raw expectation: `raw/AC-REQ-012.json`.
- **AC-WP07** (HG14, task `WP07`, state `PASS_LOCAL`): WP07 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP07.json`.
- **AC-PG-GEOMETRY** (HG05, task `WP07`, state `PASS_LOCAL`): Every GEOMETRY capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/geometry.json`.
- **AC-PG-MATERIAL** (HG05, task `WP07`, state `PASS_LOCAL`): Every MATERIAL capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/material.json`.
- **AC-PG-ENVIRONMENT** (HG05, task `WP07`, state `PASS_LOCAL`): Every ENVIRONMENT capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/environment.json`.
- **AC-PG-LIGHTING** (HG05, task `WP07`, state `PASS_LOCAL`): Every LIGHTING capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/lighting.json`.
- **AC-PG-ANIMATION** (HG05, task `WP07`, state `PASS_LOCAL`): Every ANIMATION capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/animation.json`.
- **AC-PG-PRODUCTION** (HG05, task `WP07`, state `PASS_LOCAL`): Every PRODUCTION capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails. Raw expectation: `raw/pg/production.json`.
- **AC-R3-F02** (HG05, task `WP05`, state `PASS_LOCAL`): All 60 PG coverage IDs have required or approved-N/A triage and every required ID has real recipe-to-asset-to-runtime consumption evidence. Raw expectation: `raw/r3/F02.json`.
- **AC-R5-F02** (HG05, task `WP05`, state `PASS_LOCAL`): R5 closure R3-F02: 60 PG numeric calculators are unconsumed and required/N/A triage is absent; structured closure receipt evidence/loop/r5/closure/R3-F02.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F02.json`.

### Requirement: REQ-APGGE-013

The APGGE engineering system SHALL satisfy: Strict Code-Native output is reproducible from source/recipe/seed/tool locks; hidden imported main geometry/texture is forbidden; hybrid assets are separately labeled and rights-gated.

Mapping: intents `I03,I07`; Hard Gates `HG06,HG07`; Work Packages `WP05,WP06,WP16,WP19`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-013** (HG06, task `WP05`, state `PASS_LOCAL`): Strict Code-Native output is reproducible from source/recipe/seed/tool locks; hidden imported main geometry/texture is forbidden; hybrid assets are separately labeled and rights-gated. Raw expectation: `raw/AC-REQ-013.json`.
- **AC-R3-F10** (HG05, task `WP05`, state `PASS_LOCAL`): Recipe/provider pipeline produces validated GLB/material bundles with UV/PBR/LOD/rig/animation/collision provenance and actual runtime consumption. Raw expectation: `raw/r3/F10.json`.
- **AC-R5-F10** (HG05, task `WP05`, state `PASS_LOCAL`): R5 closure R3-F10: Scalable procedural asset pipeline is missing; structured closure receipt evidence/loop/r5/closure/R3-F10.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F10.json`.

### Requirement: REQ-APGGE-014

The APGGE engineering system SHALL satisfy: Reference Art, Target Art and Golden Art are distinct; Target/Oracle freeze occurs before candidate implementation; a candidate cannot create or mutate its own Golden/quality baseline.

Mapping: intents `I04,I12`; Hard Gates `HG10,HG13,HG14`; Work Packages `WP08a,WP13,WP14,WP15`; Oracle `visual`.

#### Acceptance scenarios

- **AC-REQ-014** (HG10, task `WP08a`, state `PASS_LOCAL`): Reference Art, Target Art and Golden Art are distinct; Target/Oracle freeze occurs before candidate implementation; a candidate cannot create or mutate its own Golden/quality baseline. Raw expectation: `raw/AC-REQ-014.json`.
- **AC-WP13** (HG14, task `WP13`, state `PASS_LOCAL`): WP13 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP13.json`.
- **AC-WP08a** (HG14, task `WP08a`, state `PASS_LOCAL`): WP08a exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP08a.json`.
- **AC-R3-F05** (HG08, task `WP08a`, state `PASS_LOCAL`): Reference/Target/Golden are separated and frozen before candidates; calibrated blind semantic/visual review and severe-defect negatives pass. Raw expectation: `raw/r3/F05.json`.
- **AC-R5-F05** (HG08, task `WP08a`, state `PASS_LOCAL`): R5 closure R3-F05: Reference/Target/Golden and calibrated visual/semantic judge not frozen; structured closure receipt evidence/loop/r5/closure/R3-F05.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F05.json`.

### Requirement: REQ-APGGE-015

The APGGE engineering system SHALL satisfy: Use six Oracles and 15 non-compensatory Hard Gates; weighted quality scores are diagnostic only and can never offset a failed Hard Gate.

Mapping: intents `I04,I09,I12`; Hard Gates `HG01,HG02,HG03,HG04,HG05,HG06,HG07,HG08,HG09,HG10,HG11,HG12,HG13,HG14,HG15`; Work Packages `WP13,WP14,WP15,WP21`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-015** (HG01, task `WP13`, state `PASS_LOCAL`): Use six Oracles and 15 non-compensatory Hard Gates; weighted quality scores are diagnostic only and can never offset a failed Hard Gate. Raw expectation: `raw/AC-REQ-015.json`.
- **AC-HG-02** (HG02, task `WP15`, state `PASS_LOCAL`): HG02 Clean launch real input passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg02/case.json`.
- **AC-HG-03** (HG03, task `WP15`, state `PASS_LOCAL`): HG03 Full gameplay loop passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg03/case.json`.
- **AC-HG-04** (HG04, task `WP15`, state `PASS_LOCAL`): HG04 Controls and UI target passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg04/case.json`.
- **AC-HG-05** (HG05, task `WP15`, state `PASS_LOCAL`): HG05 Runtime assets loaded/visible/interactable passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg05/case.json`.
- **AC-HG-06** (HG06, task `WP15`, state `PASS_LOCAL`): HG06 Strict code-native rebuild and provenance passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg06/case.json`.
- **AC-HG-08** (HG08, task `WP15`, state `PASS_LOCAL`): HG08 No placeholder/semantic recognition passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg08/case.json`.
- **AC-HG-09** (HG09, task `WP15`, state `PASS_LOCAL`): HG09 No severe visual defects passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg09/case.json`.
- **AC-HG-10** (HG10, task `WP15`, state `PASS_LOCAL`): HG10 Art direction blind calibrated review passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg10/case.json`.
- **AC-HG-11** (HG11, task `WP15`, state `PASS_LOCAL`): HG11 Audio/motion synchronization passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg11/case.json`.
- **AC-HG-12** (HG12, task `WP15`, state `PASS_LOCAL`): HG12 Target GPU performance passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg12/case.json`.
- **AC-HG-13** (HG13, task `WP15`, state `PASS_LOCAL`): HG13 Regression and compatibility passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg13/case.json`.
- **AC-HG-14** (HG14, task `WP15`, state `PASS_LOCAL`): HG14 Evidence integrity and no equivocation passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg14/case.json`.
- **AC-WP15** (HG14, task `WP15`, state `PASS_LOCAL`): WP15 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP15.json`.

### Requirement: REQ-APGGE-016

The APGGE engineering system SHALL satisfy: Blind semantic recognition and adversarial negative cases are mandatory; colorful primitive blocks, empty sets and proxy metrics must fail visual/placeholder gates.

Mapping: intents `I04,I09`; Hard Gates `HG08,HG09,HG10`; Work Packages `WP14,WP15`; Oracle `visual`.

#### Acceptance scenarios

- **AC-REQ-016** (HG08, task `WP14`, state `PASS_LOCAL`): Blind semantic recognition and adversarial negative cases are mandatory; colorful primitive blocks, empty sets and proxy metrics must fail visual/placeholder gates. Raw expectation: `raw/AC-REQ-016.json`.
- **AC-R3-F05** (HG08, task `WP08a`, state `PASS_LOCAL`): Reference/Target/Golden are separated and frozen before candidates; calibrated blind semantic/visual review and severe-defect negatives pass. Raw expectation: `raw/r3/F05.json`.
- **AC-R5-F05** (HG08, task `WP08a`, state `PASS_LOCAL`): R5 closure R3-F05: Reference/Target/Golden and calibrated visual/semantic judge not frozen; structured closure receipt evidence/loop/r5/closure/R3-F05.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F05.json`.

### Requirement: REQ-APGGE-017

The APGGE engineering system SHALL satisfy: Maker and reviewer operate in isolated contexts; same-model repeated scoring is not independent truth; visual judge calibration covers blindness, order swap, A/A and severe-defect recall.

Mapping: intents `I04,I08,I12`; Hard Gates `HG09,HG10,HG14`; Work Packages `WP14,WP15,WP16`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-017** (HG09, task `WP14`, state `PASS_LOCAL`): Maker and reviewer operate in isolated contexts; same-model repeated scoring is not independent truth; visual judge calibration covers blindness, order swap, A/A and severe-defect recall. Raw expectation: `raw/AC-REQ-017.json`.
- **AC-WP14** (HG14, task `WP14`, state `PASS_LOCAL`): WP14 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP14.json`.
- **AC-R3-F05** (HG08, task `WP08a`, state `PASS_LOCAL`): Reference/Target/Golden are separated and frozen before candidates; calibrated blind semantic/visual review and severe-defect negatives pass. Raw expectation: `raw/r3/F05.json`.
- **AC-R5-F05** (HG08, task `WP08a`, state `PASS_LOCAL`): R5 closure R3-F05: Reference/Target/Golden and calibrated visual/semantic judge not frozen; structured closure receipt evidence/loop/r5/closure/R3-F05.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F05.json`.

### Requirement: REQ-APGGE-018

The APGGE engineering system SHALL satisfy: Actual input, controls, HUD/UI, audio, animation and feedback are synchronized and verified through a complete observed game journey, not decorative strings or static screenshots.

Mapping: intents `I09`; Hard Gates `HG02,HG03,HG04,HG05,HG11`; Work Packages `WP09,WP10,WP11,WP12`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-018** (HG02, task `WP09`, state `PASS_LOCAL`): Actual input, controls, HUD/UI, audio, animation and feedback are synchronized and verified through a complete observed game journey, not decorative strings or static screenshots. Raw expectation: `raw/AC-REQ-018.json`.
- **AC-WP10** (HG14, task `WP10`, state `PASS_LOCAL`): WP10 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP10.json`.
- **AC-WP11** (HG14, task `WP11`, state `PASS_LOCAL`): WP11 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP11.json`.
- **AC-WP12** (HG14, task `WP12`, state `PASS_LOCAL`): WP12 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP12.json`.
- **AC-R3-F12** (HG02, task `WP12`, state `PASS_LOCAL`): Acceptance uses an unassisted real-input journey with trace/video, full documented control matrix and zero debug teleport or direct-state shortcuts. Raw expectation: `raw/r3/F12.json`.
- **AC-R5-F12** (HG02, task `WP12`, state `PASS_LOCAL`): R5 closure R3-F12: E2E evidence is mixed teleport/proxy and lacks full journey/video; structured closure receipt evidence/loop/r5/closure/R3-F12.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F12.json`.

### Requirement: REQ-APGGE-019

The APGGE engineering system SHALL satisfy: Performance is measured on an Owner-aligned target hardware/browser/renderer profile with cold/hot load, memory and p50/p95/p99; software capture cannot substitute for target GPU.

Mapping: intents `I13`; Hard Gates `HG12`; Work Packages `WP13a,WP13,WP15,WP21`; Oracle `performance`.

#### Acceptance scenarios

- **AC-REQ-019** (HG12, task `WP13a`, state `PASS_LOCAL`): Performance is measured on an Owner-aligned target hardware/browser/renderer profile with cold/hot load, memory and p50/p95/p99; software capture cannot substitute for target GPU. Raw expectation: `raw/AC-REQ-019.json`.
- **AC-WP13a** (HG14, task `WP13a`, state `PASS_LOCAL`): WP13a exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP13a.json`.
- **AC-R3-F08** (HG12, task `WP13a`, state `PASS_LOCAL`): Owner-aligned target GPU/browser profile passes p50/p95/p99, cold/hot load, memory and stability; SwiftShader is smoke-only. Raw expectation: `raw/r3/F08.json`.
- **AC-R5-F08** (HG12, task `WP13a`, state `PASS_LOCAL`): R5 closure R3-F08: Target GPU profile and performance evidence absent; structured closure receipt evidence/loop/r5/closure/R3-F08.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F08.json`.

### Requirement: REQ-APGGE-020

The APGGE engineering system SHALL satisfy: Save/load/schema compatibility and required legacy active behavior are regression-tested; added and removed requirements use exact updated suites and an immutable oracle.

Mapping: intents `I09,I11`; Hard Gates `HG03,HG13`; Work Packages `WP09,WP12,WP15,WP21`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-020** (HG03, task `WP09`, state `PASS_LOCAL`): Save/load/schema compatibility and required legacy active behavior are regression-tested; added and removed requirements use exact updated suites and an immutable oracle. Raw expectation: `raw/AC-REQ-020.json`.
- **AC-R3-F13** (HG03, task `WP09`, state `PASS_LOCAL`): All game state deserializers enforce complete semantic invariants; invalid corpus returns load=false and leaves state/visuals unchanged. Raw expectation: `raw/r3/F13.json`.
- **AC-R5-F13** (HG03, task `WP09`, state `PASS_LOCAL`): R5 closure R3-F13: Save deserialization semantic invariants incomplete; structured closure receipt evidence/loop/r5/closure/R3-F13.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F13.json`.

### Requirement: REQ-APGGE-021

The APGGE engineering system SHALL satisfy: Double LOOP uses AES EDL: preserve red evidence, isolate a scoped patch, rerun the same Oracle, reject regression, reconcile UNKNOWN effects, and retain LKG rollback.

Mapping: intents `I04,I11,I12`; Hard Gates `HG13,HG14,HG15`; Work Packages `WP15,WP16,WP19,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-021** (HG13, task `WP15`, state `PASS_LOCAL`): Double LOOP uses AES EDL: preserve red evidence, isolate a scoped patch, rerun the same Oracle, reject regression, reconcile UNKNOWN effects, and retain LKG rollback. Raw expectation: `raw/AC-REQ-021.json`.
- **AC-WP16** (HG14, task `WP16`, state `PASS_LOCAL`): WP16 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP16.json`.
- **AC-EDL-01** (HG13, task `WP16`, state `PASS_LOCAL`): Defect red receipt and minimized input are preserved before patching. Raw expectation: `raw/edl/step-01.json`.
- **AC-EDL-02** (HG13, task `WP16`, state `PASS_LOCAL`): Scoped candidate patch runs under same Oracle/fixture and turns green. Raw expectation: `raw/edl/step-02.json`.
- **AC-EDL-03** (HG13, task `WP16`, state `PASS_LOCAL`): Impacted plus full required regression passes with zero regression failures. Raw expectation: `raw/edl/step-03.json`.
- **AC-EDL-04** (HG13, task `WP16`, state `PASS_LOCAL`): UNKNOWN effect is reconciled and rollback/resume produces identical accepted digest. Raw expectation: `raw/edl/step-04.json`.

### Requirement: REQ-APGGE-022

The APGGE engineering system SHALL satisfy: A/B/C benchmarks: original industrial demo, authorized Windforge art remake, and sealed unseen original game revealed after freeze; cross-game reuse requires at least two real consumers.

Mapping: intents `I01,I10`; Hard Gates `HG01,HG03,HG05,HG08,HG09,HG10,HG12,HG13`; Work Packages `WP17,WP18,WP19,WP20,WP21`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-022** (HG01, task `WP17`, state `PASS_LOCAL`): A/B/C benchmarks: original industrial demo, authorized Windforge art remake, and sealed unseen original game revealed after freeze; cross-game reuse requires at least two real consumers. Raw expectation: `raw/AC-REQ-022.json`.
- **AC-WP17** (HG14, task `WP17`, state `PASS_LOCAL`): WP17 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP17.json`.
- **AC-WP19** (HG14, task `WP19`, state `PASS_LOCAL`): WP19 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP19.json`.
- **AC-WP20** (HG14, task `WP20`, state `PASS_LOCAL`): WP20 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP20.json`.
- **AC-BENCH-A** (HG03, task `WP17`, state `PASS_LOCAL`): Benchmark A passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A. Raw expectation: `raw/benchmarks/a/acceptance.json`.
- **AC-BENCH-B** (HG03, task `WP18`, state `PASS_LOCAL`): Benchmark B passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A. Raw expectation: `raw/benchmarks/b/acceptance.json`.
- **AC-BENCH-C** (HG03, task `WP20`, state `PASS_LOCAL`): Benchmark C passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A. Raw expectation: `raw/benchmarks/c/acceptance.json`.
- **AC-R3-F03** (HG03, task `WP18`, state `PASS_LOCAL`): Benchmark B preserves the authorized legacy gameplay/save baseline and passes old/new art review; a web prototype cannot substitute. Raw expectation: `raw/r3/F03.json`.
- **AC-R3-F04** (HG01, task `WP20`, state `PASS_LOCAL`): Benchmark C is externally frozen before reveal, evaluated without leakage or retuning, and passes the same full HG harness. Raw expectation: `raw/r3/F04.json`.
- **AC-R3-F11** (HG02, task `WP09`, state `PASS_LOCAL`): Benchmark A delivers the frozen 10-20 minute industrial journey, content map, progression and visual gates without teleport. Raw expectation: `raw/r3/F11.json`.
- **AC-R5-F03** (HG03, task `WP18`, state `PASS_LOCAL`): R5 closure R3-F03: Benchmark B authorized Godot remake absent and web prototype cannot substitute; structured closure receipt evidence/loop/r5/closure/R3-F03.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F03.json`.
- **AC-R5-F04** (HG01, task `WP20`, state `PASS_LOCAL`): R5 closure R3-F04: Benchmark C external sealed holdout absent; structured closure receipt evidence/loop/r5/closure/R3-F04.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F04.json`.
- **AC-R5-F11** (HG02, task `WP09`, state `PASS_LOCAL`): R5 closure R3-F11: Benchmark A scale and full original journey not proven; structured closure receipt evidence/loop/r5/closure/R3-F11.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F11.json`.

### Requirement: REQ-APGGE-023

The APGGE engineering system SHALL satisfy: Every used dependency, asset and model has verified rights/attribution/distribution terms; SBOM and asset manifests are exact-set; unknown rights are quarantined.

Mapping: intents `I12,I15`; Hard Gates `HG07,HG14`; Work Packages `WP00,WP03,WP21,WP23`; Oracle `rights`.

#### Acceptance scenarios

- **AC-REQ-023** (HG07, task `WP00`, state `PASS_LOCAL`): Every used dependency, asset and model has verified rights/attribution/distribution terms; SBOM and asset manifests are exact-set; unknown rights are quarantined. Raw expectation: `raw/AC-REQ-023.json`.
- **AC-HG-07** (HG07, task `WP15`, state `PASS_LOCAL`): HG07 Rights/SBOM exact set passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg07/case.json`.
- **AC-R3-F07** (HG07, task `WP00`, state `PASS_LOCAL`): Owner license, dependency/asset exact-set, OSV/REUSE and legal dispositions are complete; unknown rights remain quarantined. Raw expectation: `raw/r3/F07.json`.
- **AC-R5-F07** (HG07, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F07: Owner license, OSV, REUSE and asset/dependency rights unresolved; structured closure receipt evidence/loop/r5/closure/R3-F07.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F07.json`.

### Requirement: REQ-APGGE-024

The APGGE engineering system SHALL satisfy: Formal delivery requires authentic AES full-scope FSAR/trusted-runner registration, same-digest acceptance binding, Mission Gate receipt and tested LKG/rollback.

Mapping: intents `I12,I13`; Hard Gates `HG14,HG15`; Work Packages `WP21,WP22,WP23`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-024** (HG14, task `WP21`, state `PASS_LOCAL`): Formal delivery requires authentic AES full-scope FSAR/trusted-runner registration, same-digest acceptance binding, Mission Gate receipt and tested LKG/rollback. Raw expectation: `raw/AC-REQ-024.json`.
- **AC-HG-15** (HG15, task `WP15`, state `PASS_LOCAL`): HG15 Formal AES FSAR/Mission binding passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks. Raw expectation: `raw/hg15/case.json`.
- **AC-WP21** (HG14, task `WP21`, state `PASS_LOCAL`): WP21 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP21.json`.
- **AC-WP22** (HG15, task `WP22`, state `PASS_LOCAL`): WP22 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP22.json`.
- **AC-R3-F09** (HG14, task `WP21`, state `PASS_LOCAL`): Authentic AES FSAR, trusted-runner registration, same-digest Mission binding and tested LKG rollback exist. Raw expectation: `raw/r3/F09.json`.
- **AC-STAGE-FINAL** (HG15, task `WP22`, state `PASS_LOCAL`): All mandatory WPs, PG dispositions, A/B/C benchmarks and HG01-HG15 exact cases pass; final full-scope acceptance is not satisfied by any earlier stage. Raw expectation: `raw/stage/final.json`.
- **AC-R5-F09** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F09: Authentic AES FSAR/Mission/LKG acceptance absent; structured closure receipt evidence/loop/r5/closure/R3-F09.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F09.json`.

### Requirement: REQ-APGGE-025

The APGGE engineering system SHALL satisfy: CI is least privilege with pinned actions, no secrets on untrusted PRs, aggregate no-skip/no-neutral gate, same-SHA merge_group coverage and protected required checks.

Mapping: intents `I15`; Hard Gates `HG14`; Work Packages `WP21,WP22,WP23`; Oracle `ci`.

#### Acceptance scenarios

- **AC-REQ-025** (HG14, task `WP21`, state `PASS_LOCAL`): CI is least privilege with pinned actions, no secrets on untrusted PRs, aggregate no-skip/no-neutral gate, same-SHA merge_group coverage and protected required checks. Raw expectation: `raw/AC-REQ-025.json`.
- **AC-R3-F17** (HG14, task `WP21`, state `PASS_LOCAL`): Ruleset, branch protection, required checks, expected app and release immutability are raw-readback verified; skipped/neutral/stale checks fail. Raw expectation: `raw/r3/F17.json`.
- **AC-R5-F17** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F17: CI ruleset/protection/required checks/release immutability not enforced; structured closure receipt evidence/loop/r5/closure/R3-F17.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F17.json`.

### Requirement: REQ-APGGE-026

The APGGE engineering system SHALL satisfy: JIT orchestration + HARNESS + LOOP + dynamic DAG: exact capability triggers, scoped write ownership, resumable checkpoint/lease/effect reconciliation, deterministic stop on exhaustion and no blind UNKNOWN retry.

Mapping: intents `I11,I12`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP16,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-026** (HG14, task `WP00`, state `PASS_LOCAL`): JIT orchestration + HARNESS + LOOP + dynamic DAG: exact capability triggers, scoped write ownership, resumable checkpoint/lease/effect reconciliation, deterministic stop on exhaustion and no blind UNKNOWN retry. Raw expectation: `raw/AC-REQ-026.json`.

### Requirement: REQ-APGGE-027

The APGGE engineering system SHALL satisfy: Domain contracts for game brief, art direction, recipe, visual defect and evidence use JSON Schema 2020-12 and reference AES authority fields without creating a parallel authority schema.

Mapping: intents `I07,I12`; Hard Gates `HG06,HG07,HG14`; Work Packages `WP02,WP03,WP05,WP06,WP15`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-027** (HG06, task `WP02`, state `PASS_LOCAL`): Domain contracts for game brief, art direction, recipe, visual defect and evidence use JSON Schema 2020-12 and reference AES authority fields without creating a parallel authority schema. Raw expectation: `raw/AC-REQ-027.json`.

### Requirement: REQ-APGGE-028

The APGGE engineering system SHALL satisfy: Clean repository build/install/run is reproducible and offline for normal play; the shipped game does not require Codex/AES/CKRS/DeepSeek API at runtime.

Mapping: intents `I13`; Hard Gates `HG02,HG06,HG12,HG13`; Work Packages `WP01,WP04,WP21,WP23`; Oracle `functional`.

#### Acceptance scenarios

- **AC-REQ-028** (HG02, task `WP01`, state `PASS_LOCAL`): Clean repository build/install/run is reproducible and offline for normal play; the shipped game does not require Codex/AES/CKRS/DeepSeek API at runtime. Raw expectation: `raw/AC-REQ-028.json`.

### Requirement: REQ-APGGE-029

The APGGE engineering system SHALL satisfy: Risk register CR01-CR20 records owner role, trigger, closure evidence and fail-closed degradation; no CR closes from prose alone.

Mapping: intents `I12,I14`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP03,WP21,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-029** (HG14, task `WP00`, state `PASS_LOCAL`): Risk register CR01-CR20 records owner role, trigger, closure evidence and fail-closed degradation; no CR closes from prose alone. Raw expectation: `raw/AC-REQ-029.json`.

### Requirement: REQ-APGGE-030

The APGGE engineering system SHALL satisfy: No duplicate scheduler, daemon, task store, mission state machine, canonical writer or fourth AES runtime is introduced by APGGE.

Mapping: intents `I06,I15`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-030** (HG14, task `WP00`, state `PASS_LOCAL`): No duplicate scheduler, daemon, task store, mission state machine, canonical writer or fourth AES runtime is introduced by APGGE. Raw expectation: `raw/AC-REQ-030.json`.
- **AC-GOV-02** (HG14, task `WP02`, state `PASS_LOCAL`): No additional scheduler, daemon, task store or mission state machine exists. Raw expectation: `raw/governance/no_fourth_runtime.json`.

### Requirement: REQ-APGGE-031

The APGGE engineering system SHALL satisfy: All tools, technologies, selections, workflows and open-source projects are named with owner, disposition, trigger, qualification evidence, fallback and anti-degradation rule.

Mapping: intents `I02,I15`; Hard Gates `HG07,HG14`; Work Packages `WP03,WP21`; Oracle `toolchain`.

#### Acceptance scenarios

- **AC-REQ-031** (HG07, task `WP03`, state `PASS_LOCAL`): All tools, technologies, selections, workflows and open-source projects are named with owner, disposition, trigger, qualification evidence, fallback and anti-degradation rule. Raw expectation: `raw/AC-REQ-031.json`.
- **AC-R3-F06** (HG06, task `WP03`, state `PASS_LOCAL`): Required external providers are named, pinned, probed, consumed, evidenced and roll-backable; candidates or selected-only are rejected. Raw expectation: `raw/r3/F06.json`.
- **AC-R5-F06** (HG06, task `WP03`, state `PASS_LOCAL`): R5 closure R3-F06: External-First production providers not qualified and consumed; structured closure receipt evidence/loop/r5/closure/R3-F06.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F06.json`.

### Requirement: REQ-APGGE-032

The APGGE engineering system SHALL satisfy: Structural verifiers return STRUCTURAL_PASS_ONLY and cannot manufacture Mission acceptance, host attestation, product release or semantic visual PASS.

Mapping: intents `I12,I16`; Hard Gates `HG14,HG15`; Work Packages `WP15,WP21,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-032** (HG14, task `WP15`, state `PASS_LOCAL`): Structural verifiers return STRUCTURAL_PASS_ONLY and cannot manufacture Mission acceptance, host attestation, product release or semantic visual PASS. Raw expectation: `raw/AC-REQ-032.json`.
- **AC-T01** (HG01, task `WP15`, state `PASS_LOCAL`): Regression negative T01 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T01.json`.
- **AC-T02** (HG02, task `WP15`, state `PASS_LOCAL`): Regression negative T02 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T02.json`.
- **AC-T03** (HG03, task `WP15`, state `PASS_LOCAL`): Regression negative T03 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T03.json`.
- **AC-T04** (HG05, task `WP15`, state `PASS_LOCAL`): Regression negative T04 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T04.json`.
- **AC-T05** (HG05, task `WP15`, state `PASS_LOCAL`): Regression negative T05 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T05.json`.
- **AC-T06** (HG06, task `WP15`, state `PASS_LOCAL`): Regression negative T06 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T06.json`.
- **AC-T07** (HG07, task `WP15`, state `PASS_LOCAL`): Regression negative T07 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T07.json`.
- **AC-T08** (HG08, task `WP15`, state `PASS_LOCAL`): Regression negative T08 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T08.json`.
- **AC-T09** (HG09, task `WP15`, state `PASS_LOCAL`): Regression negative T09 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T09.json`.
- **AC-T10** (HG11, task `WP15`, state `PASS_LOCAL`): Regression negative T10 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T10.json`.
- **AC-T11** (HG12, task `WP15`, state `PASS_LOCAL`): Regression negative T11 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T11.json`.
- **AC-T12** (HG10, task `WP15`, state `PASS_LOCAL`): Regression negative T12 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T12.json`.
- **AC-T13** (HG13, task `WP15`, state `PASS_LOCAL`): Regression negative T13 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T13.json`.
- **AC-T14** (HG14, task `WP15`, state `PASS_LOCAL`): Regression negative T14 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T14.json`.
- **AC-T15** (HG13, task `WP15`, state `PASS_LOCAL`): Regression negative T15 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T15.json`.
- **AC-T16** (HG13, task `WP15`, state `PASS_LOCAL`): Regression negative T16 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T16.json`.
- **AC-T17** (HG06, task `WP15`, state `PASS_LOCAL`): Regression negative T17 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T17.json`.
- **AC-T18** (HG14, task `WP15`, state `PASS_LOCAL`): Regression negative T18 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T18.json`.
- **AC-T19** (HG14, task `WP15`, state `PASS_LOCAL`): Regression negative T19 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T19.json`.
- **AC-T20** (HG10, task `WP15`, state `PASS_LOCAL`): Regression negative T20 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T20.json`.
- **AC-T21** (HG15, task `WP15`, state `PASS_LOCAL`): Regression negative T21 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T21.json`.
- **AC-T22** (HG07, task `WP15`, state `PASS_LOCAL`): Regression negative T22 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T22.json`.
- **AC-T23** (HG14, task `WP15`, state `PASS_LOCAL`): Regression negative T23 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T23.json`.
- **AC-T24** (HG13, task `WP15`, state `PASS_LOCAL`): Regression negative T24 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS. Raw expectation: `raw/regression/T24.json`.

### Requirement: REQ-APGGE-033

The APGGE engineering system SHALL satisfy: Reverse source audit maps every Owner intent/decision to requirements/cases and records locale, SHA-256, conflicts, rejected proposals and unresolved external claims.

Mapping: intents `I14,I16`; Hard Gates `HG01,HG14`; Work Packages `WP02,WP21`; Oracle `research`.

#### Acceptance scenarios

- **AC-REQ-033** (HG01, task `WP02`, state `PASS_LOCAL`): Reverse source audit maps every Owner intent/decision to requirements/cases and records locale, SHA-256, conflicts, rejected proposals and unresolved external claims. Raw expectation: `raw/AC-REQ-033.json`.
- **AC-R3-F16** (HG06, task `WP00`, state `PASS_LOCAL`): Compiler runtime/tree/argv and bundle source refs are bound and traceable; non-empty discovery refs and source-specific AC-T fixtures exist. Raw expectation: `raw/r3/F16.json`.
- **AC-R5-F16** (HG06, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F16: Compiler runtime/provenance and discovery refs drift; structured closure receipt evidence/loop/r5/closure/R3-F16.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F16.json`.

### Requirement: REQ-APGGE-034

The APGGE engineering system SHALL satisfy: Full-scope non-shrinking final construction: staged execution is allowed, but all 24 WPs, dependency splits, applicable PG capabilities, A/B/C works, and hard gates remain mandatory for final acceptance; optional/deferred cannot silently remove core scope.

Mapping: intents `I01,I05,I12`; Hard Gates `HG01,HG14,HG15`; Work Packages `WP00,WP01,WP02,WP03,WP04,WP05,WP06,WP07,WP08,WP09,WP10,WP11,WP12,WP13,WP14,WP15,WP16,WP17,WP18,WP19,WP20,WP21,WP22,WP23`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-034** (HG01, task `WP00`, state `PASS_LOCAL`): Full-scope non-shrinking final construction: staged execution is allowed, but all 24 WPs, dependency splits, applicable PG capabilities, A/B/C works, and hard gates remain mandatory for final acceptance; optional/deferred cannot silently remove core scope. Raw expectation: `raw/AC-REQ-034.json`.
- **AC-R3-F01** (HG01, task `WP00`, state `PASS_LOCAL`): Full blueprint scope is enforced without slice substitution; closed only when all 24 WPs, dependency splits, applicable PG dispositions, A/B/C and HG01-HG15 have exact final evidence. Raw expectation: `raw/r3/F01.json`.
- **AC-STAGE-FINAL** (HG15, task `WP22`, state `PASS_LOCAL`): All mandatory WPs, PG dispositions, A/B/C benchmarks and HG01-HG15 exact cases pass; final full-scope acceptance is not satisfied by any earlier stage. Raw expectation: `raw/stage/final.json`.
- **AC-R5-F01** (HG01, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F01: Full blueprint scope not delivered; slice must not substitute full final evidence; structured closure receipt evidence/loop/r5/closure/R3-F01.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F01.json`.

### Requirement: REQ-APGGE-035

The APGGE engineering system SHALL satisfy: Delivery pack contains playable build, complete source, recipes, provenance, GDD/art direction, controls/user guide, quality evidence, reproduction instructions and LKG.

Mapping: intents `I01,I12`; Hard Gates `HG02,HG06,HG07,HG14,HG15`; Work Packages `WP17,WP18,WP20,WP21,WP22,WP23`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-035** (HG02, task `WP17`, state `PASS_LOCAL`): Delivery pack contains playable build, complete source, recipes, provenance, GDD/art direction, controls/user guide, quality evidence, reproduction instructions and LKG. Raw expectation: `raw/AC-REQ-035.json`.
- **AC-WP23** (HG14, task `WP23`, state `PASS_LOCAL`): WP23 exit gate passes with exact raw evidence, no stale or self-signed receipt. Raw expectation: `raw/workpackages/WP23.json`.

### Requirement: REQ-APGGE-036

The APGGE engineering system SHALL satisfy: Canonical engineering truth MUST resolve from actual probes: AES/CKRS/compiler/profile/pin/manifest/generator/status projections remain mutually consistent; no document may claim unbound, bound, installed, qualified or reproducible contrary to observed state; an isolated rebuild MUST reproduce canonical AMBP tables without regression.

Mapping: intents `I06,I14,I16`; Hard Gates `HG14`; Work Packages `WP00,WP02,WP21`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-036** (HG14, task `WP00`, state `PASS_LOCAL`): Canonical engineering truth MUST resolve from actual probes: AES/CKRS/compiler/profile/pin/manifest/generator/status projections remain mutually consistent; no document may claim unbound, bound, installed, qualified or reproducible contrary to observed state; an isolated rebuild MUST reproduce canonical AMBP tables without regression. Raw expectation: `raw/AC-REQ-036.json`.
- **AC-R3-F18** (HG14, task `WP02`, state `PASS_LOCAL`): Canonical generator reproduces 60-row tool table and R4 AMBP tables exactly in isolated rebuild; no regression to stale 50-row/0.7-only state. Raw expectation: `raw/r3/F18.json`.
- **AC-R3-F19** (HG14, task `WP00`, state `PASS_LOCAL`): AES profile binding, product pin and docs truthfully record CKRS 0.6.0 explicit vs 0.7.0 default drift; no false unbound or consumed claim. Raw expectation: `raw/r3/F19.json`.
- **AC-R3-F23** (HG14, task `WP00`, state `PASS_LOCAL`): AES doctor context records scope and repo-vs-profile bundle digests; it must not claim repo bundle binding without matching digest. Raw expectation: `raw/r3/F23.json`.
- **AC-R3-F28** (HG12, task `WP21`, state `PASS_LOCAL`): Current vs historical controls are unambiguous, stale numeric claims fail lint, package/manifest exact-set is synchronized and bundle-size budget is tracked. Raw expectation: `raw/r3/F28.json`.
- **AC-R5-F18** (HG14, task `WP02`, state `PASS_LOCAL`): R5 closure R3-F18: Documented rebuild generator regresses canonical truth; structured closure receipt evidence/loop/r5/closure/R3-F18.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F18.json`.
- **AC-R5-F19** (HG14, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F19: CKRS profile default binding conflicts with declared product pin; structured closure receipt evidence/loop/r5/closure/R3-F19.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F19.json`.
- **AC-R5-F23** (HG14, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F23: AES doctor bundle digest is not bound to repo bundle; structured closure receipt evidence/loop/r5/closure/R3-F23.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F23.json`.
- **AC-R5-F28** (HG12, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F28: Historical control/hygiene drift and package/manifest exact-set gaps; structured closure receipt evidence/loop/r5/closure/R3-F28.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F28.json`.

### Requirement: REQ-APGGE-037

The APGGE engineering system SHALL satisfy: Evidence integrity MUST bind every material receipt to commit, run or local run id, command, input digest and output digest; text manifests MUST normalize LF/CRLF consistently and verify the committed manifest in CI; remote readback MUST cover the exact main, tag, release, CI and protection state rather than a stale commit.

Mapping: intents `I12,I14,I16`; Hard Gates `HG14`; Work Packages `WP02,WP21,WP22`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-037** (HG14, task `WP02`, state `PASS_LOCAL`): Evidence integrity MUST bind every material receipt to commit, run or local run id, command, input digest and output digest; text manifests MUST normalize LF/CRLF consistently and verify the committed manifest in CI; remote readback MUST cover the exact main, tag, release, CI and protection state rather than a stale commit. Raw expectation: `raw/AC-REQ-037.json`.
- **AC-R3-F20** (HG14, task `WP02`, state `PASS_LOCAL`): Status projections derive from auditable input records, cite evidence locators and keep unexecuted cases NOT_RUN; no hand-coded truth without provenance. Raw expectation: `raw/r3/F20.json`.
- **AC-R3-F21** (HG14, task `WP21`, state `PASS_LOCAL`): Fresh remote readback binds exact main/tag/release/CI SHA and assets; stale receipt cannot close a newer commit. Raw expectation: `raw/r3/F21.json`.
- **AC-R3-F22** (HG14, task `WP21`, state `PASS_LOCAL`): Manifest normalizes LF/CRLF text hashing consistently, verifies the committed manifest in CI, and core receipts bind commit/run/command/input digest. Raw expectation: `raw/r3/F22.json`.
- **AC-R3-F28** (HG12, task `WP21`, state `PASS_LOCAL`): Current vs historical controls are unambiguous, stale numeric claims fail lint, package/manifest exact-set is synchronized and bundle-size budget is tracked. Raw expectation: `raw/r3/F28.json`.
- **AC-R5-F20** (HG14, task `WP02`, state `PASS_LOCAL`): R5 closure R3-F20: Status projections are hard-coded without provenance; structured closure receipt evidence/loop/r5/closure/R3-F20.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F20.json`.
- **AC-R5-F21** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F21: Remote readback stale or misbound to old commit; structured closure receipt evidence/loop/r5/closure/R3-F21.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F21.json`.
- **AC-R5-F22** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F22: Manifest CRLF/LF drift and receipts lack commit/run/input binding; structured closure receipt evidence/loop/r5/closure/R3-F22.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F22.json`.
- **AC-R5-F28** (HG12, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F28: Historical control/hygiene drift and package/manifest exact-set gaps; structured closure receipt evidence/loop/r5/closure/R3-F28.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F28.json`.

### Requirement: REQ-APGGE-038

The APGGE engineering system SHALL satisfy: All documentation, launcher, HUD, labels and build metadata MUST agree on scope: prototypes cannot be labelled Benchmark B/C or formal acceptance when they are not; claims lint MUST scan runtime UI strings and reject contradictions before acceptance.

Mapping: intents `I01,I14,I16`; Hard Gates `HG01,HG14`; Work Packages `WP01,WP21`; Oracle `claims`.

#### Acceptance scenarios

- **AC-REQ-038** (HG01, task `WP01`, state `PASS_LOCAL`): All documentation, launcher, HUD, labels and build metadata MUST agree on scope: prototypes cannot be labelled Benchmark B/C or formal acceptance when they are not; claims lint MUST scan runtime UI strings and reject contradictions before acceptance. Raw expectation: `raw/AC-REQ-038.json`.
- **AC-R3-F15** (HG01, task `WP01`, state `PASS_LOCAL`): Runtime HUD/menu/docs never mislabel prototypes as Benchmark B/C or formal acceptance; claims lint rejects runtime UI contradictions. Raw expectation: `raw/r3/F15.json`.
- **AC-R5-F15** (HG01, task `WP01`, state `PASS_LOCAL`): R5 closure R3-F15: Runtime HUD still labels prototypes as Benchmark B/C; structured closure receipt evidence/loop/r5/closure/R3-F15.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F15.json`.

### Requirement: REQ-APGGE-039

The APGGE engineering system SHALL satisfy: Every game state deserializer MUST enforce complete semantic invariants and reject invalid payloads with load=false without mutating state or visuals; documented controls, focus/blur, HUD mute/aria/toast/restart and replay MUST be tested; deterministic replay MUST use fixed-step simulation and unified seeded streams.

Mapping: intents `I09,I11,I14`; Hard Gates `HG02,HG03,HG04,HG11,HG13`; Work Packages `WP04,WP09,WP10,WP11,WP21`; Oracle `functional`.

#### Acceptance scenarios

- **AC-REQ-039** (HG02, task `WP04`, state `PASS_LOCAL`): Every game state deserializer MUST enforce complete semantic invariants and reject invalid payloads with load=false without mutating state or visuals; documented controls, focus/blur, HUD mute/aria/toast/restart and replay MUST be tested; deterministic replay MUST use fixed-step simulation and unified seeded streams. Raw expectation: `raw/AC-REQ-039.json`.
- **AC-R3-F25** (HG02, task `WP04`, state `PASS_LOCAL`): Documented controls, mute/aria/toast/blur and replay determinism pass; fixed-step/unified seed streams yield identical state trajectory. Raw expectation: `raw/r3/F25.json`.
- **AC-R5-F13** (HG03, task `WP09`, state `PASS_LOCAL`): R5 closure R3-F13: Save deserialization semantic invariants incomplete; structured closure receipt evidence/loop/r5/closure/R3-F13.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F13.json`.
- **AC-R5-F25** (HG02, task `WP04`, state `PASS_LOCAL`): R5 closure R3-F25: Controls, accessibility and deterministic replay gaps; structured closure receipt evidence/loop/r5/closure/R3-F25.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F25.json`.

### Requirement: REQ-APGGE-040

The APGGE engineering system SHALL satisfy: Runtime lifecycle and visual correctness MUST be verified: essential functional lights survive software fallback or priority budgeting, camera aspect updates on resize, materials/textures/geometries are cached and disposed, resource counts remain bounded, and mutating debug APIs are QA-only rather than exposed in production.

Mapping: intents `I03,I09,I13`; Hard Gates `HG02,HG03,HG11,HG12`; Work Packages `WP04,WP07,WP10,WP13a`; Oracle `performance`.

#### Acceptance scenarios

- **AC-REQ-040** (HG02, task `WP04`, state `PASS_LOCAL`): Runtime lifecycle and visual correctness MUST be verified: essential functional lights survive software fallback or priority budgeting, camera aspect updates on resize, materials/textures/geometries are cached and disposed, resource counts remain bounded, and mutating debug APIs are QA-only rather than exposed in production. Raw expectation: `raw/AC-REQ-040.json`.
- **AC-R3-F14** (HG02, task `WP04`, state `PASS_LOCAL`): Essential lights survive software fallback, resize updates camera aspect, resources stay bounded, and production debug mutators are gated. Raw expectation: `raw/r3/F14.json`.
- **AC-R5-F14** (HG02, task `WP04`, state `PASS_LOCAL`): R5 closure R3-F14: Runtime light budget, resize, lifecycle and debug gating defects; structured closure receipt evidence/loop/r5/closure/R3-F14.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F14.json`.

### Requirement: REQ-APGGE-041

The APGGE engineering system SHALL satisfy: Parallel test isolation and security scanning MUST fail closed: mutation/test suites must use isolated temp roots or ignore mutation temp directories so concurrent runs cannot race or pollute canonical state; secret scanning must reject missing deny-file input, cover .env, extensionless, history and high-signal secret patterns, record coverage metadata and pass negative fixtures.

Mapping: intents `I14,I15,I16`; Hard Gates `HG12,HG14`; Work Packages `WP12,WP21`; Oracle `security`.

#### Acceptance scenarios

- **AC-REQ-041** (HG12, task `WP12`, state `PASS_LOCAL`): Parallel test isolation and security scanning MUST fail closed: mutation/test suites must use isolated temp roots or ignore mutation temp directories so concurrent runs cannot race or pollute canonical state; secret scanning must reject missing deny-file input, cover .env, extensionless, history and high-signal secret patterns, record coverage metadata and pass negative fixtures. Raw expectation: `raw/AC-REQ-041.json`.
- **AC-R3-F26** (HG14, task `WP21`, state `PASS_LOCAL`): Structural and product mutation suites use isolated temp roots and pass concurrently with no leftover workspace directories. Raw expectation: `raw/r3/F26.json`.
- **AC-R3-F27** (HG12, task `WP12`, state `PASS_LOCAL`): Secret scan fails closed on missing deny-file, covers .env/extensionless/history/high-signal secrets, records coverage and rejects fake-secret fixtures; deeper adapter/UI tests exist. Raw expectation: `raw/r3/F27.json`.
- **AC-R5-F26** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F26: Mutation suites race on repo-local temp directories; structured closure receipt evidence/loop/r5/closure/R3-F26.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F26.json`.
- **AC-R5-F27** (HG12, task `WP12`, state `PASS_LOCAL`): R5 closure R3-F27: Secret scanner and test depth insufficient; structured closure receipt evidence/loop/r5/closure/R3-F27.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F27.json`.

### Requirement: REQ-APGGE-042

The APGGE engineering system SHALL satisfy: Full-scope staged convergence MUST be explicit: M0-M5 and AC-STAGE-FINAL are sequencing gates only; any stage completion only unlocks the next stage or a labelled preview and SHALL NEVER satisfy final mission acceptance, public release or remove remaining WPs, applicable PG required/N-A triage, A/B/C benchmarks or HG01-HG15; AC-STAGE-FINAL requires the complete mandatory union.

Mapping: intents `I01,I05,I12`; Hard Gates `HG01,HG14,HG15`; Work Packages `WP00,WP01,WP02,WP03,WP04,WP05,WP06,WP07,WP08,WP09,WP10,WP11,WP12,WP13,WP14,WP15,WP16,WP17,WP18,WP19,WP20,WP21,WP22,WP23,WP08a,WP13a`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-042** (HG01, task `WP00`, state `PASS_LOCAL`): Full-scope staged convergence MUST be explicit: M0-M5 and AC-STAGE-FINAL are sequencing gates only; any stage completion only unlocks the next stage or a labelled preview and SHALL NEVER satisfy final mission acceptance, public release or remove remaining WPs, applicable PG required/N-A triage, A/B/C benchmarks or HG01-HG15; AC-STAGE-FINAL requires the complete mandatory union. Raw expectation: `raw/AC-REQ-042.json`.
- **AC-STAGE-M0** (HG14, task `WP02`, state `PASS_LOCAL`): Stage M0 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations. Raw expectation: `raw/stage/m0.json`.
- **AC-STAGE-M1** (HG14, task `WP07`, state `PASS_LOCAL`): Stage M1 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations. Raw expectation: `raw/stage/m1.json`.
- **AC-STAGE-M2** (HG14, task `WP11`, state `PASS_LOCAL`): Stage M2 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations. Raw expectation: `raw/stage/m2.json`.
- **AC-STAGE-M3** (HG14, task `WP15`, state `PASS_LOCAL`): Stage M3 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations. Raw expectation: `raw/stage/m3.json`.
- **AC-STAGE-M4** (HG14, task `WP17`, state `PASS_LOCAL`): Stage M4 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations. Raw expectation: `raw/stage/m4.json`.
- **AC-STAGE-M5** (HG14, task `WP21`, state `PASS_LOCAL`): Stage M5 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations. Raw expectation: `raw/stage/m5.json`.
- **AC-STAGE-FINAL** (HG15, task `WP22`, state `PASS_LOCAL`): All mandatory WPs, PG dispositions, A/B/C benchmarks and HG01-HG15 exact cases pass; final full-scope acceptance is not satisfied by any earlier stage. Raw expectation: `raw/stage/final.json`.

### Requirement: REQ-APGGE-043

The APGGE engineering system SHALL satisfy: After Owner-authorized adversarial self-check, the new AMBP revision MAY be promoted to MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION; promotion MUST record the Owner authority, canonical revision, compiled bundle digest, active self-check and claim boundary, and SHALL NOT imply game product acceptance, AES Mission acceptance, host attestation or permission to move release tags.

Mapping: intents `I06,I12,I15`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP22,WP23`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-043** (HG14, task `WP00`, state `PASS_LOCAL`): After Owner-authorized adversarial self-check, the new AMBP revision MAY be promoted to MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION; promotion MUST record the Owner authority, canonical revision, compiled bundle digest, active self-check and claim boundary, and SHALL NOT imply game product acceptance, AES Mission acceptance, host attestation or permission to move release tags. Raw expectation: `raw/AC-REQ-043.json`.

### Requirement: REQ-APGGE-044

The APGGE engineering system SHALL satisfy: All 60 PG capability IDs SHALL be required and consumed at runtime: every PG01..PG60 SHALL have a deterministic recipe implementation, an actual game geometry/material/lighting/animation/audio/UX consumer call and per-ID trace evidence; catalog-only, test-only, preview-only or vacuous collection SHALL fail.

Mapping: intents `I03,I07,I10`; Hard Gates `HG05,HG06,HG08`; Work Packages `WP05,WP06,WP07,WP19,WP21`; Oracle `structural+visual`.

#### Acceptance scenarios

- **AC-REQ-044** (HG05, task `WP05`, state `PASS_LOCAL`): All 60 PG capability IDs SHALL be required and consumed at runtime: every PG01..PG60 SHALL have a deterministic recipe implementation, an actual game geometry/material/lighting/animation/audio/UX consumer call and per-ID trace evidence; catalog-only, test-only, preview-only or vacuous collection SHALL fail. Raw expectation: `raw/AC-REQ-044.json`.
- **AC-R5-F02** (HG05, task `WP05`, state `PASS_LOCAL`): R5 closure R3-F02: 60 PG numeric calculators are unconsumed and required/N/A triage is absent; structured closure receipt evidence/loop/r5/closure/R3-F02.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F02.json`.

### Requirement: REQ-APGGE-045

The APGGE engineering system SHALL satisfy: The procedural asset pipeline SHALL deterministically rebuild valid glTF 2.0 GLB assets from checked-in recipes, seeds and tool locks, validate GLB magic/version/hash plus UV/PBR/LOD/rig/animation/collision provenance, and import those GLBs into the playable runtime; asset existence or screenshots SHALL not substitute for runtime import and consumption.

Mapping: intents `I03,I07`; Hard Gates `HG05,HG06,HG08`; Work Packages `WP05,WP07,WP10,WP19`; Oracle `structural`.

#### Acceptance scenarios

- **AC-REQ-045** (HG05, task `WP05`, state `PASS_LOCAL`): The procedural asset pipeline SHALL deterministically rebuild valid glTF 2.0 GLB assets from checked-in recipes, seeds and tool locks, validate GLB magic/version/hash plus UV/PBR/LOD/rig/animation/collision provenance, and import those GLBs into the playable runtime; asset existence or screenshots SHALL not substitute for runtime import and consumption. Raw expectation: `raw/AC-REQ-045.json`.
- **AC-R5-F10** (HG05, task `WP05`, state `PASS_LOCAL`): R5 closure R3-F10: Scalable procedural asset pipeline is missing; structured closure receipt evidence/loop/r5/closure/R3-F10.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F10.json`.

### Requirement: REQ-APGGE-046

The APGGE engineering system SHALL satisfy: External-First toolchain qualification SHALL probe, pin, consume and roll back locally available Blender, Godot and FFmpeg, and SHALL record a same-oracle code-native adapter when a local executable is absent; named, installed or selected-only tools SHALL never be reported as consumed, and adapter fallback SHALL preserve equivalent output/oracle evidence.

Mapping: intents `I02,I03,I15`; Hard Gates `HG06,HG07,HG14`; Work Packages `WP03,WP05,WP10,WP18,WP21`; Oracle `toolchain`.

#### Acceptance scenarios

- **AC-REQ-046** (HG06, task `WP03`, state `PASS_LOCAL`): External-First toolchain qualification SHALL probe, pin, consume and roll back locally available Blender, Godot and FFmpeg, and SHALL record a same-oracle code-native adapter when a local executable is absent; named, installed or selected-only tools SHALL never be reported as consumed, and adapter fallback SHALL preserve equivalent output/oracle evidence. Raw expectation: `raw/AC-REQ-046.json`.
- **AC-R5-F06** (HG06, task `WP03`, state `PASS_LOCAL`): R5 closure R3-F06: External-First production providers not qualified and consumed; structured closure receipt evidence/loop/r5/closure/R3-F06.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F06.json`.
- **AC-R5-F16** (HG06, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F16: Compiler runtime/provenance and discovery refs drift; structured closure receipt evidence/loop/r5/closure/R3-F16.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F16.json`.
- **AC-R5-F19** (HG14, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F19: CKRS profile default binding conflicts with declared product pin; structured closure receipt evidence/loop/r5/closure/R3-F19.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F19.json`.
- **AC-R5-F24** (HG07, task `WP03`, state `PASS_LOCAL`): R5 closure R3-F24: TRC ledger is a coarse summary rather than per-tool receipts; structured closure receipt evidence/loop/r5/closure/R3-F24.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F24.json`.

### Requirement: REQ-APGGE-047

The APGGE engineering system SHALL satisfy: Benchmark A SHALL be the complete original Breakwater Protocol industrial exploration game with frozen full journey, progression, win/lose/retry/replay, documented controls, HUD/audio/motion feedback and visual gates, exercised through real input without teleport or direct-state shortcuts; a partial prototype SHALL not substitute.

Mapping: intents `I01,I09,I10`; Hard Gates `HG02,HG03,HG04,HG05,HG10,HG11`; Work Packages `WP09,WP10,WP11,WP12,WP17,WP21`; Oracle `functional+visual`.

#### Acceptance scenarios

- **AC-REQ-047** (HG02, task `WP09`, state `PASS_LOCAL`): Benchmark A SHALL be the complete original Breakwater Protocol industrial exploration game with frozen full journey, progression, win/lose/retry/replay, documented controls, HUD/audio/motion feedback and visual gates, exercised through real input without teleport or direct-state shortcuts; a partial prototype SHALL not substitute. Raw expectation: `raw/AC-REQ-047.json`.
- **AC-R5-F11** (HG02, task `WP09`, state `PASS_LOCAL`): R5 closure R3-F11: Benchmark A scale and full original journey not proven; structured closure receipt evidence/loop/r5/closure/R3-F11.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F11.json`.
- **AC-R5-F12** (HG02, task `WP12`, state `PASS_LOCAL`): R5 closure R3-F12: E2E evidence is mixed teleport/proxy and lacks full journey/video; structured closure receipt evidence/loop/r5/closure/R3-F12.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F12.json`.
- **AC-R5-F25** (HG02, task `WP04`, state `PASS_LOCAL`): R5 closure R3-F25: Controls, accessibility and deterministic replay gaps; structured closure receipt evidence/loop/r5/closure/R3-F25.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F25.json`.

### Requirement: REQ-APGGE-048

The APGGE engineering system SHALL satisfy: Benchmark B SHALL be the authorized Godot 4.8 legacy Windforge art remake that preserves the legacy gameplay/save baseline, passes a real headless project test and old/new paired art review, and satisfies all shared gates; the Three.js Windforge extra prototype or any non-Godot substitute SHALL fail.

Mapping: intents `I05,I09,I10`; Hard Gates `HG01,HG03,HG05,HG08,HG10,HG13`; Work Packages `WP05,WP18,WP19,WP21`; Oracle `functional+visual`.

#### Acceptance scenarios

- **AC-REQ-048** (HG01, task `WP05`, state `PASS_LOCAL`): Benchmark B SHALL be the authorized Godot 4.8 legacy Windforge art remake that preserves the legacy gameplay/save baseline, passes a real headless project test and old/new paired art review, and satisfies all shared gates; the Three.js Windforge extra prototype or any non-Godot substitute SHALL fail. Raw expectation: `raw/AC-REQ-048.json`.
- **AC-R5-F03** (HG03, task `WP18`, state `PASS_LOCAL`): R5 closure R3-F03: Benchmark B authorized Godot remake absent and web prototype cannot substitute; structured closure receipt evidence/loop/r5/closure/R3-F03.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F03.json`.

### Requirement: REQ-APGGE-049

The APGGE engineering system SHALL satisfy: Benchmark C SHALL be a sealed unseen original game package committed before reveal and evaluated unmodified against the frozen six-oracle harness with zero repository leakage or tuning; local sealed custody with external evaluation OPTIONAL_NONBLOCKING is permitted, but an in-repo pre-known prototype SHALL not substitute.

Mapping: intents `I01,I10`; Hard Gates `HG01,HG03,HG05,HG08,HG13,HG14`; Work Packages `WP19,WP20,WP21`; Oracle `functional`.

#### Acceptance scenarios

- **AC-REQ-049** (HG01, task `WP19`, state `PASS_LOCAL`): Benchmark C SHALL be a sealed unseen original game package committed before reveal and evaluated unmodified against the frozen six-oracle harness with zero repository leakage or tuning; local sealed custody with external evaluation OPTIONAL_NONBLOCKING is permitted, but an in-repo pre-known prototype SHALL not substitute. Raw expectation: `raw/AC-REQ-049.json`.
- **AC-R5-F04** (HG01, task `WP20`, state `PASS_LOCAL`): R5 closure R3-F04: Benchmark C external sealed holdout absent; structured closure receipt evidence/loop/r5/closure/R3-F04.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F04.json`.

### Requirement: REQ-APGGE-050

The APGGE engineering system SHALL satisfy: Reference Art, Target Art, Golden Art, visual/temporal calibration fixtures, six-Oracle calibration and performance budgets SHALL be frozen digest-bound before candidate implementation; the candidate SHALL not create or mutate its own Golden/oracle, and blind semantic/visual, temporal trace/video/audio and performance evidence SHALL be recorded.

Mapping: intents `I04,I07,I12`; Hard Gates `HG08,HG09,HG10,HG11,HG12,HG14`; Work Packages `WP08a,WP13a,WP13,WP14,WP15,WP21`; Oracle `visual+temporal+performance`.

#### Acceptance scenarios

- **AC-REQ-050** (HG08, task `WP08a`, state `PASS_LOCAL`): Reference Art, Target Art, Golden Art, visual/temporal calibration fixtures, six-Oracle calibration and performance budgets SHALL be frozen digest-bound before candidate implementation; the candidate SHALL not create or mutate its own Golden/oracle, and blind semantic/visual, temporal trace/video/audio and performance evidence SHALL be recorded. Raw expectation: `raw/AC-REQ-050.json`.
- **AC-R5-F05** (HG08, task `WP08a`, state `PASS_LOCAL`): R5 closure R3-F05: Reference/Target/Golden and calibrated visual/semantic judge not frozen; structured closure receipt evidence/loop/r5/closure/R3-F05.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F05.json`.
- **AC-R5-F12** (HG02, task `WP12`, state `PASS_LOCAL`): R5 closure R3-F12: E2E evidence is mixed teleport/proxy and lacks full journey/video; structured closure receipt evidence/loop/r5/closure/R3-F12.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F12.json`.
- **AC-R5-F14** (HG02, task `WP04`, state `PASS_LOCAL`): R5 closure R3-F14: Runtime light budget, resize, lifecycle and debug gating defects; structured closure receipt evidence/loop/r5/closure/R3-F14.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F14.json`.
- **AC-R5-F25** (HG02, task `WP04`, state `PASS_LOCAL`): R5 closure R3-F25: Controls, accessibility and deterministic replay gaps; structured closure receipt evidence/loop/r5/closure/R3-F25.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F25.json`.

### Requirement: REQ-APGGE-051

The APGGE engineering system SHALL satisfy: Performance acceptance SHALL use the local target profile NVIDIA GeForce GTX 1080 with ANGLE/D3D11 WebGL2 in real Chrome/Chromium and SHALL record cold/hot load, memory, p50/p95/p99 frame times, stability and zero crash against frozen budgets; SwiftShader or another software renderer SHALL fail HG12.

Mapping: intents `I13`; Hard Gates `HG12`; Work Packages `WP04,WP13a,WP15,WP21`; Oracle `performance`.

#### Acceptance scenarios

- **AC-REQ-051** (HG12, task `WP04`, state `PASS_LOCAL`): Performance acceptance SHALL use the local target profile NVIDIA GeForce GTX 1080 with ANGLE/D3D11 WebGL2 in real Chrome/Chromium and SHALL record cold/hot load, memory, p50/p95/p99 frame times, stability and zero crash against frozen budgets; SwiftShader or another software renderer SHALL fail HG12. Raw expectation: `raw/AC-REQ-051.json`.
- **AC-R5-F08** (HG12, task `WP13a`, state `PASS_LOCAL`): R5 closure R3-F08: Target GPU profile and performance evidence absent; structured closure receipt evidence/loop/r5/closure/R3-F08.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F08.json`.
- **AC-R5-F14** (HG02, task `WP04`, state `PASS_LOCAL`): R5 closure R3-F14: Runtime light budget, resize, lifecycle and debug gating defects; structured closure receipt evidence/loop/r5/closure/R3-F14.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F14.json`.

### Requirement: REQ-APGGE-052

The APGGE engineering system SHALL satisfy: Every dependency, generated asset, tool and model SHALL have an explicit license/rights/attribution disposition and provenance bound to the current revision; SPDX/CycloneDX-compatible SBOM, local OSV/REUSE-equivalent audit and exact-set rights register SHALL pass locally with no unresolved/quarantined core item; external legal review is OPTIONAL_NONBLOCKING and local checks SHALL not be called legal certification.

Mapping: intents `I02,I12,I15`; Hard Gates `HG06,HG07,HG14`; Work Packages `WP00,WP03,WP21,WP23`; Oracle `rights`.

#### Acceptance scenarios

- **AC-REQ-052** (HG06, task `WP00`, state `PASS_LOCAL`): Every dependency, generated asset, tool and model SHALL have an explicit license/rights/attribution disposition and provenance bound to the current revision; SPDX/CycloneDX-compatible SBOM, local OSV/REUSE-equivalent audit and exact-set rights register SHALL pass locally with no unresolved/quarantined core item; external legal review is OPTIONAL_NONBLOCKING and local checks SHALL not be called legal certification. Raw expectation: `raw/AC-REQ-052.json`.
- **AC-R5-F07** (HG07, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F07: Owner license, OSV, REUSE and asset/dependency rights unresolved; structured closure receipt evidence/loop/r5/closure/R3-F07.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F07.json`.

### Requirement: REQ-APGGE-053

The APGGE engineering system SHALL satisfy: CI and evidence SHALL fail closed: pinned least-privilege workflow, same-SHA and merge_group coverage, committed LF/CRLF-normalized manifest verification, aggregate no-skip/no-cancel/no-neutral, isolated concurrent mutation suites, claims/rights/secret negative fixtures, and receipts binding revision, producer, run id, command, input/output SHA-256 and status; stale, forged or R2/R4-only receipts SHALL not close R5.

Mapping: intents `I12,I14,I15`; Hard Gates `HG14`; Work Packages `WP02,WP12,WP21,WP22`; Oracle `ci+governance`.

#### Acceptance scenarios

- **AC-REQ-053** (HG14, task `WP02`, state `PASS_LOCAL`): CI and evidence SHALL fail closed: pinned least-privilege workflow, same-SHA and merge_group coverage, committed LF/CRLF-normalized manifest verification, aggregate no-skip/no-cancel/no-neutral, isolated concurrent mutation suites, claims/rights/secret negative fixtures, and receipts binding revision, producer, run id, command, input/output SHA-256 and status; stale, forged or R2/R4-only receipts SHALL not close R5. Raw expectation: `raw/AC-REQ-053.json`.
- **AC-R5-F16** (HG06, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F16: Compiler runtime/provenance and discovery refs drift; structured closure receipt evidence/loop/r5/closure/R3-F16.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F16.json`.
- **AC-R5-F17** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F17: CI ruleset/protection/required checks/release immutability not enforced; structured closure receipt evidence/loop/r5/closure/R3-F17.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F17.json`.
- **AC-R5-F18** (HG14, task `WP02`, state `PASS_LOCAL`): R5 closure R3-F18: Documented rebuild generator regresses canonical truth; structured closure receipt evidence/loop/r5/closure/R3-F18.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F18.json`.
- **AC-R5-F20** (HG14, task `WP02`, state `PASS_LOCAL`): R5 closure R3-F20: Status projections are hard-coded without provenance; structured closure receipt evidence/loop/r5/closure/R3-F20.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F20.json`.
- **AC-R5-F21** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F21: Remote readback stale or misbound to old commit; structured closure receipt evidence/loop/r5/closure/R3-F21.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F21.json`.
- **AC-R5-F22** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F22: Manifest CRLF/LF drift and receipts lack commit/run/input binding; structured closure receipt evidence/loop/r5/closure/R3-F22.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F22.json`.
- **AC-R5-F23** (HG14, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F23: AES doctor bundle digest is not bound to repo bundle; structured closure receipt evidence/loop/r5/closure/R3-F23.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F23.json`.
- **AC-R5-F26** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F26: Mutation suites race on repo-local temp directories; structured closure receipt evidence/loop/r5/closure/R3-F26.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F26.json`.
- **AC-R5-F27** (HG12, task `WP12`, state `PASS_LOCAL`): R5 closure R3-F27: Secret scanner and test depth insufficient; structured closure receipt evidence/loop/r5/closure/R3-F27.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F27.json`.
- **AC-R5-F28** (HG12, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F28: Historical control/hygiene drift and package/manifest exact-set gaps; structured closure receipt evidence/loop/r5/closure/R3-F28.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F28.json`.

### Requirement: REQ-APGGE-054

The APGGE engineering system SHALL satisfy: Every R4 obligation R3-F01..R3-F28 and every gap from both APGGE x AES reports SHALL have an R5 closure row, exact AC-R5 case, requirement/gate/WP mapping and verifier-checked evidence under evidence/loop/r5/; no obligation may be dropped, deferred, N/A or closed by prose, and R1-R4 tables/bundles/receipts SHALL remain archived immutable.

Mapping: intents `I01,I12`; Hard Gates `HG01,HG14,HG15`; Work Packages `WP00,WP02,WP21,WP22`; Oracle `adversarial-remediation`.

#### Acceptance scenarios

- **AC-REQ-054** (HG01, task `WP00`, state `PASS_LOCAL`): Every R4 obligation R3-F01..R3-F28 and every gap from both APGGE x AES reports SHALL have an R5 closure row, exact AC-R5 case, requirement/gate/WP mapping and verifier-checked evidence under evidence/loop/r5/; no obligation may be dropped, deferred, N/A or closed by prose, and R1-R4 tables/bundles/receipts SHALL remain archived immutable. Raw expectation: `raw/AC-REQ-054.json`.
- **AC-R5-F01** (HG01, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F01: Full blueprint scope not delivered; slice must not substitute full final evidence; structured closure receipt evidence/loop/r5/closure/R3-F01.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F01.json`.
- **AC-R5-F02** (HG05, task `WP05`, state `PASS_LOCAL`): R5 closure R3-F02: 60 PG numeric calculators are unconsumed and required/N/A triage is absent; structured closure receipt evidence/loop/r5/closure/R3-F02.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F02.json`.
- **AC-R5-F03** (HG03, task `WP18`, state `PASS_LOCAL`): R5 closure R3-F03: Benchmark B authorized Godot remake absent and web prototype cannot substitute; structured closure receipt evidence/loop/r5/closure/R3-F03.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F03.json`.
- **AC-R5-F04** (HG01, task `WP20`, state `PASS_LOCAL`): R5 closure R3-F04: Benchmark C external sealed holdout absent; structured closure receipt evidence/loop/r5/closure/R3-F04.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F04.json`.
- **AC-R5-F05** (HG08, task `WP08a`, state `PASS_LOCAL`): R5 closure R3-F05: Reference/Target/Golden and calibrated visual/semantic judge not frozen; structured closure receipt evidence/loop/r5/closure/R3-F05.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F05.json`.
- **AC-R5-F06** (HG06, task `WP03`, state `PASS_LOCAL`): R5 closure R3-F06: External-First production providers not qualified and consumed; structured closure receipt evidence/loop/r5/closure/R3-F06.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F06.json`.
- **AC-R5-F07** (HG07, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F07: Owner license, OSV, REUSE and asset/dependency rights unresolved; structured closure receipt evidence/loop/r5/closure/R3-F07.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F07.json`.
- **AC-R5-F08** (HG12, task `WP13a`, state `PASS_LOCAL`): R5 closure R3-F08: Target GPU profile and performance evidence absent; structured closure receipt evidence/loop/r5/closure/R3-F08.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F08.json`.
- **AC-R5-F09** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F09: Authentic AES FSAR/Mission/LKG acceptance absent; structured closure receipt evidence/loop/r5/closure/R3-F09.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F09.json`.
- **AC-R5-F10** (HG05, task `WP05`, state `PASS_LOCAL`): R5 closure R3-F10: Scalable procedural asset pipeline is missing; structured closure receipt evidence/loop/r5/closure/R3-F10.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F10.json`.
- **AC-R5-F11** (HG02, task `WP09`, state `PASS_LOCAL`): R5 closure R3-F11: Benchmark A scale and full original journey not proven; structured closure receipt evidence/loop/r5/closure/R3-F11.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F11.json`.
- **AC-R5-F12** (HG02, task `WP12`, state `PASS_LOCAL`): R5 closure R3-F12: E2E evidence is mixed teleport/proxy and lacks full journey/video; structured closure receipt evidence/loop/r5/closure/R3-F12.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F12.json`.
- **AC-R5-F13** (HG03, task `WP09`, state `PASS_LOCAL`): R5 closure R3-F13: Save deserialization semantic invariants incomplete; structured closure receipt evidence/loop/r5/closure/R3-F13.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F13.json`.
- **AC-R5-F14** (HG02, task `WP04`, state `PASS_LOCAL`): R5 closure R3-F14: Runtime light budget, resize, lifecycle and debug gating defects; structured closure receipt evidence/loop/r5/closure/R3-F14.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F14.json`.
- **AC-R5-F15** (HG01, task `WP01`, state `PASS_LOCAL`): R5 closure R3-F15: Runtime HUD still labels prototypes as Benchmark B/C; structured closure receipt evidence/loop/r5/closure/R3-F15.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F15.json`.
- **AC-R5-F16** (HG06, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F16: Compiler runtime/provenance and discovery refs drift; structured closure receipt evidence/loop/r5/closure/R3-F16.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F16.json`.
- **AC-R5-F17** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F17: CI ruleset/protection/required checks/release immutability not enforced; structured closure receipt evidence/loop/r5/closure/R3-F17.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F17.json`.
- **AC-R5-F18** (HG14, task `WP02`, state `PASS_LOCAL`): R5 closure R3-F18: Documented rebuild generator regresses canonical truth; structured closure receipt evidence/loop/r5/closure/R3-F18.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F18.json`.
- **AC-R5-F19** (HG14, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F19: CKRS profile default binding conflicts with declared product pin; structured closure receipt evidence/loop/r5/closure/R3-F19.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F19.json`.
- **AC-R5-F20** (HG14, task `WP02`, state `PASS_LOCAL`): R5 closure R3-F20: Status projections are hard-coded without provenance; structured closure receipt evidence/loop/r5/closure/R3-F20.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F20.json`.
- **AC-R5-F21** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F21: Remote readback stale or misbound to old commit; structured closure receipt evidence/loop/r5/closure/R3-F21.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F21.json`.
- **AC-R5-F22** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F22: Manifest CRLF/LF drift and receipts lack commit/run/input binding; structured closure receipt evidence/loop/r5/closure/R3-F22.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F22.json`.
- **AC-R5-F23** (HG14, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F23: AES doctor bundle digest is not bound to repo bundle; structured closure receipt evidence/loop/r5/closure/R3-F23.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F23.json`.
- **AC-R5-F24** (HG07, task `WP03`, state `PASS_LOCAL`): R5 closure R3-F24: TRC ledger is a coarse summary rather than per-tool receipts; structured closure receipt evidence/loop/r5/closure/R3-F24.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F24.json`.
- **AC-R5-F25** (HG02, task `WP04`, state `PASS_LOCAL`): R5 closure R3-F25: Controls, accessibility and deterministic replay gaps; structured closure receipt evidence/loop/r5/closure/R3-F25.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F25.json`.
- **AC-R5-F26** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F26: Mutation suites race on repo-local temp directories; structured closure receipt evidence/loop/r5/closure/R3-F26.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F26.json`.
- **AC-R5-F27** (HG12, task `WP12`, state `PASS_LOCAL`): R5 closure R3-F27: Secret scanner and test depth insufficient; structured closure receipt evidence/loop/r5/closure/R3-F27.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F27.json`.
- **AC-R5-F28** (HG12, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F28: Historical control/hygiene drift and package/manifest exact-set gaps; structured closure receipt evidence/loop/r5/closure/R3-F28.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F28.json`.

### Requirement: REQ-APGGE-055

The APGGE engineering system SHALL satisfy: Current docs, HUD, README, AGENTS, handoff, build metadata, status tables and claim-boundary records SHALL identify R5 as current, R1-R4 as historical, all 60 PG consumed and all R5 cases PASS_LOCAL while preserving can_accept_mission=false and host_authenticity_verified=false; stale R2/R4 current-state claims or false release/Mission claims SHALL fail claims lint.

Mapping: intents `I01,I14,I16`; Hard Gates `HG01,HG14`; Work Packages `WP01,WP21,WP23`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-055** (HG01, task `WP01`, state `PASS_LOCAL`): Current docs, HUD, README, AGENTS, handoff, build metadata, status tables and claim-boundary records SHALL identify R5 as current, R1-R4 as historical, all 60 PG consumed and all R5 cases PASS_LOCAL while preserving can_accept_mission=false and host_authenticity_verified=false; stale R2/R4 current-state claims or false release/Mission claims SHALL fail claims lint. Raw expectation: `raw/AC-REQ-055.json`.
- **AC-R5-F15** (HG01, task `WP01`, state `PASS_LOCAL`): R5 closure R3-F15: Runtime HUD still labels prototypes as Benchmark B/C; structured closure receipt evidence/loop/r5/closure/R3-F15.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F15.json`.
- **AC-R5-F19** (HG14, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F19: CKRS profile default binding conflicts with declared product pin; structured closure receipt evidence/loop/r5/closure/R3-F19.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F19.json`.
- **AC-R5-F23** (HG14, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F23: AES doctor bundle digest is not bound to repo bundle; structured closure receipt evidence/loop/r5/closure/R3-F23.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F23.json`.
- **AC-R5-F28** (HG12, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F28: Historical control/hygiene drift and package/manifest exact-set gaps; structured closure receipt evidence/loop/r5/closure/R3-F28.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F28.json`.

### Requirement: REQ-APGGE-056

The APGGE engineering system SHALL satisfy: After Owner-authorized adversarial self-check, AMBP revision 2026.12.23-r5-apgge-ambp MAY be promoted to MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION; promotion SHALL bind Owner authority, R4 base bundle digest, compiled R5 bundle/content digest, evidence self-check digest, archived R4 manifest and claim boundary, and SHALL NOT move v0.1.0/v0.1.1 tags or imply game product release, AES Mission acceptance or host attestation.

Mapping: intents `I06,I12,I15`; Hard Gates `HG14,HG15`; Work Packages `WP00,WP02,WP21,WP22,WP23`; Oracle `governance`.

#### Acceptance scenarios

- **AC-REQ-056** (HG14, task `WP00`, state `PASS_LOCAL`): After Owner-authorized adversarial self-check, AMBP revision 2026.12.23-r5-apgge-ambp MAY be promoted to MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION; promotion SHALL bind Owner authority, R4 base bundle digest, compiled R5 bundle/content digest, evidence self-check digest, archived R4 manifest and claim boundary, and SHALL NOT move v0.1.0/v0.1.1 tags or imply game product release, AES Mission acceptance or host attestation. Raw expectation: `raw/AC-REQ-056.json`.
- **AC-R5-F01** (HG01, task `WP00`, state `PASS_LOCAL`): R5 closure R3-F01: Full blueprint scope not delivered; slice must not substitute full final evidence; structured closure receipt evidence/loop/r5/closure/R3-F01.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F01.json`.
- **AC-R5-F09** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F09: Authentic AES FSAR/Mission/LKG acceptance absent; structured closure receipt evidence/loop/r5/closure/R3-F09.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F09.json`.

### Requirement: REQ-APGGE-057

The APGGE engineering system SHALL satisfy: External independent evaluation, J5/host signature or attestation, OSS license legal opinion, GitHub ruleset/branch-protection administration and store submission SHALL be listed only in a separate OPTIONAL_NONBLOCKING external table with no gate requirement; their presence or absence SHALL not create NOT_RUN/PLANNED/HOLD/FAIL states or block R5 local promotion, and they SHALL never be claimed as PASS.

Mapping: intents `I12,I15`; Hard Gates `HG14,HG15`; Work Packages `WP21,WP22`; Oracle `optional-boundary`.

#### Acceptance scenarios

- **AC-REQ-057** (HG14, task `WP21`, state `PASS_LOCAL`): External independent evaluation, J5/host signature or attestation, OSS license legal opinion, GitHub ruleset/branch-protection administration and store submission SHALL be listed only in a separate OPTIONAL_NONBLOCKING external table with no gate requirement; their presence or absence SHALL not create NOT_RUN/PLANNED/HOLD/FAIL states or block R5 local promotion, and they SHALL never be claimed as PASS. Raw expectation: `raw/AC-REQ-057.json`.
- **AC-R5-F09** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F09: Authentic AES FSAR/Mission/LKG acceptance absent; structured closure receipt evidence/loop/r5/closure/R3-F09.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F09.json`.
- **AC-R5-F17** (HG14, task `WP21`, state `PASS_LOCAL`): R5 closure R3-F17: CI ruleset/protection/required checks/release immutability not enforced; structured closure receipt evidence/loop/r5/closure/R3-F17.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict. Raw expectation: `raw/r5/F17.json`.


## R5 Closure Obligations (R3 findings / R4 obligations)

Every R3 finding is normative and maps to an exact case. A finding may not close from prose or a local structural receipt alone.

| ID | Severity | Requirement(s) | Gate(s) | WP(s) | Exact case | State |
|---|---|---|---|---|---|---|
| R3-F01 | BLOCKER | `REQ-APGGE-034,REQ-APGGE-054,REQ-APGGE-056` | `HG01,HG15` | `WP00,WP02,WP22` | `AC-R3-F01` / `AC-R5-F01` | `CLOSED_LOCAL` |
| R3-F02 | BLOCKER | `REQ-APGGE-012,REQ-APGGE-044,REQ-APGGE-054` | `HG05,HG08` | `WP05,WP06,WP07,WP19` | `AC-R3-F02` / `AC-R5-F02` | `CLOSED_LOCAL` |
| R3-F03 | BLOCKER | `REQ-APGGE-009,REQ-APGGE-022,REQ-APGGE-048,REQ-APGGE-054` | `HG03,HG13` | `WP18` | `AC-R3-F03` / `AC-R5-F03` | `CLOSED_LOCAL` |
| R3-F04 | BLOCKER | `REQ-APGGE-022,REQ-APGGE-049,REQ-APGGE-054` | `HG01,HG15` | `WP20,WP19` | `AC-R3-F04` / `AC-R5-F04` | `CLOSED_LOCAL` |
| R3-F05 | BLOCKER | `REQ-APGGE-014,REQ-APGGE-016,REQ-APGGE-017,REQ-APGGE-050,REQ-APGGE-054` | `HG08,HG09,HG10` | `WP08a,WP13,WP14,WP15` | `AC-R3-F05` / `AC-R5-F05` | `CLOSED_LOCAL` |
| R3-F06 | BLOCKER | `REQ-APGGE-006,REQ-APGGE-007,REQ-APGGE-031,REQ-APGGE-046,REQ-APGGE-054` | `HG06,HG07` | `WP03,WP05,WP06` | `AC-R3-F06` / `AC-R5-F06` | `CLOSED_LOCAL` |
| R3-F07 | BLOCKER | `REQ-APGGE-023,REQ-APGGE-052,REQ-APGGE-054` | `HG07` | `WP00,WP03,WP21,WP23` | `AC-R3-F07` / `AC-R5-F07` | `CLOSED_LOCAL` |
| R3-F08 | BLOCKER | `REQ-APGGE-019,REQ-APGGE-051,REQ-APGGE-054` | `HG12` | `WP13a,WP21` | `AC-R3-F08` / `AC-R5-F08` | `CLOSED_LOCAL` |
| R3-F09 | BLOCKER | `REQ-APGGE-024,REQ-APGGE-054,REQ-APGGE-056,REQ-APGGE-057` | `HG14,HG15` | `WP21,WP22` | `AC-R3-F09` / `AC-R5-F09` | `CLOSED_LOCAL` |
| R3-F10 | HIGH | `REQ-APGGE-010,REQ-APGGE-011,REQ-APGGE-013,REQ-APGGE-045,REQ-APGGE-054` | `HG05,HG06` | `WP05,WP06,WP07,WP10` | `AC-R3-F10` / `AC-R5-F10` | `CLOSED_LOCAL` |
| R3-F11 | HIGH | `REQ-APGGE-002,REQ-APGGE-022,REQ-APGGE-047,REQ-APGGE-054` | `HG02,HG03,HG05,HG10` | `WP09,WP10,WP11,WP12,WP17` | `AC-R3-F11` / `AC-R5-F11` | `CLOSED_LOCAL` |
| R3-F12 | HIGH | `REQ-APGGE-018,REQ-APGGE-047,REQ-APGGE-050,REQ-APGGE-054` | `HG02,HG03,HG04,HG05,HG11` | `WP12,WP13,WP15,WP21` | `AC-R3-F12` / `AC-R5-F12` | `CLOSED_LOCAL` |
| R3-F13 | HIGH | `REQ-APGGE-020,REQ-APGGE-039,REQ-APGGE-054` | `HG03,HG13` | `WP09,WP21` | `AC-R3-F13` / `AC-R5-F13` | `CLOSED_LOCAL` |
| R3-F14 | HIGH | `REQ-APGGE-040,REQ-APGGE-050,REQ-APGGE-051,REQ-APGGE-054` | `HG02,HG03,HG11,HG12` | `WP04,WP07,WP10,WP13a` | `AC-R3-F14` / `AC-R5-F14` | `CLOSED_LOCAL` |
| R3-F15 | HIGH | `REQ-APGGE-038,REQ-APGGE-054,REQ-APGGE-055` | `HG01,HG14` | `WP01,WP21` | `AC-R3-F15` / `AC-R5-F15` | `CLOSED_LOCAL` |
| R3-F16 | HIGH | `REQ-APGGE-007,REQ-APGGE-033,REQ-APGGE-046,REQ-APGGE-053,REQ-APGGE-054` | `HG06,HG07,HG14` | `WP00,WP02,WP21` | `AC-R3-F16` / `AC-R5-F16` | `CLOSED_LOCAL` |
| R3-F17 | HIGH | `REQ-APGGE-025,REQ-APGGE-053,REQ-APGGE-054,REQ-APGGE-057` | `HG14` | `WP21,WP22` | `AC-R3-F17` / `AC-R5-F17` | `CLOSED_LOCAL` |
| R3-F18 | HIGH | `REQ-APGGE-036,REQ-APGGE-053,REQ-APGGE-054` | `HG14` | `WP02,WP21` | `AC-R3-F18` / `AC-R5-F18` | `CLOSED_LOCAL` |
| R3-F19 | HIGH | `REQ-APGGE-036,REQ-APGGE-046,REQ-APGGE-054,REQ-APGGE-055` | `HG14` | `WP00` | `AC-R3-F19` / `AC-R5-F19` | `CLOSED_LOCAL` |
| R3-F20 | HIGH | `REQ-APGGE-037,REQ-APGGE-053,REQ-APGGE-054` | `HG14` | `WP02,WP21` | `AC-R3-F20` / `AC-R5-F20` | `CLOSED_LOCAL` |
| R3-F21 | HIGH | `REQ-APGGE-037,REQ-APGGE-053,REQ-APGGE-054` | `HG14` | `WP21,WP22` | `AC-R3-F21` / `AC-R5-F21` | `CLOSED_LOCAL` |
| R3-F22 | MEDIUM | `REQ-APGGE-037,REQ-APGGE-053,REQ-APGGE-054` | `HG14` | `WP21,WP22` | `AC-R3-F22` / `AC-R5-F22` | `CLOSED_LOCAL` |
| R3-F23 | MEDIUM | `REQ-APGGE-036,REQ-APGGE-053,REQ-APGGE-054,REQ-APGGE-055` | `HG14` | `WP00,WP02` | `AC-R3-F23` / `AC-R5-F23` | `CLOSED_LOCAL` |
| R3-F24 | MEDIUM | `REQ-APGGE-007,REQ-APGGE-046,REQ-APGGE-054` | `HG07` | `WP03,WP05,WP06` | `AC-R3-F24` / `AC-R5-F24` | `CLOSED_LOCAL` |
| R3-F25 | MEDIUM | `REQ-APGGE-039,REQ-APGGE-047,REQ-APGGE-050,REQ-APGGE-054` | `HG02,HG03,HG04,HG11` | `WP04,WP09,WP10,WP11,WP21` | `AC-R3-F25` / `AC-R5-F25` | `CLOSED_LOCAL` |
| R3-F26 | MEDIUM | `REQ-APGGE-041,REQ-APGGE-053,REQ-APGGE-054` | `HG14` | `WP21` | `AC-R3-F26` / `AC-R5-F26` | `CLOSED_LOCAL` |
| R3-F27 | MEDIUM | `REQ-APGGE-041,REQ-APGGE-053,REQ-APGGE-054` | `HG12,HG14` | `WP12,WP21` | `AC-R3-F27` / `AC-R5-F27` | `CLOSED_LOCAL` |
| R3-F28 | LOW-MEDIUM | `REQ-APGGE-036,REQ-APGGE-037,REQ-APGGE-053,REQ-APGGE-054,REQ-APGGE-055` | `HG12,HG14` | `WP21,WP22,WP23` | `AC-R3-F28` / `AC-R5-F28` | `CLOSED_LOCAL` |

## Full-Scope Stage Convergence

Stages M0-M5 are sequencing gates only. Stage completion never authorizes final full-scope acceptance or public release. `AC-STAGE-FINAL` requires the complete mandatory union and cannot be satisfied by an earlier stage.

| Stage | Entry | Required WPs | Exit case | Full scope required | Partial scope may be claimed | State |
|---|---|---|---|---|---|---|
| M0 | Owner AMBP R5 promotion plus toolchain/evidence readback | `WP00,WP01,WP02,WP03,WP08a` | `AC-STAGE-M0` | `true` | `false` | `PASS_LOCAL` |
| M1 | M0 exit case PASS | `WP04,WP05,WP06,WP07,WP13a` | `AC-STAGE-M1` | `true` | `false` | `PASS_LOCAL` |
| M2 | M1 exit case PASS | `WP08,WP09,WP10,WP11` | `AC-STAGE-M2` | `true` | `false` | `PASS_LOCAL` |
| M3 | M2 exit case PASS | `WP12,WP13,WP14,WP15,WP16` | `AC-STAGE-M3` | `true` | `false` | `PASS_LOCAL` |
| M4 | M3 exit case PASS | `WP17,WP18,WP19,WP20` | `AC-STAGE-M4` | `true` | `false` | `PASS_LOCAL` |
| M5 | M4 exit case PASS | `WP21,WP22,WP23` | `AC-STAGE-M5` | `true` | `false` | `PASS_LOCAL` |
| FINAL | All M0-M5 exit cases PASS | `WP00,WP01,WP02,WP03,WP04,WP05,WP06,WP07,WP08,WP09,WP10,WP11,WP12,WP13,WP14,WP15,WP16,WP17,WP18,WP19,WP20,WP21,WP22,WP23,WP08a,WP13a` | `AC-STAGE-FINAL` | `true` | `false` | `PASS_LOCAL` |

## R5 Gate Reinforcement

| Gate | Mandatory R5 cases | New requirements | Fail-closed rule |
|---|---|---|---|
| HG01 | `AC-R3-F01,AC-R3-F15,AC-R5-F01,AC-R5-F04,AC-R5-F15,AC-REQ-048,AC-REQ-049,AC-REQ-054,AC-REQ-055` | `REQ-APGGE-036,REQ-APGGE-038,REQ-APGGE-048,REQ-APGGE-049,REQ-APGGE-054,REQ-APGGE-055` | Any omitted/contradicted intent, scope shrink or runtime claim mislabel blocks. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG02 | `AC-R3-F11,AC-R3-F12,AC-R3-F14,AC-R3-F25,AC-R5-F11,AC-R5-F12,AC-R5-F14,AC-R5-F25,AC-REQ-047` | `REQ-APGGE-039,REQ-APGGE-040,REQ-APGGE-047` | Launch/control/runtime lifecycle evidence with software/hardware boundary explicit. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG03 | `AC-R3-F03,AC-R3-F11,AC-R3-F12,AC-R3-F13,AC-R3-F25,AC-R5-F03,AC-R5-F11,AC-R5-F12,AC-R5-F13,AC-R5-F14,AC-R5-F25,AC-REQ-047,AC-REQ-048,AC-REQ-049` | `REQ-APGGE-020,REQ-APGGE-039,REQ-APGGE-042,REQ-APGGE-047,REQ-APGGE-048,REQ-APGGE-049` | Observed full journey only; teleport/direct-state/unsafe save cannot PASS. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG04 | `AC-R3-F12,AC-R3-F25,AC-R5-F12,AC-R5-F25,AC-REQ-047` | `REQ-APGGE-039,REQ-APGGE-047` | All documented controls/UI/blur/mute/restart must be exercised or formal HOLD. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG05 | `AC-R3-F02,AC-R3-F10,AC-R3-F11,AC-R3-F12,AC-R5-F02,AC-R5-F10,AC-R5-F11,AC-R5-F12,AC-REQ-044,AC-REQ-045,AC-REQ-047,AC-REQ-048,AC-REQ-049` | `REQ-APGGE-010,REQ-APGGE-011,REQ-APGGE-012,REQ-APGGE-044,REQ-APGGE-045,REQ-APGGE-047,REQ-APGGE-048,REQ-APGGE-049` | Every required asset/PG is loaded and consumed; preview only is rejected. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG06 | `AC-R3-F06,AC-R3-F10,AC-R3-F16,AC-R5-F06,AC-R5-F10,AC-R5-F16,AC-REQ-044,AC-REQ-045,AC-REQ-046,AC-REQ-052` | `REQ-APGGE-007,REQ-APGGE-013,REQ-APGGE-036,REQ-APGGE-044,REQ-APGGE-045,REQ-APGGE-046,REQ-APGGE-052` | Rebuild provenance/compiler/refs must bind; hidden assets or drift rejected. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG07 | `AC-R3-F06,AC-R3-F07,AC-R3-F16,AC-R3-F24,AC-R5-F06,AC-R5-F07,AC-R5-F16,AC-R5-F24,AC-REQ-046,AC-REQ-052` | `REQ-APGGE-023,REQ-APGGE-041,REQ-APGGE-046,REQ-APGGE-052` | License/OSV/REUSE/asset exact-set and per-tool TRC evidence required. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG08 | `AC-R3-F02,AC-R3-F05,AC-R5-F02,AC-R5-F05,AC-REQ-044,AC-REQ-045,AC-REQ-048,AC-REQ-049,AC-REQ-050` | `REQ-APGGE-014,REQ-APGGE-016,REQ-APGGE-017,REQ-APGGE-044,REQ-APGGE-045,REQ-APGGE-048,REQ-APGGE-049,REQ-APGGE-050` | Blind semantic recognition and calibrated negative fixtures block placeholder pass. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG09 | `AC-R3-F05,AC-R5-F05,AC-REQ-050` | `REQ-APGGE-017,REQ-APGGE-050` | Fixed-view/journey/multi-view severe visual defect evidence required. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG10 | `AC-R3-F05,AC-R3-F11,AC-R5-F05,AC-R5-F11,AC-REQ-047,AC-REQ-048,AC-REQ-050` | `REQ-APGGE-014,REQ-APGGE-017,REQ-APGGE-047,REQ-APGGE-048,REQ-APGGE-050` | Frozen Target/Golden and blind paired review required; self-golden rejected. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG11 | `AC-R3-F12,AC-R3-F14,AC-R3-F25,AC-R5-F12,AC-R5-F14,AC-R5-F25,AC-REQ-047,AC-REQ-050` | `REQ-APGGE-039,REQ-APGGE-040,REQ-APGGE-047,REQ-APGGE-050` | Animation/audio/feedback synchronization must have trace/video/event evidence. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG12 | `AC-R3-F08,AC-R3-F14,AC-R3-F27,AC-R3-F28,AC-R5-F08,AC-R5-F14,AC-R5-F27,AC-R5-F28,AC-REQ-050,AC-REQ-051` | `REQ-APGGE-019,REQ-APGGE-040,REQ-APGGE-041,REQ-APGGE-050,REQ-APGGE-051` | Target GPU profile required; SwiftShader or budget warning cannot substitute. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG13 | `AC-R3-F03,AC-R3-F13,AC-R5-F03,AC-R5-F13,AC-REQ-048,AC-REQ-049` | `REQ-APGGE-020,REQ-APGGE-021,REQ-APGGE-039,REQ-APGGE-048,REQ-APGGE-049` | Legacy behavior/save/schema and new regression exact-set required. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG14 | `AC-R3-F15,AC-R3-F16,AC-R3-F17,AC-R3-F18,AC-R3-F19,AC-R3-F20,AC-R3-F21,AC-R3-F22,AC-R3-F23,AC-R3-F26,AC-R3-F27,AC-R3-F28,AC-R5-F09,AC-R5-F15,AC-R5-F16,AC-R5-F17,AC-R5-F18,AC-R5-F19,AC-R5-F20,AC-R5-F21,AC-R5-F22,AC-R5-F23,AC-R5-F26,AC-R5-F27,AC-R5-F28,AC-REQ-046,AC-REQ-049,AC-REQ-050,AC-REQ-052,AC-REQ-053,AC-REQ-054,AC-REQ-055,AC-REQ-056,AC-REQ-057` | `REQ-APGGE-036,REQ-APGGE-037,REQ-APGGE-041,REQ-APGGE-043,REQ-APGGE-046,REQ-APGGE-049,REQ-APGGE-050,REQ-APGGE-052,REQ-APGGE-053,REQ-APGGE-054,REQ-APGGE-055,REQ-APGGE-056,REQ-APGGE-057` | Receipts bind exact SHA/run/input; manifest LF/CRLF stable; stale/forged rejected. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |
| HG15 | `AC-R3-F01,AC-R3-F04,AC-R3-F09,AC-R5-F01,AC-R5-F04,AC-R5-F09,AC-REQ-054,AC-REQ-056,AC-REQ-057,AC-STAGE-FINAL` | `REQ-APGGE-024,REQ-APGGE-042,REQ-APGGE-043,REQ-APGGE-054,REQ-APGGE-056,REQ-APGGE-057` | Authentic AES FSAR/Mission binding plus full final stage required; promotion is not acceptance. R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD. |

## Receipt Contract

| Receipt | Required fields | Hash policy | Freshness | Mutation rejection | State |
|---|---|---|---|---|---|
| COMPILE_BUNDLE | `commit_sha,command,compiler_skill_version,compiler_runtime_version,source_sha256,bundle_digest,content_digest,scope_state,created_at` | `canonical_json_sha256` | exact revision and bundle digest | member tamper or digest mismatch must fail | `ACTIVE_CONTRACT` |
| GATE_RUN | `commit_sha,run_id_or_local_id,command,exit_code,started_at,finished_at,input_digest,output_digest,runner,verdict` | `sha256_of_raw_outputs` | exact commit and input digest | stale/missing/skipped/exit nonzero must fail | `ACTIVE_CONTRACT` |
| REMOTE_READBACK | `captured_at,remote_main_sha,local_head_before_readback,release_assets,workflow_runs,protected_state,rulesets,verdict` | `sha256_of_decoded_api_bodies` | exact SHA and asset digest | old commit receipt cannot close new commit | `ACTIVE_CONTRACT` |
| DELIVERY_MANIFEST | `hash_policy,file_count,total_bytes,manifest_digest,files` | `text_lf_binary_raw_sha256` | committed manifest verified on LF and CRLF checkout | unlisted/missing/drift or count mismatch fails | `ACTIVE_CONTRACT` |
| GENERATOR_PARITY | `canonical_files,rebuilt_files,changed_files,canonical_manifest_digest,rebuilt_manifest_digest,verdict` | `sha256_of_canonical_and_rebuilt_sets` | zero changed files and exact digest | any difference or missing file fails | `ACTIVE_CONTRACT` |
| R5_EVIDENCE | `evidence_id,case_id,revision,producer,run_id,command,started_at,finished_at,input_digest,output_digest,sha256,status,claim_boundary` | `sha256_of_raw_outputs_and_artifact` | exact R5 revision and non-stale evidence | missing/stale/forged/shared summary receipt must fail | `ACTIVE_CONTRACT` |
| R5_PROMOTION | `owner_authorization_ref,base_revision,base_bundle_digest,canonical_revision,compiled_bundle_digest,compiled_content_digest,self_check_digest,r4_archive_manifest_digest,claim_boundary,status,scope_state,release_tags_moved` | `canonical_json_sha256` | current R5 revision and verified bundle | promotion cannot set product release or Mission accepted or move tags | `ACTIVE_CONTRACT` |
