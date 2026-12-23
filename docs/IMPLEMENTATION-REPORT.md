# APGGE 0.1.1 — Implementation Report (R2-Hardened Truthful Status)

Promotion/release status: `MAIN_PRIMARY_RELEASED_V0_1_1` (product release of a
R2-hardened web reference slice). Full-scope AMBP acceptance: **NOT ACHIEVED**.

## 1. Delivered Product

APGGE 0.1.1 is a working Three.js/TypeScript procedural **reference slice** with
a launcher and three original playable web prototypes:

| Prototype | Route | Genre / Camera | Art direction | Win condition |
|---|---|---|---|---|
| Breakwater Protocol | `breakwater.html` | First-person industrial exploration | Wet steel/teal/amber, rain, fog | 3 cells → 3 breaker repairs → extraction gate before timer/stability fail |
| Windforge: Ember Line | `windforge.html` | Elevated third-person defense | Warm brass/ember desert, turbines, forge core | Collect ore → pulse drones → survive 3 waves with core intact |
| Signal Vault | `holdout.html` | 2.5D isometric grid tactics | Violet/cyan holographic vault | Spend AP to move, strike adjacent wardens and capture 3 relays |

Windforge: Ember Line is an extra web prototype, **not** AMBP Benchmark B
(authorized Godot legacy Windforge remake). Signal Vault is an in-repository
prototype, **not** an externally sealed unseen Benchmark C.

All three have real keyboard/mouse input, procedural Web Audio, HUD stats,
objective prompts, win/lose overlays, Play Again/Restart, Save/Load checkpoints,
Sound mute and `window.__APGGE__` QA telemetry. No imported art, external asset
pack, remote API or runtime agent is required.

## 2. Code Map

- `src/engine/core.ts` — seeded RNG, 64-bit hash, clamp, storage and debug API.
- `src/engine/materials.ts` — 12 procedural CanvasTexture material families,
  emissive material factory and sky-dome shader.
- `src/engine/geometry.ts` — 10 reusable procedural model builders (containers,
  crates, barrels, breaker consoles, energy cells, mech, drones, ore, relays,
  wind turbines).
- `src/engine/recipes.ts` — 60 PG numeric recipe calculators. **NOT_CONSUMED**
  by game geometry/material/runtime; not claimed as 60 delivered capabilities.
- `src/engine/audio.ts` — Web Audio tone/chord/noise/ambience synthesis.
- `src/engine/input.ts` — keyboard/pointer-lock/mouse-look input controller.
- `src/engine/runtime.ts` — Three.js render loop, sizing, metrics and
  software-renderer fallback (reduced internal resolution, no shadow map).
- `src/ui/hud.ts`, `src/ui/styles.css` — HUD, focus/reduced-motion support and
  launcher styling.
- `src/games/{breakwater,windforge,holdout}/state.ts` — pure deterministic
  state machines with deep fail-closed deserialization.
- `src/games/{breakwater,windforge,holdout}/world.ts` — Three.js worlds,
  camera/input mapping, gameplay loop, audio, HUD and debug hooks.
- `tests/unit/` — 26 unit tests across core, recipes and all three state
  machines (including semantic-invalid save payload tests).
- `tests/qa/e2e.mjs` — real Chrome/WebGL smoke journey with real keyboard/HUD
  paths, screenshots, proxy visual metrics, save/load, restart/Play Again and
  negative-input checks.

## 3. AMBP Requirement Status (No Paraphrase Substitution)

The exact 35-requirement projection is
`AMBP/r2/requirements-status.tsv`; the 15-Hard-Gate projection is
`AMBP/r2/hard-gates-status.tsv`; the 60-PG projection is
`AMBP/r2/pg-status.tsv`. This report does not rewrite requirement text.

Summary at R2:

- `PASS_LOCAL`: 6 requirements (local control plane, greenfield, domain schema,
  offline build, no duplicate runtime, structural claim boundary).
- `PARTIAL`: 19 requirements (real prototype evidence exists, full scope or
  formal evidence is incomplete).
- `FAIL`: 10 requirements (Godot B, named external asset toolchain, 60 PG
  consumption, Reference/Target/Golden, six-Oracle/HG acceptance, target GPU,
  A/B/C benchmarks, rights/license, AES Mission Gate, full-scope non-shrinking).

Key explicit non-claims:

- **REQ-009 / REQ-022**: Benchmark B/C are not implemented; three web prototypes
  are not a substitute.
- **REQ-012**: 60 PG numeric calculators are unconsumed; no 60/60 capability
  claim.
