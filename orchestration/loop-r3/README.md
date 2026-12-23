# APGGE LOOP R3 — Deep RCA & Full-Scope Solution Research

This directory is the additive control pack for the third independent
AES/CKRS review of APGGE 0.1.1. It does not replace AMBP r1, AMBP r2, the
published `v0.1.0` / `v0.1.1` releases, or their immutable evidence.

## Mission

Read the cross-session APGGE 0.1.0 / R2 HANDOFFs, integrate the two external
APGGE × AES assessment reports with the Owner blueprint, independently inspect
APGGE and AMBP, rerun local gates, and produce an evidence-led RCA plus a
full-scope remediation research report.

## Canonical writer and lanes

- Single Owner: `user`.
- Single Main canonical writer: `Main`.
- A1 writes only `workstreams/loop-r3/A1-product-runtime-rca.md`.
- A2 writes only `workstreams/loop-r3/A2-toolchain-governance-rca.md`.
- A3 writes only `workstreams/loop-r3/A3-acceptance-evidence-rca.md`.
- Main writes `orchestration/loop-r3/`, `AMBP/r3/`,
  `docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md`, `evidence/loop/r3/`, and final
  manifest/Git state.

## Outputs

| Output | Purpose |
|---|---|
| `GOAL-CARD.json` | Mission, authority stack, guards and verification contract |
| `PLAN.md` | JIT / HARNESS / LOOP / dynamic-DAG execution plan |
| `task-list.tsv` | Auditable task list |
| `DAG.tsv` | Acyclic dependency graph |
| `jit-routing.json` | Invoked, blocked and not-triggered capabilities |
| `harness-contract.json` | Writer and disjoint-lane enforcement |
| `RESULTS.md` | Integrated outcomes and evidence references |
| `../../docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md` | Main research report |
| `../../AMBP/r3/` | Machine-readable findings, remediation plan and residual holds |
| `../../evidence/loop/r3/` | Fresh local gate, CKRS, AES and report evidence |

## Claim boundary

All local receipts in this pack are `TEST_ENV_ONLY` /
`STRUCTURAL_PASS_ONLY`; `host_authenticity_verified=false`. Nothing here is a
formal AES Mission Gate acceptance, host attestation, target-GPU proof,
calibrated visual acceptance, legal rights opinion or authorization to move a
release tag.
