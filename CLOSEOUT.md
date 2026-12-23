# CLOSEOUT — APGGE 0.2.0 / AMBP R5 Full-Scope Local Implementation Release

Date: 2026-12-23  
Repository: `https://github.com/shw097-team/APGGE`  
Workspace: `C:\Projects\Agent_Workspace\APGGE_Workspace`  
Product release: **APGGE 0.2.0** — `MAIN_PRIMARY_RELEASED_V0_2_0`  
Release tag: `v0.2.0`  
AMBP revision: `2026.12.23-r5-apgge-ambp`  
Bundle digest: `cd6e599615315e72ef9937130ca94eea56b590104327ea963db0cd3da4d040fd`  
Previous immutable releases: `v0.1.0` (`MAIN_PRIMARY_RELEASED_V0_1_0`), `v0.1.1` (`MAIN_PRIMARY_RELEASED_V0_1_1`)

## 1. Session result

This session integrated the APGGE RCA research, both APGGE × AES assessment/acceptance reports and the APGGE × AES blueprint; upgraded the AMBP from R4 to R5; implemented and locally evidenced every core gap in the reports; and released APGGE **0.2.0** on `main` as a new version while leaving `v0.1.0` and `v0.1.1` untouched.

- **60/60 PG capabilities** are runtime consumed (`src/engine/pg-runtime.ts`, `pg-kit.ts`, 40 runtime scene objects per game).
- **Generated GLB pipeline**: 12 deterministic stdlib GLBs + 1 Blender 5.3.1 headless bmesh hero GLB, imported at runtime (`src/engine/assets.ts`, `assets/generated/`, `public/assets/generated/`).
- **Four playable web games**: Breakwater Protocol (Benchmark A), Windforge: Ember Line (extra), Signal Vault (extra), Tideglass Foundry (Benchmark C revealed sealed holdout, `sealed-holdout.html`).
- **Benchmark B**: Godot 4.8 legacy-profile Windforge remake under `benches/windforge-godot/` (10/10 headless checks).
- **Oracle**: pre-implementation frozen target (`docs/R5-ART-TARGET.md`, `evidence/oracle-freeze.json`), separate golden captures (`evidence/loop/r5/golden-art/`), hardware GPU profile GTX 1080 ANGLE/D3D11, 48/48 local visual-oracle checks.
- **Rights/SBOM/CI**: MIT repository code/assets (`LICENSE`, `docs/RIGHTS.md`), 95 npm packages with known licenses, 13 generated GLBs exact-set, no imported third-party assets, claims/rights/secret-scan/CI integrity receipts.
- **AMBP R5**: 57 requirements, 207 exact cases (`PASS_LOCAL`), 28 R3→R5 closure obligations (`CLOSED_LOCAL`), 7 non-shrinking stages, 63 tool rows, 19 TRC rows, 7 receipt contracts, 6 optional external items (`OPTIONAL_NONBLOCKING`).

## 2. Promotion and evidence verification (candidate → main)

- The R5 implementation and evidence are merged on canonical `main`; no reviewed R5 deliverable remains in a candidate/discard directory.
- `workstreams/loop-r5/` remains non-canonical audit provenance by design; `evidence/loop/legacy/implementation-r0/` holds archived initial planning files explicitly marked historical; `evidence/loop/r5/history/` holds intermediate logs; `evidence/loop/r5/baseline/` holds pre-R5 baseline verification.
- Local gates: `verify_ambp.py` **1986/1986** checks `STRUCTURAL_PASS_ONLY`, errors 0; generator parity PASS; structural mutations **85/85** rejected; product mutations **7/7** rejected; unit tests **38 passed**; Chrome E2E **68 assertions / 9 screenshots** pass; visual oracle **48/48**; claims `PASS_LOCAL`; rights `PASS_LOCAL_STRUCTURAL_NOT_LEGAL_CERT`; secret scan `CLEAN`; delivery manifest verify PASS.
- **CI drift fix**: GitHub Actions failure on the earlier R5 commits was caused by Windows CRLF vs Linux LF hashing for `AMBP/r4/ARCHIVE-MANIFEST.json` and `AMBP/r5/SELF-CHECK-REPORT.md`. R5+ now uses canonical `text_lf_binary_raw` hashing for those digests; Linux LF simulation passes 1986/1986 and the workflow validates committed manifest + parity on Ubuntu.

## 3. Release assets

