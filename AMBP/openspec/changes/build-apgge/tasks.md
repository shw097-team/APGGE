# Tasks: APGGE Full Construction

The task graph below is the same projection as `AMBP/bundle/dag.tsv`. It is a
construction order, not a reduced scope. Every task must produce exact raw
evidence and pass its documented exit gate.

## M0 — Clean Foundation

- [ ] **WP00** (no dependency): identity, version/tree, grant, rights, budget probe.
- [ ] **WP01** (WP00): Greenfield APGGE repo, AGENTS, permission boundary.
- [ ] **WP02** (WP01): OIRP, real AMBP compilation and exact-case contract.
- [ ] **WP03** (WP00, WP02): CKRS/SBB-LI/TRC candidate liveness and rights.
- [ ] **WP08a** (WP02): initial GDD/art target/minimal Oracle freeze.

## M1 — First Professional Scene

- [ ] **WP04** (WP03, WP08a): stock Three/TS/Vite starter and controls.
- [ ] **WP13a** (WP04): fixed capture and gameplay trace.
- [ ] **WP05** (WP03, WP08a): Greenware smoke or qualified Blender fallback.
- [ ] **WP06** (WP03, WP08a): material families in scene.
- [ ] **WP07** (WP04–06, WP13a): professional scene playable pilot.

## M2 — Complete Vertical Slice

- [ ] **WP08** (WP07, WP08a): final GDD/Art Contract/exact cases.
- [ ] **WP09** (WP08): full core loop/level/state/save.
- [ ] **WP10** (WP05, WP09): characters/rig/animation/interaction/physics.
- [ ] **WP11** (WP09, WP10): UI/audio/game feel complete slice.

## M3 — Autonomous QA and Refinement

- [ ] **WP12** (WP11): Playwright journey and negative input.
- [ ] **WP13** (WP12, WP13a): multi-view/diagnostic captures.
- [ ] **WP14** (WP13): independent reviewer calibration.
- [ ] **WP15** (WP12–14): all 15 Hard Gates and adversarial cases.
- [ ] **WP16** (WP15): EDL red-green, rollback and resume.

## M4 — Full Game and Cross-Game

- [ ] **WP17** (WP11, WP16): Breakwater Protocol original demo.
- [ ] **WP18** (WP05, WP16): authorized Windforge art remake.
- [ ] **WP19** (WP17, WP18): reusable recipes with two consumers.
- [ ] **WP20** (WP19): sealed unseen original game.

## M5 — Formal Delivery

- [ ] **WP21** (WP17–20): full regression/license/security/clean build/GPU.
- [ ] **WP22** (WP21): AES FSAR/trust binding/Mission Gate.
- [ ] **WP23** (WP22): packaged plugin/source/build/docs/LKG/rollback.

## AMBP Maintenance Gates

- [ ] Run `scripts/verify_ambp.py`; result must be `STRUCTURAL_PASS_ONLY`.
- [ ] Run `scripts/test_mutations.py`; every mutation must fail closed.
- [ ] Rebuild delivery manifest and scan secrets before publication.
- [ ] Read back remote commit/tree/bundle digest after publication.

## R4 Maintenance Gates

- [ ] Run `python -B scripts/build_ambp_artifacts.py` and `build_openspec_spec.py` in an isolated copy; parity must show zero changed files.
- [ ] Compile R4 bundle with `python -B -m pa_ases compile --sources AMBP/sources.json --out AMBP/bundle` and verify with `bundle-info`.
- [ ] Run `verify_ambp.py`; result must be `STRUCTURAL_PASS_ONLY` and `can_accept_mission=false`.
- [ ] Run extended `test_mutations.py`; every legacy + R4 mutation must be rejected with expected reason.
- [ ] Rebuild LF-normalized manifest and scan secrets before publication; record exact remote readback.

## R5 Update

Current revision `2026.12.23-r5-apgge-ambp`: R5 upgrades all requirement/case/closure rows to local implementation evidence, 60/60 PG runtime consumption, deterministic GLB pipeline, Benchmarks A/B/C, frozen visual/performance oracle and rights/SBOM/provenance. Local boundary `STRUCTURAL_PASS_ONLY`; external independent evaluation/J5/host signature optional nonblocking.
