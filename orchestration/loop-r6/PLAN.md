# PLAN — APGGE R6 Full-Stack Audit & Remediation LOOP

Method: JIT orchestration + HARNESS + LOOP + dynamic DAG.

## Dynamic DAG stages

| Stage | Tasks | Purpose | Exit gate |
|---|---|---|---|
| R6-0 | R6-00, R6-01 | Mount AES, capture R5 baseline, launch A1-A4 adversarial lanes | baseline receipts + 4 lane reports |
| R6-1 | R6-02 | Consolidate findings, RCA, source-reverse, coverage/drift and downgrade audit | findings register with evidence + severity |
| R6-2 | R6-03, R6-04 | Determinism/scanner hardening and real 60-PG runtime consumption for Material/Production | RED->GREEN unit tests + generated evidence |
| R6-3 | R6-05, R6-06 | Oracle/golden provenance hardening and Benchmark A/B/C truth/coverage remediation | pre-change freeze commit + rerun evidence |
| R6-4 | R6-07, R6-08 | Governance/claims/CI/rights corrections; R6 review, acceptance and remediation reports | verifier/claims/mutations/regression green; external gates explicit |
| R6-5 | R6-09, R6-10 | Full regression, version bump, package, manifest, secret scan, commit/push, remote readback | clean tree + remote SHA/CI readback |

Stages are sequencing only. They never reduce the final mandatory union. If a
local gap is found in a later stage, Main reopens the owning task and appends a
plan revision rather than marking the loop complete.

## Evidence boundary

Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`. External independent
blind visual review, formal AES FSAR/Mission acceptance, J5/host attestation and
external legal certification cannot be manufactured locally; they remain explicit
external gates and are never claimed as passed.
