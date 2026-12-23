# APGGE 0.2.4 — R6 Hardening + Deterministic Parity CI

Release date: 2026-12-23  
Supersedes: APGGE 0.2.1 / 0.2.2 / 0.2.3 (CI determinism iterations)  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`

0.2.4 is the final R6 audit/remediation hardening release. It carries the full
R6 changes (true 60/60 PG live runtime consumption, seeded engine audio,
Holdout/Sealed/Windforge save invariants, camera resize, Sealed R/M + rest,
raw-PNG R6 visual self-check, secret history scan, Benchmark A instrumentation,
Benchmark B/C honest audits, custodian key removal, R6 verifier and destructive
mutations) and finalizes cross-OS parity determinism:

- parity evidence canonicalizes text line endings, normalizes interpreter path,
  and emits relative OpenSpec output paths;
- deterministic ZIP metadata fixes Unix creator system and LF text;
- GitHub Actions verifies committed manifest, R5 parity, R6 verifier, secret
  history scan, structural/product mutations, build/unit/E2E, and fails on
  generated parity drift (not on cross-OS Vite bundle-byte differences, which
  are recorded locally rather than claimed as bit-identical).

## Verification snapshot

- Build PASS; unit 43 passed; E2E 68 assertions / 9 screenshots.
- PG runtime 60/60 live world objects, 10 per group, zero anchor-only.
- R6 verifier 84/84 `STRUCTURAL_PASS_ONLY`; R5 historical verifier 1986/1986.
- Product mutations 8/8 rejected; R6 mutations 7/7 rejected; secret scan with
  history CLEAN; manifest verify 0 errors.
- R6 hardware capture GTX 1080 ANGLE/D3D11; 74/74 local structural visual
  self-checks; independent visual acceptance=false.
- Benchmark A won + keyboard restart, mutator audit zero; Benchmark B
  `LOCAL_PROTOTYPE_NOT_LEGACY_PARITY`; Benchmark C
  `LOCAL_SIMULATION_ONLY_NOT_SEALED_ACCEPTANCE`.

## Open gates

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian, CNPGP legacy Benchmark B
remake, 600-1200s Benchmark A journey, 207 raw exact-case evidence, Owner GDD/
provider triage, remote ruleset, online OSV/REUSE, QA/debug API split and full
resource disposal remain open (`AMBP/r6/EXTERNAL-GATES.md`).
`formal_qualification=false`, `host_authenticity_verified=false`,
`can_accept_mission=false`.
