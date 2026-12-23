# APGGE 0.2.2 — R6 Audit/Remediation + Cross-OS Deterministic Packaging

Release date: 2026-12-23  
Supersedes: APGGE 0.2.1 (CI drift fix)  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`

APGGE 0.2.2 carries the complete R6 audit/remediation hardening from 0.2.1
(true 60-PG runtime consumption, engine determinism, save invariants, camera
lifecycle, Sealed rest rule, raw-PNG R6 visual self-check, secret history scan,
Benchmark A instrumentation, Benchmark B/C honest audits, custodian key removal,
R6 verifier and destructive mutations) and fixes the cross-OS packaging/parity
determinism exposed by the 0.2.1 GitHub Actions drift gate:

- `package_apgge.py` canonicalizes text files to LF inside deterministic ZIPs
  with fixed timestamps, so Windows local and Linux CI produce identical bytes.
- `check_ambp_parity.py` normalizes the Python interpreter path in parity logs
  so tracked parity evidence is identical across Windows and Linux.

## Verification snapshot

- Build PASS; unit 43 passed; E2E 68 assertions / 9 screenshots.
- PG runtime: 60/60 live world objects, 10 per group, zero anchor-only.
- R6 verifier: 84/84 `STRUCTURAL_PASS_ONLY`; R5 historical verifier: 1986/1986.
- Product mutations 8/8 rejected; R6 mutations 7/7 rejected; secret scan with
  history CLEAN; manifest verify 0 errors.
- Hardware GPU capture: GTX 1080 ANGLE/D3D11; 74/74 local structural visual
  self-checks; independent visual acceptance=false.
- Benchmark A: real-keyboard 15-waypoint journey won/restarted; mutator audit
  all zeros.
- Benchmark B: `LOCAL_PROTOTYPE_NOT_LEGACY_PARITY`; Benchmark C:
  `LOCAL_SIMULATION_ONLY_NOT_SEALED_ACCEPTANCE` (`sealed=false`).

## Open gates

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian, CNPGP legacy Benchmark B
remake, 600-1200s Benchmark A journey, 207 raw exact-case evidence, Owner GDD/
provider triage, remote ruleset, online OSV/REUSE, QA/debug API split and full
resource disposal remain open; see `AMBP/r6/EXTERNAL-GATES.md`.
`formal_qualification=false`, `host_authenticity_verified=false`,
`can_accept_mission=false`.
