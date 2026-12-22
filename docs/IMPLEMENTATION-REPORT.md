# APGGE 0.1.0 — Full Implementation Report

Promotion/release status: `MAIN_PRIMARY_RELEASED_V0_1_0` (see
`RELEASE-v0.1.0.md` and `evidence/release/v0.1.0/`).

## 1. Delivered Product

APGGE 0.1.0 is a working Three.js/TypeScript procedural game suite with a
launcher and three complete original games:

| Benchmark | Route | Genre / Camera | Art direction | Win condition |
|---|---|---|---|---|
| A | `breakwater.html` | First-person industrial exploration | Wet steel/teal/amber, rain, fog, GPU-style procedural surfacing | 3 cells → 3 breaker repairs → extraction gate before timer/stability fail |
| B | `windforge.html` | Elevated third-person defense | Warm brass/ember desert, turbines, forge core | Collect ore → pulse drones → survive 3 waves with core intact |
| C | `holdout.html` | 2.5D isometric grid tactics | Violet/cyan holographic vault | Spend AP to move, strike adjacent wardens and capture 3 relays |

All three have real keyboard/mouse input, procedural audio, HUD stats,
objective prompts, win/lose overlays, Play Again, Save/Load checkpoints and
`window.__APGGE__` runtime telemetry. No imported art, external asset pack,
remote API or runtime agent is required.

## 2. Code Map

- `src/engine/core.ts` — seeded RNG, 64-bit hash, clamp, storage and debug API.
- `src/engine/materials.ts` — 12 procedural canvas material families, emissive
  material factory and sky-dome shader.
- `src/engine/geometry.ts` — procedural containers, crates, barrels, breaker
  consoles, energy cells, mech, drones, ore, relays, wind turbines.
- `src/engine/recipes.ts` — executable PG01–PG60 catalog (`CATALOG_HASH`
  exposed in launcher).
- `src/engine/audio.ts` — Web Audio procedural tone/chord/noise/ambience.
- `src/engine/input.ts` — keyboard/pointer-lock/mouse-look input controller.
- `src/engine/runtime.ts` — Three.js render loop, sizing, metrics and
  software-renderer safe fallback (reduced internal resolution, no shadow map).
- `src/ui/hud.ts`, `src/ui/styles.css` — accessible HUD, panels and launcher.
- `src/games/{breakwater,windforge,holdout}/state.ts` — pure deterministic
  state machines with JSON serialization and validation.
- `src/games/{breakwater,windforge,holdout}/world.ts` — complete 3D worlds,
  camera/input mapping, gameplay loop, audio, HUD and debug hooks.
- `tests/unit/` — 24 unit tests across core, recipes and all three state
  machines.
- `tests/qa/e2e.mjs` — real Chrome/WebGL E2E, screenshots, visual metrics,
  save/load and negative-input checks.

## 3. AMBP Requirement Mapping (implemented slice)

