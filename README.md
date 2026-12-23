# APGGE — Agentic Procedural Graphics Game Engine

**APGGE 0.2.0** · AMBP R5 · `MAIN_PRIMARY_RELEASED_V0_2_0`

APGGE is a Code-Native, reproducible procedural game-engine suite: one TypeScript / Three.js web engine, **four playable original web games**, one **Godot 4.8 legacy-profile Benchmark B remake**, **60/60 PG capabilities consumed at runtime**, deterministic generated GLB assets, real hardware-GPU visual capture, and a frozen visual/temporal/performance oracle.

> **Local engineering boundary:** all receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`, `formal_qualification=false`, `host_authenticity_verified=false`, `can_accept_mission=false`. APGGE 0.2.0 is an Owner-authorized local full-scope implementation release; it is **not** a formal AES Mission acceptance or external independent certification. External independent evaluation, J5/host signature, legal opinion, GitHub ruleset administration, store submission and online OSV lookup are **OPTIONAL_NONBLOCKING** and are never claimed as PASS. See [Boundary and optional items](#boundary-and-optional-items).

## Release and current truth

| Field | Value |
|---|---|
| Product release | **APGGE 0.2.0** — `MAIN_PRIMARY_RELEASED_V0_2_0` |
| Release tag | `v0.2.0` (2026-12-23) |
| Previous immutable releases | `v0.1.0`, `v0.1.1` (never moved or overwritten) |
| AMBP revision | `2026.12.23-r5-apgge-ambp` |
| AMBP promotion | `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION` + Owner-authorized product release v0.2.0 |
| Compiled bundle digest | `cd6e599615315e72ef9937130ca94eea56b590104327ea963db0cd3da4d040fd` |
| Base bundle (R4, archived) | `21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882` |
| Requirements / acceptance cases | **57 / 207**, all `PASS_LOCAL` |
| R3→R5 closure obligations | **28/28** `CLOSED_LOCAL` (`evidence/loop/r5/closure/R3-F01..F28.json`) |
| PG runtime consumption | **60 / 60** (`src/engine/pg-runtime.ts` + `src/engine/pg-kit.ts`) |
| Generated GLB assets | **13** imported at runtime (12 deterministic stdlib GLBs + 1 Blender 5.3.1 bmesh hero GLB) |
| Verification | `verify_ambp.py` **1986/1986** · structural mutations **85/85** · product mutations **7/7** · unit **38 passed** · E2E **68 assertions / 9 screenshots** · visual oracle **48/48** |
| License | MIT for repository code/recipes/generated assets (`LICENSE`, `docs/RIGHTS.md`); source reference documents remain Owner-controlled inputs |

## Play now

```powershell
npm ci
npm run build
npm run preview
```

Open `http://127.0.0.1:4173/`.

| Entry | Game | Role |
|---|---|---|
| `/index.html` | Launcher | Four playable games, 60/60 PG consumed status, evidence links |
| `/breakwater.html` | **Breakwater Protocol** | **Benchmark A** — original first-person industrial exploration; collect 3 energy cells, repair 3 grid breakers, survive hazards and extract before the storm timer |
| `/windforge.html` | **Windforge: Ember Line** | Extra original third-person desert forge-defense prototype (not Benchmark B) |
| `/holdout.html` | **Signal Vault** | Extra 2.5D tactics prototype (not Benchmark C) |
| `/sealed-holdout.html` | **Tideglass Foundry** | **Benchmark C** — revealed sealed-holdout original 2.5D tidal-glass routing game |
| `benches/windforge-godot/` | **Windforge Godot Remake** | **Benchmark B** — Godot 4.8 legacy-profile 3D remake with headless test harness |

Controls, objectives and save/load semantics are shown in each HUD and in `public/PLAYABLE-README.txt`. Normal play requires no remote agent/API/DeepSeek call.

## What is implemented

