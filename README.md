# APGGE — Full-Scope Local Implementation (AMBP R5)

**APGGE 0.1.1 + AMBP R5** is now a full-scope locally implemented and evidenced Three.js / Godot-legacy procedural game suite. Four original playable web games plus the Godot 4.8 Benchmark B remake consume all 60 PG capabilities at runtime and load deterministic generated GLB assets. No external art, model, texture, audio pack or agent API is required to play.

## Current truth
- **AMBP revision:** `2026.12.23-r5-apgge-ambp`
- **Promotion:** `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION` (contract/local implementation only; not formal product release or AES Mission acceptance)
- **Product release tags (immutable):** `v0.1.0` and `v0.1.1`; `MAIN_PRIMARY_RELEASED_V0_1_1` remains the prior public reference-slice release
- **Requirements / acceptance cases:** 57 / 207 — all `PASS_LOCAL` with local evidence under `evidence/loop/r5/`
- **PG capability runtime consumption:** 60 / 60 (`src/engine/pg-runtime.ts` + `src/engine/pg-kit.ts`; evidence `evidence/loop/r5/pg-consumption.json`)
- **Generated GLB assets:** 12 deterministic stdlib GLBs + 1 real Blender 5.3.1 headless hero GLB, all imported into runtime (`src/engine/assets.ts`, `public/assets/generated/`)
- **Benchmark A:** Breakwater Protocol real-keyboard input journey win + restart, hardware GPU, `teleport_used=false` (`evidence/loop/r5/benchmark-a.json`)
- **Benchmark B:** Godot 4.8 legacy profile Windforge remake, 10/10 headless checks (`benches/windforge-godot/`, `evidence/loop/r5/benchmark-b.json`)
- **Benchmark C:** Tideglass Foundry sealed-holdout commitment freeze → reveal → tests (`benchmarks/sealed-holdout/`, `evidence/loop/r5/benchmark-c.json`)
- **Visual/temporal/performance oracle:** pre-implementation frozen target `docs/R5-ART-TARGET.md`, golden library `evidence/loop/r5/golden-art/`, hardware GPU profile `ANGLE NVIDIA GeForce GTX 1080 D3D11`, 48/48 oracle checks (`evidence/loop/r5/visual-oracle.json`, `evidence/loop/r5/gpu-profile.json`)
- **Toolchain consumed locally:** AES 0.11.0/r12, AES-CKRS 0.6.0 explicit (0.7.0 drift recorded, not consumed), Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime, FDE Stack 0.4.0 skill contract, Blender 5.3.1, Godot 4.8, FFmpeg 8.1, Chrome hardware ANGLE/D3D11 (`evidence/loop/r5/toolchain-probes.json`)
- **Rights:** repository code/recipes/generated assets MIT; pinned npm dependency licenses recorded in SBOM/notices; source reference documents remain Owner-controlled inputs (`LICENSE`, `docs/RIGHTS.md`)
- **Claim boundary:** local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `formal_qualification=false`, `host_authenticity_verified=false`, `can_accept_mission=false`

## Quick start
```powershell
npm ci
npm run build
npm run test:unit
npm run test:e2e
```
Play pages: `index.html` (launcher + 4 games), `breakwater.html` (Benchmark A), `windforge.html` (extra web prototype), `holdout.html` (extra 2.5D tactics prototype), `sealed-holdout.html` (Benchmark C revealed game), plus Godot Benchmark B under `benches/windforge-godot/`.

## Verification
```powershell
python -B scripts\extract_source_tables.py
python -B scripts\build_ambp_artifacts.py
python -B scripts\build_openspec_spec.py
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
python -B scripts\verify_ambp.py --root . --out evidence\loop\r5\verify-raw.json
python -B scripts\test_mutations.py --root . --out evidence\loop\r5\destructive-gap-tests.json
python -B scripts\check_ambp_parity.py
python -B scripts\verify_claims.py
python -B scripts\verify_rights.py
python -B scripts\secret_scan.py --root . --out evidence\loop\r5\secret-scan.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```
Live runtime evidence generators: `scripts/build_procedural_assets.py`, `scripts/run_r5_capture.mjs`, `scripts/build_visual_oracle.py`, `scripts/run_r5_journey.mjs`, `scripts/run_toolchain_probes.py`, `scripts/build_benchmark_c_evidence.py`, `scripts/build_asset_manifest_r5.py`.

## Scope boundary and optional external items
External independent evaluation, J5/host signature or attestation, OSS license legal opinion, GitHub ruleset/branch-protection administration, store submission and online OSV lookup are `OPTIONAL_NONBLOCKING` external items. They are not HOLDs, do not block R5 local structural promotion, and are never claimed as PASS. The full register is `AMBP/acceptance/optional-external.tsv`.

Historical R1-R4 tables/bundles/receipts remain archived and immutable; `v0.1.0` / `v0.1.1` tags and release assets were not moved.
