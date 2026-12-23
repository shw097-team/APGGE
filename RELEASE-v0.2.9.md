# APGGE 0.2.9 — Benchmark C Real-Keyboard Browser Journey + Active Remote Branch Protection

Release date: 2026-12-23  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`; supersedes 0.2.1–0.2.8 iterations.  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`.

## Added/fixed in 0.2.9

- **Benchmark C real-keyboard browser journey (local route gap closed):**
  `scripts/run_r6_sealed_journey.mjs` drives the built production
  `sealed-holdout.html` page with no QA mode and only real keyboard/HUD input:
  47 key events, all 4 tideglass shards collected, all 3 relays channeled,
  extraction reached on turn 12/26 (score 375, stability 100); deliberate
  hazard hit (-8) followed by two X rest actions (+4 each) restored stability
  to 100; HUD save → restart → load round-trip; keyboard R replay reset;
  zero production mutators exposed (`debugKeys=[]`, `load` stub) and zero
  console/page errors. Evidence:
  `evidence/loop/r6/benchmark-c-browser-journey.json` and
  `evidence/loop/r6/captures/benchmark-c-win.png`.
  This stays honest: `sealed=false`, `sealed_claim_supported=false`,
  `external_custody_required=true`; external Benchmark C custody/unseen
  evaluation remains an open gate (EXT-04).
- **Remote main branch protection enabled (EXT-08 closed as remote admin):**
  classic branch protection on `shw097-team/APGGE` `main` with required status
  checks `APGGE local structural validation (R6 hardening)` and
  `APGGE local structural gate`, `strict=true`, force pushes and deletions
  disabled, admin bypass retained (`enforce_admins=false`). Readback records
  `protection_enabled=true`.
- **Raw case evidence refreshed:** 207 digest-bound records regenerated with
  canonical LF evidence-index digests; custody cases (`AC-BENCH-C`,
  `AC-REQ-049`, `AC-R5-F04`) now cite the browser journey while retaining
  `EXTERNAL_CUSTODY_OPEN` status (overall counts unchanged: 173 local
  structural pass, 3 local partial, 28 external gate open, 3 external custody
  open).
- **R6 verifier strengthened:** two new checks verify the Benchmark C browser
  journey pass fields and its non-sealed/external-custody boundary (102/102
  checks total, `STRUCTURAL_PASS_ONLY`).
- **Carried R6 0.2.5–0.2.8 deliverables:** canonical-LF cross-OS evidence
  index, 多子代理並行協作 parallel audit lanes A1–A4, Godot 4.8 Benchmark B
  legacy-parity remake (40/40 WF cases + both art profiles), Benchmark A
  success and failure/retry/save journeys, QA mutator gating, listener/resource
  disposal, Breakwater collected-cell provenance, 60/60 live PG runtime,
  raw-PNG visual self-check, secret history scan and parity gate.

## Verification snapshot

- Build PASS; unit **44 passed / 8 files**; E2E 68 assertions / 9 screenshots.
- R6 verifier **102/102** `STRUCTURAL_PASS_ONLY`; R5 historical verifier 1986/1986.
- R6 mutations **8/8**; product mutations **8/8**; R5 structural mutations 85/85.
- Benchmark B **40/40 WF cases + 1 scene boot** for both art profiles.
- Benchmark C local browser journey PASS_LOCAL (47 key events, won turn 12/26);
  `sealed=false`, external custody remains open.
- Benchmark A success/restart and failure/retry/save journeys pass; production
  pages expose zero mutators.
- R6 PG consumption 60/60 live objects, 10/group, zero anchor-only.
- Hardware capture GTX 1080 ANGLE/D3D11; 74/74 local structural visual checks;
  independent visual acceptance=false.
- Remote `main` branch protection active (`protection_enabled=true`) with
  required verify + aggregate CI checks.
- GitHub Actions on the v0.2.9 release commit: Linux CI success on both push
  runs (run IDs in `evidence/loop/r6/remote-readback.json`).

## Open gates

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian/unseen evaluation, paired
old/new human art review for Benchmark B, 600-1200s Benchmark A complete
journey, formal closure of externally gated/partial raw cases, R5 canonical
table migration decision, Owner GDD/provider triage and online OSV/REUSE remain
open (`AMBP/r6/EXTERNAL-GATES.md`). `formal_qualification=false`,
`host_authenticity_verified=false`, `can_accept_mission=false`.
