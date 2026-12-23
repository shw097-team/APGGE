# A7 Lane — APGGE LOOP R2 Product / Acceptance Audit

- Lane: A7 (Product / acceptance reviewer), independent read-only audit.
- Scope audited: APGGE 0.1.0 as shipped on `main` / tag `v0.1.0` (`c756473`, tag target `6d70f45`), plus current R2 work-tree state.
- Write scope: this file only (`workstreams/loop-r2/A7-product-acceptance-audit.md`). No canonical, evidence, dist or repo-mutating command was executed.
- Verdict summary: **APGGE 0.1.0 is a real, buildable, playable 3-game Three.js prototype with genuine state machines, procedural rendering and a working Chrome E2E harness. It is NOT a full-scope AMBP implementation and several README/RELEASE/menu/report claims overstate what was verified.** 5 BLOCKER-class gaps, 6 HIGH, 8 MEDIUM, 3 LOW, 2 OBSERVATION.

---

## 1. Scope, Method, Files Actually Read

### 1.1 Method

1. Read the AMBP acceptance contract (requirements / cases / hard gates / oracles / PG / WPs) and the original Owner blueprint sections on benchmarks, 60 PG and 15 HG.
2. Read the HANDOFF / README / RELEASE / CLOSEOUT / IMPLEMENTATION-REPORT / release notes / reviewer report.
3. Read the full product source: engine (`core`, `recipes`, `materials`, `geometry`, `audio`, `input`, `runtime`), UI (`hud`, `main-menu`), all three games (`state.ts` + `world.ts` + `main.ts`), and the E2E script and unit tests line by line.
4. Cross-checked every product claim against code locators and against `evidence/implementation/qa-report.json`, `e2e-final.txt`, `unit-final.txt`, `build-final.txt`, `history/*`, `red/*`, `verify-raw.json`, `AMBP/r1/*`, `evidence/release/v0.1.0/*`, `deliverables/SHA256SUMS.txt`, `.github/workflows/validate.yml`, `scripts/*.py`.
5. Ran only read-only commands (`Get-Content`, `Select-String`, `git log/tag/status/show`, `python -B scripts/build_manifest.py --verify` which only reads). Did not run build/test/e2e/package/mutation because those write `dist/`, `evidence/` or `AMBP/`.

### 1.2 Files read (exact)

AMBP contract:
`AMBP/acceptance/requirements.tsv`, `cases.tsv`, `hard-gates.tsv`, `oracles.tsv`, `pg-capabilities.tsv`, `work-packages.tsv`, `intents.tsv`, `risk-register.tsv`, `toolchain-coverage.tsv`;
`AMBP/blueprint/04-implementation-verification.md`; `AMBP/r1/ACCEPTANCE-REPORT.md`, `CONFLICTS-AND-BLOCKERS.md`, `DRIFT-AND-COVERAGE-AUDIT.md`;
`AMBP/MASTER-BLUEPRINT.md` (tokens), `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` lines 434–475, 890–940;
`evidence/source/source-inventory.json`; `evidence/loop/verify-raw.json`; `evidence/loop/r2/before/*`.

Docs / claims:
`HANDOFF.md`, `README.md`, `RELEASE-v0.1.0.md`, `CLOSEOUT.md`, `AGENTS.md`, `LICENSE-PENDING.md`, `docs/IMPLEMENTATION-REPORT.md`, `docs/reproduction.md`, `docs/releases/v0.1.0.md`, `public/PLAYABLE-README.txt`, `IMPLEMENTATION-GOAL.md`, `IMPLEMENTATION-PLAN.md`, `IMPLEMENTATION-TASKS.tsv`, `IMPLEMENTATION-DAG.tsv`, `orchestration/loop-r2/PLAN.md`, `task-list.tsv`, `DAG.tsv`, `GOAL-CARD.json`.

Source:
`src/engine/recipes.ts` (full 1470 lines), `core.ts`, `materials.ts`, `geometry.ts`, `audio.ts`, `input.ts`, `runtime.ts`;
`src/ui/hud.ts`, `src/ui/styles.css` (grep + context);
`src/main-menu.ts`; `src/games/breakwater/{state,world,main}.ts`; `src/games/windforge/{state,world,main}.ts`; `src/games/holdout/{state,world,main}.ts`; `index.html`, `breakwater.html`.

Tests / evidence / scripts / CI:
`tests/qa/e2e.mjs` (full), `tests/unit/{core,recipes,breakwater-state,windforge-state,holdout-state}.test.ts`;
`evidence/implementation/qa-report.json` (all 62 assertions + 9 screenshot metrics), `e2e-final.txt`, `unit-final.txt`, `build-final.txt`, `package-receipt.json`, `review/reviewer-report.md`, `history/e2e-run-1.txt`, `red/unit-before-implementation.txt`;
`evidence/release/v0.1.0/{readback.json,github-release.json}`, `evidence/github/implementation-ci.json`, `evidence/secret-scan.json`, `deliverables/SHA256SUMS.txt`;
`scripts/verify_ambp.py`, `test_mutations.py`, `build_manifest.py`, `package_apgge.py`, `secret_scan.py`; `.github/workflows/validate.yml`; `package.json`, `package-lock.json` (license metadata grep).

Not viewable in this lane: PNG pixels via image viewer (tool rejected image input); screenshots were assessed only through `qa-report.json` numeric metrics and the code that produces them.

---

## 2. Findings (F-A7-xx)

### F-A7-01 — BLOCKER — PLAY AGAIN / RESTART buttons are dead in all three games (retry/replay broken)

- Observed: `Hud` dispatches `new CustomEvent("apgge:restart")` on `this.root` (`src/ui/hud.ts:51-53` for the RESTART button and `src/ui/hud.ts:93-95` for PLAY AGAIN). `CustomEvent` defaults to `bubbles: false`, so the event never reaches `window`. All three worlds subscribe on `window`: `src/games/breakwater/world.ts:415`, `src/games/windforge/world.ts:293`, `src/games/holdout/world.ts:377` (`window.addEventListener("apgge:restart", resetRuntime)`). No listener is attached to `hud.root`.
- Expected: Clicking PLAY AGAIN after win/lose or RESTART mid-run resets the game (README.md:40 "Games support win/lose, retry, HUD Save/Load checkpoints, audio mute"; HG03 "failure/retry"; HG04 must reject "button decorative/input dead").
- Evidence: `src/ui/hud.ts:51-53,93-95`; `src/games/breakwater/world.ts:415`; `src/games/windforge/world.ts:293`; `src/games/holdout/world.ts:377` (apgge:restart listener); `tests/qa/e2e.mjs` never clicks `[data-end="restart"]` or `[data-hud="restart"]` (only `window.__APGGE__.restart()` at line 203 and `[data-hud="save"/"load"]` at 201/205).
- Impact: The only user-visible retry/replay control in every game does nothing. Breakwater's `KeyR` only resets when `state.status !== "playing" || event.shiftKey` (`breakwater/world.ts:422`); Windforge and Holdout have no working keyboard restart. This invalidates "complete playable loop with retry" claims and is exactly the "decorative button" failure HG04 must reject.
- RCA: Event was dispatched on the HUD root with default non-bubbling semantics while consumers listen on `window`; unit/E2E never exercised the UI retry path, so it shipped undetected.
- Repair: Dispatch on `window` or set `{ bubbles: true }` (e.g. `window.dispatchEvent(new CustomEvent("apgge:restart"))`), or attach the listener to `this.root` in the worlds.
- Same-Oracle regression: in `e2e.mjs`, after each game reaches `won`, click `[data-end="restart"]` and assert `getState().status === "playing"` and score/cells reset; also click `[data-hud="restart"]` mid-run and assert reset; re-run `npm run test:e2e` (same 62+ assertions) and unit suite.

### F-A7-02 — BLOCKER — "60 executable PG recipes" are unconsumed numeric simulations, not executable procedural capabilities

- Observed: `RECIPE_CATALOG` (`src/engine/recipes.ts:185-1428`) has 60 entries PG01–PG60. Each `compute(seed)` returns a finite number vector, e.g. PG57 "Multi-view Asset Review" returns `defectCount = int(rng, 0, 6)` (`recipes.ts:1357`), PG59 "Visual Regression" returns `pixelDiff = snap(range(rng, 0, 0.08), 5)` (`recipes.ts:1394`) — values are randomly sampled, not computed from any asset, view, screenshot or diff. `evaluateRecipe` (`recipes.ts:1433`) is only called from `computeCatalogHash()` (`recipes.ts:1459-1470`) and the unit test. The only runtime consumer of `RECIPE_CATALOG` is `src/main-menu.ts:2,46,49,65,90` (a count and a hash string). No geometry/material/lighting/animation/audio code imports or consumes any recipe; grep for `recipes|Recipe` outside `recipes.ts` returns only `main-menu.ts`.
- Expected: AMBP PG contract: every PG is "required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails" (`AMBP/acceptance/cases.tsv` AC-PG-*), `pg-capabilities.tsv` state must be resolved, REQ-012 "no silently dropped or vacuous capability", and the blueprint states each PG row is an ID/candidate, NOT a passed feature, and must bind "實際 recipe/runtime evidence + HG" (`source/...藍圖.md:904`). README.md:51-53 explicitly says "every PG01–PG60 capability from the AMBP is a real deterministic compute(seed) function ... not a label or placeholder"; RELEASE-v0.1.0.md:35 repeats it.
- Evidence: `src/engine/recipes.ts:185,1347-1405,1430-1470`; `src/main-menu.ts:2,46,49,65,90`; `tests/unit/recipes.test.ts:11-44` only asserts 60 ids, 6 groups, determinism/finiteness and catalog hash; `AMBP/acceptance/pg-capabilities.tsv` all 60 rows remain `NOT_RUN`; no per-PG disposition (required/N-A), no `raw/pg/*.json`, no recipe→asset provenance.
- Impact: The headline "60 executable PG" claim is true only as "60 deterministic numeric toy functions that print plausible numbers about a capability". No capability (bevel, lathe, CSG, SDF, UV, normal/height map, weathering, decal, atlas, NPR, vegetation, scatter, WFC layout, AO, bloom, water, skinning, IK, LOD, BVH, KTX2, visual regression, etc.) is actually performed in the product. This is the exact "vacuous capability / proxy metric" anti-pattern the AMBP forbids (REQ-012, REQ-016, HG05, HG08).
- RCA: The E1 lane was asked for a "recipe catalog" and produced pure numeric feature vectors; no acceptance step tied each recipe to a runtime consumer or scene artifact, and the AMBP PG state table was never updated.
- Repair: Either (a) downgrade all docs/menu to "60 PG catalog stubs / numeric models — NOT_RUN, not consumed" and mark all PG rows `NOT_RUN`/`DEFERRED` with justification, or (b) make a real subset consumed (e.g., PG01/03/11/12/13/16/18/31-33/38/40/48/50/56) by the three games and add per-PG runtime evidence, keeping the rest explicitly `NOT_APPLICABLE`/`DEFERRED` with frozen approval. Do not claim 60/60 capability coverage.
- Same-Oracle regression: add a unit/integration test that fails if any PG claimed `CONSUMED` has zero import references outside `recipes.ts`/tests; add a check that `pg-capabilities.tsv` state is not all `NOT_RUN` when docs claim coverage; re-run unit + E2E + `verify_ambp.py`.

