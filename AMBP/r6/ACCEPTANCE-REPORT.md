# APGGE R6 Acceptance Report

## Disposition

**LOCAL_REMEDIATION_VERIFIED / FORMAL_FULL_SCOPE_ACCEPTANCE_NOT_CLAIMED**

The R6 four-lane audit rejected R5's full-scope/formal acceptance claim. R6
then repaired the locally-fixable runtime, evidence, verifier, determinism,
save, lifecycle and secret/CI defects, and verified them with fresh local
receipts. Remaining Owner/external obligations are explicitly open in
`AMBP/r6/EXTERNAL-GATES.md`; no local receipt closes them.

## Acceptance basis

- R6 verifier: 84/84 `STRUCTURAL_PASS_ONLY` (see `evidence/loop/r6/verify-r6.json`).
- R6 destructive mutations: 7/7 rejected (`evidence/loop/r6/r6-mutations.json`).
- Product mutations: 8/8 rejected (`evidence/loop/r6/product-mutations.json`).
- Unit 43 passed; E2E 68 assertions / 9 screenshots; build PASS.
- PG runtime: 60/60 live objects, 10 per group, zero anchor-only.
- Hardware capture: GTX 1080 ANGLE/D3D11; 74/74 local structural visual checks;
  independent visual acceptance false.
- Benchmark A: real-keyboard journey won/restarted; instrumented mutators all 0.
- Benchmark B/C honest audits: legacy parity not established; Benchmark C
  sealed claim not supported.
- Secret scan with history: CLEAN; rights/SBOM local structural pass.

## Not accepted locally

Independent blind visual/semantic review; external oracle anchor; authentic AES
FSAR/trusted-runner/same-digest Mission Gate; external Benchmark C custodian;
CNPGP Windforge legacy remake; 600-1200s Benchmark A complete journey; 207 raw
exact-case evidence and exact gate union; Owner GDD/provider triage; remote
GitHub ruleset administration; online OSV/REUSE; QA/debug API split and full
resource disposal; Breakwater wrapper provenance.

## Claim boundary

Local receipts only: `formal_qualification=false`,
`host_authenticity_verified=false`, `can_accept_mission=false`.