### Engine (`src/engine/`)
- **60-PG runtime library** — `pg-runtime.ts` implements PG01–PG60 with real deterministic artifacts: THREE.BufferGeometry for geometry capabilities, structured PBR/material/lighting/environment/animation/production specs for the rest. `pg-kit.ts` consumes all 60 in every game and attaches 40 PG runtime scene objects per world.
- **Deterministic GLB asset pipeline** — `scripts/build_procedural_assets.py` builds 12 valid glTF 2.0 GLBs (13,868 triangles) with deterministic rebuild parity; `scripts/blender_generate_r5.py` drives Blender 5.3.1 headless bmesh/bevel/UV/GLB export for `blender_hero_tower.glb`; `src/engine/assets.ts` imports generated GLBs into each Three.js world and exposes consumption through `window.__APGGE__.getAssets()`.
- **Core runtime** — seeded RNG/hash, 12 CanvasTexture procedural material families, 10 geometry builders, sky/weather/water, Web Audio synthesis, input, HUD, save/load, runtime metrics and QA debug API.
- **Game state machines** — pure TypeScript, deterministic, unit-tested and save-serialization fail-closed.

### Benchmarks
- **Benchmark A — Breakwater Protocol**: real-keyboard closed-loop journey (304 key events, 15 waypoints, no teleport or direct-state mutation), win + HUD restart, hardware GPU. Evidence: `evidence/loop/r5/benchmark-a.json`.
- **Benchmark B — Windforge Godot Remake**: Godot 4.8 project with procedural 3D art, gather/repair/3-wave/boss/win/lose/retry, save/load + corrupt-save rejection, deterministic replay; 10/10 headless checks. Evidence: `evidence/loop/r5/benchmark-b.json`.
- **Benchmark C — Tideglass Foundry**: sealed-holdout freeze (payload + capability/recipe/rubric commitments) before reveal; reveal verifies commitments; 4/4 unit tests. Evidence: `evidence/loop/r5/benchmark-c.json`.

### Verification and oracle
- **Frozen oracle** — `docs/R5-ART-TARGET.md` and `evidence/oracle-freeze.json` are frozen before candidate implementation; Reference / Target / Golden Art remain distinct; accepted golden captures live in `evidence/loop/r5/golden-art/`.
- **Hardware-GPU profile** — Chrome ANGLE / D3D11 / NVIDIA GeForce GTX 1080: p50 **16.7 ms**, p95 **16.8 ms**, cold ready ≤ 3.9 s, 0 console/page errors, 0 external requests; 48/48 visual-oracle checks. Evidence: `evidence/loop/r5/gpu-profile.json`, `visual-oracle.json`.
- **Toolchain** — AES 0.11.0 / AMBP 2026.12.22-r12, AES-CKRS 0.6.0 explicit (0.7.0 cache drift recorded, not consumed), Blueprint Compiler 0.5.0 skill contract + `pa-ases 0.1.0` runtime, FDE Stack 0.4.0 skill contract, Blender 5.3.1, Godot 4.8, FFmpeg 8.1, Chrome. Evidence: `evidence/loop/r5/toolchain-probes.json`.

## Verify locally

```powershell
npm ci
npm run build
npm run test:unit
npm run test:e2e

python -B scripts\verify_ambp.py --root . --out evidence\loop\r5\verify-raw.json
python -B scripts\test_mutations.py --root . --out evidence\loop\r5\destructive-gap-tests.json
python -B scripts\test_product_mutations.py --root . --out evidence\loop\r5\product-mutations.json
python -B scripts\check_ambp_parity.py
python -B scripts\verify_claims.py
python -B scripts\verify_rights.py
python -B scripts\secret_scan.py --root . --out evidence\loop\r5\secret-scan.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```

Expected local results: `STRUCTURAL_PASS_ONLY` with **1986/1986** checks; **85/85** structural and **7/7** product mutations rejected; **38** unit tests; **68** Chrome E2E assertions; **48/48** visual-oracle checks; claims `PASS_LOCAL`; secret scan `CLEAN` (with missing deny-file fixture exit 2).

