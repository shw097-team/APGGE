# HANDOFF — APGGE 0.1.0 + R2 Audit to a Fresh Session

## Start here

1. Open `C:\Projects\Agent_Workspace\APGGE_Workspace`.
2. Read `README.md`, `AMBP/r2/ACCEPTANCE-RECONCILIATION.md`,
   `AMBP/r2/RESIDUAL-HOLDS.md`, `docs/IMPLEMENTATION-REPORT.md` and
   `AMBP/r2/SELF-CHECK-REPORT.md`.
3. Check repository state:

```powershell
git fetch --all --tags
git status --short --branch
git log --oneline --decorate -8
```

Canonical branch: `main`; immutable release tag: `v0.1.0`; repository:
`https://github.com/shw097-team/APGGE`.

## Current truth

- APGGE 0.1.0 is a buildable, playable **Three.js reference slice** with three
  original web prototypes, not a full-scope AMBP implementation.
- Owner-authorized product release: `MAIN_PRIMARY_RELEASED_V0_1_0`, tag
  `v0.1.0`. This is not formal AES Mission acceptance, J5 or host attestation.
- Benchmark B (Godot legacy Windforge remake) and Benchmark C (externally
  sealed unseen holdout) are **not** satisfied by the two extra web prototypes.
- The 60 PG catalog is deterministic numeric calculators and is **not consumed**
  by game runtime; PG status remains `NOT_CONSUMED`.
- Owner license, formal rights/OSV/REUSE, frozen Target/Golden art, calibrated
  blind visual review, physical target-GPU 60 FPS, external provider
  qualification and AES FSAR/Mission Gate remain open holds.

## Reproduce / verify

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

Chrome path can be overridden with `CHROME_PATH`; local default is
`C:\Program Files\Google\Chrome\Application\chrome.exe`.

## Evidence map

| Item | Path |
|---|---|
| Playable prototypes | `index.html`, `breakwater.html`, `windforge.html`, `holdout.html` |
| Product source | `src/engine/`, `src/games/`, `src/ui/`, `src/main-menu.ts` |
| Unit tests | `tests/unit/` |
| Chrome E2E | `tests/qa/e2e.mjs` |
| QA report + screenshots | `evidence/implementation/` |
| R2 control pack | `orchestration/loop-r2/` |
| R2 independent lanes | `workstreams/loop-r2/A6..A8` |
| R2 reconciliation/status | `AMBP/r2/` |
| R2 raw evidence | `evidence/loop/r2/` |
| R2 SBOM/notices/assets | `sbom.json`, `THIRD_PARTY_NOTICES.md`, `ASSET-MANIFEST.json` |
| R2 GDD/art direction | `docs/GDD.md`, `docs/ART-DIRECTION.md` |
| Release/promotion record | `RELEASE-v0.1.0.md`, `evidence/release/v0.1.0/` |
| Final manifest | `DELIVERY-MANIFEST.json` |

## Authority and ownership

- Owner: user; single Main canonical writer for future sessions.
- Engineering control plane: AES 0.11.0 / AMBP 2026.12.22-r12.
- CKRS live binding verified with pinned 0.6.0; 0.7.0 is also present in cache
  but not selected/bound.
- Credentials are read into process memory/environment only; never commit,
  print, pass in argv, or include in logs/manifests.
- Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; no formal J5 or
  host attestation is claimed.

## Open holds

Read `AMBP/r2/RESIDUAL-HOLDS.md` before planning any follow-up. Do not relabel
open holds as PASS and do not move or overwrite tag `v0.1.0`.

Publication: after explicit Owner approval, commit `b033261` was pushed to
`shw097-team/APGGE` `main`; GitHub API readback returned `REMOTE_MATCH` with
280 remote blobs and matching bundle/manifest digests. A later evidence-only
commit may advance `main` without moving the verified commit.
