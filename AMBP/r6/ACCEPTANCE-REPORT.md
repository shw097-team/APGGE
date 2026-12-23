# APGGE R6 Acceptance Report

Product: APGGE 0.3.0 (R6 remediation revision R6-8)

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

- R6 verifier: 106/106 `STRUCTURAL_PASS_ONLY` (see `evidence/loop/r6/verify-r6.json`).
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
- Benchmark C local browser route: real-keyboard production-page journey wins
  Tideglass Foundry on turn 12/26 (4 shards, 3 relays, exit; hazard -8 then
  X rest +4 x2 restoring stability 100; HUD save/restart/load; R replay; 47
  key events; exposed production mutators=[]; 0 console/page errors);
  `sealed=false` and external custody/unseen evaluation remain open.
- Remote `main` branch protection is active (`protection_enabled=true`):
  required status checks `APGGE local structural validation (R6 hardening)` and
  `APGGE local structural gate`, strict=true, force pushes/deletions disabled,
  admin bypass kept (`enforce_admins=false`).
- Real OSV-Scanner 2.8.0 online lookup of `package-lock.json`: 95 locked
  packages scanned, 0 packages with vulnerabilities, exit 0; digest-bound in
  `evidence/loop/r6/osv-online-lookup.json` with raw output
  `evidence/loop/r6/osv-online-scan.json`.
- Real REUSE 6.3.0 lint: exit 0, `compliant=true`, every scanned file with
  copyright/licensing info; `REUSE.toml` + `LICENSES/MIT.txt` +
  `LICENSES/LicenseRef-Owner-Controlled-Input.txt`; digest-bound in
  `evidence/loop/r6/reuse-lint.json` with raw output
  `evidence/loop/r6/reuse-lint-raw.json`. EXT-09 closed as real local tool
  receipts, not legal certification or continuous guarantee.
- Secret scan with history: CLEAN; rights/SBOM local structural pass.
- Remote v0.2.9 publication readback: release id `494770063`, release commit
  `0904c6e504ca729b3bfe16ecbd8530b08a86f440`, Linux CI runs `51364136023` and
  `51364141511` both success, asset SHA-256 match local deliverables,
  `protection_enabled=true`, historical tags preserved.
- Remote v0.3.0 publication readback: release id `494801755`, release commit
  `d815803fbdefef80da62ef976fc018e65bd138a2`, Linux CI runs `51368904032` and
  `51368909250` both success, asset SHA-256 match local deliverables,
  `protection_enabled=true`, historical tags/releases preserved.

## Not accepted locally

Independent blind visual/semantic review; external oracle anchor; authentic AES
FSAR/trusted-runner/same-digest Mission Gate; external Benchmark C custodian;
paired old/new human art review for Benchmark B; 600-1200s Benchmark A complete
journey; formal closure of the externally gated/partial raw cases (local
207-case raw records and exact evidence-index/gate-union rebuild are complete,
but 28 external gate + 3 external custody + 3 partial statuses remain open);
Owner GDD/provider triage. (Online OSV/REUSE is closed by real tool receipts in
v0.3.0; external legal opinion/store remains optional nonblocking not claimed.)

## Claim boundary

Local receipts only: `formal_qualification=false`,
`host_authenticity_verified=false`, `can_accept_mission=false`.
