# AMBP R2 — Self-Check Report

> Claim ceiling: `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
> `host_authenticity_verified=false`; `can_accept_mission=false`.

## Structural and regression totals

- AMBP verifier: **1,252/1,252 checks passed**, 0 errors,
  verdict `STRUCTURAL_PASS_ONLY`.
- Structural mutation suite: **49/49 rejected** with expected reason,
  0 unexpected pass, 0 reason mismatch.
- Product mutation suite: **5/5 rejected** with expected unit-test failure,
  0 unexpected pass, 0 reason mismatch.
- Product build: exit 0.
- Unit tests: 5 files / **26 tests passed**.
- Chrome E2E: **68 assertions**, 9 screenshots, three `won` states,
  0 page errors, 0 console errors.
- Claims lint: `PASS_LOCAL`, 0 errors.
- Rights/SBOM lint: local structural pass with Owner license HOLD.
- Secret scan: CLEAN, 0 findings.
- Local commits: `6b50c28`, `39f1c8b`, `b033261`, `20e266a`, `a8e9d66`
  (plus post-release evidence commit).
- Remote push/readback: commit `b0332615c70e3237594d3b728f04d9a242dc4e71`
  pushed to `shw097-team/APGGE` `main`; GitHub API readback verdict
  `REMOTE_MATCH`, 280 remote blobs, bundle byte/digest match, manifest
  byte/digest match, master byte match; evidence
  `evidence/github/r2-remote-readback.json`. A later evidence-only commit may
  advance `main` without changing the verified commit.
- Remote CI finding: Actions run `51208593020` failed on `b033261` because
  product-layer mutation ran before `npm ci`; fixed in `20e266a`, and follow-up
  CI run `51213577303` succeeded.
- Release promotion `v0.1.1`: release commit
  `a8e9d66a5d93d67010e3dcc06700b3a24e74218e`, GitHub Release ID `493839990`;
  main CI `51215958178` success; tag CI `51215997687` success on attempt 2
  after initial SwiftShader timing flake; all four release assets match local
  SHA-256 in `evidence/release/v0.1.1/readback.json`.
- Bundle digest unchanged from frozen AMBP r1:
  `dbaaca94bb25715f06743ec4b27a254375dc3eab26deb426e9d367610dedc5f0`.

## Status projections

- `requirements-status.tsv`: 35 rows — 6 `PASS_LOCAL`, 19 `PARTIAL`,
  10 `FAIL`.
- `hard-gates-status.tsv`: 15 rows — no formal PASS; open/partial/fail/not
  verified as recorded.
- `pg-status.tsv`: 60 rows — all `NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY`.

## Explicit non-claims

This report does not claim full-scope AMBP acceptance, 60 consumed PG
capabilities, Benchmark B/C satisfaction, frozen Target/Golden art, blind
visual acceptance, target-GPU 60 FPS, Owner license approval, formal rights/OSV,
external provider qualification, J5/host attestation, or AES Mission Gate.
Those items remain in `RESIDUAL-HOLDS.md`.
