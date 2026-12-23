# Evidence — APGGE LOOP R3

All files in this directory are local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`
research evidence. They are not a formal AES Mission receipt, host attestation,
target-GPU benchmark or legal/rights qualification.

| Group | Files |
|---|---|
| Toolchain readback | `aes-version.json`, `aes-doctor.json`, `aes-doctor-default.json`, `aes-doctor-ckrs07-mismatch.json`, `ckrs-version.json`, `ckrs-plugins.json`, `ckrs/` |
| Fresh local gates | `build.txt`, `unit.txt`, `e2e.txt`, `verify-raw.json`, `destructive-gap-tests.json`, `product-mutations.json`, `verify-claims.txt`, `verify-rights.txt`, `secret-scan.json`, `local-gates-summary.json` |
| Fresh E2E artifacts | `qa/qa-report.json`, `qa/screenshots/` |
| RCA experiments | `rebuild-parity-check.json`, `mutation-concurrency-red.json` |
| Source lock | `source-hashes.json` |
| Publication | report manifest and `../../github/r3-remote-readback.json` after push |

The `rebuild-parity-check.json` isolated temp-copy experiment is red evidence
that the documented generator regresses the R2 canonical 60-row tool table.
The `mutation-concurrency-red.json` record is red evidence of a repo-local
temporary-directory race when both mutation suites run concurrently.
