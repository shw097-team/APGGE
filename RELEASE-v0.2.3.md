# APGGE 0.2.3 — R6 Hardening + Cross-OS Deterministic Package & Parity

Release date: 2026-12-23  
Supersedes: APGGE 0.2.2 (CI parity-path fix)  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`

APGGE 0.2.3 carries the complete R6 audit/remediation hardening from 0.2.1 and
fixes the cross-OS deterministic package/parity defects exposed by the GitHub
Actions drift gate:

- deterministic ZIP writer canonicalizes text to LF and uses fixed timestamps;
- parity evidence normalizes interpreter path, relative OpenSpec output path,
  and canonical LF bytes in `canonical_manifest_digest`, so Windows local and
  Linux CI produce identical `evidence/loop/r5/generator-parity.json` content;
- `RELEASE-v0.2.1.md`/`RELEASE-v0.2.2.md` remain historical; v0.2.1/v0.2.2
  artifacts are preserved immutable and superseded by this release.

## R6 capability/evidence snapshot

- True 60/60 PG runtime consumption (60 live THREE objects, 10 per group, zero
  anchor-only), deterministic engine audio and engine+games claims lint.
- Complete Holdout/Sealed/Windforge save invariants, camera resize aspect,
  Sealed R/M after end and `rest` action (+4 stability, 1 AP).
- R6 target oracle, raw-PNG metric recomputation, separated candidate captures,
  independent visual acceptance explicitly false; secret scan with history and
  deny-file input CLEAN.
- Instrumented real-keyboard Benchmark A (won + KeyR restart, 0 mutators);
  Benchmark B honest legacy-gap audit; Benchmark C key removed/quarantined,
  builder requires external custodian inputs, `sealed=false`.
- Four lane audit reports, R6 verifier 84/84, R6 mutations 7/7, product
  mutations 8/8, unit 43 passed, E2E 68 assertions / 9 screenshots.

## Open gates (unchanged)

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian, CNPGP legacy Benchmark B
remake, 600-1200s Benchmark A journey, 207 raw exact-case evidence, Owner GDD/
provider triage, remote ruleset, online OSV/REUSE, QA/debug API split and full
resource disposal remain open; see `AMBP/r6/EXTERNAL-GATES.md`.
`formal_qualification=false`, `host_authenticity_verified=false`,
`can_accept_mission=false`.
