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
- Local commit: `6b50c28` (plus follow-up hold record).
- Remote push/readback: `HOLD_PUSH_APPROVAL`; see `RESIDUAL-HOLDS.md` H-R2-16.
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
