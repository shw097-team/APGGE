# APGGE 0.2.6 — R6 Hardening: Failure/Retry/Save Journey + Honest 207 Raw Cases

Release date: 2026-12-23  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`; supersedes 0.2.1–0.2.5 iterations.  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`.

## Added in 0.2.6

- **Benchmark A failure/retry/save journey:** production page (no QA mode)
  exposed mutators = `[]`; real-keyboard hazard exposure reaches `lost`,
  `KeyR` retries to full stability, `F5` saves and `F9` restores the exact
  collected-cell checkpoint after `Shift+R` reset. Evidence:
  `evidence/loop/r6/benchmark-a-failure-retry-save.json`.
- **Honest 207 raw case records:** `scripts/build_r6_raw_cases.py` writes
  `raw/INDEX.json` and all 207 exact `raw_requirement` paths from `cases.tsv`
  with digest-bound records and explicit R6 status split:
  173 `LOCAL_STRUCTURAL_PASS`, 3 `LOCAL_PARTIAL`, 28 `EXTERNAL_GATE_OPEN`,
  3 `EXTERNAL_CUSTODY_OPEN` (never blanket `PASS_LOCAL`).
- **Carried from 0.2.5:** Godot 4.8 Benchmark B legacy-parity remake (40/40 WF
  cases + scene boot for `painted-frontier` and `inked-myth`); QA debug-mutator
  gating; named-listener cleanup and scene resource disposal; Breakwater
  collected-cell provenance; R6 visual oracle raw PNG recomputation; 60/60 live
  PG runtime; save invariants; secret history scan; deterministic cross-OS
  parity and CI gate.

## Verification snapshot

- Build PASS; unit **44 passed / 8 files**; E2E 68 assertions / 9 screenshots.
- R6 verifier **93/93** `STRUCTURAL_PASS_ONLY`; R5 historical verifier 1986/1986.
- R6 mutations **8/8**; product mutations **8/8**; secret scan with history CLEAN.
- Benchmark B **40/40 WF cases + 1 scene boot** for both art profiles.
- R6 PG consumption 60/60 live objects, 10/group, zero anchor-only.
- R6 hardware capture GTX 1080 ANGLE/D3D11; 74/74 local structural visual
  self-checks; independent visual acceptance false.
- Benchmark A success/restart and failure/retry/save journeys pass; production
  pages expose zero mutators.

## Open gates

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian, paired old/new human art
review for Benchmark B, 600-1200s Benchmark A complete journey,
evidence-index/gate-union rebuild, Owner GDD/provider triage, remote ruleset and
online OSV/REUSE remain open (`AMBP/r6/EXTERNAL-GATES.md`).
`formal_qualification=false`, `host_authenticity_verified=false`,
`can_accept_mission=false`.
