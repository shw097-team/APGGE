# APGGE LOOP R4 — Results

## Mission control

- Mission: `APGGE-LOOP-R4-AMBP-UPGRADE`.
- Owner: `user`; sole canonical writer: `Main`.
- Design lanes A1/A2/A3 wrote only `workstreams/loop-r4/A1..A3`.
- JIT: AES/CKRS/Blueprint Compiler/provenance/verifier/mutation invoked;
  external provider install, physical GPU and formal AES Mission remain
  explicit HOLD/blocked obligations, not removed scope.

## AMBP R4 result

- Revision: `2026.12.23-r4-apgge-ambp`.
- Requirements: 43 (original 35 + REQ-APGGE-036..043).
- Exact cases: 165, all `NOT_RUN`.
- R3 obligations: 28 (`AC-R3-F01..F28`).
- Stage rows: 7 (`M0..M5` + `FINAL`), all full-scope required and no partial-scope claim.
- Hard Gates: 15 reinforced; Work Packages: 26; PG rows: 60 with triage rule.
- Toolchain rows: 60; workflows: 19; risks: 25; receipt contracts: 6; TRC rows: 12.
- Compiled bundle digest: `21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882`.
- Bundle base_ref: `dbaaca94bb25715f06743ec4b27a254375dc3eab26deb426e9d367610dedc5f0`.
- Promotion: `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION` for the AMBP contract only.

## Verification

- Generator parity: `GENERATOR_PARITY_PASS`, 26 generated files, 0 changed.
- `pa_ases compile` / `bundle-info`: exit 0.
- `verify_ambp.py`: 1,687/1,687 `STRUCTURAL_PASS_ONLY`, 0 errors,
  `can_accept_mission=false`.
- Structural mutations: 70/70 rejected with expected reason.
- Product mutations: 5/5 rejected with expected reason.
- Concurrent mutation isolation: both suites pass in parallel.
- Build PASS; 26 unit tests; 68 E2E assertions / 9 screenshots / 3 `won` /
  0 page or console errors.
- Claims `PASS_LOCAL`; rights local pass with Owner-license HOLD; secret scan
  CLEAN with deny-file; missing deny-file returns exit 2 `DENY_FILE_UNAVAILABLE`.

## Promotion boundary

R4 makes the complete AMBP contract main and executable for construction. It
does not claim game product acceptance, A/B/C completion, target-GPU/visual
acceptance, rights qualification, host attestation or AES Mission acceptance,
and does not move `v0.1.0` / `v0.1.1` tags.

## Publication

Initial R4 code/doc/evidence commit is prepared on `main`; remote readback and
evidence-only follow-up commit will be recorded in
`evidence/github/r4-remote-readback.json`.
