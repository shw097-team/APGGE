# AMBP r1 — Red → Repair → Regression Report

## Observed Repairs

1. **Control-plane baseline**: Owner selected AES 0.11.0 / AMBP 2026.12.22-r12.
   The on-disk GoalCard and ExecPlan projection were validated by AES r12
   (`ok=true`, 19 tasks, 0 warnings); the AMBP was recompiled on that baseline.
2. **Compiler contract drift**: documented that Blueprint Compiler 0.5.0 is a
   skill contract while local `pa-ases 0.1.0` compiled the bundle and emits a
   declared `discovery.json`; no manual digest edit was performed.
3. **AES/CKRS binding**: doctor readback recorded `0.7.0 vs 0.6.0` mismatch as a
   scoped WP00 hold instead of hiding it or claiming automatic compatibility.
4. **Coverage repair**: separated 60 PG from legacy 60 Q and 15 HG; mapped all
   three tables explicitly.
5. **Governance verification**: added fail-closed validator and destructive
   mutation suite; local structural verification and all mutation results are
   in `../evidence/loop/` and `DESTRUCTIVE-GAP-TESTS.json`.

## Actual Red → Repair → Green Rounds

### Round 1: Requirement serialization and task dependency

- Red: verifier failed on all 35 requirement rows because Python lists were
  serialized as `"['I01', ...]"` instead of CSV list text, and `gates/wps`
  keys did not match TSV headers. Top-level `DAG.tsv` also referenced an
  external stage label `S1` as if it were a task.
- RCA: generator field-key mismatch plus non-task dependency notation.
- Repair: serialize list cells with comma join and map keys explicitly; map
  T15 dependency to `T13,T07` (the completed review artifact producer).
- Recompile: final bundle digest became
  `dbaaca94bb25715f06743ec4b27a254375dc3eab26deb426e9d367610dedc5f0`.
- Regression: verifier reached 1,154/1,154 PASS; all 42 mutations then ran.

### Round 2: Mutation oracle precision

- Red: mutation run had `unexpected_pass=["M18"]` (removing one historical
  tool row still left 304 ≥ 300) and reason mismatches M17/M30/M31/M32.
- RCA: historical count used a floor instead of the locked 305-row source
  denominator; M17 did not assert the PG group case itself; M30 did not create
  a duplicate MAIN lane ID; placeholder marker case was normalized differently;
  M32 replaced only the first boundary-token occurrence.
- Repair: require exact 305 historical rows and exact PG group cases; mutate
  duplicate MAIN ID; normalize placeholder error key; replace all boundary
  token occurrences in the false-acceptance mutation.
- Regression: verifier 1,154/1,154 PASS; mutation suite 42/42 rejected with
  expected reason, `unexpected_pass=[]`, `reason_mismatch=[]`.

### Round 3: Linux GitHub Actions portability

- Red: GitHub Actions run 51116648109 checked out the exact commit on Ubuntu
  and failed the verify step on all three source files; the job log showed
  `/source\\...` Windows separators embedded in
  `evidence/source/source-inventory.json`, so the Linux runner treated the
  backslash as part of a filename.
- RCA: the initial PowerShell-created source inventory used platform-native
  path separators instead of canonical POSIX relative paths.
- Repair: added `scripts/build_source_inventory.py`, regenerated the inventory
  with forward-slash relative paths (`source/<file>`), and added the generator
  to the reproduction guide.
- Regression: rebuilt AMBP artifacts and reran verifier (1,154/1,154 PASS),
  42/42 mutation rejection, secret scan clean, manifest verified. Remote CI
  revalidation is performed after the fixing commit is pushed.

## Regression Rule

The same verifier and exact-set oracle are run before/after any repair.
Failure is retained as `FAIL_CLOSED`; no threshold is lowered. Final counts
and any remaining reason mismatch are recorded in `SELF-CHECK-REPORT.md`.
