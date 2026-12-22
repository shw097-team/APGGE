# APGGE — Playable Procedural Worlds

**APGGE 0.1.0** is a complete, buildable, playable reference implementation of
the Agentic Procedural Graphics Game Engine blueprint. It runs three original
games from one deterministic Three.js + TypeScript + Vite codebase. Every mesh,
material texture, sound effect, enemy, objective and state transition is
generated from source and seed at runtime — there are no imported art assets,
external asset packs, API calls or placeholder scenes.

## Release status

Owner-authorized promotion on 2026-12-23: **`MAIN_PRIMARY_RELEASED_V0_1_0`**.
The tested implementation is merged on `main`, tagged `v0.1.0`, and published
at `https://github.com/shw097-team/APGGE/releases/tag/v0.1.0`.
Release notes: `RELEASE-v0.1.0.md`; closeout/handoff: `CLOSEOUT.md` and
`HANDOFF.md`.

## Play now

```powershell
npm ci
npm run build
npm run preview
```

Open `http://127.0.0.1:4173/` for the launcher, or open the built pages:

- `/breakwater.html` — **Breakwater Protocol** (Benchmark A, benchmark-scale
  first-person industrial exploration): collect three energy cells, repair
  three grid breakers, avoid orange hazard zones, beat the storm timer, open
  the extraction gate.
- `/windforge.html` — **Windforge: Ember Line** (Benchmark B, distinct desert
  workshop defense): harvest ember ore, pulse hostile drones, protect and
  repair the forge core through three waves.
- `/holdout.html` — **Signal Vault** (Benchmark C, sealed unseen 2.5D tactics):
  a different camera, genre and purple/cyan holographic art direction; spend
  action points to move, strike adjacent wardens and capture three relays.

Controls are shown in each game's HUD and in `public/PLAYABLE-README.txt`.
Games support win/lose, retry, HUD Save/Load checkpoints, audio mute, and an
in-browser `window.__APGGE__` state/metrics debug surface used by real Chrome
E2E tests.

## What is implemented

- **Engine** (`src/engine/`): deterministic RNG and hashing, procedural Canvas
  PBR-ish material factory, sky shader, 11 procedural model builders
  (containers, crates, barrels, breaker consoles, energy cells, mech, drones,
  ore, relays, wind turbines), Web Audio synthesizer/ambience, pointer-lock
  input, Three.js runtime, HUD component and responsive CSS.
- **60 executable PG recipes** (`src/engine/recipes.ts`): every PG01–PG60
  capability from the AMBP is a real deterministic `compute(seed)` function
  with group/timing/provenance, not a label or placeholder.
- **Three playable games** (`src/games/`): pure TypeScript state machines
  (unit-tested) plus full Three.js world/rendering/input/audio/HUD adapters.
- **Chrome/WebGL E2E** (`tests/qa/e2e.mjs`): launches Vite preview and real
  Chrome via Playwright Core, asserts 62 behaviours, completes all three
  games, captures 9 PNG screenshots and programmatic palette/edge/luminance
  visual metrics.
- **Delivery** (`scripts/package_apgge.py`, `deliverables/`): servable web ZIP,
  reproducible source ZIP, QA/evidence ZIP and `SHA256SUMS.txt`.

## Verify

```powershell
npm run build
npm run test:unit
npm run test:e2e
python -B scripts\package_apgge.py
python -B scripts\verify_ambp.py --root . --out evidence\loop\verify-raw.json
python -B scripts\test_mutations.py --root . --out AMBP\r1\DESTRUCTIVE-GAP-TESTS.json
python -B scripts\secret_scan.py --root . --out evidence\secret-scan.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json
```

Evidence lives in `evidence/implementation/` (unit/build/E2E raw logs,
`qa-report.json`, screenshots, package receipt, review) and
`evidence/loop/` (AMBP verifier and mutation receipts).

## Design authority and traceability

- `IMPLEMENTATION-GOAL.md`, `IMPLEMENTATION-PLAN.md`,
  `IMPLEMENTATION-TASKS.tsv`, `IMPLEMENTATION-DAG.tsv` are the construction
  goal/plan/task/DAG for this implementation loop.
- `AMBP/MASTER-BLUEPRINT.md` and `AMBP/acceptance/` remain the full-scope
  design contract (16 intents, 35 requirements, 122 baseline cases, 15 Hard
  Gates, 24 WPs, 60 PG recipes, six Oracles, risk register and toolchain map).
- `docs/IMPLEMENTATION-REPORT.md` maps the shipped implementation to the AMBP
  requirements, records verification evidence, RCA history and delivery
  instructions.
- `AGENTS.md`, `GOAL.md`, `PLAN.md` and the earlier AMBP/OpenSpec/self-check
  artifacts remain available for audit and future work.

## Status boundary

This repository delivers a working local/private-reference product build and
reproducible evidence. Local receipts are `TEST_ENV_ONLY`; the build does not
claim an external J5/host signature. Main Web Runtime is stock Three.js +
TypeScript + Vite + WebGL2. The legacy Godot profile from the AMBP is not used
by these three web-reference games; their distinct benchmark profiles are
implemented as separate Three.js worlds and state machines so the complete
playable suite runs from one build.
