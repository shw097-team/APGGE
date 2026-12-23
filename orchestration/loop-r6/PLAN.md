# PLAN — APGGE R6 Full-Stack Audit & Remediation LOOP

Method: JIT orchestration + HARNESS + LOOP + dynamic DAG, executed with mandatory **多子代理並行協作（parallel multi-subagent lanes A1–A4）**. The active GOAL-CARD objective and constraints explicitly require parallel subagents; Main launches the four lanes concurrently, each owns disjoint read-only audit output, and Main alone integrates and writes canonical product/evidence files.

## Dynamic DAG stages

| Stage | Tasks | Purpose | Exit gate |
|---|---|---|---|
| R6-0 | R6-00, R6-01 | Mount AES, capture R5 baseline, launch A1-A4 adversarial lanes in parallel (多子代理並行協作) | baseline receipts + 4 lane reports |
| R6-1 | R6-02 | Consolidate findings, RCA, source-reverse, coverage/drift and downgrade audit | findings register with evidence + severity |
| R6-2 | R6-03, R6-04 | Determinism/scanner hardening and real 60-PG runtime consumption for Material/Production | RED->GREEN unit tests + generated evidence |
| R6-3 | R6-05, R6-06 | Oracle/golden provenance hardening and Benchmark A/B/C truth/coverage remediation | pre-change freeze commit + rerun evidence |
| R6-4 | R6-07, R6-08 | Governance/claims/CI/rights corrections; R6 review, acceptance and remediation reports | verifier/claims/mutations/regression green; external gates explicit |
| R6-5 | R6-09, R6-10 | Full regression, version bump, package, manifest, secret scan, commit/push, remote readback | clean tree + remote SHA/CI readback |
| R6-6 | R6-11 | Post-release Linux CI failure RCA: canonical-LF EVIDENCE-INDEX digests; preserve v0.2.7 immutable; publish v0.2.8 and verify CI success on Windows checkout and Linux CI | v0.2.8 CI success + readback |

Stages are sequencing only. They never reduce the final mandatory union. If a
local gap is found in a later stage, Main reopens the owning task and appends a
plan revision rather than marking the loop complete.

## Evidence boundary

Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`. External independent
blind visual review, formal AES FSAR/Mission acceptance, J5/host attestation and
external legal certification cannot be manufactured locally; they remain explicit
external gates and are never claimed as passed.

## Parallel subagent lane evidence

`multi_agent_v1__spawn_agent` launched A1 (product/runtime), A2 (toolchain/governance), A3 (acceptance/oracle) and A4 (source drift) concurrently before consolidation. Their disjoint outputs are:

- `workstreams/loop-r6/A1-product-runtime-audit.md`
- `workstreams/loop-r6/A2-toolchain-governance-audit.md`
- `workstreams/loop-r6/A3-acceptance-oracle-audit.md`
- `workstreams/loop-r6/A4-source-drift-audit.md`
- `workstreams/loop-r6/CONSOLIDATED.md` (Main integration)

## Revision R6-6 (v0.2.8)

The pushed `v0.2.7` tag/release is preserved unchanged, but its Linux CI failed
because `EVIDENCE-INDEX.tsv` recorded SHA-256/byte lengths of CRLF working-tree
bytes while the Linux checkout contains LF blobs. `scripts/build_r6_gate_union_index.py`
and `scripts/verify_r6.py` now hash canonical LF bytes; the index was rebuilt
and `v0.2.8` is the replacement release. The failure and remediation are
recorded in `AMBP/r6/FINDINGS.tsv` and `AMBP/r6/R6-AUDIT-RCA.md`.
