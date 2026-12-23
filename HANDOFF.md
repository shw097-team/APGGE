# HANDOFF — APGGE 0.2.0 / AMBP R5 to a Fresh Session

## Start here

1. Open `C:\Projects\Agent_Workspace\APGGE_Workspace`.
2. Read `README.md`, `AGENTS.md`, `CLOSEOUT.md`, `AMBP/README.md`, `AMBP/MASTER-BLUEPRINT.md`, `AMBP/r5/SELF-CHECK-REPORT.md`, `orchestration/loop-r5/RESULTS.md`, `docs/R5-IMPLEMENTATION-REPORT.md`.
3. Check repo/release state:

```powershell
git status --short --branch
git log --oneline --decorate -8
git tag -n
git remote -v
```

4. Read release readback: `evidence/release/v0.2.0/readback.json`, `github-release.json`, `package-receipt.json`, and `evidence/loop/r5/remote-readback.json`.

## Current truth

- Product: **APGGE 0.2.0**, `MAIN_PRIMARY_RELEASED_V0_2_0`; current release tag `v0.2.0`.
- Canonical branch: `main`; remote: `https://github.com/shw097-team/APGGE`.
- Previous immutable releases: `v0.1.0`, `v0.1.1` (never move/delete/overwrite).
- AMBP revision: `2026.12.23-r5-apgge-ambp`; promotion `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`; R5 bundle digest `cd6e599615315e72ef9937130ca94eea56b590104327ea963db0cd3da4d040fd`; R4 archive `AMBP/r4/` (`ARCHIVE-MANIFEST.json`).
- Owner-authorized release: `AMBP/r5/OWNER-AUTHORITY-RELEASE-v0.2.0.md`.
- 57 requirements / 207 exact cases all `PASS_LOCAL`; 28 closure obligations `CLOSED_LOCAL`; 60/60 PG consumed; Benchmarks A/B/C implemented; frozen target/golden/GPU oracle 48/48; 38 unit tests; 68 Chrome E2E assertions; verify_ambp 1986/1986; structural mutations 85/85; product mutations 7/7.

## Main entry points

| Area | Paths |
|---|---|
| Playable build | `index.html`, `breakwater.html`, `windforge.html`, `holdout.html`, `sealed-holdout.html`, `dist/` |
| Source | `src/engine/` (incl. `pg-runtime.ts`, `pg-kit.ts`, `assets.ts`), `src/games/` (breakwater/windforge/holdout/sealed), `src/ui/` |
| Benchmarks | `benches/windforge-godot/` (B), `benchmarks/sealed-holdout/` + `src/games/sealed/` (C), `breakwater.html` (A) |
| Assets/rights | `assets/generated/`, `public/assets/generated/`, `ASSET-MANIFEST.json`, `LICENSE`, `docs/RIGHTS.md`, `sbom.json`, `THIRD_PARTY_NOTICES.md` |
| AMBP R5 | `AMBP/acceptance/`, `AMBP/r5/`, `AMBP/bundle/`, `AMBP/MASTER-BLUEPRINT.md`, `AMBP/sources.json` |
| Evidence | `evidence/loop/r5/` (benchmarks, pg-consumption, procedural-assets, gpu-profile, visual-oracle, golden-art, rights, closure, mutations, verify-raw), `evidence/loop/r5/{baseline,history}/`, `evidence/release/v0.2.0/` |
| Control pack | `orchestration/loop-r5/`, `workstreams/loop-r5/` (non-canonical audit provenance) |
| Release assets | `deliverables/apgge-0.2.0-{web,source,evidence}.zip`, `deliverables/SHA256SUMS.txt`; historical `apgge-0.1.*` preserved |
| Docs | `README.md`, `AGENTS.md`, `RELEASE-v0.2.0.md`, `docs/releases/v0.2.0.md`, `docs/reproduction.md`, `docs/R5-IMPLEMENTATION-REPORT.md` |

## Reproduce / verify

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
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```

Expected: `STRUCTURAL_PASS_ONLY` 1986/1986, 85/85 + 7/7 mutation rejections, 38 tests, 68 E2E assertions, claims PASS_LOCAL, rights PASS_LOCAL_STRUCTURAL_NOT_LEGAL_CERT, secret scan CLEAN, manifest verify 0 errors. GitHub Actions workflow `.github/workflows/validate.yml` runs the same gates on Ubuntu with canonical LF hashing.

## What remains for a future session

No core APGGE R5 implementation gap remains in the local scope. The following are explicitly **OPTIONAL_NONBLOCKING** Owner/external todos (not HOLD, not blockers; never report as PASS):
- External independent evaluation / third-party audit.
- J5 / host signature / host attestation.
- OSS license legal opinion (local MIT code/assets + SBOM rights register already complete).
- GitHub ruleset / branch protection / required-check administration.
- Store submission / store review (no Steam AppID claimed).
- Online OSV vulnerability lookup (re-run when network/DNS permits; local static audit passed).

If a future session performs any core change, repeat the full local gates, update AMBP/evidence with fresh digests, bump to a **new** version/tag (`v0.2.1` or later, never rewrite `v0.2.0`), package new deliverables, create a new GitHub Release, and record remote readback under `evidence/release/<version>/`.

## Boundaries and authority

- Single Owner: user; single canonical writer: Main; child lanes write disjoint scopes only.
- AES 0.11.0 / AMBP 2026.12.22-r12 sole control plane; CKRS 0.6.0 explicit (0.7.0 drift recorded, not consumed); Compiler 5.0 skill contract + local `pa-ases 0.1.0` runtime; FDE 4.0 skill contract.
- Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `formal_qualification=false`, `host_authenticity_verified=false`, `can_accept_mission=false`.
- Credentials: only process memory/environment from `C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt`; never in repo, argv, logs or manifests.
- Never move/delete tags `v0.1.0`, `v0.1.1`, `v0.2.0` or their release assets; never rewrite historical `AMBP/r1..r4` archives.


## Release Readback Snapshot

- APGGE 0.2.0 GitHub Release id `494537493` — https://github.com/shw097-team/APGGE/releases/tag/v0.2.0; tag `v0.2.0` targets release commit `d983a8afeb014d09f32650c70a0dd092e98e3d98`.
- All four release assets match local SHA-256 (`evidence/release/v0.2.0/assets-readback.json`); CI runs on main `51330471841` and tag `51330478320` both completed `success`.
- `main` advanced after the tag with post-release readback/closeout evidence only; the tag and release assets remain immutable.
- Full readback: `evidence/release/v0.2.0/readback.json`; release promotion: `AMBP/r5/RELEASE-PROMOTION-v0.2.0.json`.