### F-A7-03 — BLOCKER — Benchmark B and C are substituted/mislabeled relative to the AMBP and original blueprint

- Observed:
  - Benchmark B in AMBP WP18 / blueprint §6.3 is "Windforge authorized original game art remake — preserve gameplay on Godot, reject legacy visual baseline; rights unauthorized → HOLD B, do not substitute A" (`AMBP/acceptance/work-packages.tsv` WP18; `source/...藍圖.md:443`). The shipped product's "Windforge: Ember Line" is a brand-new Three.js desert forge-defense game (`src/games/windforge/world.ts:1-27`, `state.ts`), not a Godot project, does not preserve any original Windforge gameplay, and no rights authorization exists (`LICENSE-PENDING.md`). README.md:32 labels it "Benchmark B"; `docs/IMPLEMENTATION-REPORT.md:57` maps REQ-009 to "Windforge is a separate world/state/art/camera profile from A"; RELEASE-v0.1.0.md:48-49 admits Godot legacy runtime was not executed but still presents it as the B benchmark.
  - Benchmark C in AMBP WP20 is "external holdout sealed after freeze; unseen original game revealed after freeze" (`work-packages.tsv` WP20; `source/...藍圖.md:444`). The shipped "Signal Vault" (`src/games/holdout/state.ts`, `world.ts`) was authored in the same session/repo by the same maker, with no freeze-before-reveal, no external owner brief, no sealed evaluator. README.md:35 labels it "Benchmark C, sealed unseen 2.5D tactics"; the menu card says "SEALED HOLDOUT" (`src/main-menu.ts:30`).
- Expected: A/B/C are distinct acceptance constructs; B cannot be substituted and must HOLD without rights/Godot preservation; C must be externally sealed after freeze (REQ-022, WP18, WP20, T21/T24).
- Evidence: locators above; `AMBP/acceptance/cases.tsv` `AC-BENCH-B`, `AC-BENCH-C` remain `NOT_RUN`; no Godot project, no `.pck`/`project.godot`; no sealed-holdout manifest or freeze receipt anywhere.
- Impact: Two of the three benchmark claims are not the benchmark the AMBP defines. Downstream readers will believe the A/B/C generalization requirement was met when only A is a plausible A-style demo.
- RCA: The implementation loop (`IMPLEMENTATION-GOAL.md` §Mission) silently redefined the three games as three Three.js demos without a change request/recompile of the AMBP scope; `docs/IMPLEMENTATION-REPORT.md` header says "(implemented slice)" but README/RELEASE/menu do not carry that boundary.
- Repair: Rename/relabel in README, RELEASE, menu, implementation report and QA report: "A = Breakwater Protocol (original web demo, partial A scope)"; "B = NOT_IMPLEMENTED / HOLD (no Godot legacy remake, no rights)"; "C = NOT_SEALED / NOT_VERIFIED (in-repo holdout-style game, not an external sealed holdout)". Update REQ-009/REQ-022 mapping to FAIL/NOT_RUN. Do not use "Benchmark B/C" or "sealed unseen" for these games.
- Same-Oracle regression: add a doc/claim lint test asserting no file outside `AMBP/` says "Benchmark B"/"Benchmark C"/"sealed unseen" while the corresponding `AC-BENCH-*` case state is `NOT_RUN`; re-run `verify_ambp.py` + unit.

### F-A7-04 — BLOCKER — E2E "wins" are driven by debug state injection/teleport, not observed real input; HG03's must-reject condition is met

- Observed (`tests/qa/e2e.mjs`):
  - Breakwater: after one real `W` key test (lines 175-180), every objective is achieved by `debug.teleport(x,z)` + `debug.interact()`: cell at 196-199, breakers at 210-217, remaining cell/breakers/gate at 221-230. `teleport` writes `player.x/z` directly (`src/games/breakwater/world.ts:444-449`), bypassing movement, collision, navigation and hazard traversal. The assertion message at line 229 says "Breakwater reaches won state through real interactions".
  - Windforge: one real `D` key test (243-247), then the win loop calls `api.debug.teleport(x,z); api.debug.pulse()` / `api.debug.collect()` (lines 269-283). `teleport` assigns `state.player` directly (`src/games/windforge/world.ts:322-325`).
  - Holdout: no real keyboard/pointer event at all. `debug.move`, `debug.capture`, `debug.endTurn` are called through `page.evaluate` (lines 328-389). `debug.move` reuses `actOnTile` (good) but bypasses the pointer raycast (`holdout/world.ts:392-395`) and key handler (`397-421`).
  - The only real input events in the entire E2E are: `page.click('[data-launch="breakwater"]')` (169), `keyboard.down("w")` (176), `keyboard.down("d")` (243), and HUD `save`/`load` DOM clicks (201, 205).
- Expected: HG03 exact acceptance "full core loop success + failure/retry, state transitions asserted via observed action"; must reject "direct state injection/scenario skip" (`AMBP/acceptance/hard-gates.tsv` HG03). HG02 "actual input"; HG04 "actual focus/key/mouse/controller as scoped".
- Evidence: locators above; `qa-report.json` assertions list shows "Breakwater reaches won state through real interactions" and "Signal Vault captures three relays" as PASS.
- Impact: The central product acceptance evidence does not demonstrate that a player can actually play through the games with real controls; it demonstrates the debug hooks can mutate/advance state. A regression that breaks real movement/collision/pointer raycast for the full journey would still pass the E2E win assertions.
- RCA: The QA script was written to finish quickly under SwiftShader (~1.4–4.2 fps); teleport was the pragmatic shortcut, and the assertion labels were not corrected. No negative test asserts that state injection is disallowed or that real input is required.
- Repair: keep debug hooks, but add at least one real-input full journey per game (or explicitly mark teleport-driven assertions as `DEBUG_HARNESS_ONLY` and do not count them as HG03 evidence). For Holdout, use `page.mouse.click` on projected tile centres and keyboard arrows/Space/Enter; for Windforge/Breakwater use real WASD/E/F/R/Space plus mouse look; assert movement, collision block, and state changes from real events. Record `input_source` per assertion in `qa-report.json`.
- Same-Oracle regression: new E2E assertions that (a) a real key/pointer journey reaches `won` in each game, (b) `debug.teleport` is never used in the journey block (lint the script), (c) an injected-state-only run is labelled non-acceptance.

### F-A7-05 — BLOCKER — Six Oracles and 15 Hard Gates are not actually executed; all 122 AMBP cases remain NOT_RUN with no raw evidence

