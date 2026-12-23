# APGGE 0.2.1 — R6 Full-Stack Audit & Remediation Hardening

Release date: 2026-12-23  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`

This is a hardening release, not a new formal acceptance certificate. The R6
four-lane audit found serious R5 overclaims (Benchmark B legacy parity,
Benchmark C custody, 60-PG runtime consumption, engine determinism, oracle
provenance/verifier raw trust). R6 fixes the locally-fixable code/evidence
defects and records the remaining Owner/external gates openly.

## Changes

- All 60 PG capabilities now have live THREE runtime consumers (60 world
  objects, zero anchor-only; Material PG11-20 bind real meshes/materials,
  Production PG51-60 create InstancedMesh/LOD/frustum/DataTexture/cache/
  deterministic/review/capture/regression/profile objects).
- Engine audio determinism fix; engine+games lint; determinism test and P08.
- Complete Save invariants for Holdout/Sealed/Windforge + invalid corpora.
- Camera resize aspect tracking; Sealed R/M after end; Sealed `rest` action.
- R6 target oracle + raw-PNG recomputing visual self-check; candidate captures
  separated from acceptance golden and marked non-independent.
- Secret scan history coverage; CI working-tree drift check.
- Benchmark A instrumented real-keyboard runner; Benchmark B legacy-gap audit;
  Benchmark C key/spec removal and honest local-simulation audit.
- Four lane reports, consolidated findings, R6 verifier and explicit external
  gates under `AMBP/r6/`, `workstreams/loop-r6/`, `evidence/loop/r6/`.

## Verification snapshot

- Build PASS; unit tests 43 passed; E2E 68 assertions / 9 screenshots.
- R6 PG consumption: 60/60 live world objects, 10 per group.
- R6 hardware capture: GTX 1080 ANGLE/D3D11; 74/74 local structural visual
  self-checks (independent visual acceptance = false).
- R6 Benchmark A journey: won + keyboard restart, mutator audit all zeros.
- Product mutations: 8/8 rejected; secret scan with history: CLEAN.

## Non-claims / open gates

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian, CNPGP legacy Benchmark B
remake, 600-1200s Benchmark A journey, 207 raw exact-case evidence, Owner GDD/
provider triage, remote ruleset administration, online OSV/REUSE, QA/debug API
split and full resource disposal remain open. See `AMBP/r6/EXTERNAL-GATES.md`.
`formal_qualification=false`, `host_authenticity_verified=false`,
`can_accept_mission=false`.
