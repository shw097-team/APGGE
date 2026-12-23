# Orchestration Projections

- `goal-card.json`: on-disk GoalCard projection; required fields align with
  AES 0.11.0/r12 `validate_goal_card`.
- `aes-r12-plan.json`: AES r12-compatible ExecPlan projection; validated by
  `python -B -m aes plan validate` with topological order T00–T18.
- `plan-revision.json` / `plan-revision-r2.json`: human audit trail for plan
  revisions; r2 records Owner's switch to AES 0.11.0/r12.
- `lane-matrix.json`, `harness-contract.json`, `jit-routing.json`: APGGE
  planning projections. They are not AES state-database receipts and do not
  claim AES grant/lease activation.
- The five A1–A5 research agents were native host read-only lanes with
  disjoint `workstreams/` files; Main remained the sole canonical writer.
- `loop-r2/` is the second independent LOOP control pack (GoalCard, PLAN,
  task-list, DAG, JIT routing, HARNESS) with three fresh internal lanes
  A6/A7/A8 under `workstreams/loop-r2/`; it does not replace the earlier
  projections or create a second scheduler.
- `loop-r3/` is the post-v0.1.1 deep-RCA and full-scope solution research
  control pack with three fresh internal lanes A1/A2/A3 under
  `workstreams/loop-r3/`; its findings and remediation waves live in
  `AMBP/r3/` and `docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md`. Historical
  `loop-r2/` execution notes remain provenance and are not the current
  remediation plan.
- The only authoritative accept state would be an authentic AES r12 full-scope
  Mission receipt. No such receipt is created by these files or by the local
  structural verifier.

- `loop-r4/` is the current full-scope AMBP upgrade control pack. It records
  R4 requirements/stage convergence, verifier/mutation upgrade, compile and
  promotion evidence; A1/A2/A3 are read-only design lanes under
  `workstreams/loop-r4/`. Earlier packs are historical provenance.