- Observed:
  - `AMBP/acceptance/cases.tsv` all rows state `NOT_RUN`; no `raw/` directory exists anywhere in the repo; grep for `AC-REQ-001`/`AC-HG-01` finds only the contract files, `verify-raw.json` and `r2/before/verify-before.json` (the structural verifier's own check names). No `raw/<case>.json` acceptance artifact exists.
  - `verify_ambp.py` only validates the AMBP design artifacts and returns `STRUCTURAL_PASS_ONLY`, `can_accept_mission=false`, `host_authenticity_verified=false` (`evidence/loop/verify-raw.json`).
  - Oracle coverage actually present: O1 partial (tsc/vite build, manifest hashes, unit recipe determinism); O2 partial (unit + E2E, mostly debug-driven); O3 none (no blind labels/independent reviewer); O4 none (no Art Direction/target/blind paired review); O5 none (no trace/video/audio/event-log sync evidence); O6 none (no target hardware profile, no p50/p95/p99, no memory/load; only frames/fps/triangles/calls counters and `frames>5` asserts).
  - `docs/IMPLEMENTATION-REPORT.md:63` maps REQ-015 to "semantic visual metrics, performance metrics, integrity hashes implemented; formal host acceptance not claimed" — palette/luminance/edge-energy are proxy image statistics, not semantic/visual Oracles. `src/main-menu.ts:65` says "six-oracle evidence pipeline". `evidence/implementation/review/reviewer-report.md` itself admits limitation #5: "Visual metrics are proxy checks ... not a semantic blind-recognition or art-direction judge."
- Expected: REQ-015 "Use six Oracles and 15 non-compensatory Hard Gates"; each HG exact acceptance + raw; HG08/HG09/HG10/HG11/HG12/HG15 require independent/calibrated/target-hardware/formal evidence (`AMBP/acceptance/hard-gates.tsv`).
- Evidence: `AMBP/acceptance/cases.tsv` (all 122 `NOT_RUN`), `evidence/loop/verify-raw.json` verdict, `tests/qa/e2e.mjs:53-113,233,303,392`, `qa-report.json` screenshot metrics (palette/std/edge only), `reviewer-report.md` limitations 1-5.
- Impact: "complete ... reference implementation of the blueprint" (README.md:3) and "six-oracle evidence pipeline" (menu) imply acceptance that has not happened. The product is an implemented slice, not an accepted deliverable.
- RCA: The implementation loop defined its own Definition of Done (`IMPLEMENTATION-GOAL.md`) and stopped at build/unit/E2E; the AMBP's 122 exact cases and 15 HG were never wired to the product loop, and proxy metrics were reported under Oracle-like names.
- Repair: produce an explicit `AMBP/r2/PRODUCT-ACCEPTANCE-STATUS.tsv` (or equivalent) mapping every REQ/HG/WP/PG to PASS/PARTIAL/FAIL/NOT_VERIFIED with locators; keep `cases.tsv` states truthful; replace "six-oracle evidence pipeline"/"semantic visual metrics implemented" language with the actual boundary (O1 partial, O2 partial, O3–O6 NOT_VERIFIED). Do not mark cases PASS without raw artifacts.
- Same-Oracle regression: `verify_ambp.py` should reject any repo doc that claims a case passed while `cases.tsv` state is `NOT_RUN`; add a claim-vs-state consistency check to the mutation suite (e.g., mutate README to say "all 15 HG passed" and require fail-closed).

### F-A7-06 — HIGH — "62 behaviours/assertions" is inflated; coverage omits loss, retry, Play Again, mute, pause, audio, controller, holdout real input, negative inputs, accessibility, performance thresholds

- Observed: 62 E2E assertions break down as: 36 screenshot heuristic checks (9 screenshots × 4: bytes, palette, std, edge; `e2e.mjs:109-112`), 3 menu checks, 3 "entry active" checks, 2 keyboard movement, 3 save/load API `{broken-json}` checks, 1 hazard tick, 1 cell collect, 1 HUD save/load, 1 breaker repair, 1 won state, 1 breakers/gate, 3 "renders real Three.js geometry" (`frames>5`, `triangles>500`, `calls>5`), 1 Windforge won, 1 holdout illegal move, 1 holdout adjacent move, 1 holdout won, 2 console/page error checks. Only ~14 assertions concern actual game behaviour, and 2 of them are real keyboard input.
- Not tested anywhere: loss states in browser; retry/Play Again/RESTART UI (see F-A7-01); mute button and audio output/AudioContext state; pause/resume (not implemented at all); mouse look/pointer-lock/drag-look; controller; holdout real pointer/keyboard; windforge E/R/F/Space keys; breakwater E key; HUD objective/stats text; accessibility (ARIA/focus/reduced-motion/contrast); performance thresholds; cold/hot load/memory; offline/no-network assertion; malformed-but-valid-JSON payloads; save schema compatibility/migration.
- Expected: README.md:56-59 "asserts 62 behaviours"; RELEASE-v0.1.0.md:36-38 "62 assertions ... negative payload checks"; REQ-018/REQ-020/HG03/HG04/HG11/HG12.
- Evidence: `tests/qa/e2e.mjs:109-112,161-163,172,180,189,194,199,208,217,229-233,239,247,255,300,303,309,318,329,343,389,392,395-396`; `qa-report.json` assertion list.
- Impact: Claim inflation; users/engineers will assume retry, mute, loss, audio, mouse and holdout input were verified. They were not.
- RCA: Assertion count was reported as "behaviours" including 36 screenshot metric checks; no coverage matrix was produced against REQ/HG.
- Repair: report actual counts by category (e.g., "62 assertions = 36 screenshot heuristics + 3 menu + 14 gameplay + ..."), and add the missing tests (see §5). Add a coverage table in the implementation report mapping each E2E assertion to HG/REQ.
- Same-Oracle regression: `e2e.mjs` emits `assertions_by_category` in `qa-report.json`; a test asserts README numbers match the JSON.

### F-A7-07 — HIGH — `docs/IMPLEMENTATION-REPORT.md` requirement mapping redefines AMBP requirements (requirement drift)

- Observed rows in `docs/IMPLEMENTATION-REPORT.md:49-83` vs AMBP `requirements.tsv`:
  - REQ-009 (Godot legacy profile for Windforge) → "distinct B profile: Windforge is a separate world/state/art/camera profile from A" (line 57). This drops the Godot/legacy-preservation requirement.
  - REQ-015 (six Oracles, 15 non-compensatory HG) → "semantic visual metrics, performance metrics ... implemented" (line 63) — proxy stats are not O3/O4/O6.
  - REQ-017 (isolated maker/reviewer, blind calibration, A/A, order swap) → "QA script runs in real browser independent of author state" (line 65) — a browser is not an independent reviewer; `reviewer-report.md` says it is a Main-compiled internal review after QA1 was interrupted.
  - REQ-022 (A/B/C benchmarks incl. sealed unseen) → "Three separate games, cameras, genres and art directions" (line 70).
  - REQ-024 (authentic AES FSAR/trusted-runner/Mission Gate) → "Build, package receipt, manifest and remote readback evidence" (line 72) — none of those is FSAR/Mission binding.
  - REQ-034 (full-scope non-shrinking: all 24 WPs, PG, A/B/C, HG mandatory) → "All three game benchmarks and both web/source packages delivered" (line 82) — factually false w.r.t. WP05/06/10/13/14/15/16/18/20/21/22/23.
  - REQ-020 "invalid-payload tests" (line 68): only `api.load("{broken-json")` in E2E; no unit test passes schema-invalid-but-valid-JSON to any deserializer (grep of `tests/unit/*.test.ts` shows only round-trip `serialize`→`deserialize`).
- Expected: REQ-001 "Owner intent atoms MUST map to ... active requirements and exact cases without omission or contradiction"; no requirement text may be weakened by the implementation report.
- Evidence: `docs/IMPLEMENTATION-REPORT.md:49-83`; `AMBP/acceptance/requirements.tsv` rows REQ-009/015/017/020/022/024/034; `tests/unit/*.test.ts` (no invalid-payload cases); `tests/qa/e2e.mjs:186,253,316`.
- Impact: Readers comparing the report table to AMBP will think requirements are met. The table is the main traceability artifact in the delivery pack and it is materially inaccurate.
- RCA: The table was written as a narrative mapping without checking requirement text or evidence locators; "(implemented slice)" in the heading was not carried into each row.
- Repair: rewrite the table with truthful status per requirement (PASS/PARTIAL/FAIL/NOT_VERIFIED) and exact evidence locator, preserving the original requirement text; for REQ-009/022/024/034 mark FAIL/NOT_VERIFIED.
- Same-Oracle regression: add a lint test that each row's status is consistent with `cases.tsv`/`AMBP/r2` status and that no row contains a paraphrased requirement without the original ID text.

### F-A7-08 — HIGH — Rights/licensing/SBOM not delivered (HG07/REQ-023 FAIL)

- Observed: `LICENSE-PENDING.md` states no license chosen; `package.json` has no `license` field (package.json:1-30); no `SBOM`, `THIRD-PARTY-NOTICES`, `NOTICE`, asset manifest or attribution file exists anywhere outside `node_modules` (file search). `package-lock.json` has 95 `"license"` fields but no script verifies them, no exact-set asset manifest, no SBOM generation (CycloneDX/Syft not run; toolchain row STD-04 still `CANDIDATE_NEEDS_TRC`). `docs/IMPLEMENTATION-REPORT.md:71` says "dependency license metadata from lockfile" — metadata is present but not verified/attributed.
- Expected: HG07 "every used dep/asset has verified permission/attribution/distribution terms; SBOM & asset manifest exact-set; unknown/mixed restricted assets must reject"; REQ-023.
- Impact: The public release (`MAIN_PRIMARY_RELEASED_V0_1_0`) distributes code with no license grant and no third-party notices (three.js MIT, vite MIT, vitest MIT, playwright-core Apache-2.0, typescript Apache-2.0, etc. are in lockfile but unattributed). Legal/distribution risk; HG07 cannot pass.
- RCA: WP00/WP03/WP21 rights work was not performed; the release was promoted with `LICENSE-PENDING.md` explicitly open.
- Repair: add `THIRD_PARTY_NOTICES.md` + machine-readable `sbom.json` generated from `package-lock.json` with verified SPDX ids and attribution; add an asset manifest listing every procedural asset family/seed/recipe provenance; keep `LICENSE-PENDING.md` until Owner decides (do not invent a license), and mark HG07/REQ-023 as FAIL/BLOCKED in the status matrix.
- Same-Oracle regression: `scripts/verify_rights.py` that fails if any `package.json` dependency lacks an SBOM entry or if `LICENSE-PENDING.md` exists while a release doc claims HG07 pass; add to CI.

### F-A7-09 — HIGH — Performance evidence fails HG12; "60 FPS RENDER LOOP" menu claim is unmeasured/false in evidence; delta cap couples game speed to frame rate

- Observed: `qa-report.json` metrics: Breakwater fps 4.2 / 45 frames / 4.41 s; Windforge 1.4 fps / 97 frames / 8.36 s; Holdout 3.0 fps / 45 frames / 4.04 s, all under SwiftShader (`--use-angle=swiftshader`, `tests/qa/e2e.mjs:143-152`). No target hardware/browser/GPU profile is defined; no p50/p95/p99, cold/hot load, memory or crash metrics; E2E performance assertions are only `frames>5`, `triangles>500`, `calls>5` (`e2e.mjs:233,303,392`). `src/main-menu.ts:49` renders "60 FPS RENDER LOOP". `src/engine/runtime.ts:55` clamps `dt` to 0.12 s; at 1.4–4.2 fps real frame time is ~240–700 ms, so game time advances at ~0.24–0.5× wall-clock on software rendering (timers, wave spawns, hazard damage). The hazard E2E assertion (teleport into hazard, wait 1400 ms, expect stability<100; `e2e.mjs:191-194`) depends on ≥5 frames × 0.12 s ≥ 0.5 s game-time and is therefore flaky on slower machines.
- Expected: HG12 "actual target hardware profile agreed bounds; p50/p95/p99, cold/hot load, memory, no crash; software capture cannot substitute for GPU"; REQ-019; README.md:99-101 admits "legacy Godot profile not used" and RELEASE-v0.1.0.md:47-48 admits no target physical-GPU 60 FPS claim.
- Impact: The only measured performance is single-digit software-rendered FPS. The menu's "60 FPS" string is a false product claim in the shipped build. Frame-rate-dependent game speed is a temporal/gameplay defect under slow rendering.
- RCA: SwiftShader was the only available renderer; the runtime added a software fallback (0.5 pixel ratio, shadows off, `limitPointLights`) and raised the delta cap to 0.12 s to make the movement test pass (`docs/IMPLEMENTATION-REPORT.md` §5.3), which masks rather than measures the performance gap.
- Repair: remove "60 FPS RENDER LOOP" from `main-menu.ts`; record the software renderer honestly; if possible add fixed-timestep accumulator (or sub-stepping) so game time is frame-rate independent, and expose `fps_p50/p95/p99`, load time, memory in `getMetrics`; mark HG12/O6 NOT_VERIFIED pending physical GPU.
- Same-Oracle regression: unit test fixed-timestep behaviour (simulate dt=0.5 vs 10×0.05 gives same game-time outcome); E2E records `fps` and fails if `fps` assertion is made without a target profile; doc lint forbids "60 FPS" without a measurement receipt.

### F-A7-10 — HIGH — "42/42 destructive mutations rejected" only mutates AMBP structural docs; no product negative/mutation coverage (T01–T24 not executed)

- Observed: `scripts/test_mutations.py:72-276` defines 42 mutations, all targeting `AMBP/bundle/*`, `AMBP/acceptance/*.tsv`, `AMBP/contracts/*`, `AMBP/MASTER-BLUEPRINT.md`, `AMBP/r1/*`, `orchestration/*.json`, `evidence/source/source-inventory.json`, `DAG.tsv`, `.github/workflows/validate.yml`. None mutate `src/`, `tests/`, `tests/qa/e2e.mjs` or `dist/`. `CLOSEOUT.md` §4 and `docs/IMPLEMENTATION-REPORT.md` §4 list "42/42 rejected" next to product evidence; README.md:87-88 lists it in the verify block.
- Expected: `AMBP/acceptance/cases.tsv` `AC-T01`–`AC-T24` are product/game destructive tests (e.g., T02 clean launch + real input/no build fails; T03 journey success/fail/retry/save-load, input mutation fails; T08 colorful primitive placeholder/empty artifact fails; T10 static nice frame but audio/HUD sync missing fails; T11 software fallback as GPU fails; T13 self-updated golden/leaked holdout fails; T16 rollback/crash fails; T22 offline/license/rollback fails; T24 cross-game two real consumers fails). All remain `NOT_RUN`.
- Impact: The mutation receipt gives false assurance for product acceptance. There is no test proving that a broken retry button (F-A7-01), a vacuous recipe catalog (F-A7-02), or a proxy visual metric would be caught.
- RCA: `test_mutations.py` was built for the AMBP structural verifier (r1), not for the product loop; the product loop had no mutation/negative harness.
- Repair: add product negative/mutation tests (mutate `src` in temp copy and require unit/E2E fail): e.g., M-P01 break `applyBreakwaterAction` breaker requirement → breakwater unit test fails; M-P02 make `hud` restart dispatch non-bubbling → new E2E retry test fails; M-P03 make `deserializeWindforge` accept `{ore:[null]}` → new unit test fails; M-P04 replace a real input assertion with debug-only → input lint fails; M-P05 blank a screenshot → visual metric fails. Report them separately from the AMBP-doc mutation suite.
- Same-Oracle regression: run product mutation suite in CI; each mutation must produce a matching failing test.

### F-A7-11 — HIGH — No GDD / Art Direction / target art / golden artifacts; Reference/Target/Golden separation absent (REQ-014, REQ-035, HG10)

- Observed: `docs/` contains only `IMPLEMENTATION-REPORT.md`, `reproduction.md`, `releases/v0.1.0.md`; `public/` only `PLAYABLE-README.txt`; no GDD, no Art Direction document, no target/golden/reference art pack, no frozen oracle/threshold, no Owner preference record. `AMBP/contracts/{game-brief,art-direction,recipe,visual-defect,evidence}.schema.json` exist but no product artifact validates against them. `docs/IMPLEMENTATION-REPORT.md:62` (REQ-014) says "Real runtime screenshots are evidence artifacts, not used to replace acceptance state" — this answers a different question than Reference/Target/Golden separation and freeze-before-candidate.
- Expected: REQ-014 "Reference Art, Target Art and Golden Art are distinct; Target/Oracle freeze occurs before candidate implementation; candidate cannot create or mutate its own Golden/quality baseline"; REQ-035 delivery pack includes GDD/art direction; WP08/WP08a/WP13/WP14.
- Impact: There is no frozen target to judge the three games against; O4/HG10 cannot be evaluated; the delivery pack is missing required design artifacts.
- RCA: WP08/08a/13/14 were not executed; the implementation loop used a self-authored `IMPLEMENTATION-GOAL.md` without GDD/art contract.
- Repair: add `docs/GDD.md` (per-game rules, objectives, controls, win/lose, scope), `docs/ART-DIRECTION.md` (palette, lighting, material families, camera, references, target), a frozen `evidence/oracle-freeze.json` with digests, and explicit Reference/Target/Golden artifact separation; mark O4/HG10 NOT_VERIFIED.
- Same-Oracle regression: contract validation test that each schema instance in `docs/`/`evidence/` validates against `AMBP/contracts/*.schema.json`; doc lint requiring GDD/art-direction files exist.

### F-A7-12 — MEDIUM — `deserializeWindforge` accepts malformed nested payloads ("fail-closed" overstated)

- Observed: `src/games/windforge/state.ts:395-421` only checks top-level types: `Array.isArray(candidate.ore)`, `Array.isArray(candidate.enemies)`, `Array.isArray(candidate.events)`; element shapes are not validated. `player` only checks `typeof x/z === "number"`. A payload with `ore: [null]`, `enemies: [{}]`, `events: [123]`, `player: {x: "a", z: 0}`, `energy: NaN` (JSON can't encode NaN but `Infinity` via `1e999` parses to Infinity) would be accepted and then crash the render loop at `state.ore[i].x` / `state.enemies` access (`src/games/windforge/world.ts` loops). Compare `deserializeHoldout` (`src/games/holdout/state.ts:394-520`) which validates deeply.
- Expected: HG13 save schema compatibility; `docs/IMPLEMENTATION-REPORT.md:68` "API round-trip/invalid-payload tests"; README.md:40 "HUD Save/Load".
- Impact: Corrupted or older-schema localStorage can crash the game loop instead of showing "CHECKPOINT INVALID".
- RCA: Windforge deserializer was written as a minimal type guard; the E2E only tested `"{broken-json"` (JSON.parse throws) for Windforge/Holdout/Breakwater (`e2e.mjs:186,253,316`).
- Repair: deep-validate every field and array element (finite numbers, bounds, string events, boolean collected/active, hp range); add unit tests for `{ore:[null]}`, `{enemies:[{}]}`, `{player:{x:"a"}}`, missing fields, extra wrong types; assert `load` returns false and state unchanged.
- Same-Oracle regression: new `tests/unit/windforge-state.test.ts` negative cases + `api.load(JSON.stringify(bad))` returns false in E2E.

### F-A7-13 — MEDIUM — Holdout `captureHere()` shows "RELAY CAPTURED" + chord even when AP=0 and state did not change

- Observed: `src/games/holdout/world.ts:312-323`: finds uncaptured relay on current tile, calls `applyHoldoutAction(state,{type:"capture"})` (which returns the same state when `actionPoints <= 0`, `holdout/state.ts` `captureAction`), then unconditionally `audio.chord(...)` and `hud.toast(\`RELAY CAPTURED · ...\`)`. The click path `actOnTile` checks the captured count delta (lines ~270-282), but the keyboard Space/E path and `debug.capture()` use `captureHere()`.
- Expected: HG11 "animation/action/feedback/visible state sync ... must reject static nice but clipping/unsynced"; feedback must match state.
- Impact: Player gets false "captured" audio/text with no state change; can mislead during real play.
- RCA: Feedback was placed after the action call without checking whether the state transition occurred.
- Repair: compare `capturedBefore`/`capturedAfter`; play chord + toast only on delta>0, else toast "CAPTURE UNAVAILABLE — NEED 1 AP" (and no chord).
- Same-Oracle regression: E2E: move onto a relay tile, spend AP to 0 via `endTurn`/moves, press Space, assert captured count unchanged and toast text is not "RELAY CAPTURED".

### F-A7-14 — MEDIUM — Breakwater save/load reconstructs cell visuals with an order-blind heuristic; `debug.load` does not sync cell visuals

- Observed: `src/games/breakwater/world.ts:396-407` (HUD load): `const consumed = state.breakers.filter(Boolean).length + state.cells; for i: cellActive[i] = i >= consumed;` — assumes cells were collected in index order 0,1,2. Collecting cell 2 first then saving gives `consumed=1` → cell 0 hidden, cell 2 visible again, while state.cells=1. `debug.load` (`world.ts:433-442`) calls `applyVisualState()` only, which does not touch `cellActive` at all. State has no record of which cell indices were collected (`state.ts` `BreakwaterState` only stores `cells: number`).
- Expected: save/load checkpoint restores exact game state (REQ-020/HG13); "HUD save/load restores checkpoint" (`e2e.mjs:208`).
- Impact: After load, the visible world can disagree with state: the player can re-collect an already-collected cell (state `collectCell` caps at 3, so it silently no-ops) or see an already-collected cell still floating.
- RCA: `cells: number` is an aggregate count; visuals need per-cell flags; the heuristic was accepted because the E2E only collected cell index 0.
- Repair: add `collectedCellIndices: number[]` (or `cellActive: [bool,bool,bool]`) to BreakwaterState with backward-compatible default in deserialize; sync visuals in both HUD load and `debug.load`; bump save key to v2 or migrate v1.
- Same-Oracle regression: unit test collect cell index 2, serialize/deserialize preserves collected indices; E2E collect cell 2 first, save, restart, load, assert `cells[2]` hidden and `cells[0]` visible.

### F-A7-15 — MEDIUM — Scene composition uses `Math.random()`, contradicting deterministic/reproducible claims

- Observed: `src/games/breakwater/world.ts:275-277` rain positions; `src/games/holdout/world.ts:93-95` starfield; `src/games/windforge/world.ts:161-163` dust. `audio.ts:66,100` also uses `Math.random()` for noise buffers (acceptable for audio texture, but still nondeterministic). README.md:7-9 "Every mesh, material texture, sound effect, enemy, objective and state transition is generated from source and seed at runtime"; REQ-013 "Strict Code-Native output is reproducible from source/recipe/seed/tool locks"; HG06 "clean rebuild ... verify normalized outputs and provenance".
- Expected: deterministic generation from seed for scene composition so screenshots/visual regression are reproducible.
- Impact: Screenshots and visual metrics differ run to run; cannot do pixel regression; the "from source and seed" claim is only partly true (gameplay state is seeded, decoration is not).
- RCA: Decorative particle fields were written with `Math.random()` for convenience; no determinism test covers them.
- Repair: use `createSeededRandom(seed)` (already in `src/engine/core.ts`) with fixed seeds for rain/stars/dust; optionally seed audio noise from a constant.
- Same-Oracle regression: unit test that two app initializations with same seed produce identical initial particle buffers; or screenshot hash repeatability run.

### F-A7-16 — MEDIUM — Windforge `doPulse()` plays pulse VFX/audio even when state action is a no-op (no target in range)

- Observed: `src/games/windforge/world.ts:251-259`: if `state.energy > 0`, calls `applyWindforgeAction(state,{type:"pulse"})` then always `pulseEffect()` (ring mesh + chord + noise). State `handlePulse` returns unchanged state when no active enemy within `WINDFORGE_PULSE_RANGE` (`windforge/state.ts` "pulse with no target in range is a harmless no-op; it does not burn energy or create misleading feedback events").
- Expected: HG11 feedback/state sync; no misleading feedback events.
- Impact: Player sees/hears a pulse burst with no effect and no energy cost — confusing and contradicts the state machine comment.
- Repair: capture `beforeEnergy`; call `pulseEffect()` only when `state.energy < beforeEnergy`, else `hud.toast("NO DRONE IN PULSE RANGE")`.
- Same-Oracle regression: E2E: at start with energy>0 and no enemy in range, press F, assert energy unchanged and no pulse effect (e.g., debug counter or toast).

### F-A7-17 — MEDIUM — Controls/UI/accessibility gaps: no pause/resume, no controller, no ARIA/focus/reduced-motion, wrong `lang`, dead keyboard semantics

- Observed: grep across `src/` and tests finds no `pause`, `gamepad`, `aria-`, `role=`, `tabindex`, `prefers-reduced-motion`. `index.html`/game HTML declare `<html lang="zh-Hant">` while all UI text is English. `#game-canvas { outline: none; }` (`src/ui/styles.css:43`) with no `:focus-visible` replacement; canvas has no accessible name or fallback text. HUD mute button has no `aria-pressed`. Holdout `window.addEventListener("keydown", ...)` (`holdout/world.ts:397-421`) does not ignore `event.repeat` and intercepts WASD/arrows/Space even when a HUD button has focus (can trigger game moves while operating buttons). Windforge keydown handlers (`windforge/world.ts:294-299`) also do not ignore repeat. Breakwater has no pause; "Esc Release" only releases pointer lock (`hud.ts` controls list; `input.ts`).
- Expected: HG04 "actual focus/key/mouse/controller as scoped, pause/resume and UI target"; REQ-018 "actual input, controls, HUD/UI ..."; accessibility is an implicit product-quality expectation.
- Impact: Cannot satisfy HG04's pause/resume or controller clauses; keyboard-only/screen-reader users get a canvas with no accessible semantics; pressing Space/Enter on a focused button may both activate the button and the game action.
- Repair: add Pause (Escape toggles a pause overlay; game loop skips state updates), optional Gamepad API mapping, `aria-label` on canvas, `aria-pressed` on mute, `:focus-visible` outlines, `prefers-reduced-motion` handling, set `lang="en"` (or localize), ignore `event.repeat` and skip game keys when `document.activeElement` is a button/input.
- Same-Oracle regression: E2E asserts Escape toggles pause (state frozen while paused), mute button `aria-pressed` toggles, canvas has accessible name, and keyboard events on focused HUD button do not move the player.

### F-A7-18 — MEDIUM — CI is incomplete for REQ-025 (no merge_group, no protected ruleset readback, no packaging/secret/manifest/rights steps; product acceptance not run)

- Observed: `.github/workflows/validate.yml` triggers only `push`, `pull_request`, `workflow_dispatch` (no `merge_group`); jobs: `verify` runs `verify_ambp.py`, `test_mutations.py`, `npm ci`, build, unit, E2E, upload-artifact; `aggregate` only checks `needs.verify.result == "success"`. It does not run `package_apgge.py`, `secret_scan.py`, `build_manifest.py --verify`, SBOM/rights checks, or any AMBP acceptance cases; no `merge_group` same-SHA coverage; no evidence of protected required checks/ruleset readback (`AMBP/r1/CONFLICTS-AND-BLOCKERS.md` H-09 says NOT_CONFIGURED/NOT_VERIFIED). Actions are pinned to full SHAs and `permissions: contents: read` (good).
- Expected: REQ-025 "CI is least privilege with pinned actions, no secrets on untrusted PRs, aggregate no-skip/no-neutral gate, same-SHA merge_group coverage and protected required checks".
- Evidence: `.github/workflows/validate.yml:1-74`; `evidence/github/implementation-ci.json` (run 51124806660 success, steps listed); `AMBP/r1/CONFLICTS-AND-BLOCKERS.md` H-09.
- Impact: CI success does not cover packaging/secret/manifest/rights or merge-queue protection; a release could drift from manifest without CI noticing.
- Repair: add `merge_group:` trigger; add packaging + `build_manifest.py --verify` + `secret_scan.py` steps; add a job that checks `DELIVERY-MANIFEST.json`; record Owner ruleset/required-check readback (or mark NOT_VERIFIED); do not claim protected required checks without readback.
- Same-Oracle regression: workflow lint/mutation test that removing `merge_group` or a verification step fails the CI contract check.

### F-A7-19 — MEDIUM — Release vs AMBP acceptance state conflict; "complete reference implementation of the blueprint" overclaim

- Observed: `AMBP/r1/ACCEPTANCE-REPORT.md` states "Game product acceptance: NOT_RUN", "Public game release: not authorized by this AMBP task"; `AMBP/acceptance/cases.tsv` all 122 `NOT_RUN`; `AMBP/r1/CONFLICTS-AND-BLOCKERS.md` H-11 "Package public game release | not authorized". `RELEASE-v0.1.0.md:3-22` and `README.md:10-16` say `MAIN_PRIMARY_RELEASED_V0_1_0` with tag `v0.1.0` and GitHub Release ID 493736568, citing "Owner authorized promotion on 2026-12-23". No AMBP case state, acceptance report, or Mission receipt was updated to reflect any acceptance; the release is an Owner product/version promotion decision, not AMBP acceptance. `README.md:3` calls it "a complete ... reference implementation of the Agentic Procedural Graphics Game Engine blueprint".
- Expected: REQ-032 structural verifiers cannot manufacture Mission acceptance; REQ-024 formal delivery requires FSAR/Mission Gate; the product release must not be conflated with AMBP acceptance; claims must match evidence.
- Impact: External readers/agents may treat `MAIN_PRIMARY_RELEASED_V0_1_0` as AMBP-accepted. The release is legitimate only as an Owner-authorized prototype release with documented open gates.
- Repair: keep the release record but add an explicit banner in README/RELEASE/CLOSEOUT: "Owner-authorized prototype release; AMBP product acceptance NOT_RUN; all 122 AMBP cases NOT_RUN; not a Mission acceptance"; change README.md:3 to "playable reference prototype implementing a subset of the AMBP"; update AMBP/r2 status matrix.
- Same-Oracle regression: doc lint forbidding "complete ... blueprint" unless all HG PASS; verify `cases.tsv` untouched and status matrix consistent.

### F-A7-20 — LOW — Builder count and material/PBR description overstated

- Observed: README.md:47-50 and RELEASE-v0.1.0.md:33 say "11 procedural model builders / 11 geometry builders"; `src/engine/geometry.ts` exports 10 builders: `createContainer`, `createCrate`, `createBarrel`, `createBreakerConsole`, `createEnergyCell`, `createMech`, `createDrone`, `createOre`, `createRelay`, `createWindTurbine` (lines 46,85,102,117,157,180,215,239,258,279). The other two (`createForgeCore`, `createAvatar`) live in the worlds. "12 CanvasTexture material families" is accurate for albedo CanvasTexture, but there are no normal/roughness/metalness/AO maps; PBR is scalar `roughness/metalness` + albedo map (`src/engine/materials.ts:18-31,139-162`).
- Impact: Minor claim inaccuracy; "PBR" is PBR-ish only.
- Repair: say "10 engine geometry builders (+2 world-local)" and "12 procedural albedo CanvasTexture material families with per-family scalar roughness/metalness/emissive; no normal/roughness/AO maps".
- Same-Oracle regression: doc count test against exports.

### F-A7-21 — LOW — Screenshot visual metrics are weak proxies that cannot detect placeholder content

- Observed: thresholds `distinct_colors_12bit >= 40`, `std_luma >= 8`, `edge_energy >= 1.5` (`tests/qa/e2e.mjs:110-112`). A menu screenshot passes with colors 252 / std 42.3 / edge 18.4; win screenshots have colors 55-68 / mean luma 13.6-37.2 / std 18.1-19.8. A colorful primitive-block scene or a gradient with HUD text would pass all three thresholds. No semantic/object-identity check, no baseline/diff against golden, no per-view review.
- Expected: HG08 "semantic positive/negative recognition ... colorful primitive blocks ... must fail"; HG09 "no severe visual defects"; HG10 blind review.
- Impact: The "visual metrics reject blank/flat frames" claim is true only for blank/flat, not for placeholders or visual defects; do not present as O3/O4.
- Repair: keep as smoke check labelled "blank-frame guard only"; add real negative fixtures (flat frame, solid color, primitive blocks) to prove it catches only what it claims; do not count toward HG08-10.
- Same-Oracle regression: add a synthetic blank PNG and a solid-color PNG to the metric function and assert they fail; add a colorful-primitive synthetic and document that it passes (proving the proxy is insufficient).

### F-A7-22 — LOW — Unit test coverage limited to RNG/hash, recipe determinism and pure state machines; no engine/HUD/world-adapter tests; invalid-payload claim unsupported

- Observed: 5 unit files / 24 tests: `core.test.ts` (4), `recipes.test.ts` (4), `breakwater-state.test.ts` (5), `windforge-state.test.ts` (5), `holdout-state.test.ts` (6). No tests import `materials.ts`, `geometry.ts`, `audio.ts`, `input.ts`, `runtime.ts`, `hud.ts`, or any `world.ts`. No unit test passes malformed payloads to `deserialize*` (only round-trip). `docs/IMPLEMENTATION-REPORT.md:68` claims "invalid-payload tests" — only E2E `"{broken-json"` exists.
- Expected: REQ-020/HG13; reasonable coverage of engine and adapters.
- Repair: add unit tests for `deserialize*` negative shapes, `Hud` event wiring (restart/play-again dispatch target), input mapping (keys/look/pressed), material/texture determinism, geometry counts; keep world adapter coverage via E2E.
- Same-Oracle regression: `npm run test:unit` with new cases.

### F-A7-23 — OBSERVATION — Mid-R2 working-tree state: screenshots modified and manifest verify fails due to untracked R2 files

- Observed at audit time: `git status --short --branch` shows `M evidence/implementation/screenshots/02..06*.png` plus untracked `evidence/loop/r2/` and `orchestration/loop-r2/`. `python -B scripts/build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify` returns `{"ok": false, "errors": ["UNLISTED:evidence/loop/r2/...", "UNLISTED:orchestration/loop-r2/...", ...], "file_count": 205}` (exit 1). This is expected mid-R2 (Main will rebuild the manifest), not a v0.1.0 release defect. The tag `v0.1.0` points at `6d70f45`; `HEAD` is `c756473` (post-release evidence commit).
- Action: Main must rebuild `DELIVERY-MANIFEST.json`, re-run `secret_scan.py`, re-package deliverables (if any tracked evidence changed) and re-verify before final acceptance; do not report the current manifest as verified.

### F-A7-24 — OBSERVATION — Breakwater is far below the blueprint's Benchmark A candidate scale; "benchmark-scale" wording is loose

- Observed: Breakwater is a 48×46 m dock with 3 cells, 3 breakers, 2 hazard rings, a 300 s timer (`src/games/breakwater/world.ts:27-33`, `src/games/breakwater/state.ts:2` (`BREAKWATER_INITIAL_TIME = 300`)). Blueprint §6.3 describes A as a 10–20 minute first-person industrial exploration with equipment tasks/challenges, and lists 30 asset families / 16 materials / 40 labels as candidate scale (`source/...藍圖.md:442`). README.md:28 calls it "benchmark-scale first-person industrial exploration".
- Impact: It is a valid small playable demo but not a 10–20 minute benchmark-scale work; wording should be "small playable industrial demo".
- Repair: downgrade wording; record actual playtime/asset-family counts; do not claim benchmark-scale attainment.

---

## 3. Verdicts (PASS / PARTIAL / FAIL / NOT_VERIFIED)

### 3.1 Three games

| Game | Playable loop (real input) | Controls | Audio | Visual feedback | Win/Lose | Retry/Replay | Save/Load | Benchmark identity (AMBP) |
|---|---|---|---|---|---|---|---|---|
| Breakwater Protocol (A) | PARTIAL — state machine complete/unit-tested; real WASD+E code exists; E2E win via teleport+interact (F-A7-04) | PARTIAL — W key tested once; mouse look/pointer-lock/Shift/E untested; no pause | PARTIAL — WebAudio synth/ambience implemented, never asserted | PARTIAL — procedural geometry/materials/sky/rain; screenshots + proxy metrics only; no visual judge | PARTIAL — win tested; lose only unit-tested; no browser loss | **FAIL** — PLAY AGAIN/RESTART dead (F-A7-01) | PARTIAL — HUD save/load tested once; cell-visual heuristic bug (F-A7-14) | PARTIAL — plausible original A-style demo; smaller than blueprint candidate (F-A7-24) |
| Windforge: Ember Line | PARTIAL — distinct 3D defense; D key tested once; win via debug teleport+collect/pulse | PARTIAL — E/R/F/Space handlers exist untested; no pause | PARTIAL — implemented, untested; pulse VFX on no-op (F-A7-16) | PARTIAL — procedural desert/forge/turbines/drones; proxy metrics only | PARTIAL — win via debug; lose only unit-tested | **FAIL** — dead (F-A7-01) | PARTIAL — HUD save/load code exists untested; weak deserializer (F-A7-12) | **FAIL** — not Godot legacy remake / not authorized Windforge preservation (F-A7-03) |
| Signal Vault (C) | PARTIAL — tactical grid state machine complete; E2E uses debug.move/capture/endTurn only, no real pointer/keyboard events | PARTIAL — click raycast + WASD/Space/F/Enter code exists, never tested; repeat/focus issues (F-A7-17) | PARTIAL — implemented, untested; capture feedback lie at AP=0 (F-A7-13) | PARTIAL — distinct violet/cyan isometric board; proxy metrics only | PARTIAL — win via debug; lose only unit-tested | **FAIL** — dead (F-A7-01) | PARTIAL — deep deserializer + API round-trip tested; HUD save/load untested | **FAIL** — in-repo game, not externally sealed unseen holdout (F-A7-03) |

### 3.2 60 PG capabilities

| Dimension | Verdict | Reason |
|---|---|---|
| 60 entries exist PG01–PG60, six groups, deterministic finite `compute(seed)` | PASS (as a numeric catalog) | `recipes.ts:185-1428`; `recipes.test.ts:11-44` |
| Actually consumed into scene/runtime/evidence as procedural capability | **FAIL** | zero imports outside `main-menu.ts`/tests; values are random simulations (PG57 defectCount, PG59 pixelDiff, etc.) (F-A7-02) |
| Per-PG required / not-applicable / deferred disposition with frozen approval | **FAIL** | `pg-capabilities.tsv` all `NOT_RUN`; no `raw/pg/*.json`; AC-PG-* NOT_RUN |
| AMBP PG acceptance (AC-PG-GEOMETRY..PRODUCTION, REQ-012, HG05) | **FAIL** | unconsumed + vacuous |

### 3.3 Six Oracles

| Oracle | Verdict | Evidence / gap |
|---|---|---|
| O1 Structural | PARTIAL | tsc+vite build, manifest SHA-256, recipe catalog hash, unit tests; but no glTF/recipe measure/provenance per asset, no clean-rebuild digest equality, nondeterministic decoration (F-A7-15), no SBOM/asset manifest (F-A7-08) |
| O2 Functional | PARTIAL | 24 unit tests + E2E green; but only ~14 behavioural assertions, 2 real key tests, wins via debug teleport/API, no loss/retry/mute/pause/mouse/holdout real input/negative (F-A7-04/06) |
| O3 Semantic | **NOT_VERIFIED / FAIL** | no blind labels, no independent semantic reviewer, no locked judge; palette/luma/edge proxies cannot judge object identity (F-A7-05) |
| O4 Visual | **NOT_VERIFIED / FAIL** | no Art Direction target, no golden/reference, no blind paired review, no calibrated threshold, no human/Owner preference study (F-A7-11) |
| O5 Temporal | **NOT_VERIFIED** | no video/trace/audio/event-log sync evidence; audio never asserted; holdout/windforge feedback lies (F-A7-13/16); only static screenshots |
| O6 Performance | **FAIL / NOT_VERIFIED** | SwiftShader 1.4–4.2 fps; no target hardware profile; no p50/p95/p99, cold/hot load, memory; assertions `frames>5/tris>500/calls>5`; menu "60 FPS" claim (F-A7-09) |

### 3.4 15 Hard Gates (product evidence)

| HG | Verdict | Basis |
|---|---|---|
| HG01 Intent exact coverage | PARTIAL (design) / **FAIL** (product) | AMBP traceability structurally exact (1154 checks), but no OIRP/GDD/art contract, report table redefines reqs (F-A7-07), all cases NOT_RUN |
| HG02 Clean launch + real input | PARTIAL | boot/menu/no console errors pass; only 2 real key inputs; no mouse/controller; holdout no real input |
| HG03 Full loop success + failure/retry via observed action | **FAIL** | wins via debug teleport/state injection; no failure/retry in browser; retry buttons dead; meets must-reject "direct state injection/scenario skip" (F-A7-01/04) |
| HG04 Controls/UI target/pause | **FAIL** | no pause/resume; no controller; mouse look/pointer lock untested; dead RESTART/PLAY AGAIN buttons; accessibility gaps (F-A7-01/17) |
| HG05 Runtime assets loaded/visible/interactable/collision/LOD | PARTIAL | procedural objects rendered and interactable via debug; no per-ID loaded/visible/interactable assertions; no collision/LOD tests; recipes not bound to scene |
| HG06 Code-native rebuild/provenance | PARTIAL | no hidden imported blobs; code-native; but Math.random decoration breaks determinism; no rebuild same-digest check; no per-asset recipe/seed provenance (F-A7-15) |
| HG07 Rights/SBOM exact set | **FAIL** | LICENSE-PENDING, no SBOM, no asset manifest, no notices (F-A7-08) |
| HG08 Placeholder/semantic recognition | **FAIL / NOT_VERIFIED** | no locked judge/blind recognition/negative fixtures; proxies only; 60 PG vacuous (F-A7-02/05/21) |
| HG09 Severe visual defects | **NOT_VERIFIED** | 9 static screenshots, no multi-view/video/journey review, no independent defect list |
| HG10 Art direction blind calibrated review | **FAIL / NOT_VERIFIED** | no target/golden/blind paired review/calibration/Owner preference (F-A7-11) |
| HG11 Audio/motion sync | **NOT_VERIFIED / FAIL** | audio code untested; no event log/video/audio; mute untested; feedback lies (F-A7-13/16) |
| HG12 Target GPU performance | **FAIL** | target undefined; software FPS 1.4–4.2; no percentiles/load/memory; menu 60 FPS claim (F-A7-09) |
| HG13 Regression/compat/legacy | PARTIAL | unit+E2E green; red evidence (missing modules) and e2e history; no legacy Windforge regression; no save schema compat; invalid payload only broken JSON; 24 T negatives not run (F-A7-10/12/22) |
| HG14 Integrity/no equivocation | PARTIAL | manifest hashes, release asset readback sha match, GitHub readback/CI evidence; but no immutable acceptance manifest binding oracle/active req/run/runner; cases NOT_RUN; current manifest verify fails mid-R2 (F-A7-23) |
| HG15 Formal AES FSAR/Mission binding | **FAIL / NOT_VERIFIED** | explicitly not performed; `STRUCTURAL_PASS_ONLY`, `can_accept_mission=false`, `host_authenticity_verified=false`; release is Owner product decision, not Mission acceptance (F-A7-19) |

### 3.5 Requirement mapping (35 REQs)

| REQ | Verdict | Short reason |
|---|---|---|
| 001 | PARTIAL | AMBP traceability exact; product has no OIRP/GDD/art contract; cases NOT_RUN |
| 002 | PARTIAL | 3 playable demos exist; failure/retry UI broken; loss/retry not E2E |
| 003 | PASS (product scope) | static Vite app, no second scheduler/daemon/task store; AES control plane in docs |
| 004 | PASS | greenfield package.json; no CNPGP runtime dependency |
| 005 | PARTIAL | single Main writer in R2 plan; reviewer report is Main-compiled internal (QA1 interrupted), not independent |
| 006 | FAIL / NOT_VERIFIED | no CKRS/SBB-LI external-first receipts; dependencies chosen via npm; no two-support qualification |
| 007 | FAIL / PARTIAL | TRC table still `CANDIDATE_NEEDS_TRC` for Three/TS/Vite/Vitest/Playwright; no consumed receipts/rollback |
| 008 | PASS | stock Three.js 0.188 + TS + Vite + WebGL2; WebGPU not used |
| 009 | **FAIL** | Godot legacy Windforge profile not implemented; B substituted (F-A7-03) |
| 010 | **FAIL** | Greenware/Blender/GLB fallback not used; only Three.js procedural primitives |
| 011 | PARTIAL | 12 albedo CanvasTexture families with differing roughness/metalness/emissive; no normal/roughness/AO maps; Material Maker/LYGIA not used |
| 012 | **FAIL** | 60 PG mapped but unconsumed/vacuous; no required/N-A disposition; AC-PG NOT_RUN (F-A7-02) |
| 013 | PARTIAL | code-native/no hidden import; but Math.random decoration; no per-asset recipe/seed provenance; recipes unconsumed |
| 014 | **FAIL** | no Reference/Target/Golden artifacts or freeze (F-A7-11) |
| 015 | **FAIL** | six Oracles/15 HG not executed; proxies presented as oracles (F-A7-05) |
| 016 | **FAIL** | no blind semantic recognition/negative placeholder tests; proxies only |
| 017 | **FAIL** | reviewer report is internal Main-compiled; no calibration/blindness/order swap/A-A |
| 018 | PARTIAL | real input/HUD/audio/animation code exists; not verified through a complete observed journey; feedback lies |
| 019 | **FAIL** | no target hardware profile; SwiftShader; no percentiles/memory (F-A7-09) |
| 020 | PARTIAL / FAIL | round-trip state tests + one HUD save/load; no schema compatibility/legacy regression; invalid payload only broken JSON (F-A7-07/12/22) |
| 021 | PARTIAL | red missing-module log + e2e history; no EDL scoped patch/UNKNOWN reconciliation/LKG rollback test |
| 022 | **FAIL** | A partial; B substituted; C not sealed/external; recipes not cross-consumed (F-A7-03) |
| 023 | **FAIL** | no license/SBOM/asset manifest/notices (F-A7-08) |
| 024 | **FAIL / NOT_VERIFIED** | no FSAR/trusted-runner/Mission Gate; local receipts only (F-A7-19) |
| 025 | PARTIAL / FAIL | CI pinned/least-privilege/no-skip aggregate; no merge_group, no protected checks readback, no package/secret/manifest/rights steps (F-A7-18) |
| 026 | PARTIAL | R2 goal/plan/DAG/harness present; no checkpoint/lease/effect-reconciliation evidence; 0.1.0 tasks only |
| 027 | PARTIAL | 5 JSON Schemas exist in AMBP/contracts; product data not validated against recipe/evidence schemas |
| 028 | PASS (code inspection) | static build, no fetch/XHR/API calls in src; offline not explicitly browser-tested |
| 029 | PARTIAL | CR01–CR20 register exists; no closure evidence; 0.1.0 limitations recorded only in review report |
| 030 | PASS | no duplicate scheduler/daemon/task store; static app only |
| 031 | FAIL / PARTIAL | AMBP toolchain-coverage design exists; used tools not updated to consumed/qualified; no per-used-tool owner/disposition/qualification |
| 032 | PASS | `verify_ambp.py` returns `STRUCTURAL_PASS_ONLY`, `can_accept_mission=false`; docs disclaim J5 |
| 033 | PARTIAL | AMBP r1 reverse audit exists; product-level reverse traceability only narrative table |
| 034 | **FAIL** | full-scope non-shrinking violated: many WPs/PG/benchmarks missing; report row claims all three benchmarks delivered (F-A7-07) |
| 035 | PARTIAL / FAIL | build/source/recipes/evidence/repro present; missing GDD/art direction, LKG, license, controls guide (README/PLAYABLE-README only) |

### 3.6 E2E / unit / CI

| Area | Verdict | Basis |
|---|---|---|
| Unit (Vitest) | PARTIAL | 24 real tests pass; only core RNG/hash, recipe determinism, 3 pure state machines; no engine/HUD/world-adapter tests; no malformed-payload unit tests |
| E2E (Chrome/WebGL) | PARTIAL (smoke) / **FAIL** (as acceptance evidence) | 62 assertions = 36 screenshot heuristics + ~14 behaviour; only 2 real key tests; wins via debug teleport/API; no loss/retry/mute/pause/mouse/controller/audio/holdout real input/negative/perf thresholds; HG03 must-reject met (F-A7-04/06) |
| CI (`validate.yml`) | PARTIAL | pinned SHAs, read-only perms, aggregate no-skip, runs verify/mutations/install/build/unit/E2E; no merge_group, no protected ruleset readback, no packaging/secret/manifest/rights, no AMBP acceptance (F-A7-18) |

---

## 4. What Must Be Repaired This Round vs Known Boundaries Not to Fake

### 4.1 Truly needs repair in LOOP R2 (bounded, verifiable)

1. **F-A7-01** restart/Play Again event bug (code + E2E) — small, definite.
2. **F-A7-13** holdout capture feedback lie (code + E2E).
3. **F-A7-12** windforge deserialize deep validation + negative unit tests.
4. **F-A7-14** breakwater save/load per-cell state + visual sync (schema v2/migration).
5. **F-A7-16** windforge pulse no-op feedback.
6. **F-A7-15** replace `Math.random()` decoration with seeded RNG (if determinism is claimed).
7. **F-A7-06/F-A7-04** E2E: add real-input assertions (holdout pointer/keys, windforge E/R/F/Space, breakwater E, mute, pause if added, Play Again, loss path, HUD save/load for all 3, malformed-but-valid JSON payloads, negative inputs, accessibility basics); label debug-driven assertions as harness-only; emit category counts.
8. **Claim corrections** (no scope inflation): README.md:3,32,35,40,47,51-59,94-102; RELEASE-v0.1.0.md:30-49; `src/main-menu.ts:30,46,49,65`; `docs/IMPLEMENTATION-REPORT.md:45-83` (truthful status per REQ, original requirement text); `docs/releases/v0.1.0.md`; `evidence/implementation/review/reviewer-report.md` already honest but must be referenced from README/RELEASE. Specifically: remove "complete ... blueprint", "Benchmark B/C"/"sealed unseen", "60 executable PG ... not a label or placeholder", "six-oracle evidence pipeline", "62 behaviours", "60 FPS RENDER LOOP", "11 geometry builders"; replace with the real boundary.
9. **F-A7-08** add SBOM/THIRD_PARTY_NOTICES/asset manifest from verified lockfile metadata (do not invent a license; keep `LICENSE-PENDING.md` and mark HG07 FAIL/BLOCKED pending Owner).
10. **F-A7-11** add GDD/Art Direction/freeze manifest documents; mark O3/O4/HG10 NOT_VERIFIED.
11. **F-A7-10** add product negative/mutation tests separate from the AMBP-doc mutation suite; update CLOSEOUT/README wording so 42/42 is described as "AMBP structural-doc mutations only".
12. **F-A7-18** CI: add `merge_group`, packaging/secret/manifest verify steps; record ruleset readback or mark NOT_VERIFIED.
13. **F-A7-19/F-A7-23** add explicit `AMBP/r2/PRODUCT-ACCEPTANCE-STATUS.*` mapping 35 REQ / 15 HG / 26 WP / 60 PG / 122 cases with PASS/PARTIAL/FAIL/NOT_VERIFIED; rebuild `DELIVERY-MANIFEST.json`, re-run secret scan and manifest verify before final acceptance.

### 4.2 Known boundaries that must NOT be faked as completed

- **HG15 / REQ-024**: no authentic AES FSAR, trusted-runner registration, same-digest Mission binding, Mission Gate receipt. Local receipts stay `TEST_ENV_ONLY`/`STRUCTURAL_PASS_ONLY`.
- **HG12 / REQ-019 / O6**: no physical target GPU/browser profile, no 60 FPS, no p50/p95/p99/cold-hot/memory. SwiftShader numbers must stay labelled software.
- **WP18 / REQ-009 / Benchmark B**: no Godot legacy project, no authorized Windforge original gameplay/art remake; must be `HOLD`/`NOT_IMPLEMENTED`, not substituted.
- **WP20 / Benchmark C**: no externally sealed holdout revealed after freeze; Signal Vault is an in-repo holdout-style game, not a sealed unseen benchmark.
- **WP05/WP06/WP14 external providers**: Greenware, Blender/Geometry Nodes, Material Maker, LYGIA, FastNoiseLite, DeepSeek V4.1 Flash, MiMo-Pro, OpenCV/FLIP etc. were not installed/qualified/consumed (TRC `NOT_RUN`/`CANDIDATE_NEEDS_TRC`); do not claim qualification.
- **O3/O4/HG08/HG09/HG10**: no blind semantic judge, no independent calibrated visual reviewer, no Reference/Target/Golden art pack, no Owner preference study.
- **License**: Owner decision pending (`LICENSE-PENDING.md`); do not choose or imply a license.
- **Legacy CNPGP behavior regression**: no authorized legacy baseline data available; cannot claim HG13 legacy regression passed.

---

## 5. Minimal Executable Test / Code Modification Suggestions (do not edit canonical from A7)

### 5.1 Code fixes (smallest diffs)

1. `src/ui/hud.ts:52,94` — make restart reachable:
   ```ts
   // either
   window.dispatchEvent(new CustomEvent("apgge:restart"));
   // or
   this.root.dispatchEvent(new CustomEvent("apgge:restart", { bubbles: true }));
   ```
   (If `bubbles: true`, `window` listener fires; both are one-line changes.)
2. `src/games/holdout/world.ts:312-324` — truthful capture feedback:
   ```ts
   const before = state.relays.filter((r) => r.captured).length;
   state = applyHoldoutAction(state, { type: "capture" });
   const after = state.relays.filter((r) => r.captured).length;
   if (after > before) {
     audio.chord([392, 523, 784], 0.3, "sine", 0.09);
     hud.toast(`RELAY CAPTURED · ${after}/3`);
   } else {
     hud.toast("CAPTURE UNAVAILABLE — NEED 1 AP");
   }
   ```
3. `src/games/windforge/world.ts:251-259` — pulse feedback only on state change:
   ```ts
   const beforeEnergy = state.energy;
   state = applyWindforgeAction(state, { type: "pulse" });
   if (state.energy < beforeEnergy) pulseEffect();
   else hud.toast("NO DRONE IN PULSE RANGE");
   ```
4. `src/games/windforge/state.ts:395-421` — deep validation (extract helpers):
   validate `player.x/z` finite in `[-WINDFORGE_ARENA_HALF, WINDFORGE_ARENA_HALF]`; `energy/coreIntegrity/wave/wavesCleared/maxWaves/elapsed/spawnCooldown/score` finite, integer/range as appropriate; `ore` items: `id` non-empty string, `x/z` finite, `collected` boolean; `enemies` items: `id` string, `x/z` finite, `hp` finite >=0, `active` boolean; `events` all strings; throw on any failure.
5. Breakwater save/load (schema v2): add `collectedCells: number[]` to `BreakwaterState`, set in `collectCell` (needs index argument in state action or track in world and serialize wrapper). Minimal alternative: world saves `{ state, cellActive }` under `apgge.breakwater.save.v2` and `deserializeBreakwater` remains state-only; HUD load and `debug.load` both call `syncCellVisuals()`. Add a unit/E2E case collecting cell index 2 first.
6. Determinism: replace `Math.random()` with `createSeededRandom(seed ^ const)` in `breakwater/world.ts:275-277`, `holdout/world.ts:93-95`, `windforge/world.ts:161-163`; keep audio noise `Math.random()` (audio texture, not geometry).
7. Accessibility/controls: add `aria-label="Game viewport"` to `<canvas>`, `aria-pressed` on mute button, `:focus-visible` outline, `prefers-reduced-motion` CSS, `lang="en"`, Escape pause overlay (freeze state updates), `event.repeat` guard in windforge/holdout keydown, skip game keys when `document.activeElement` is a `BUTTON`.

### 5.2 E2E additions (same `tests/qa/e2e.mjs` harness)

1. After each `won`: click `[data-end="restart"]`, wait one frame, assert `status === "playing"`, `score === 0`, cells/energy/turn reset.
2. Mid-run: click `[data-hud="restart"]`; assert reset.
3. Click `[data-hud="mute"]`; assert toast text toggles ("AUDIO MUTED"/"AUDIO ONLINE") and `aria-pressed` toggles.
4. Holdout real input: `page.keyboard.press("ArrowRight")` (or WASD) → player/AP changes; `page.mouse.click` on the screen projection of a tile → move/strike; `Space` on relay tile → capture; `Enter` → turn increments; assert toast on AP=0 capture is "CAPTURE UNAVAILABLE".
5. Windforge real keys: press `E` near ore (move with real keys or set player via real keys), `F` with enemy in range, `R` when core <100, assert state deltas; press `F` with no target → energy unchanged, no ring added (expose pulse effect count in debug or check toast).
6. Breakwater real key: `KeyE` on a cell; hazard loss: teleport into hazard and wait until `status==="lost"` (with timeout) → assert end overlay `.hud-end.lost` visible → click PLAY AGAIN → playing.
7. Save/load: malformed-but-valid JSON for all 3: `JSON.stringify({status:"playing", ore:[null]})` etc.; assert `load` returns false and state unchanged; HUD save/load for windforge and holdout (click save, restart, click load, compare state fields).
8. Label debug-driven assertions: add `input_source: "real" | "debug" | "metric"` to each assertion; add a lint that the "journey" assertions for at least one game per type use `"real"`.
9. Screenshot negative fixtures: run the same metric function on a blank 1×1/solid PNG and assert it fails; document that a colorful-primitive fixture passes (proves proxy limitation).

### 5.3 Unit additions

- `windforge-state.test.ts`: negative deserializer cases (`ore:[null]`, `enemies:[{}]`, `player:{x:"a"}`, `events:[1]`, missing keys, `energy:1e999`).
- `breakwater-state.test.ts`: collected-cell index persistence; deserialize rejects non-boolean breakers, wrong length, non-finite numbers.
- `holdout-state.test.ts`: already deep; add invalid payload cases (`relays` length 2, out-of-range coords, captured non-boolean).
- New `tests/unit/hud.test.ts` (jsdom or minimal DOM stub): clicking restart/play-again dispatches an event that reaches `window` (would have caught F-A7-01).
- New `tests/unit/recipes-consumption.test.ts`: for every PG claimed `CONSUMED`, assert at least one import outside `recipes.ts`/tests; currently would fail for all 60 → forces truthful status.

### 5.4 Product negative/mutation additions (separate from AMBP-doc mutations)

- `scripts/test_product_mutations.py` (or JS) copying repo to temp dir and applying:
  - P01: remove `state.cells <= 0` guard in `breakwater/state.ts` → `breakwater-state.test.ts` must fail.
  - P02: revert `hud.ts` restart dispatch to non-bubbling root event → new E2E/unit retry test must fail.
  - P03: weaken `deserializeWindforge` to accept `ore:[null]` → new negative unit must fail.
  - P04: replace `debug.move` with direct `state.player = ...` in holdout world → E2E/input lint must fail.
  - P05: make `screenshot` return a solid PNG → visual metric assertion must fail.
  - P06: delete a `RECIPE_CATALOG` entry → recipes unit test must fail.
- Report `product_mutations_rejected` separately from `ambp_doc_mutations_rejected` in `evidence/loop/r2/` and docs.

### 5.5 Claim/doc lint (cheap, high value)

- Add `scripts/verify_claims.py` (or extend `verify_ambp.py`): fails if
  - README/RELEASE/menu contain "complete ... blueprint", "60 FPS", "62 behaviours", "Benchmark B", "Benchmark C", "sealed unseen", "six-oracle evidence pipeline", "60 executable PG recipes" while corresponding status is `NOT_RUN`/`NOT_VERIFIED`;
  - `cases.tsv` has any non-`NOT_RUN` state without a matching `raw/<case>.json` file with digest;
  - `LICENSE-PENDING.md` exists while a doc claims HG07 PASS.
- Mutation-test the lint (e.g., insert "all 15 HG passed" into README → must fail closed).

---

## 6. Handoff to Main

- A7 lane wrote only `workstreams/loop-r2/A7-product-acceptance-audit.md`; no canonical/evidence/dist files were modified by A7.
- Suggested disposition mapping for R2-05: F-A7-01/13/12/14/16/15 → R2-06 code+tests; F-A7-04/06/10/18 → R2-06 tests/CI; F-A7-02/03/05/07/08/11/19 → R2-06 doc/claim/status-matrix corrections + honest boundary (no scope fabrication); F-A7-09/17 → code/claim corrections (no fake GPU); F-A7-20/21/22 → low-priority claim/test corrections; F-A7-23 → Main rebuild manifest/secret/package before R2-08.
- Any "repair" that marks HG08/HG10/HG12/HG15 or Benchmark B/C as PASS without new independent evidence would itself be a new BLOCKER finding (false acceptance).
