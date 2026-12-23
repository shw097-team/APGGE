# APGGE — Playable Procedural Worlds (Reference Slice)

**APGGE 0.1.0** is a buildable, playable **Three.js reference slice** for the
Agentic Procedural Graphics Game Engine blueprint. It contains one launcher
and three original web prototypes built from one deterministic TypeScript +
Vite codebase. Geometry, CanvasTexture materials, world visuals and gameplay
state machines are generated from source and seeds; sound is synthesized with
Web Audio at runtime. No imported art asset, model, texture, audio pack, remote
API or agent runtime is required to play.

## Status and claim boundary

- Owner-authorized product promotion: `MAIN_PRIMARY_RELEASED_V0_1_0` on
  `main`, tag `v0.1.0`, release
  <https://github.com/shw097-team/APGGE/releases/tag/v0.1.0>.
- This is a **product release of a reference slice**, not full-scope AMBP
  acceptance. See `AMBP/r2/ACCEPTANCE-RECONCILIATION.md`,
  `AMBP/r2/requirements-status.tsv`, `AMBP/r2/hard-gates-status.tsv` and
  `AMBP/r2/RESIDUAL-HOLDS.md`.
- Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; no external J5,
  host attestation, target-GPU 60 FPS, blind art review or AES Mission Gate is
  claimed.
- The three web prototypes are **not** AMBP Benchmark B (authorized Godot
  legacy Windforge remake) or Benchmark C (externally sealed unseen holdout).
  Signal Vault is an in-repository tactics prototype.

## Play now

```powershell
npm ci
npm run build
npm run preview
```

Open `http://127.0.0.1:4173/` for the launcher, or open the built pages:

- `/breakwater.html` — **Breakwater Protocol** (original industrial web demo):
  collect three energy cells, repair three grid breakers, avoid hazard rings,
  reach the extraction gate before storm time/stability expires.
- `/windforge.html` — **Windforge: Ember Line** (extra original web prototype):
  harvest ember ore, pulse drones, repair the forge core and survive three
  waves. Not the Godot Benchmark B remake.
- `/holdout.html` — **Signal Vault** (in-repo 2.5D tactics prototype): spend AP
  to move, strike adjacent wardens and capture three relays. Not an externally
  sealed Benchmark C.

Controls are shown in each HUD and in `public/PLAYABLE-README.txt`. All three
prototypes support win/lose, HUD Save/Load, Sound mute, Restart and Play Again.

## What is implemented

- **Engine** (`src/engine/`): seeded RNG/hash, 12 CanvasTexture material
  families, sky shader, 10 reusable procedural geometry builders, Web Audio
  synthesis/ambience, pointer/keyboard input, Three.js runtime metrics and
  responsive HUD.
- **60 PG numeric recipe calculators** (`src/engine/recipes.ts`): each PG01–PG60
  has a deterministic `compute(seed)` numeric function. They are **not**
  consumed by game geometry/material/runtime and are **not** counted as 60
  delivered procedural graphics capabilities; status is `NOT_CONSUMED`.
- **Three playable web prototypes** (`src/games/`): pure TypeScript state
  machines with unit tests plus Three.js world/render/input/audio/HUD adapters.
- **Chrome/WebGL E2E** (`tests/qa/e2e.mjs`): real browser smoke journey with
  real keyboard/HUD input for core actions, 9 screenshots and proxy
  palette/luminance/edge checks. It is local smoke evidence, not a full
  independent six-Oracle acceptance suite.
- **Delivery** (`scripts/package_apgge.py`, `deliverables/`): web/source/evidence
  ZIPs and `SHA256SUMS.txt`.

## Verify

```powershell
npm run build
npm run test:unit
npm run test:e2e
python -B scripts\build_r2_status.py
python -B scripts\generate_sbom.py
python -B scripts\verify_rights.py
python -B scripts\verify_claims.py
python -B scripts\verify_ambp.py --root . --out evidence\loop\r2\verify-raw.json
python -B scripts\test_mutations.py --root . --out evidence\loop\r2\destructive-gap-tests.json
python -B scripts\test_product_mutations.py --root . --out evidence\loop\r2\product-mutations.json
python -B scripts\secret_scan.py --root . --out evidence\loop\r2\secret-scan.json
python -B scripts\package_apgge.py
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```

## Design authority and traceability

- `AMBP/MASTER-BLUEPRINT.md` and `AMBP/acceptance/` remain the full-scope design
  contract; `AMBP/r1/` is the frozen construction-baseline audit.
- `AMBP/r2/` is the current post-release truthful reconciliation overlay.
- `orchestration/loop-r2/` holds the R2 GoalCard/PLAN/task-list/DAG/JIT/HARNESS
  control pack.
- `workstreams/loop-r2/A6..A8` are fresh internal subagent audit lanes.
- `docs/IMPLEMENTATION-REPORT.md` maps implemented evidence and open gaps;
  `docs/GDD.md`, `docs/ART-DIRECTION.md`, `THIRD_PARTY_NOTICES.md`, `sbom.json`
  and `ASSET-MANIFEST.json` document the slice and its limits.

## Open holds

Owner license selection, formal rights/OSV/REUSE, Godot Benchmark B, external
sealed Benchmark C, 60 PG runtime consumption, frozen Target/Golden art,
calibrated blind visual review, physical target-GPU performance, external
provider qualification and AES FSAR/Mission Gate remain open. They are listed
in `AMBP/r2/RESIDUAL-HOLDS.md` and must not be reported as PASS.