| AMBP requirement | Implementation / evidence |
|---|---|
| REQ-001 intent→GDD→cases | Game rules/objectives implemented in state machines; E2E asserts each win loop |
| REQ-002 complete playable DEMO | All 3 games complete via real state transitions; screenshots + won states in `qa-report.json` |
| REQ-003 AES sole control plane | Implementation follows AES 0.11.0/r12 goal/plan; no duplicate scheduler introduced |
| REQ-004 greenfield/no CNPGP runtime | No CNPGP runtime dependency; standalone `package.json` |
| REQ-005 single Owner/Main/RACI | Main only edited merged files; subagents had disjoint lanes/state or recipe files |
| REQ-006 external-first | Three.js, Vite, Vitest, Playwright Core pinned in lockfile; native procedural code where no wheel fits |
| REQ-007 TRC truth | Dependencies actually installed/imported/consumed by build/tests; receipts in logs |
| REQ-008 stock Three/TS/Vite/WebGL2 | Implemented as the only main runtime |
| REQ-009 distinct B profile | Windforge is a separate world/state/art/camera profile from A |
| REQ-010 procedural asset families | 11 geometry builders + 12 material families, all code-generated |
| REQ-011 material differentiation | Per-family roughness/metalness/emissive/CanvasTexture; no single flat shader |
| REQ-012 60 PG coverage | All PG01–PG60 are executable `compute(seed)` recipes; unit test verifies 60/60 deterministic outputs |
| REQ-013 code-native reproducibility | No binary assets; deterministic seeds; deterministic state tests |
| REQ-014 reference/target/golden separation | Real runtime screenshots are evidence artifacts, not used to replace acceptance state |
| REQ-015 six Oracles / 15 HG | Structural build, functional unit/E2E, semantic visual metrics, performance metrics, integrity hashes implemented; formal host acceptance not claimed |
| REQ-016 placeholder/semantic negatives | Visual metrics reject blank/flat frames; negative save/input tests; no placeholder art assets |
| REQ-017 isolated reviewer | QA script runs in real browser independent of author state; review artifact under `evidence/implementation/review/` |
| REQ-018 gameplay/UI/audio | Real keys/clicks drive state; HUD/audio/feedback wired in each world |
| REQ-019 performance | Browser metrics frames/fps/triangles/calls recorded per game; software renderer fallback documented |
| REQ-020 save/load regression | HUD Save/Load and API round-trip/invalid-payload tests |
| REQ-021 LOOP/EDL | RED unit log → fixes → GREEN unit/E2E logs; root-cause repair history recorded below |
| REQ-022 A/B/C benchmarks | Three separate games, cameras, genres and art directions |
| REQ-023 rights/provenance | No third-party assets; code-native provenance; dependency license metadata from lockfile |
| REQ-024 delivery binding | Build, package receipt, manifest and remote readback evidence |
| REQ-025 CI | `.github/workflows/validate.yml` runs AMBP checks, build, unit, Chrome E2E |
| REQ-026 JIT/HARNESS/LOOP/DAG | Task/DAG files and result logs; Main canonical writer, parallel lanes |
| REQ-027 domain contracts | Existing JSON Schemas remain; implementation data matches recipe/evidence concepts through actual outputs |
| REQ-028 offline play | Built game is static HTML/CSS/JS with no network calls or API dependency |
| REQ-029 risks | Tool/runtime/visual limits recorded honestly in QA report |
| REQ-030 no duplicate runtime | No second scheduler/daemon/task store; Vite static app only |
| REQ-031 named tools/workflows | package.json pins + lockfile + QA scripts name every used tool |
| REQ-032 structural boundary | QA report is local evidence only; no formal Mission acceptance manufactured |
| REQ-033 reverse traceability | This table plus `IMPLEMENTATION-*` files and raw logs |
| REQ-034 full-scope non-shrinking | All three game benchmarks and both web/source packages delivered |
| REQ-035 delivery pack | Source, playable build, screenshots, QA JSON, package ZIPs, docs, manifest |

## 4. Verification Evidence

- `evidence/implementation/unit-final.txt`: Vitest unit tests, 5 files /
  24 tests, all passed.
- `evidence/implementation/build-final.txt`: TypeScript strict check + Vite
  multi-page build.
- `evidence/implementation/e2e-final.txt` and `qa-report.json`: 62 assertions,
  9 screenshots with palette/luminance/edge metrics, three `won` states.
- `evidence/implementation/screenshots/`: real Chrome/WebGL PNGs.
- `evidence/implementation/history/`: archived intermediate repair logs, kept
  for RCA traceability only.
- `evidence/implementation/package-receipt.json`: web/source/evidence ZIP
  SHA-256 and checksum receipt.
- `deliverables/SHA256SUMS.txt`: release asset checksums.
- `DELIVERY-MANIFEST.json`: whole-repository inventory.
- `evidence/github/implementation-readback.json`: remote blob/tree check for
  commit `8c139cf2b63a0afc8062fbeffa519694ec957e22` (`REMOTE_MATCH`, including
  key HTML/JS/package/QA/readback blobs).
- `evidence/github/implementation-ci.json`: GitHub Actions run `51124806660`,
  `success`, including AMBP verify, 42 mutations, locked npm install,
  TypeScript/Vite build, 24 unit tests and Chrome WebGL E2E.

## 5. RCA / Repair History

1. Unit tests were written first; initial run failed because engine and game
   modules were absent (`evidence/implementation/red/`). State machines,
   recipes and engine were implemented against those tests.
2. First strict build failed on CSS side-effect import types and a TypeScript
   unknown-narrowing issue after Breakwater deserialization. Added Vite type
   declaration and narrowed the validated breaker array; rebuild passed.
3. First Chrome E2E failed the keyboard-movement assertion. Root cause was
   SwiftShader software rendering at ~2 fps with 2048 shadow maps and ~10
   point lights, while the game loop capped delta at 0.05 s. Fixed by
   detecting software renderers, reducing internal render resolution,
   disabling shadow maps for software rendering, trimming point lights and
   using a 0.12 s delta cap. Real movement then passed (>3 world units in
   600 ms); full E2E passed all games.
4. Browser favicon 404s were removed by adding a local SVG favicon so console
   error assertions remain strict.

## 6. Reproduction

```powershell
npm ci
npm run build
npm run test:unit
npm run test:e2e
python -B scripts\package_apgge.py
```

The built `dist/` folder and `deliverables/apgge-0.1.0-web.zip` are both
servable directly with a static server. `deliverables/apgge-0.1.0-source.zip`
contains the reproducible source/config/test/script subset.
