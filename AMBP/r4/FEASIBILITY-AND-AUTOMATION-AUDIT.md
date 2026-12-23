# AMBP R4 — Feasibility and Automation Audit

## JIT / HARNESS / LOOP / DAG

- JIT routing is explicit in `orchestration/loop-r4/jit-routing.json`; invoked
  capabilities have evidence, while external providers/GPU/Mission are
  `NOT_TRIGGERED`/`BLOCKED` rather than silently removed.
- HARNESS requires Main as sole canonical writer and disjoint lane scopes.
- LOOP preserves red evidence, repairs, then reruns same Oracle/regression.
- Dynamic DAG is acyclic and every task has owner, write scope and expected
  result; stage completion cannot bypass final convergence.

## Unattended feasibility

Deterministic local checks can run unattended: source extraction, canonical
generation, parity check, compile, bundle-info, verifier, mutation suites,
claims/rights/secret scans and manifest verification.

External effects that cannot be automated without Owner/AES authority remain
explicitly blocked: paid provider installation/use, rights/legal decisions,
physical target GPU testing, protected GitHub settings changes, public product
release and formal AES Mission acceptance.

## Governance-weight guard

R4 does not add a new scheduler or task database. It adds exact tables and
deterministic scripts to the existing AMBP/verifier workflow, keeping a single
current pointer (`AMBP/README.md`, `AMBP/HANDOFF-R4.md`) and preserving
historical overlays as clearly historical.
