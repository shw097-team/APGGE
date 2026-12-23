# R58 Red-Team Review Disposition (Main)

R1's preserved review is `workstreams/loop-r58/R1-red-team-review.md` (verdict
`LIMITED` at its review snapshot). Main accepts the findings and records the
following dispositions. This file does not rewrite R1's history.

| R1 finding | Disposition | Main fix / reference |
|---|---|---|
| R1-F01 v0.3.0 tamper-resistance overclaim | FIXED | Final remedy now states R6 narrowed fraud paths but acceptance chain is not fully fail-closed; verifier gaps remain blockers in `R58-ACCEPTANCE-CONTRACT.json` and `deliverables/APGGE-R58-ART-PLAYABILITY-RCA.md` |
| R1-F02 GLB manifest 17,704 vs 13,868 not a blocking work item | FIXED | Severity raised to `BLOCKER` in `R58-GAP-LEDGER.tsv` G15; added M0/asset baseline fix and pinned-parser requirement in `R58-ACCEPTANCE-CONTRACT.json`, `R58-WORK-PACKAGES.tsv` WP01 |
| R1-F03 R6 provisional overlay cannot become current truth directly | FIXED | Replaced with three-stage truth migration: archive R5, quarantine provisional R6 records, derive current truth only from per-case raw artifacts + obligation matrix |
| R1-F04 M1 relative pairwise threshold can pass weak art | FIXED | M1 now requires absolute 5-axis rubric median >=4, no axis <3, zero critical defect, calibrated non-maker reviewers, COI/randomization; pairwise is diagnostic only |
| R1-F05 M2/M3A/M3B thresholds, palette-only B risk | FIXED | M2 requires 5/5 complete full journey and >=4/5 at 600-1200s plus anchored rubric; M3A reuses same game; M3B explicitly requires 3 zone arts, named actor families, NPR/PBR, animation/VFX/UI and prohibits palette-only/headless boot as art acceptance |
| R1-F06 external gates not operationally owned and timeline overclaims | FIXED | Added `R58-EXTERNAL-DEPENDENCY-REGISTER.tsv`; C and AES Mission are marked not in agent-controlled schedule; A/B local work is conditional |
| R1-F07 command interface is prospective, ownership/rollback missing | FIXED | Renamed to "待施工命令介面"; added `R58-WORK-PACKAGES.tsv` mapping WP→gate→owner→inputs→outputs→command→attempt→rollback |
| R1-F08 M0 gate missing from acceptance contract | FIXED | Added M0 gate with OD receipts, truth migration, asset baseline, provider/rights, reviewer/custodian responsibility, AES/CKRS identity |

## Accepted limitations (not turned into false PASS)

- External blind visual/semantic review, external golden anchor, external
  Benchmark C custody, authentic AES FSAR/Mission Gate remain OPEN.
- AES 1.0.0/r14 is a dirty source candidate; CKRS 0.7.0 is a local candidate
  plugin tree; R58 records only readback and `PORTABLE_GOAL` validation.
- CKRS `evidence-verify` is `LIMITED` / `INSUFFICIENT` (single planning-corpus
  origin), and `report-audit` is coverage-only.
- R58 is an audit/remedy-design session, not product implementation or new
  release.

## A3 supersession crosswalk

- A3's early-snapshot statements that baseline snapshot, GoalCard validation,
  report-audit, evidence-verify, A5, JIT progress were absent are superseded by
  later session artifacts.
- A3's control-plane findings that AES 1.0.0/r14 source is dirty/unclosed, its
  plugin-dist runtime remains 0.11.0, CKRS 0.7.0 is a dirty candidate, and R58
  has no AES grant/lease activation remain VALID.

**Main disposition:** all R1 findings addressed in session artifacts. R1's
status remains a historical `LIMITED` snapshot; final audit statuses are those
of the CKRS run and `verify_r58_harness.py --require-complete`.
