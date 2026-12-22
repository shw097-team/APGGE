# APGGE 0.1.0 — MAIN_PRIMARY Public Release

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

- One launcher and three original playable games: Breakwater Protocol,
  Windforge: Ember Line, Signal Vault.
- Procedural Three.js/TypeScript engine with 12 CanvasTexture material
  families, 11 geometry builders, sky shader, Web Audio synthesis, HUD and
  deterministic gameplay state machines.
- 60 executable PG01–PG60 procedural recipes.
- Unit tests (24), Chrome/WebGL E2E (62 assertions), nine screenshot
  captures with programmatic visual metrics, save/load checks, negative
  payload checks and runtime metrics.
- Reproducible source/package archives, checksums, delivery manifest,
  secret-scan result, AMBP verifier/mutation receipts and implementation
  review report.

## Evidence and claim boundary

The promotion is based on local deterministic verification and GitHub Actions
CI (`success`). It is a product/version release decision by the Owner. It is
not an external J5/host attestation and does not claim target physical-GPU
60 FPS, external DeepSeek/Blender/Greenware qualification or Godot legacy
runtime execution. Those are recorded as explicit follow-ups in `HANDOFF.md`.
