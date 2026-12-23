# APGGE 0.2.7 — Exact R6 Coverage Overlays + Benchmark/Failure/Parity Hardening

Release date: 2026-12-23  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`; supersedes 0.2.1–0.2.6 iterations.  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`.

## Added/confirmed in 0.2.7

- **Exact R6 coverage overlays:** `AMBP/r6/GATE-UNION.tsv` recomputes all 207
  cases exactly by gate from `cases.tsv`; `GATE-UNION-GAPS.tsv` records R5
  deltas; `AMBP/r6/EVIDENCE-INDEX.tsv` covers 207 cases / 57 requirements with
  exact path/SHA-256/bytes; `raw/INDEX.json` + 207 honest digest-bound case
  records preserve local/external/partial statuses.
- **TRC/canonical truth delta:** `AMBP/r6/TRC-DELTA.tsv` resolves FFmpeg vs
  Chrome QA-05 identity, fresh AES/CKRS readback and compiler-contract boundary;
  `AMBP/r6/CANONICAL-TRUTH-NOTES.md` records R5 table conflicts without
  silently rewriting the historical R5 bundle.
- **Carried R6 0.2.5–0.2.6 deliverables:** Godot 4.8 Benchmark B legacy-parity
  remake (40/40 WF cases + scene boot for both art profiles); real-keyboard
  Benchmark A failure/retry/F5-F9 save journey; production QA debug-mutator
  gating; listener/resource disposal; Breakwater collected-cell provenance;
  60/60 live PG runtime; raw-PNG R6 visual self-check; secret history scan;
  deterministic cross-OS parity and CI gate.

## Verification snapshot

- Build PASS; unit **44 passed / 8 files**; E2E 68 assertions / 9 screenshots.
- R6 verifier **95/95** `STRUCTURAL_PASS_ONLY`; R5 historical verifier 1986/1986.
- R6 mutations **8/8**; product mutations **8/8**; secret scan with history CLEAN.
- Benchmark B **40/40 WF cases + 1 scene boot** for both art profiles.
- Benchmark A success/restart and failure/retry/save journeys pass; production
  pages expose zero mutators.
- R6 PG consumption 60/60 live objects, 10/group, zero anchor-only.
- Hardware capture GTX 1080 ANGLE/D3D11; 74/74 local structural visual checks;
  independent visual acceptance=false.

## Open gates

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian, paired old/new human art
review for Benchmark B, 600-1200s Benchmark A complete journey, R5 canonical
table migration, Owner GDD/provider triage, remote ruleset and online OSV/REUSE
remain open (`AMBP/r6/EXTERNAL-GATES.md`).
`formal_qualification=false`, `host_authenticity_verified=false`,
`can_accept_mission=false`.
