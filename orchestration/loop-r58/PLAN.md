# PLAN — APGGE R58 Full-Stack Audit & Remedy LOOP

Method: **JIT orchestration + HARNESS + LOOP + 動態 DAG + 多子代理並行協作**.
Main is the single canonical writer; child lanes are read-only on product and
canonical files and write only disjoint `workstreams/loop-r58/` reports.

## Baseline

- APGGE tag: `v0.3.0` / `d815803fbdefef80da62ef976fc018e65bd138a2`;
  audited workspace snapshot HEAD: `6e95cea194d5adf42d628130492b393a8da7964d`;
  exact hashes and pre-existing dirty state in
  `evidence/loop/r58/baseline/SUBJECT-SNAPSHOT.json`.
- Prior audit/remediation: R5 AMBP + R6 overlay, 106/106 R6 structural checks,
  `v0.3.0` OSV/REUSE receipts; remaining Owner/external gates explicit.
- Control/research: AES `1.0.0` / AMBP `2026.12.23-r14` from the workspace
  source checkout; CKRS `0.7.0` workspace plugin-dist (tree
  `4da41ade1fded274b1a0486b0e331278256cd9f3d360d1b74e11ca7688faed39`).

## Stages

| Stage | Tasks | Purpose | Exit gate |
|---|---|---|---|
| R58-0 | R58-00..02 | Mount/read back tools, freeze baseline, write scope/registry, initialize CKRS brief + JIT DAG | version/doctor receipts + brief + jit state |
| R58-1 | R58-03 | Launch A1-A5 concurrently; each writes only its assigned report | five lane reports present |
| R58-2 | R58-04..05 | Consolidate current state, gaps, contradictions, external cross-comparison, risk and decision matrix | main analysis artifacts |
| R58-3 | R58-06 | Run non-mutating current-product verification and collect observed results | baseline test/verifier evidence |
| R58-4 | R58-07 | Author executable global remedy: target architecture, work packages, milestones, acceptance, governance, rollback and Owner decisions | full R58 solution |
| R58-5 | R58-08 | Independent red-team review; Main resolves findings or records residual blockers | review verdict + disposition |
| R58-6 | R58-09..10 | Final CKRS audit/manifest, R58 delivery manifest, task/DAG closure and final report | audit pass or explicit gaps + manifest verify |

## Dynamic JIT / HARNESS / LOOP mapping

The research DAG is owned by CKRS `O0..O8` under
`evidence/loop/r58/ckrs-run/jit-state.json`. A coverage gap from `O4` creates
`O1b/O3b`; high-risk or decision-flipping claims trigger `O6`; the final
canonical report is checked by `report-audit` before `O8`.

The R58 implementation DAG is `orchestration/loop-r58/DAG.tsv`. A failed gate
within a stage reopens that task without adding a second scheduler.

## Scope boundaries

- This session does not publish a new APGGE version and does not alter product
  code or prior canonical evidence.
- It produces a review verdict, verified gap ledger, and a complete executable
  remedy. Any product implementation begins under a separate explicitly
  authorized implementation grant/version.
- External blind human review, external Benchmark C custody, authentic AES
  Mission acceptance/gate, and legal/store decisions remain external unless
  independently supplied.
