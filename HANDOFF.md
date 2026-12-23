# HANDOFF — APGGE 0.1.1 to a Fresh Session

## Start here

1. Open `C:\Projects\Agent_Workspace\APGGE_Workspace`.
2. Read `README.md`, `AGENTS.md`, `CLOSEOUT.md`,
   `AMBP/r2/ACCEPTANCE-RECONCILIATION.md`,
   `AMBP/r2/RESIDUAL-HOLDS.md`, `AMBP/r2/HYGIENE-AUDIT.md` and
   `docs/IMPLEMENTATION-REPORT.md`.
3. Check repository and release state:

```powershell
git fetch --all --tags
git status --short --branch
git log --oneline --decorate -10
git tag -n
```

Canonical branch: `main`; current release tag: `v0.1.1`; previous immutable
release: `v0.1.0`; repository: `https://github.com/shw097-team/APGGE`.
Current release commit: `a8e9d66a5d93d67010e3dcc06700b3a24e74218e`; GitHub
Release ID: `493839990`; release URL:
`https://github.com/shw097-team/APGGE/releases/tag/v0.1.1`.

## Current truth

- APGGE 0.1.1 is a buildable, playable **Three.js reference slice** with three
  original web prototypes, R2-hardened and Owner-promoted to
  `MAIN_PRIMARY_RELEASED_V0_1_1`.
- It is **not** full-scope AMBP acceptance, J5 or host attestation.
- Benchmark B (Godot legacy Windforge remake) and Benchmark C (externally
  sealed unseen holdout) remain **not satisfied** by the extra web prototypes.
- The 60 PG entries are deterministic numeric calculators and are **not
  consumed** by game runtime; status remains `NOT_CONSUMED`.
- Owner license, formal rights/OSV/REUSE, frozen Target/Golden art, calibrated
  blind visual review, physical target-GPU performance, external provider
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
| R2 independent audit lanes | `workstreams/loop-r2/A6..A8` |
| R2 reconciliation/status | `AMBP/r2/` |
| R2 raw evidence | `evidence/loop/r2/` |
| R2 intermediate log history | `evidence/loop/r2/history/` |
| Release evidence | `evidence/release/v0.1.1/` |
| Current packages | `deliverables/apgge-0.1.1-*.zip` |
| Previous immutable packages | `deliverables/apgge-0.1.0-*.zip` |
| Current release notes | `RELEASE-v0.1.1.md`, `docs/releases/v0.1.1.md` |
| Current GDD/art direction | `docs/GDD.md`, `docs/ART-DIRECTION.md` |
| SBOM/notices/assets | `sbom.json`, `THIRD_PARTY_NOTICES.md`, `ASSET-MANIFEST.json` |
| Final manifest | `DELIVERY-MANIFEST.json` |

## Authority and ownership

- Owner: user; single Main canonical writer for future sessions.
- Engineering control plane: AES 0.11.0 / AMBP 2026.12.22-r12.
- CKRS live binding verified with pinned 0.6.0; 0.7.0 is present in cache but
  not selected/bound.
- Blueprint Compiler 0.5.0 is a skill contract; local pa-ases 0.1.0 runtime
  drift is recorded and must not be mislabeled as 0.5.0 executable.
- Credentials are read into process memory/environment only; never commit,
  print, pass in argv, or include in logs/manifests.
- Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; no formal J5 or
  host attestation is claimed.
- CI status at release: main run `51215958178` success; tag run `51215997687`
  rerun attempt 2 success after initial SwiftShader timing flake. Tag `v0.1.1`
  is immutable; do not move it.
- Post-release `main` includes E2E timing stabilization (bounded
  `waitForFunction` instead of fixed millisecond waits) for SwiftShader
  reliability; the release tag/assets remain at release commit `a8e9d66`.

## Open holds and next actions

Read `AMBP/r2/RESIDUAL-HOLDS.md` before planning follow-up. Priority follow-ups
are Owner license selection, formal rights/OSV/REUSE, physical target-GPU
measurement, Benchmark B/C authorized work, 60 PG runtime consumption or frozen
N/A disposition, Target/Golden art freeze and calibrated blind review, external
provider qualification, and AES FSAR/Mission Gate.

Do not relabel open holds as PASS, do not move `v0.1.0` or `v0.1.1` tags, and
keep future temporary artifacts out of the canonical tree or in the matching
`history/` folder.

## Post-Release AMBP R4 Update

A new AMBP contract revision `2026.12.23-r4-apgge-ambp` is promoted as
`MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION` under Owner pre-authorization. The game
release remains the v0.1.1 reference slice; R4 does not mean full product
acceptance. Start from `AMBP/HANDOFF-R4.md`. No release tag or asset was moved.



## R5 Handoff — Current Entry (2026-12-23)

Start with `AMBP/HANDOFF-R5.md`, `AMBP/MASTER-BLUEPRINT.md`, `AMBP/README.md`, `orchestration/loop-r5/RESULTS.md` and `docs/R5-IMPLEMENTATION-REPORT.md`.

- Current AMBP revision: `2026.12.23-r5-apgge-ambp`; promotion `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`.
- Bundle digest: see `AMBP/bundle/bundle.json` and `evidence/loop/r5/bundle-info.txt`.
- 57 requirements, 207 exact cases (`PASS_LOCAL`), 28 R5 closure obligations (`CLOSED_LOCAL`), 7 stage rows (`PASS_LOCAL`), 63 tool rows, 19 TRC rows, 6 optional external items (`OPTIONAL_NONBLOCKING`).
- Implementation: 60/60 PG runtime (`src/engine/pg-runtime.ts`), generated GLB assets + runtime loader (`src/engine/assets.ts`), Benchmark A real-keyboard journey, Benchmark B Godot project, Benchmark C sealed holdout, hardware-GPU visual/performance oracle, rights/SBOM/CI/claims/secret-scan closure.
- No release tag or release asset was moved; v0.1.0/v0.1.1 remain immutable.
- External independent evaluation, J5/host signature, legal opinion, ruleset administration, store submission are optional nonblocking, not HOLDs.
