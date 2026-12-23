# APGGE R6 Acceptance Report

Product: APGGE 0.2.8 (R6 remediation revision R6-6)

## Disposition

**LOCAL_REMEDIATION_VERIFIED / FORMAL_FULL_SCOPE_ACCEPTANCE_NOT_CLAIMED**

The R6 four-lane audit — executed as **多子代理並行協作** with A1-A4 launched
concurrently by Main — rejected R5's full-scope/formal acceptance claim. R6
then had Main integrate and repair the locally-fixable runtime, evidence,
verifier, determinism, save, lifecycle and secret/CI defects, and verified
them with fresh local receipts. Remaining Owner/external obligations are
explicitly open in
`AMBP/r6/EXTERNAL-GATES.md`; no local receipt closes them.

## Acceptance basis

- R6 verifier: 99/99 `STRUCTURAL_PASS_ONLY` (see `evidence/loop/r6/verify-r6.json`).
- R6 destructive mutations: 8/8 rejected (`evidence/loop/r6/r6-mutations.json`).
- Product mutations: 8/8 rejected (`evidence/loop/r6/product-mutations.json`).
- Unit 44 passed; E2E 68 assertions / 9 screenshots; build PASS.
- Honest raw case records: 207 digest-bound files under `raw/` with external
  and partial obligations explicitly marked (not blanket PASS).
- R6 evidence index covers 207 cases / 57 requirements with file digests; R6
  gate union is recomputed exactly from `cases.tsv` and R5 deltas recorded.
  v0.2.8 hashes canonical LF bytes so Windows CRLF and Linux LF checkouts
  verify the same index (v0.2.7 Linux CI failure preserved as history).
- PG runtime: 60/60 live objects, 10 per group, zero anchor-only.
- Hardware capture: GTX 1080 ANGLE/D3D11; 74/74 local structural visual checks;
  independent visual acceptance false.
- Benchmark A: real-keyboard journey won/restarted; instrumented mutators all 0.
- Benchmark A failure/retry/save: real-keyboard hazard loss, KeyR retry, F5/F9
  checkpoint; production pages expose zero mutators.
- Benchmark B legacy parity: Godot 4.8 40/40 WF cases + scene boot for both
  art profiles; paired human art review remains external. Benchmark C sealed
  claim not supported (`sealed=false`).
- Secret scan with history: CLEAN; rights/SBOM local structural pass.

## Not accepted locally

Independent blind visual/semantic review; external oracle anchor; authentic AES
FSAR/trusted-runner/same-digest Mission Gate; external Benchmark C custodian;
paired old/new human art review for Benchmark B; 600-1200s Benchmark A complete
journey; formal closure of the externally gated/partial raw cases (local
207-case raw records and exact evidence-index/gate-union rebuild are complete,
but 28 external gate + 3 external custody + 3 partial statuses remain open);
Owner GDD/provider triage; remote GitHub ruleset administration; online
OSV/REUSE.

## Claim boundary

Local receipts only: `formal_qualification=false`,
`host_authenticity_verified=false`, `can_accept_mission=false`.
