# APGGE 0.1.1 — MAIN_PRIMARY R2-Hardened Release

## Promotion decision

On 2026-12-23, the Owner authorized promoting the R2-hardened APGGE reference
slice from reviewed upgrade state to **MAIN_PRIMARY**, merging it on `main`,
publishing the versioned release, and uploading related test evidence.

| Field | Value |
|---|---|
| Release | `APGGE 0.1.1` |
| Promotion state | `MAIN_PRIMARY_RELEASED_V0_1_1` |
| Canonical branch | `main` |
| Release tag | `v0.1.1` |
| Previous immutable release | `v0.1.0` |
| Repository | `https://github.com/shw097-team/APGGE` |
| GitHub Release | `https://github.com/shw097-team/APGGE/releases/tag/v0.1.1` |
| Product package | `deliverables/apgge-0.1.1-web.zip` |
| Source package | `deliverables/apgge-0.1.1-source.zip` |
| Evidence package | `deliverables/apgge-0.1.1-evidence.zip` |
| Checksums | `deliverables/SHA256SUMS.txt` |

## Included product

- One launcher and three original playable web prototypes: Breakwater Protocol,
  Windforge: Ember Line (extra web prototype, not Benchmark B), Signal Vault
  (in-repo tactics prototype, not sealed Benchmark C).
- Procedural Three.js/TypeScript engine with 12 CanvasTexture material
  families, 10 reusable geometry builders, sky shader, Web Audio synthesis, HUD
  and deterministic gameplay state machines.
- 60 deterministic PG01–PG60 numeric recipe calculators (`NOT_CONSUMED`; not
  counted as delivered procedural capabilities).
- 26 unit tests, 68 Chrome/WebGL E2E assertions, 9 screenshots with proxy visual
  metrics, save/load and negative payload checks, real keyboard/HUD paths.
- R2 structural verifier, 49 structural mutations, 5 product-layer mutations,
  claims/rights checks, secret scan, SBOM/notices and manifest verification.

## R2 hardening in this release

- Fixed HUD Play Again/Restart event dispatch and added real UI E2E coverage.
- Added deep fail-closed Breakwater/Windforge save validation and negative tests.
- Preserved exact Breakwater collected-cell visuals across save/load.
- Fixed false Holdout capture feedback and Windforge empty-pulse VFX.
- Replaced game-world `Math.random()` with seeded RNG.
- Corrected claims/labels; removed Benchmark B/C and GPU 60 FPS overclaims.
- Added SBOM/notices, asset manifest, GDD, Art Direction, oracle NOT_FROZEN
  record, toolchain dispositions, truthful R2 status projections and hygiene
  history organization.
- Fixed CI ordering so `npm ci` precedes product-layer mutations on Linux.

## Evidence and claim boundary

The promotion is based on local deterministic verification and GitHub Actions
CI. It is a product release decision by the Owner for the web reference slice,
not full-scope AMBP acceptance, external J5/host attestation, target physical
GPU 60 FPS, blind visual acceptance, rights qualification or AES Mission Gate.
Open holds remain in `AMBP/r2/RESIDUAL-HOLDS.md`.

## R5 Post-Release Amendment (2026-12-23)

This release note describes the immutable v0.1.1 reference-slice release. Post-release main advanced to AMBP `2026.12.23-r5-apgge-ambp` with 60/60 PG runtime consumption, generated GLB assets, Benchmarks A/B/C, frozen visual/performance oracle, and R5 evidence under `evidence/loop/r5/`. The `v0.1.1` tag and assets are unchanged; local R5 results are `STRUCTURAL_PASS_ONLY` and external independent evaluation/J5/host signature are OPTIONAL_NONBLOCKING.
