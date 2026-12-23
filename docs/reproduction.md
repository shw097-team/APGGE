# Reproduction Guide

本指南重建 APGGE AMBP 的結構與證據；它不執行遊戲施工，也不宣告產品已驗收。

## 0. APGGE 0.1.1 playable implementation

```powershell
npm ci
npm run build
npm run test:unit
npm run test:e2e
python -B scripts\build_r2_status.py
python -B scripts\generate_sbom.py
python -B scripts\verify_rights.py
python -B scripts\verify_claims.py
python -B scripts\package_apgge.py
```

Start `npm run preview` and open `http://127.0.0.1:4173/`. The three game
routes are `/breakwater.html`, `/windforge.html` and `/holdout.html`. The E2E
step requires Chrome/Chromium (`CHROME_PATH` may override the detected path)
and writes screenshots, `qa-report.json`, runtime metrics and visual
palette/edge/luminance checks under `evidence/implementation/`.

## 1. Environment

- Owner-selected canonical control plane: `AES 0.11.0 / AMBP 2026.12.22-r12`
  at `C:\Projects\Agent_Workspace\AES_Workspace\AES`.
- Available compiler runtime: `pa-ases 0.1.0` at
  `C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src`, used under the
  mounted Blueprint Compiler `0.5.0` skill contract. This runtime drift is
  explicit and must not be described as a 0.5.0 executable.
- CKRS `0.6.0` is the pinned live binding verified by AES r12 doctor
  (`ckrs_live_binding=VERIFIED_READBACK`); `0.7.0` is also present in plugin
  cache but is not selected/bound for this mission.
- Python `3.11.9`, Git `2.53.0`, Node `24.19.0` (observed; AES pin 24.24.0
  remains a recorded drift), Chrome `159.0.8154.113` local.

## 2. Read-only control-plane evidence

```powershell
$env:PYTHONUTF8 = "1"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES\src"

Set-Location "C:\Projects\Agent_Workspace\AES_Workspace\AES"
python -B -m aes version
python -B -m aes doctor --root .
python -B -m aes plan validate `
  --goal-card "C:\Projects\Agent_Workspace\APGGE_Workspace\orchestration\goal-card.json" `
  --plan "C:\Projects\Agent_Workspace\APGGE_Workspace\orchestration\aes-r12-plan.json" `
  --root .
```

Expected version output: `version=0.11.0`, `ambp_revision=2026.12.22-r12`,
`profile=aes-joint`. The plan projection validates with topological order
T00…T18.

## 3. Rebuild local acceptance projections

```powershell
Set-Location "C:\Projects\Agent_Workspace\APGGE_Workspace"
python -B scripts\extract_source_tables.py
python -B scripts\build_source_inventory.py
python -B scripts\build_ambp_artifacts.py
python -B scripts\build_openspec_spec.py
```

## 4. Recompile the AMBP bundle

```powershell
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
python -B -m pa_ases bundle-info --bundle AMBP\bundle
```

The compiler writes four packs, `dag.tsv`, a declared `discovery.json` and
`bundle.json`. Recompilation updates `created_at`, so record the new digest
read back by `bundle-info` and never edit hashes by hand.

## 5. Structural and destructive verification

```powershell
python -B scripts\verify_ambp.py --root . --out evidence\loop\verify-raw.json
python -B scripts\test_mutations.py --root . --out evidence\loop\mutations.json
python -B scripts\verify_claims.py
python -B scripts\verify_rights.py
```

Pass criteria:

- verifier verdict `STRUCTURAL_PASS_ONLY`, zero errors;
- mutation suite positive baseline PASS;
- every mutation rejected (`unexpected_pass=[]`, `reason_mismatch=[]`);
- `can_accept_mission=false`, `host_authenticity_verified=false`.

## 6. Manifest and secret scan

```powershell
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json
python -B scripts\secret_scan.py --root . --out evidence\secret-scan.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```

Do not place credentials in the repository, command output, logs or manifest.

## 7. Publication

Publication uses the Owner-authorized GitHub token from the local credential
file only inside process memory/environment, never in command arguments or
files. After push, capture remote default-branch commit, root tree, file
count/hash check and bundle digest under `evidence/github/`.

## 9. Rebuild and Verify AMBP R4 (2026-12-23)

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
Set-Location "C:\Projects\Agent_Workspace\APGGE_Workspace"
python -B scripts\extract_source_tables.py
python -B scriptsuild_source_inventory.py
python -B scriptsuild_ambp_artifacts.py
python -B scriptsuild_openspec_spec.py
python -B scripts\check_ambp_parity.py
python -B scriptserify_ambp.py --root . --out evidence\loop
4erify-raw.json
python -B scripts	est_mutations.py --root . --out evidence\loop
4\destructive-gap-tests.json
```

Compile and validate the R4 bundle with the mounted compiler skill contract and
the actual local pa-ases runtime:

```powershell
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBPundle
python -B -m pa_ases bundle-info --bundle AMBPundle
```

R4 structural receipts remain `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
`can_accept_mission=false`; `host_authenticity_verified=false`.

## R5 Reproduction Addendum (2026-12-23)

Reproduce R5 local evidence:

```powershell
npm ci
npm run build
npm run test:unit
npm run test:e2e
node scripts\run_r5_capture.mjs
python -B scripts\build_visual_oracle.py
node scripts\run_r5_journey.mjs
python -B scripts\build_procedural_assets.py
python -B scripts\run_toolchain_probes.py
python -B scripts\build_benchmark_c_evidence.py
python -B scripts\build_asset_manifest_r5.py
python -B scripts\extract_source_tables.py
python -B scripts\build_ambp_artifacts.py
python -B scripts\build_openspec_spec.py
$env:PYTHONPATH="C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
python -B scripts\verify_ambp.py --root . --out evidence\loop\r5\verify-raw.json
python -B scripts\check_ambp_parity.py
python -B scripts\test_mutations.py --root . --out evidence\loop\r5\destructive-gap-tests.json
python -B scripts\test_product_mutations.py --root . --out evidence\loop\r5\product-mutations.json
python -B scripts\verify_claims.py
python -B scripts\verify_rights.py
python -B scripts\secret_scan.py --root . --out evidence\loop\r5\secret-scan.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```
