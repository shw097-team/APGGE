# PACK04 · 施工、驗收與交付（APGGE）

## 切片 DAG（投影原生 tasks.md，不另立清單）

| 任務 | 依賴 | 退出 |
|---|---|---|
| WP00 |  | identity/probe/grant/rights/budget captured |
| WP01 | WP00 | greenfield repo; no CNPGP dependency |
| WP02 | WP01 | OIRP and compiled exact-case AMBP digest |
| WP03 | WP00,WP02 | CKRS/SBB-LI/TRC candidate provider lock/rights |
| WP08a | WP02 | initial GDD/art target/scene and freeze |
| WP04 | WP03,WP08a | stock Three/TS/Vite starter + controls |
| WP13a | WP04 | fixed capture and gameplay trace digest |
| WP05 | WP03,WP08a | Greenware/Blender rebuildable GLB |
| WP06 | WP03,WP08a | Material Maker/LYGIA PBR families in scene |
| WP07 | WP04,WP05,WP06,WP13a | professional scene passes M1 art gate |
| WP08 | WP07,WP08a | final GDD/Art Contract and exact cases |
| WP09 | WP08 | whitebox full loop/level/state/save |
| WP10 | WP05,WP09 | rig/animation/interaction/physics |
| WP11 | WP09,WP10 | complete playable vertical slice |
| WP12 | WP11 | seeded real journey and negative input |
| WP13 | WP12,WP13a | multi-view/clay/depth/ID captures |
| WP14 | WP13 | reviewer calibration and negative examples |
| WP15 | WP12,WP13,WP14 | all 15 HG and adversarial exact set |
| WP16 | WP15 | same-oracle red-green and rollback/resume |
| WP17 | WP11,WP16 | original full demo benchmark A |
| WP18 | WP05,WP16 | authorized gameplay-preserving art remake B |
| WP19 | WP17,WP18 | LOOP B transferable recipes; two consumers |
| WP20 | WP19 | sealed unseen original game C |
| WP21 | WP17,WP18,WP19,WP20 | all regression/license/security/clean build/GPU |
| WP22 | WP21 | immutable FSAR/trust binding/Mission receipt |
| WP23 | WP22 | private plugin/source/build/docs/LKG |

## 驗收

