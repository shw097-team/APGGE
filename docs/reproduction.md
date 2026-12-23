# APGGE 0.2.0 / AMBP R5 Reproduction Guide

This guide reproduces the APGGE 0.2.0 local build, runtime evidence, AMBP R5 acceptance projections, verification and release validation. Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; they do not create formal AES Mission acceptance or external legal certification.

## 1. Environment

- Workspace: `C:\Projects\Agent_Workspace\APGGE_Workspace`
- Node.js 24.19.0 / npm 11.17.0; Python 3.11.9; Git; Windows x86_64
- Chrome: `C:\Program Files\Google\Chrome\Application\chrome.exe` (override with `CHROME_PATH`)
- AES control plane: AES 0.11.0 / AMBP 2026.12.22-r12 (`aes_cli.py doctor --ckrs-root C:\Users\user\.codex\plugins\cache\ckrs-local\ckrs\0.6.0` -> `VERIFIED_READBACK`)
- AES-CKRS 0.6.0 explicit bound; 0.7.0 cache drift recorded, not consumed (`evidence/loop/r5/ckrs-drift-0.7.0.json`)
- Blueprint Compiler 0.5.0 skill contract + local `pa-ases 0.1.0` runtime at `C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src`
- Local external tools used for R5 evidence: Blender 5.3.1, Godot 4.8 console, FFmpeg 8.1, Chrome hardware ANGLE/D3D11

## 2. Build and play

```powershell
Set-Location "C:\Projects\Agent_Workspace\APGGE_Workspace"
npm ci
npm run build
npm run test:unit
npm run test:e2e
npm run preview
```

Open `http://127.0.0.1:4173/` for the launcher. Playable entries: `index.html` (launcher / 4 games), `breakwater.html` (Benchmark A), `windforge.html` (extra web prototype), `holdout.html` (extra 2.5D prototype), `sealed-holdout.html` (Benchmark C Tideglass Foundry). Benchmark B Godot project is under `benches/windforge-godot/`.

Expected local baseline: 7 unit test files / 38 tests passed; 68 Chrome E2E assertions / 9 screenshots / 0 page or console errors; build PASS.

## 3. Runtime evidence generation

```powershell
python -B scripts\build_procedural_assets.py
python -B scripts\build_asset_manifest_r5.py
node scripts\run_r5_capture.mjs
python -B scripts\build_visual_oracle.py
node scripts\run_r5_journey.mjs
python -B scripts\run_toolchain_probes.py
python -B scripts\build_benchmark_c_evidence.py
```

- `scripts/build_procedural_assets.py` creates 12 deterministic GLBs under `assets/generated/`; copy/asset manifest mirrors them to `public/assets/generated/`.
- `scripts/run_r5_capture.mjs` captures hardware GPU profile + 5 screenshots; `scripts/build_visual_oracle.py` evaluates 48 local oracle checks and writes separate golden captures under `evidence/loop/r5/golden-art/`.
- `scripts/run_r5_journey.mjs` plays Benchmark A Breakwater with keyboard-only closed-loop navigation (no teleport/direct-state mutation) and writes `evidence/loop/r5/benchmark-a.json`.
- `scripts/run_toolchain_probes.py` re-probes Blender/Godot/FFmpeg/Chrome and encodes the gameplay capture reel.
- `scripts/build_benchmark_c_evidence.py` runs the sealed-holdout unit tests against the revealed Tideglass Foundry spec.
- Sealed-holdout reveal requires `benchmarks/sealed-holdout/custodian/key.txt` (local simulated custodian, not external independent custody).

## 4. AMBP R5 projections and compile

```powershell
python -B scripts\extract_source_tables.py
python -B scripts\build_ambp_artifacts.py
python -B scripts\build_openspec_spec.py
python -B scripts\check_ambp_parity.py

$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
python -B -m pa_ases bundle-info --bundle AMBP\bundle
```

Expected R5: revision `2026.12.23-r5-apgge-ambp`; 57 requirements; 207 exact cases / 28 R5 closure obligations; bundle compiled by `pa-ases 0.1.0` under Compiler 0.5.0 skill contract. The current bundle digest is recorded in `AMBP/bundle/bundle.json` and `evidence/loop/r5/compile-raw.txt`; recompilation changes `created_at`, so always read back the new digest instead of editing hashes.

## 5. Verification and destructive controls

```powershell
python -B scripts\verify_ambp.py --root . --out evidence\loop\r5\verify-raw.json
python -B scripts\test_mutations.py --root . --out evidence\loop\r5\destructive-gap-tests.json
python -B scripts\test_product_mutations.py --root . --out evidence\loop\r5\product-mutations.json
python -B scripts\verify_claims.py
python -B scripts\verify_rights.py
python -B scripts\secret_scan.py --root . --out evidence\loop\r5\secret-scan.json
```

Pass criteria: `verify_ambp.py` -> `STRUCTURAL_PASS_ONLY`, 1986/1986 checks, 0 errors; structural mutations 85/85 rejected; product mutations 7/7 rejected; claims `PASS_LOCAL`; rights `PASS_LOCAL_STRUCTURAL_NOT_LEGAL_CERT`; secret scan `CLEAN`.

## 6. Package, manifest and manifest verification

```powershell
python -B scripts\package_apgge.py
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```

`package_apgge.py` emits `deliverables/apgge-0.2.0-web.zip`, `apgge-0.2.0-source.zip`, `apgge-0.2.0-evidence.zip` and `SHA256SUMS.txt`; historical `apgge-0.1.0-*` and `apgge-0.1.1-*` assets remain untouched. Manifest hashes use LF-normalized text and raw binary policy so Windows/Linux checkouts agree.

## 7. Publication and readback

Credentials are read only into process memory/environment from `C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt`; never print, log, commit or place them in argv. Use a Git credential helper f-function with an environment variable token. The release procedure is documented in `AGENTS.md`; release readback evidence belongs under `evidence/release/v0.2.0/`.

## 8. Optional nonblocking external items

External independent evaluation, J5/host signature or attestation, OSS license legal opinion, GitHub ruleset/branch-protection administration, store submission and online OSV lookup are `OPTIONAL_NONBLOCKING` (`AMBP/acceptance/optional-external.tsv`). They are not HOLDs, not blockers and never claimed PASS.