- **REQ-014 / REQ-016 / REQ-017**: no frozen Target/Golden, blind semantic judge,
  A/A/swap calibration or external independent reviewer.
- **REQ-019**: no physical target GPU profile or p50/p95/p99/memory evidence.
- **REQ-023**: Owner license pending; local SBOM/notices only, no OSV/REUSE or
  legal qualification.
- **REQ-024**: no AES FSAR/Mission Gate receipt.
- **REQ-034**: full-scope non-shrinking is not achieved.

## 4. Verification Evidence

- `evidence/loop/r2/unit-after-code-fixes.txt`: Vitest 5 files / 26 tests pass.
- `evidence/loop/r2/build-after-code-fixes.txt`: TypeScript strict check + Vite
  multi-page build.
- `evidence/implementation/qa-report.json`: 68 Chrome assertions, 9 screenshots,
  three `won` states, zero console/page errors; real keyboard/HUD paths include
  E-key collection/repair, Arrow-key Holdout movement, mute, HUD restart,
  exact collected-cell save/load and Play Again in all three prototypes.
- `evidence/loop/r2/verify-raw.json`: AMBP structural verifier result (see final
  self-check for count).
- `evidence/loop/r2/destructive-gap-tests.json`: structural mutation result.
- `evidence/loop/r2/product-mutations.json`: 5/5 product-layer source mutations
  rejected by unit tests with expected failure reasons.
- `evidence/loop/r2/secret-scan.json`: secret scan result.
- `sbom.json`, `THIRD_PARTY_NOTICES.md`, `ASSET-MANIFEST.json`: local SBOM,
  notices and procedural asset manifest.
- `evidence/oracle-freeze.json`: explicitly `NOT_FROZEN`; no fake freeze.
- `AMBP/r2/INDEPENDENT-REVIEW.md`: three fresh internal subagent lanes (A6/A7/A8).

## 5. RCA / Repair History

1. Original unit tests were written first; initial implementation failures were
   repaired against the same state-machine tests.
2. Initial strict build/CSS side-effect and narrowing failures were repaired.
3. Initial Chrome E2E movement failed under SwiftShader; software-renderer
   fallback and delta cap were added. R2 records that software FPS remains low
   and cannot satisfy target-GPU performance.
4. R2 red→green: semantic-invalid save payload tests failed against the old
   Breakwater/Windforge deserializers, then passed after deep validation.
5. R2 red→green: A7 found dead Play Again/Restart HUD events; dispatch moved to
   `window` and E2E now clicks both restart paths in all three prototypes.
6. R2 fixes: Holdout AP=0 capture feedback now only fires on state change;
   Windforge pulse VFX only fires when energy was spent; Breakwater save v2
   preserves exact collected-cell visuals; world rain/dust/starfields use
   seeded RNG; menu/README/report claims were corrected.
7. R2 audit did not mark open full-scope gates as PASS; unresolved items remain
   in `AMBP/r2/RESIDUAL-HOLDS.md`.

## 6. Reproduction

```powershell
npm ci
npm run build
npm run test:unit
npm run test:e2e
python -B scripts\build_r2_status.py
python -B scripts\generate_sbom.py
python -B scripts\verify_rights.py
python -B scripts\verify_claims.py
python -B scripts\verify_ambp.py --root . --out evidence\loop\r2\verify-raw.json
python -B scripts\test_mutations.py --root . --out evidence\loop\r2\destructive-gap-tests.json
python -B scripts\secret_scan.py --root . --out evidence\loop\r2\secret-scan.json
```

## 7. Claim Boundary

Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; no formal J5,
host attestation, target-GPU performance, blind visual acceptance, rights
qualification or AES Mission acceptance is claimed.

## R5 Full-Scope Implementation Addendum (2026-12-23)

See `docs/R5-IMPLEMENTATION-REPORT.md` for the complete R5 implementation/evidence report. Current AMBP revision `2026.12.23-r5-apgge-ambp` is locally fully implemented: 60/60 PG runtime consumption, deterministic GLB assets imported at runtime, Benchmark A real-keyboard journey, Benchmark B Godot 4.8 legacy remake, Benchmark C sealed holdout Tideglass Foundry, frozen pre-implementation visual target + golden library, hardware GTX 1080 ANGLE/D3D11 profile, toolchain probes, rights/SBOM/provenance, CI/evidence integrity. Local receipts remain `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; external independent evaluation/J5/host signature are OPTIONAL_NONBLOCKING.
