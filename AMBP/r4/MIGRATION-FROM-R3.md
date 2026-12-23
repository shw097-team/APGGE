# R3 → R4 AMBP Migration

## Direct Mapping

- Original 35 requirements and 122 baseline exact cases are preserved.
- Added `REQ-APGGE-036` through `REQ-APGGE-043`, yielding 43 requirements.
- Added `AC-REQ-036..043` (8), `AC-R3-F01..F28` (28) and
  `AC-STAGE-M0..M5/FINAL` (7), yielding 165 cases, all `NOT_RUN`.
- `AMBP/acceptance/r4-obligations.tsv` maps every R3-F01..F28 to
  requirement(s), gate(s), WP(s), exact case and required evidence.
- `AMBP/acceptance/stage-convergence.tsv` encodes M0–M5 and FINAL; every row
  has `full_scope_required=true` and `allowed_partial_scope_claim=false`.
- `AMBP/acceptance/r4-gate-reinforcement.tsv` binds all 15 Hard Gates to
  mandatory R4 cases and new requirements.
- `AMBP/acceptance/receipt-contract.tsv` defines compile, gate, readback,
  manifest, generator-parity and promotion receipt contracts.
- `AMBP/acceptance/trc-ledger.tsv` records 12 per-tool TRC rows.
- `AMBP/acceptance/pg-capabilities.tsv` keeps 60 PG IDs and adds
  `REQUIRED_TRIAGE_REQUIRED` plus the required/approved-N/A rule.
- `AMBP/acceptance/risk-register.tsv` adds CR21–CR25 for canonical truth,
  evidence binding, runtime claims, parallel/security isolation and
  stage-inflation prevention.
- Toolchain rows CTL-03/04/05/09/STD-04/WORK-01 are corrected to distinguish
  skill contract, local executable, observed drift, explicit CKRS binding and
  pending rights.

## Bundle Relationship

The previous R1 bundle digest is retained as `base_ref` in the R4 bundle:
`dbaaca94bb25715f06743ec4b27a254375dc3eab26deb426e9d367610dedc5f0`.
R4 does not rewrite R1/R2/R3 history; it compiles a new revision and records
its own digest. Product v0.1.1 and release tags remain unchanged.

## Promotion Boundary

R4 promotion is `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION` for the AMBP contract.
It is not a claim that A/B/C, target GPU, rights, calibrated visual review or
AES Mission Gate have passed. Those remain mandatory final-scope obligations.
