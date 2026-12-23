# APGGE v0.2.0 Release Notes — R5 Full-Scope Local Implementation

Release date: 2026-12-23  
Status: `MAIN_PRIMARY_RELEASED_V0_2_0`  
Tag: `v0.2.0`  
Branch: `main`  
AMBP revision: `2026.12.23-r5-apgge-ambp`  
Bundle digest: `cd6e599615315e72ef9937130ca94eea56b590104327ea963db0cd3da4d040fd`

## Highlights

- **AMBP R5 full-scope implementation**: 57 requirements / 207 exact cases (`PASS_LOCAL`), 28 R3→R5 closure obligations (`CLOSED_LOCAL`), 7 non-shrinking stage convergence rows, 63 tool rows, 19 TRC rows, 7 receipt contracts.
- **60/60 PG runtime consumption**: `src/engine/pg-runtime.ts` implements PG01–PG60 with real deterministic geometry/material/environment/lighting/animation/production artifacts; `src/engine/pg-kit.ts` consumes all 60 in every game (40 runtime scene pieces per game).
- **Deterministic GLB asset pipeline**: `scripts/build_procedural_assets.py` builds 12 valid deterministic GLBs (13,868 triangles); Blender 5.3.1 headless bmesh bakes `blender_hero_tower.glb`; `src/engine/assets.ts` imports generated GLBs into all four runtime worlds.
- **Four original playable web games**: Breakwater Protocol (Benchmark A), Windforge: Ember Line (extra), Signal Vault (extra), Tideglass Foundry (Benchmark C revealed sealed holdout, `sealed-holdout.html`).
- **Benchmark A**: real-keyboard closed-loop journey win + HUD restart, 304 key events / 15 waypoints, `teleport_used=false`, hardware GPU.
- **Benchmark B**: Godot 4.8 legacy-profile Windforge remake under `benches/windforge-godot/` with procedural 3D art, gather/repair/3-wave/boss/win/lose/retry/save-load/corrupt-save rejection/deterministic replay; 10/10 headless checks.
- **Benchmark C**: sealed-holdout commitment freeze before reveal + reveal verification + Tideglass Foundry 4/4 unit tests.
- **Frozen visual and performance oracle**: pre-implementation `docs/R5-ART-TARGET.md` + `evidence/oracle-freeze.json`; golden library `evidence/loop/r5/golden-art/`; NVIDIA GeForce GTX 1080 Chrome ANGLE/D3D11 profile p50 16.7 ms / p95 16.8 ms; 48/48 visual-oracle checks.
- **Rights and provenance**: repository code/recipes/generated assets MIT (`LICENSE`); 95 locked npm packages with recorded licenses in `sbom.json` / `THIRD_PARTY_NOTICES.md`; 13 generated GLBs exact-set; no imported third-party art/model/texture/audio.
- **Verification**: `verify_ambp.py` 1986/1986 checks `STRUCTURAL_PASS_ONLY`; generator parity PASS; 85/85 structural mutations + 7/7 product mutations rejected; 38 unit tests; 68 Chrome E2E assertions; secret scan CLEAN; delivery manifest verify PASS.

## Assets

- `apgge-0.2.0-web.zip` — static playable build (`dist/` contents including generated GLB assets).
- `apgge-0.2.0-source.zip` — reproducible source, tests, scripts, AMBP R5 contract, benchmarks and docs.
- `apgge-0.2.0-evidence.zip` — R5 local evidence (benchmarks, GPU profile, visual oracle/golden library, toolchain probes, rights/SBOM, closure receipts, verification/mutation outputs) and release docs.
- `SHA256SUMS.txt` — SHA-256 checksums for the release assets.

## Quick start

```powershell
npm ci
npm run build
npm run preview
```

Open `http://127.0.0.1:4173/`. Benchmark B Godot project: `benches/windforge-godot/` (Godot 4.8 console headless test `tests/run_headless.gd`).

## Upgrade notes from v0.1.1

- `v0.1.0` and `v0.1.1` tags, GitHub Releases/assets, and `deliverables/apgge-0.1.*` are immutable and preserved unchanged.
- `AMBP/r4/` and R1–R4 historical evidence remain archived; current AMBP is `AMBP/r5` overlay + `AMBP/acceptance/` R5 tables + recompiled `AMBP/bundle/`.
- v0.1.1's "60 PG numeric-only / NOT_CONSUMED" status is superseded by R5 runtime consumption evidence (60/60).
- License: MIT for repository code/recipes/generated assets (`LICENSE`), not for Owner-controlled `source/` reference documents (`docs/RIGHTS.md`).

## Boundary and optional items

All receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `formal_qualification=false`, `host_authenticity_verified=false`, `can_accept_mission=false`. No formal AES FSAR/Mission acceptance, external independent evaluation, J5/host signature or attestation, external legal certification or human-blind art acceptance is claimed.

External independent evaluation, J5/host signature/attestation, OSS license legal opinion, GitHub ruleset/branch-protection administration, store submission and online OSV lookup are `OPTIONAL_NONBLOCKING` — not HOLDs, not blockers, never claimed PASS (`AMBP/acceptance/optional-external.tsv`).