Runtime/evidence generators: `scripts/build_procedural_assets.py`, `scripts/blender_generate_r5.py`, `scripts/run_r5_capture.mjs`, `scripts/build_visual_oracle.py`, `scripts/run_r5_journey.mjs`, `scripts/run_toolchain_probes.py`, `scripts/build_benchmark_c_evidence.py`, `scripts/build_asset_manifest_r5.py`.

## Evidence map

| Path | Content |
|---|---|
| `evidence/loop/r5/pg-consumption.json` | 60/60 PG consumption with per-ID digests and runtime consumer modules |
| `evidence/loop/r5/procedural-assets.json` | Deterministic GLB pipeline manifest + validation/determinism proof |
| `evidence/loop/r5/toolchain-probes.json` | Blender/Godot/FFmpeg/Chrome consumption receipts; OSV online lookup marked optional external |
| `evidence/loop/r5/benchmark-a.json`, `benchmark-b.json`, `benchmark-c.json` | Real Benchmark A/B/C evidence |
| `evidence/loop/r5/gpu-profile.json`, `visual-oracle.json`, `golden-art/index.json` | Hardware GPU profile, 48-check visual oracle, golden library |
| `evidence/loop/r5/rights/`, `verify-rights.json`, `verify-claims.json`, `ci-integrity.json` | Rights/SBOM/provenance, claims lint, CI integrity |
| `evidence/loop/r5/closure/R3-F01..F28.json` | 28 structured R5 closure receipts |
| `evidence/loop/r5/verify-raw.json`, `destructive-gap-tests.json`, `product-mutations.json`, `generator-parity.json`, `secret-scan.json` | Structure, mutation, parity and secret-scan receipts |
| `evidence/loop/r5/baseline/`, `history/` | Pre-R5 baseline and intermediate logs kept for provenance |
| `evidence/release/v0.2.0/` | v0.2.0 release readback, assets receipt and package metadata |
| `AMBP/acceptance/` | 57 requirements, 207 cases, 28 closure obligations, PG/HG/WP/toolchain tables |
| `AMBP/r5/` | R5 self-check, evidence index, promotion and release authorization |
| `AMBP/r4/` | Archived R4 acceptance/bundle/sources with `ARCHIVE-MANIFEST.json` |

## Boundary and optional items

All local results are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `formal_qualification=false`; `host_authenticity_verified=false`; `can_accept_mission=false`. They do not claim formal AES FSAR/Mission acceptance, external independent evaluation, J5/host signature or attestation, external legal certification, or any human-blind art review beyond the frozen local deterministic oracle.

The following are **OPTIONAL_NONBLOCKING** — not HOLDs, not blockers and never reported as PASS (`AMBP/acceptance/optional-external.tsv`):
- external independent evaluation / third-party audit
- J5 / host signature / host attestation
- OSS license legal opinion
- GitHub ruleset / branch-protection / required-check administration
- store submission / store review
- online OSV vulnerability lookup (local sandbox DNS unavailable; local SBOM/license audit passed)

## Rights and immutability
- Repository-authored code, recipes, scripts, tests and generated assets are MIT licensed (`LICENSE`); see `docs/RIGHTS.md`.
- Third-party npm dependency licenses are recorded in `sbom.json` and `THIRD_PARTY_NOTICES.md`; no third-party art/model/texture/audio pack is imported (`ASSET-MANIFEST.json`).
- `source/` reference documents are Owner-provided read-only inputs excluded from MIT relicensing.
- Tags `v0.1.0` and `v0.1.1`, their GitHub Releases and assets, and archived R1–R4 AMBP data are immutable and are never moved or overwritten.

## Documentation entry points
- `AMBP/MASTER-BLUEPRINT.md` — full-scope blueprint and R5 addendum
- `AMBP/HANDOFF-R5.md`, `AMBP/r5/evidence-index.tsv` — AMBP R5 handoff and evidence index
- `HANDOFF.md`, `CLOSEOUT.md` — latest session closeout and fresh-session handoff
- `docs/R5-IMPLEMENTATION-REPORT.md`, `docs/reproduction.md`, `docs/RIGHTS.md`
- `orchestration/loop-r5/` — R5 control pack; `workstreams/loop-r5/` — parallel lane delivery records
