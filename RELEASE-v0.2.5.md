# APGGE 0.2.5 — R6 Hardening: Benchmark B Legacy Parity + QA Gating + Lifecycle

Release date: 2026-12-23  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`; supersedes CI iterations 0.2.1–0.2.4.  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`.

## R6 additions in 0.2.5

- **Benchmark B legacy parity:** `benches/windforge-godot` is now a Godot 4.8
  legacy-parity remake using `scripts/legacy_state.gd` (3 zones, scrap/aether/
  gear, repair levels 1–3, gates/combat, Storm Edge/Ember Heart/Gale Step,
  Mire Colossus, extraction/END, save schema v2, deterministic replay). The
  harness runs all 40 `WF-CASE-01..40` contract cases plus scene boot for both
  `painted-frontier` and `inked-myth`; evidence
  `evidence/loop/r6/benchmark-b-legacy.json`.
- **QA/debug API gating:** production pages expose only read-only debug helpers;
  `load`/`restart`/teleport/debug mutators require explicit QA mode (`?qa=1` or
  localStorage `apgge_qa_mode=1`). E2E sets QA mode; R6 production journey has
  zero mutator calls.
- **Lifecycle cleanup:** named listeners removed on unload; scene geometries,
  materials and material textures disposed in all four worlds.
- **Breakwater provenance:** `BreakwaterState.collectedCells` + indexed
  `cell-collected:<i>` events are validated against the v2 wrapper's
  `cellActive`; same-count swaps are rejected.
- **Carried R6 base:** 60/60 live PG runtime objects, seeded engine audio,
  Holdout/Sealed/Windforge save invariants, camera resize, Sealed R/M + rest,
  raw-PNG R6 visual self-check, secret history scan, Benchmark A instrumentation,
  Benchmark C key removal/local-simulation audit, R6 verifier/mutations.

## Verification snapshot

- Build PASS; unit **44 passed / 8 files**; E2E 68 assertions / 9 screenshots.
- Benchmark B **40/40 WF cases + 1 scene boot** for both art profiles (Godot 4.8).
- R6 PG consumption 60/60 live objects, 10/group, zero anchor-only.
- R6 verifier (updated) `STRUCTURAL_PASS_ONLY`; R5 historical verifier 1986/1986.
- Product mutations 8/8; R6 mutations 8/8; secret scan with history CLEAN;
  manifest verify 0 errors.
- R6 hardware capture GTX 1080 ANGLE/D3D11; 74/74 local structural visual
  self-checks; independent visual acceptance false.
- Benchmark A real-keyboard journey won/restarted; mutator audit zero.

## Open gates

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian, paired old/new human art
review for Benchmark B, 600-1200s Benchmark A journey, 207 raw exact-case
evidence, Owner GDD/provider triage, remote ruleset and online OSV/REUSE remain
open (`AMBP/r6/EXTERNAL-GATES.md`). `formal_qualification=false`,
`host_authenticity_verified=false`, `can_accept_mission=false`.
