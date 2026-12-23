# APGGE 0.2.8 — Canonical-LF Evidence Index + 多子代理並行協作 GOAL

Release date: 2026-12-23  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`; supersedes 0.2.1–0.2.7 iterations.  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`.

## Fixed in 0.2.8

- **Cross-OS evidence-index digest (v0.2.7 Linux CI RCA):** v0.2.7's Linux CI
  failed `r6.evidence_index.exact` because `AMBP/r6/EVIDENCE-INDEX.tsv`
  recorded SHA-256/byte lengths of Windows CRLF working-tree bytes while the
  Linux checkout contains LF blobs. `scripts/build_r6_gate_union_index.py`
  and `scripts/verify_r6.py` now hash canonical LF bytes for text evidence;
  the 207-case / 57-requirement index was rebuilt. Windows local and Linux CI
  verification now agree. The `v0.2.7` tag/release/assets remain immutable and
  its failed CI runs are recorded in `evidence/release/v0.2.7/ci-failure.json`.
- **多子代理並行協作 explicitly required by GOAL/PLAN/task-list/JIT routing:**
  `orchestration/loop-r6/GOAL-CARD.json` objective and constraints now state
  「多子代理並行協作」and the four parallel lanes A1–A4 (product/runtime,
  toolchain/governance, acceptance/oracle, source drift) launched concurrently
  by Main, with disjoint reports integrated in
  `workstreams/loop-r6/CONSOLIDATED.md`.
- **Truth/document reconciliation:** unit count corrected to 44; raw exact-case
  rebuild (207 records: 173 local structural pass, 3 local partial, 28 external
  gate open, 3 external custody open) is recorded as locally rebuilt, while
  formal closure of external/partial cases remains an open gate; R5 canonical
  tables remain untouched history and R6 deltas remain in `AMBP/r6/`.
- **Carried R6 0.2.5–0.2.7 deliverables:** Godot 4.8 Benchmark B legacy-parity
  remake (40/40 WF cases + scene boot for both art profiles); real-keyboard
  Benchmark A success and failure/retry/F5-F9 save journeys; production QA
  debug-mutator gating; listener/resource disposal; Breakwater collected-cell
  provenance; 60/60 live PG runtime; raw-PNG R6 visual self-check; secret
  history scan; deterministic cross-OS parity and CI gate; TRC/canonical truth
  deltas.

## Verification snapshot

- Build PASS; unit **44 passed / 8 files**; E2E 68 assertions / 9 screenshots.
- R6 verifier **99/99** `STRUCTURAL_PASS_ONLY`; R5 historical verifier 1986/1986.
- R6 mutations **8/8**; product mutations **8/8**; secret scan with history CLEAN.
- Benchmark B **40/40 WF cases + 1 scene boot** for both art profiles.
- Benchmark A success/restart and failure/retry/save journeys pass; production
  pages expose zero mutators.
- R6 PG consumption 60/60 live objects, 10/group, zero anchor-only.
- Hardware capture GTX 1080 ANGLE/D3D11; 74/74 local structural visual checks;
  independent visual acceptance=false.
- GitHub Actions on the v0.2.8 release commit: Linux CI success on both `main`
  and `v0.2.8` tag runs (run IDs in `evidence/loop/r6/remote-readback.json`).

## Open gates

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian, paired old/new human art
review for Benchmark B, 600-1200s Benchmark A complete journey, formal closure
of externally gated/partial raw cases, R5 canonical table migration decision,
Owner GDD/provider triage, remote ruleset and online OSV/REUSE remain open
(`AMBP/r6/EXTERNAL-GATES.md`). `formal_qualification=false`,
`host_authenticity_verified=false`, `can_accept_mission=false`.