- `AC-REQ-001`：Owner intent atoms MUST map to OIRP/GDD/active requirements and exact cases without omission or contradiction.
- `AC-REQ-002`：Deliver a complete playable original demo with start, progression, success, failure/retry, completion and replay.
- `AC-REQ-003`：AES is the sole engineering control plane; retain native Goal/Plan/subagent/worktree/resume; no fourth runtime, scheduler or mission state machine.
- `AC-REQ-004`：Create a Greenfield APGGE repository with no mandatory CNPGP runtime dependency; migrate only licensed, verified, actually consumed fragments.
- `AC-REQ-005`：Single Owner and single Main canonical writer; RACI separates maker, reviewer, publisher and controller; reviewer cannot self-sign acceptance.
- `AC-REQ-006`：External-First discovery via CKRS/SBB-LI; material external claims require two independent supports or remain UNVERIFIED, with Build-Minimum and Reuse-with-Exit.
- `AC-REQ-007`：TRC is the single tool-status authority: every used tool is named, pinned, probed, consumed, evidenced and has rollback; Selected is never treated as Installed or Qualified.
- `AC-REQ-008`：Main web profile uses stock Three.js + TypeScript + Vite + WebGL2; WebGPU/TSL is conditional, not a mandatory simultaneous runtime.
- `AC-REQ-009`：Godot is an independent legacy profile only for authorized Windforge preservation; it is not a second concurrent main runtime.
- `AC-REQ-010`：Greenware is P0 candidate for agentic procedural assets; Blender/Geometry Nodes/Python bake+GLB is the qualified fallback path with the same oracle.
- `AC-REQ-011`：Material Maker/LYGIA/engine-native PBR and shader capabilities are qualified before use; material families must differentiate surfaces, not share one flat color shader.
- `AC-REQ-012`：All 60 PG capabilities are mapped; JIT marks required/not-applicable/deferred with justification before oracle freeze; no silently dropped or vacuous capability is allowed.
- `AC-REQ-013`：Strict Code-Native output is reproducible from source/recipe/seed/tool locks; hidden imported main geometry/texture is forbidden; hybrid assets are separately labeled and rights-gated.
- `AC-REQ-014`：Reference Art, Target Art and Golden Art are distinct; Target/Oracle freeze occurs before candidate implementation; a candidate cannot create or mutate its own Golden/quality baseline.
- `AC-REQ-015`：Use six Oracles and 15 non-compensatory Hard Gates; weighted quality scores are diagnostic only and can never offset a failed Hard Gate.
- `AC-REQ-016`：Blind semantic recognition and adversarial negative cases are mandatory; colorful primitive blocks, empty sets and proxy metrics must fail visual/placeholder gates.
- `AC-REQ-017`：Maker and reviewer operate in isolated contexts; same-model repeated scoring is not independent truth; visual judge calibration covers blindness, order swap, A/A and severe-defect recall.
- `AC-REQ-018`：Actual input, controls, HUD/UI, audio, animation and feedback are synchronized and verified through a complete observed game journey, not decorative strings or static screenshots.
- `AC-REQ-019`：Performance is measured on an Owner-aligned target hardware/browser/renderer profile with cold/hot load, memory and p50/p95/p99; software capture cannot substitute for target GPU.
- `AC-REQ-020`：Save/load/schema compatibility and required legacy active behavior are regression-tested; added and removed requirements use exact updated suites and an immutable oracle.
- `AC-REQ-021`：Double LOOP uses AES EDL: preserve red evidence, isolate a scoped patch, rerun the same Oracle, reject regression, reconcile UNKNOWN effects, and retain LKG rollback.
- `AC-REQ-022`：A/B/C benchmarks: original industrial demo, authorized Windforge art remake, and sealed unseen original game revealed after freeze; cross-game reuse requires at least two real consumers.
- `AC-REQ-023`：Every used dependency, asset and model has verified rights/attribution/distribution terms; SBOM and asset manifests are exact-set; unknown rights are quarantined.
- `AC-REQ-024`：Formal delivery requires authentic AES full-scope FSAR/trusted-runner registration, same-digest acceptance binding, Mission Gate receipt and tested LKG/rollback.
- `AC-REQ-025`：CI is least privilege with pinned actions, no secrets on untrusted PRs, aggregate no-skip/no-neutral gate, same-SHA merge_group coverage and protected required checks.
- `AC-REQ-026`：JIT orchestration + HARNESS + LOOP + dynamic DAG: exact capability triggers, scoped write ownership, resumable checkpoint/lease/effect reconciliation, deterministic stop on exhaustion and no blind UNKNOWN retry.
- `AC-REQ-027`：Domain contracts for game brief, art direction, recipe, visual defect and evidence use JSON Schema 2020-12 and reference AES authority fields without creating a parallel authority schema.
- `AC-REQ-028`：Clean repository build/install/run is reproducible and offline for normal play; the shipped game does not require Codex/AES/CKRS/DeepSeek API at runtime.
- `AC-REQ-029`：Risk register CR01-CR20 records owner role, trigger, closure evidence and fail-closed degradation; no CR closes from prose alone.
- `AC-REQ-030`：No duplicate scheduler, daemon, task store, mission state machine, canonical writer or fourth AES runtime is introduced by APGGE.
- `AC-REQ-031`：All tools, technologies, selections, workflows and open-source projects are named with owner, disposition, trigger, qualification evidence, fallback and anti-degradation rule.
- `AC-REQ-032`：Structural verifiers return STRUCTURAL_PASS_ONLY and cannot manufacture Mission acceptance, host attestation, product release or semantic visual PASS.
- `AC-REQ-033`：Reverse source audit maps every Owner intent/decision to requirements/cases and records locale, SHA-256, conflicts, rejected proposals and unresolved external claims.
- `AC-REQ-034`：Full-scope non-shrinking final construction: staged execution is allowed, but all 24 WPs, dependency splits, applicable PG capabilities, A/B/C works, and hard gates remain mandatory for final acceptance; optional/deferred cannot silently remove core scope.
- `AC-REQ-035`：Delivery pack contains playable build, complete source, recipes, provenance, GDD/art direction, controls/user guide, quality evidence, reproduction instructions and LKG.
- `AC-REQ-036`：Canonical engineering truth MUST resolve from actual probes: AES/CKRS/compiler/profile/pin/manifest/generator/status projections remain mutually consistent; no document may claim unbound, bound, installed, qualified or reproducible contrary to observed state; an isolated rebuild MUST reproduce canonical AMBP tables without regression.
- `AC-REQ-037`：Evidence integrity MUST bind every material receipt to commit, run or local run id, command, input digest and output digest; text manifests MUST normalize LF/CRLF consistently and verify the committed manifest in CI; remote readback MUST cover the exact main, tag, release, CI and protection state rather than a stale commit.
- `AC-REQ-038`：All documentation, launcher, HUD, labels and build metadata MUST agree on scope: prototypes cannot be labelled Benchmark B/C or formal acceptance when they are not; claims lint MUST scan runtime UI strings and reject contradictions before acceptance.
- `AC-REQ-039`：Every game state deserializer MUST enforce complete semantic invariants and reject invalid payloads with load=false without mutating state or visuals; documented controls, focus/blur, HUD mute/aria/toast/restart and replay MUST be tested; deterministic replay MUST use fixed-step simulation and unified seeded streams.
- `AC-REQ-040`：Runtime lifecycle and visual correctness MUST be verified: essential functional lights survive software fallback or priority budgeting, camera aspect updates on resize, materials/textures/geometries are cached and disposed, resource counts remain bounded, and mutating debug APIs are QA-only rather than exposed in production.
- `AC-REQ-041`：Parallel test isolation and security scanning MUST fail closed: mutation/test suites must use isolated temp roots or ignore mutation temp directories so concurrent runs cannot race or pollute canonical state; secret scanning must reject missing deny-file input, cover .env, extensionless, history and high-signal secret patterns, record coverage metadata and pass negative fixtures.
- `AC-REQ-042`：Full-scope staged convergence MUST be explicit: M0-M5 and AC-STAGE-FINAL are sequencing gates only; any stage completion only unlocks the next stage or a labelled preview and SHALL NEVER satisfy final mission acceptance, public release or remove remaining WPs, applicable PG required/N-A triage, A/B/C benchmarks or HG01-HG15; AC-STAGE-FINAL requires the complete mandatory union.
- `AC-REQ-043`：After Owner-authorized adversarial self-check, the new AMBP revision MAY be promoted to MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION; promotion MUST record the Owner authority, canonical revision, compiled bundle digest, active self-check and claim boundary, and SHALL NOT imply game product acceptance, AES Mission acceptance, host attestation or permission to move release tags.
- `AC-REQ-044`：All 60 PG capability IDs SHALL be required and consumed at runtime: every PG01..PG60 SHALL have a deterministic recipe implementation, an actual game geometry/material/lighting/animation/audio/UX consumer call and per-ID trace evidence; catalog-only, test-only, preview-only or vacuous collection SHALL fail.
- `AC-REQ-045`：The procedural asset pipeline SHALL deterministically rebuild valid glTF 2.0 GLB assets from checked-in recipes, seeds and tool locks, validate GLB magic/version/hash plus UV/PBR/LOD/rig/animation/collision provenance, and import those GLBs into the playable runtime; asset existence or screenshots SHALL not substitute for runtime import and consumption.
- `AC-REQ-046`：External-First toolchain qualification SHALL probe, pin, consume and roll back locally available Blender, Godot and FFmpeg, and SHALL record a same-oracle code-native adapter when a local executable is absent; named, installed or selected-only tools SHALL never be reported as consumed, and adapter fallback SHALL preserve equivalent output/oracle evidence.
- `AC-REQ-047`：Benchmark A SHALL be the complete original Breakwater Protocol industrial exploration game with frozen full journey, progression, win/lose/retry/replay, documented controls, HUD/audio/motion feedback and visual gates, exercised through real input without teleport or direct-state shortcuts; a partial prototype SHALL not substitute.
- `AC-REQ-048`：Benchmark B SHALL be the authorized Godot 4.8 legacy Windforge art remake that preserves the legacy gameplay/save baseline, passes a real headless project test and old/new paired art review, and satisfies all shared gates; the Three.js Windforge extra prototype or any non-Godot substitute SHALL fail.
- `AC-REQ-049`：Benchmark C SHALL be a sealed unseen original game package committed before reveal and evaluated unmodified against the frozen six-oracle harness with zero repository leakage or tuning; local sealed custody with external evaluation OPTIONAL_NONBLOCKING is permitted, but an in-repo pre-known prototype SHALL not substitute.
- `AC-REQ-050`：Reference Art, Target Art, Golden Art, visual/temporal calibration fixtures, six-Oracle calibration and performance budgets SHALL be frozen digest-bound before candidate implementation; the candidate SHALL not create or mutate its own Golden/oracle, and blind semantic/visual, temporal trace/video/audio and performance evidence SHALL be recorded.
- `AC-REQ-051`：Performance acceptance SHALL use the local target profile NVIDIA GeForce GTX 1080 with ANGLE/D3D11 WebGL2 in real Chrome/Chromium and SHALL record cold/hot load, memory, p50/p95/p99 frame times, stability and zero crash against frozen budgets; SwiftShader or another software renderer SHALL fail HG12.
- `AC-REQ-052`：Every dependency, generated asset, tool and model SHALL have an explicit license/rights/attribution disposition and provenance bound to the current revision; SPDX/CycloneDX-compatible SBOM, local OSV/REUSE-equivalent audit and exact-set rights register SHALL pass locally with no unresolved/quarantined core item; external legal review is OPTIONAL_NONBLOCKING and local checks SHALL not be called legal certification.
- `AC-REQ-053`：CI and evidence SHALL fail closed: pinned least-privilege workflow, same-SHA and merge_group coverage, committed LF/CRLF-normalized manifest verification, aggregate no-skip/no-cancel/no-neutral, isolated concurrent mutation suites, claims/rights/secret negative fixtures, and receipts binding revision, producer, run id, command, input/output SHA-256 and status; stale, forged or R2/R4-only receipts SHALL not close R5.
- `AC-REQ-054`：Every R4 obligation R3-F01..R3-F28 and every gap from both APGGE x AES reports SHALL have an R5 closure row, exact AC-R5 case, requirement/gate/WP mapping and verifier-checked evidence under evidence/loop/r5/; no obligation may be dropped, deferred, N/A or closed by prose, and R1-R4 tables/bundles/receipts SHALL remain archived immutable.
- `AC-REQ-055`：Current docs, HUD, README, AGENTS, handoff, build metadata, status tables and claim-boundary records SHALL identify R5 as current, R1-R4 as historical, all 60 PG consumed and all R5 cases PASS_LOCAL while preserving can_accept_mission=false and host_authenticity_verified=false; stale R2/R4 current-state claims or false release/Mission claims SHALL fail claims lint.
- `AC-REQ-056`：After Owner-authorized adversarial self-check, AMBP revision 2026.12.23-r5-apgge-ambp MAY be promoted to MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION; promotion SHALL bind Owner authority, R4 base bundle digest, compiled R5 bundle/content digest, evidence self-check digest, archived R4 manifest and claim boundary, and SHALL NOT move v0.1.0/v0.1.1 tags or imply game product release, AES Mission acceptance or host attestation.
- `AC-REQ-057`：External independent evaluation, J5/host signature or attestation, OSS license legal opinion, GitHub ruleset/branch-protection administration and store submission SHALL be listed only in a separate OPTIONAL_NONBLOCKING external table with no gate requirement; their presence or absence SHALL not create NOT_RUN/PLANNED/HOLD/FAIL states or block R5 local promotion, and they SHALL never be claimed as PASS.
- `AC-HG-01`：HG01 Intent exact coverage passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-02`：HG02 Clean launch real input passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-03`：HG03 Full gameplay loop passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-04`：HG04 Controls and UI target passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-05`：HG05 Runtime assets loaded/visible/interactable passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-06`：HG06 Strict code-native rebuild and provenance passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-07`：HG07 Rights/SBOM exact set passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-08`：HG08 No placeholder/semantic recognition passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-09`：HG09 No severe visual defects passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-10`：HG10 Art direction blind calibrated review passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-11`：HG11 Audio/motion synchronization passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-12`：HG12 Target GPU performance passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-13`：HG13 Regression and compatibility passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-14`：HG14 Evidence integrity and no equivocation passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-HG-15`：HG15 Formal AES FSAR/Mission binding passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.
- `AC-WP00`：WP00 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP01`：WP01 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP02`：WP02 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP03`：WP03 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP04`：WP04 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP05`：WP05 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP06`：WP06 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP07`：WP07 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP08`：WP08 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP09`：WP09 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP10`：WP10 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP11`：WP11 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP12`：WP12 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP13`：WP13 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP14`：WP14 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP15`：WP15 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP16`：WP16 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP17`：WP17 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP18`：WP18 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP19`：WP19 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP20`：WP20 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP21`：WP21 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP22`：WP22 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP23`：WP23 exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP08a`：WP08a exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-WP13a`：WP13a exit gate passes with exact raw evidence, no stale or self-signed receipt.
- `AC-PG-GEOMETRY`：Every GEOMETRY capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails.
- `AC-PG-MATERIAL`：Every MATERIAL capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails.
- `AC-PG-ENVIRONMENT`：Every ENVIRONMENT capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails.
- `AC-PG-LIGHTING`：Every LIGHTING capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails.
- `AC-PG-ANIMATION`：Every ANIMATION capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails.
- `AC-PG-PRODUCTION`：Every PRODUCTION capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails.
- `AC-BENCH-A`：Benchmark A passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A.
- `AC-BENCH-B`：Benchmark B passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A.
- `AC-BENCH-C`：Benchmark C passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A.
- `AC-T01`：Regression negative T01 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T02`：Regression negative T02 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T03`：Regression negative T03 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T04`：Regression negative T04 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T05`：Regression negative T05 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T06`：Regression negative T06 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T07`：Regression negative T07 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T08`：Regression negative T08 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T09`：Regression negative T09 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T10`：Regression negative T10 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T11`：Regression negative T11 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T12`：Regression negative T12 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T13`：Regression negative T13 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T14`：Regression negative T14 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T15`：Regression negative T15 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T16`：Regression negative T16 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T17`：Regression negative T17 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T18`：Regression negative T18 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T19`：Regression negative T19 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T20`：Regression negative T20 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T21`：Regression negative T21 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T22`：Regression negative T22 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T23`：Regression negative T23 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-T24`：Regression negative T24 fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.
- `AC-TOOL-01`：pin/probe/version/hash match
- `AC-TOOL-02`：actual consumer receipt and input digest
- `AC-TOOL-03`：license/rights evidence
- `AC-TOOL-04`：rollback/fallback qualification
- `AC-TOOL-05`：unqualified/selected-only defect rejected
- `AC-GOV-01`：Only Main merges canonical state; child lanes have disjoint scopes.
- `AC-GOV-02`：No additional scheduler, daemon, task store or mission state machine exists.
- `AC-GOV-03`：Reviewer has fresh/read-only context and does not write the candidate.
- `AC-GOV-04`：Checkpoint, lease/grant, effect reconciliation and stop-on-budget are evidenced.
- `AC-EDL-01`：Defect red receipt and minimized input are preserved before patching.
- `AC-EDL-02`：Scoped candidate patch runs under same Oracle/fixture and turns green.
- `AC-EDL-03`：Impacted plus full required regression passes with zero regression failures.
- `AC-EDL-04`：UNKNOWN effect is reconciled and rollback/resume produces identical accepted digest.
- `AC-R3-F01`：Full blueprint scope is enforced without slice substitution; closed only when all 24 WPs, dependency splits, applicable PG dispositions, A/B/C and HG01-HG15 have exact final evidence.
- `AC-R3-F02`：All 60 PG coverage IDs have required or approved-N/A triage and every required ID has real recipe-to-asset-to-runtime consumption evidence.
- `AC-R3-F03`：Benchmark B preserves the authorized legacy gameplay/save baseline and passes old/new art review; a web prototype cannot substitute.
- `AC-R3-F04`：Benchmark C is externally frozen before reveal, evaluated without leakage or retuning, and passes the same full HG harness.
- `AC-R3-F05`：Reference/Target/Golden are separated and frozen before candidates; calibrated blind semantic/visual review and severe-defect negatives pass.
- `AC-R3-F06`：Required external providers are named, pinned, probed, consumed, evidenced and roll-backable; candidates or selected-only are rejected.
- `AC-R3-F07`：Owner license, dependency/asset exact-set, OSV/REUSE and legal dispositions are complete; unknown rights remain quarantined.
- `AC-R3-F08`：Owner-aligned target GPU/browser profile passes p50/p95/p99, cold/hot load, memory and stability; SwiftShader is smoke-only.
- `AC-R3-F09`：Authentic AES FSAR, trusted-runner registration, same-digest Mission binding and tested LKG rollback exist.
- `AC-R3-F10`：Recipe/provider pipeline produces validated GLB/material bundles with UV/PBR/LOD/rig/animation/collision provenance and actual runtime consumption.
- `AC-R3-F11`：Benchmark A delivers the frozen 10-20 minute industrial journey, content map, progression and visual gates without teleport.
- `AC-R3-F12`：Acceptance uses an unassisted real-input journey with trace/video, full documented control matrix and zero debug teleport or direct-state shortcuts.
- `AC-R3-F13`：All game state deserializers enforce complete semantic invariants; invalid corpus returns load=false and leaves state/visuals unchanged.
- `AC-R3-F14`：Essential lights survive software fallback, resize updates camera aspect, resources stay bounded, and production debug mutators are gated.
- `AC-R3-F15`：Runtime HUD/menu/docs never mislabel prototypes as Benchmark B/C or formal acceptance; claims lint rejects runtime UI contradictions.
- `AC-R3-F16`：Compiler runtime/tree/argv and bundle source refs are bound and traceable; non-empty discovery refs and source-specific AC-T fixtures exist.
- `AC-R3-F17`：Ruleset, branch protection, required checks, expected app and release immutability are raw-readback verified; skipped/neutral/stale checks fail.
- `AC-R3-F18`：Canonical generator reproduces 60-row tool table and R4 AMBP tables exactly in isolated rebuild; no regression to stale 50-row/0.7-only state.
- `AC-R3-F19`：AES profile binding, product pin and docs truthfully record CKRS 0.6.0 explicit vs 0.7.0 default drift; no false unbound or consumed claim.
- `AC-R3-F20`：Status projections derive from auditable input records, cite evidence locators and keep unexecuted cases NOT_RUN; no hand-coded truth without provenance.
- `AC-R3-F21`：Fresh remote readback binds exact main/tag/release/CI SHA and assets; stale receipt cannot close a newer commit.
- `AC-R3-F22`：Manifest normalizes LF/CRLF text hashing consistently, verifies the committed manifest in CI, and core receipts bind commit/run/command/input digest.
- `AC-R3-F23`：AES doctor context records scope and repo-vs-profile bundle digests; it must not claim repo bundle binding without matching digest.
- `AC-R3-F24`：TRC ledger is per-tool with pin/probe/command/exit/consume/rollback/quarantine evidence; merged summary-only NOT_CONSUMED is insufficient.
- `AC-R3-F25`：Documented controls, mute/aria/toast/blur and replay determinism pass; fixed-step/unified seed streams yield identical state trajectory.
- `AC-R3-F26`：Structural and product mutation suites use isolated temp roots and pass concurrently with no leftover workspace directories.
- `AC-R3-F27`：Secret scan fails closed on missing deny-file, covers .env/extensionless/history/high-signal secrets, records coverage and rejects fake-secret fixtures; deeper adapter/UI tests exist.
- `AC-R3-F28`：Current vs historical controls are unambiguous, stale numeric claims fail lint, package/manifest exact-set is synchronized and bundle-size budget is tracked.
- `AC-STAGE-M0`：Stage M0 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations.
- `AC-STAGE-M1`：Stage M1 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations.
- `AC-STAGE-M2`：Stage M2 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations.
- `AC-STAGE-M3`：Stage M3 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations.
- `AC-STAGE-M4`：Stage M4 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations.
- `AC-STAGE-M5`：Stage M5 exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations.
- `AC-STAGE-FINAL`：All mandatory WPs, PG dispositions, A/B/C benchmarks and HG01-HG15 exact cases pass; final full-scope acceptance is not satisfied by any earlier stage.
- `AC-R5-F01`：R5 closure R3-F01: Full blueprint scope not delivered; slice must not substitute full final evidence; structured closure receipt evidence/loop/r5/closure/R3-F01.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F02`：R5 closure R3-F02: 60 PG numeric calculators are unconsumed and required/N/A triage is absent; structured closure receipt evidence/loop/r5/closure/R3-F02.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F03`：R5 closure R3-F03: Benchmark B authorized Godot remake absent and web prototype cannot substitute; structured closure receipt evidence/loop/r5/closure/R3-F03.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F04`：R5 closure R3-F04: Benchmark C external sealed holdout absent; structured closure receipt evidence/loop/r5/closure/R3-F04.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F05`：R5 closure R3-F05: Reference/Target/Golden and calibrated visual/semantic judge not frozen; structured closure receipt evidence/loop/r5/closure/R3-F05.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F06`：R5 closure R3-F06: External-First production providers not qualified and consumed; structured closure receipt evidence/loop/r5/closure/R3-F06.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F07`：R5 closure R3-F07: Owner license, OSV, REUSE and asset/dependency rights unresolved; structured closure receipt evidence/loop/r5/closure/R3-F07.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F08`：R5 closure R3-F08: Target GPU profile and performance evidence absent; structured closure receipt evidence/loop/r5/closure/R3-F08.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F09`：R5 closure R3-F09: Authentic AES FSAR/Mission/LKG acceptance absent; structured closure receipt evidence/loop/r5/closure/R3-F09.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F10`：R5 closure R3-F10: Scalable procedural asset pipeline is missing; structured closure receipt evidence/loop/r5/closure/R3-F10.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F11`：R5 closure R3-F11: Benchmark A scale and full original journey not proven; structured closure receipt evidence/loop/r5/closure/R3-F11.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F12`：R5 closure R3-F12: E2E evidence is mixed teleport/proxy and lacks full journey/video; structured closure receipt evidence/loop/r5/closure/R3-F12.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F13`：R5 closure R3-F13: Save deserialization semantic invariants incomplete; structured closure receipt evidence/loop/r5/closure/R3-F13.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F14`：R5 closure R3-F14: Runtime light budget, resize, lifecycle and debug gating defects; structured closure receipt evidence/loop/r5/closure/R3-F14.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F15`：R5 closure R3-F15: Runtime HUD still labels prototypes as Benchmark B/C; structured closure receipt evidence/loop/r5/closure/R3-F15.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F16`：R5 closure R3-F16: Compiler runtime/provenance and discovery refs drift; structured closure receipt evidence/loop/r5/closure/R3-F16.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F17`：R5 closure R3-F17: CI ruleset/protection/required checks/release immutability not enforced; structured closure receipt evidence/loop/r5/closure/R3-F17.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F18`：R5 closure R3-F18: Documented rebuild generator regresses canonical truth; structured closure receipt evidence/loop/r5/closure/R3-F18.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F19`：R5 closure R3-F19: CKRS profile default binding conflicts with declared product pin; structured closure receipt evidence/loop/r5/closure/R3-F19.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F20`：R5 closure R3-F20: Status projections are hard-coded without provenance; structured closure receipt evidence/loop/r5/closure/R3-F20.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F21`：R5 closure R3-F21: Remote readback stale or misbound to old commit; structured closure receipt evidence/loop/r5/closure/R3-F21.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F22`：R5 closure R3-F22: Manifest CRLF/LF drift and receipts lack commit/run/input binding; structured closure receipt evidence/loop/r5/closure/R3-F22.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F23`：R5 closure R3-F23: AES doctor bundle digest is not bound to repo bundle; structured closure receipt evidence/loop/r5/closure/R3-F23.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F24`：R5 closure R3-F24: TRC ledger is a coarse summary rather than per-tool receipts; structured closure receipt evidence/loop/r5/closure/R3-F24.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F25`：R5 closure R3-F25: Controls, accessibility and deterministic replay gaps; structured closure receipt evidence/loop/r5/closure/R3-F25.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F26`：R5 closure R3-F26: Mutation suites race on repo-local temp directories; structured closure receipt evidence/loop/r5/closure/R3-F26.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F27`：R5 closure R3-F27: Secret scanner and test depth insufficient; structured closure receipt evidence/loop/r5/closure/R3-F27.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.
- `AC-R5-F28`：R5 closure R3-F28: Historical control/hygiene drift and package/manifest exact-set gaps; structured closure receipt evidence/loop/r5/closure/R3-F28.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.

## SBB decision consumption（PACK03→PACK04 投影）

- `SBB_DECISION:DEF-001`：Adopt External-First with stock Three.js/TS/Vite/WebGL2 main profile; evaluate ThreeNative only in isolation; no self-built renderer.
- `SBB_DECISION:DEF-002`：Adopt Greenware as P0 candidate for WP05 with Blender bake+GLB fallback under same Oracle; no silent renderer/asset kernel swap.
- `SBB_DECISION:DEF-003`：Adopt Material Maker + LYGIA + engine-native PBR as material family candidates; selected-only is a defect until TRC consumption.
- `SBB_DECISION:DEF-004`：Use Godot only for authorized Windforge legacy profile (B); not a second concurrent main runtime.
- `SBB_DECISION:DEF-005`：Use DeepSeek V4.1 Flash as candidate visual supervisor; MiMo-Pro is non-essential deferred; calibrate judge before visual gate.
- `SBB_DECISION:DEF-006`：Use AES EDL / dual LOOP / same-Oracle RCA / LKG rollback; no new scheduler, daemon or mission state machine.
