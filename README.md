# APGGE — Playable Procedural Worlds

**APGGE 0.1.1 (R2-hardened reference slice)** is a buildable, playable Three.js
procedural game reference implementation. It contains one launcher and three
original web prototypes built from a deterministic TypeScript + Vite codebase.
Geometry, CanvasTexture materials, world visuals and gameplay state machines
are generated from source and seeds; sound is synthesized with Web Audio at
runtime. No imported art asset, model, texture, audio pack, remote API or agent
runtime is required to play.

## Release status

- Promotion state: **`MAIN_PRIMARY_RELEASED_V0_1_1`**
- Canonical branch: `main`
- Release tag: `v0.1.1`
- GitHub Release: <https://github.com/shw097-team/APGGE/releases/tag/v0.1.1>
- Previous immutable release: `v0.1.0`

This is an Owner-authorized product release of a **reference slice**, not
full-scope AMBP acceptance. Local receipts remain `TEST_ENV_ONLY` /
`STRUCTURAL_PASS_ONLY`; no external J5, host attestation, target-GPU 60 FPS,
blind art acceptance or AES Mission Gate is claimed.

## What changed in 0.1.1

R2 independently audited APGGE 0.1.0 with three fresh subagent lanes and
repaired the bounded gaps found in the reference slice:

- Fixed dead HUD `PLAY AGAIN` / `RESTART` dispatch and added real UI E2E tests.
- Added deep fail-closed Breakwater/Windforge save validation and negative tests.
- Preserved exact Breakwater collected-cell visuals across save/load.
- Fixed false Holdout capture feedback and Windforge empty-pulse VFX.
- Replaced game-world `Math.random()` with seeded RNG.
- Added real keyboard/HUD E2E paths for core actions, mute, restart and replay.
- Added a 5-case product-layer mutation suite and extended structural mutations
  to 49 cases; fixed CI ordering so Linux runs `npm ci` before product mutations.
- Corrected overclaims: 60 PG entries are numeric calculators `NOT_CONSUMED`,
  not 60 delivered procedural capabilities; Benchmark B/C labels were removed.
- Added SBOM/notices, asset manifest, GDD, Art Direction, oracle NOT_FROZEN
  record, toolchain dispositions and truthful R2 status projections.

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
  waves. Not the Godot legacy Benchmark B remake.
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
- **Chrome/WebGL E2E** (`tests/qa/e2e.mjs`): local browser smoke journey with
  real keyboard/HUD input for core actions, 9 screenshots and proxy
  palette/luminance/edge checks. It is not a full independent six-Oracle
  acceptance suite.
- **Delivery** (`scripts/package_apgge.py`, `deliverables/`): versioned web,
  source and evidence ZIPs plus `SHA256SUMS.txt`.

## Verify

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
python -B scripts\test_product_mutations.py --root . --out evidence\loop\r2\product-mutations.json
python -B scripts\secret_scan.py --root . --out evidence\loop\r2\secret-scan.json
python -B scripts\package_apgge.py
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```

## Design authority and traceability

- `AGENTS.md`: current engineering rules, authority, promotion and hygiene
  protocol for fresh sessions.
- `AMBP/MASTER-BLUEPRINT.md` and `AMBP/acceptance/`: full-scope design contract;
  `AMBP/r1/` is the frozen construction-baseline audit.
- `AMBP/r2/`: current truthful post-release reconciliation, status projections,
  residual holds and release promotion audit.
- `orchestration/loop-r2/`: R2 GoalCard/PLAN/task-list/DAG/JIT/HARNESS control
  pack; `workstreams/loop-r2/A6..A8` are fresh internal audit lanes.
- `evidence/loop/r2/`: R2 raw evidence; intermediate process logs are under
  `evidence/loop/r2/history/`.
- `docs/IMPLEMENTATION-REPORT.md`, `docs/GDD.md`, `docs/ART-DIRECTION.md`,
  `sbom.json`, `THIRD_PARTY_NOTICES.md`, `ASSET-MANIFEST.json`: implementation,
  design, rights metadata and asset provenance.
- `CLOSEOUT.md` and `HANDOFF.md`: current session closeout and fresh-session
  handoff.

## Open holds

Owner license selection, formal rights/OSV/REUSE, Godot legacy Benchmark B,
external sealed Benchmark C, 60 PG runtime consumption, frozen Target/Golden
art, calibrated blind visual review, physical target-GPU performance, external
provider qualification and AES FSAR/Mission Gate remain open. They are listed
in `AMBP/r2/RESIDUAL-HOLDS.md` and must not be reported as PASS.

## AMBP R4 — Main + Executable Construction

The canonical APGGE AMBP has been upgraded to revision
`2026.12.23-r4-apgge-ambp` and promoted under the Owner's pre-authorization as
`MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`. Start at `AMBP/README.md`,
`AMBP/MASTER-BLUEPRINT.md` and `AMBP/HANDOFF-R4.md`.

R4 preserves the 35 original requirements and adds REQ-APGGE-036..043, 28 R3
remediation obligations, stage convergence M0–M5/FINAL and machine-readable
receipt/TRC contracts. The final scope is non-shrinking; stages only sequence
construction. The AMBP promotion is not game product acceptance, formal AES
Mission acceptance or host attestation, and no release tag was moved.

