# APGGE 0.1.0 — MAIN_PRIMARY Public Release

> **Post-release R2 correction (current truth):** Tag `v0.1.0` remains immutable
> as the Owner-authorized product release of a **Three.js reference slice**.
> R2 audit found and corrected overclaims: the three games are original web
> prototypes, not AMBP Benchmark B/C; the 60 PG catalog is numeric calculators
> not consumed by runtime; Chrome E2E is local smoke evidence, not six-Oracle
> acceptance; license, SBOM/OSV, target-GPU performance and AES Mission Gate
> remain open. See `AMBP/r2/ACCEPTANCE-RECONCILIATION.md` and
> `AMBP/r2/RESIDUAL-HOLDS.md`.

## Promotion decision

On 2026-12-23, the Owner explicitly authorized using the repository credential
to promote **APGGE 0.1.0** from candidate/implementation artifact to
**MAIN_PRIMARY**, merge/publish it on `main`, and publish the related test
evidence.

| Field | Value |
|---|---|
| Release | `APGGE 0.1.0` |
| Promotion state | `MAIN_PRIMARY_RELEASED_V0_1_0` |
| Canonical branch | `main` |
| Release tag | `v0.1.0` |
| Tag target commit | `6d70f45c892d72658ed72e2dbb049a8a210abe96` |
| GitHub Release ID | `493736568` |
| GitHub Release | `https://github.com/shw097-team/APGGE/releases/tag/v0.1.0` |
| Product package | `deliverables/apgge-0.1.0-web.zip` |
| Source package | `deliverables/apgge-0.1.0-source.zip` |
| Evidence package | `deliverables/apgge-0.1.0-evidence.zip` |
| Checksums | `deliverables/SHA256SUMS.txt` |

The release notes and asset list are in `docs/releases/v0.1.0.md`.
The tag `v0.1.0` points to the tested release commit on `main`; a small
post-release evidence commit may follow on `main` without moving the tag.

## Included product

- One launcher and three original playable web prototypes: Breakwater Protocol,
  Windforge: Ember Line (not Benchmark B), Signal Vault (not sealed Benchmark C).
- Procedural Three.js/TypeScript engine with 12 CanvasTexture material
  families, 10 reusable geometry builders, sky shader, Web Audio synthesis, HUD and
  deterministic gameplay state machines.
- 60 deterministic PG01–PG60 numeric recipe calculators (NOT_CONSUMED; not
  counted as delivered procedural capabilities).
- Unit tests (26 at R2), Chrome/WebGL E2E (68 assertions at R2), nine screenshot
  captures with proxy visual metrics, save/load checks, negative payload checks
  and runtime metrics.
- Reproducible source/package archives, checksums, delivery manifest,
  secret-scan result, AMBP verifier/mutation receipts and implementation
  review report.

## Evidence and claim boundary

The promotion is based on local deterministic verification and GitHub Actions
CI (`success`). It is a product/version release decision by the Owner for the
web reference slice. It is not an external J5/host attestation and does not
claim target physical-GPU 60 FPS, full-scope AMBP acceptance, external
DeepSeek/Blender/Greenware qualification or Godot legacy runtime execution.
Those are recorded in `AMBP/r2/RESIDUAL-HOLDS.md` and `HANDOFF.md`.
