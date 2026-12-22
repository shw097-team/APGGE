# AMBP r1 — Feasibility, Automation and Governance Audit

## 1. Feasibility Verdict

The AMBP is executable as a construction baseline because every mandatory
obligation has a named owner role, Work Package, acceptance case, Hard Gate,
evidence requirement and fail-closed degradation. The technical unknowns are
explicitly assigned to WP00–WP23; none is silently waived.

## 2. Single Owner / Single Main

- One Owner: the user; public release/rights/budget/scope remain Owner-only.
- One Main canonical writer: `orchestration/goal-card.json` and
  `lane-matrix.json`; worker lanes own disjoint files only.
- Maker/reviewer/publisher/controller are separated in RACI; reviewer cannot
  self-sign, publisher cannot bypass Owner release, and Main cannot manufacture
  formal AES Mission acceptance.
- AES 0.11.0/r12 remains the only engineering control plane; APGGE adds no
  scheduler, daemon, task store or mission state machine.

## 3. JIT / HARNESS / LOOP / Dynamic DAG

- AES r12 validated the GoalCard + ExecPlan projection: 19 tasks T00–T18,
  topological order returned, zero warnings, disjoint write scopes.
- APGGE-WP DAG has 26 nodes, no cycle/orphan/dangling dependency and is
  duplicated transparently into `AMBP/bundle/dag.tsv`.
- JIT decisions enumerate control-plane, contract validation, Git/GitHub and
  deferred graphics/game capabilities; untriggered capabilities are not
  counted as installed or qualified.
- LOOP and EDL contracts preserve red evidence, isolate patch, require
  same-Oracle green/regression, reconcile `UNKNOWN`, and allow one retry only
  after `NOT_APPLIED`.
- Checkpoints preserve goal/plan revision, write scope, effect ids, provider
  locks, seed/cache, oracle and evidence roots. Resume requires fresh
  validation; no second scheduler is created.

## 4. Unattended Operation

Automation can run without a human button for deterministic validation,
manifest building, secret scanning and future tool probes once authorized.
It stops and writes an explicit `HOLD/BLOCKED` with remaining cases on:

- missing credential/rights/owner decision;
- stale/mismatched revision, grant or effect;
- missing tool qualification or model calibration;
- proof of target GPU/visual gate failure;
- exhausted budget/time/attempt or repeated root cause beyond two strategies.

No infinite retry, guessed PASS, manual-only hidden dependency or unverified
tool installation is permitted.

Verification evidence:

- Baseline `verify_ambp.py`: 1,154/1,154 checks passed, zero errors.
- Mutation `test_mutations.py`: positive baseline passed; 42/42 mutations
  rejected with expected reason; `unexpected_pass=[]`;
  `reason_mismatch=[]`.

## 5. Governance-Weight Check

Controls are reused from AES/native Codex. APGGE adds only domain contracts,
matrices, recipes and evidence references. Non-essential platform features
(SaaS, multiplayer backend, commercial storefront, extra models/runtimes) are
explicit non-goals and do not block the initial playable demo. True blockers
are limited to affected scope: rights/visual/GPU/AES-Mission evidence cannot
be waived, but unaffected lanes can continue.