- `deliverables/apgge-0.2.0-web.zip` — static playable build (dist including generated GLB assets)
- `deliverables/apgge-0.2.0-source.zip` — reproducible source, tests, scripts, AMBP R5 contract, benchmarks and docs
- `deliverables/apgge-0.2.0-evidence.zip` — R5 local evidence package
- `deliverables/SHA256SUMS.txt` — checksums for the three v0.2.0 assets
- Release readback/evidence: `evidence/release/v0.2.0/` (package receipt, GitHub Release readback, asset digests, CI run status)
- Historical `deliverables/apgge-0.1.0-*` and `deliverables/apgge-0.1.1-*` were preserved unchanged.

## 4. Hygiene actions performed in this closeout

- Moved pre-R5 baseline files out of `evidence/loop/r5-baseline/` into `evidence/loop/r5/baseline/` and removed the stray directory.
- Moved intermediate process logs (`benchmark-a-log.txt`, `capture-log.txt`, `benchmark-c-vitest.json`) and the failed-network partial OSV output into `evidence/loop/r5/history/`.
- Relocated sealed-holdout local simulated custodian key into `benchmarks/sealed-holdout/custodian/key.txt` and updated `scripts/build_sealed_holdout.py`.
- Archived root `IMPLEMENTATION-*` initial scaffolding into `evidence/loop/legacy/implementation-r0/` with a historical README; current R5 entry points are `GOAL.md`, `PLAN.md`, `task-list.tsv`, `DAG.tsv`, `AMBP/r5/`, `orchestration/loop-r5/`.
- Removed `__pycache__` caches; no credential/token exists in repository, logs, manifests or artifacts; canonical temp directories cleaned.
- Rewrote `README.md`, `AGENTS.md`, `docs/reproduction.md` for APGGE 0.2.0 / AMBP R5 (removed stale R2 3-prototype / NOT_CONSUMED contradictions and corrupted escape text).
- Rebuilt `dist/`, version-bumped `package.json`/`package-lock.json` to 0.2.0, generated v0.2.0 packages, rebuilt `DELIVERY-MANIFEST.json` (LF-normalized text hashes).

## 5. Boundary and remaining optional (nonblocking) work

All local receipts remain `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `formal_qualification=false`, `host_authenticity_verified=false`, `can_accept_mission=false`. No formal AES FSAR/Mission acceptance, external independent evaluation, J5/host signature or attestation, external legal certification or human-blind art acceptance is claimed.

Remaining optional nonblocking Owner/external items (not HOLD, not blockers, not claimed PASS; see `AMBP/acceptance/optional-external.tsv`):
1. External independent evaluation / third-party audit.
2. J5 / host signature / host attestation.
3. OSS license legal opinion (repository code/assets are MIT locally; legal review remains external).
4. GitHub ruleset / branch protection / required-check administration (current `main` remains unprotected by remote settings; local CI is fail-closed).
5. Store submission / store review (no Steam AppID or product release to store is claimed).
6. Online OSV vulnerability database lookup (local sandbox DNS unavailable; local SBOM/license audit passed; re-run online when network permitted).

Immutable: `v0.1.0`, `v0.1.1`, `v0.2.0` tags/releases/assets and archived R1–R4 AMBP data must never be moved or rewritten. A post-release evidence-only commit may advance `main` with readback/closeout without moving `v0.2.0`.


## 6. Final Release Readback (recorded after publication)

- Release commit / tag target: `d983a8afeb014d09f32650c70a0dd092e98e3d98`; tag `v0.2.0` pushed; prior tags untouched: `v0.1.0`=`f30c5e88d0d890b7a64473f34d7fb307e9aa2eb9`, `v0.1.1`=`e45e57017cf466e57a16accc90f693ff352003dd`.
- GitHub Release: id `494537493`, URL `https://github.com/shw097-team/APGGE/releases/tag/v0.2.0`, state draft=`False`, prerelease=`False`.
- Assets uploaded and SHA-256 matched local deliverables: `apgge-0.2.0-web.zip, apgge-0.2.0-source.zip, apgge-0.2.0-evidence.zip, SHA256SUMS.txt` (`all_assets_match=true`).
- GitHub Actions on release commit: main run `51330471841` success; tag run `51330478320` success.
- Readback: `evidence/release/v0.2.0/readback.json`, `assets-readback.json`, `github-release.json`, `package-receipt.json`; verdict `RELEASE_VERIFIED_REMOTE`.
- Branch protection remains `protected=false` — remote ruleset/branch-protection administration is recorded as `OPTIONAL_NONBLOCKING` external admin item, not HOLD/blocker, not claimed PASS.
- A post-release evidence/closeout commit may advance `main` with this readback without moving tag `v0.2.0` or release assets.
