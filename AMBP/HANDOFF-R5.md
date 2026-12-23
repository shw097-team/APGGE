# HANDOFF-R5 — APGGE AMBP R5 Full-Scope Local Implementation

## Fresh session start
1. Open `C:\Projects\Agent_Workspace\APGGE_Workspace`.
2. Read `README.md`, `AGENTS.md`, `HANDOFF.md`, `AMBP/README.md`, `AMBP/MASTER-BLUEPRINT.md`, `AMBP/r5/SELF-CHECK-REPORT.md`, `orchestration/loop-r5/RESULTS.md`, `docs/R5-IMPLEMENTATION-REPORT.md`.
3. Verify current truth with `python -B scripts/verify_ambp.py --root . --out evidence/loop/r5/verify-raw.json`.

## Current state
- AMBP revision: `2026.12.23-r5-apgge-ambp`; promotion `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`; bundle digest `cd6e599615315e72ef9937130ca94eea56b590104327ea963db0cd3da4d040fd`.
- 57 requirements, 207 exact cases (`PASS_LOCAL`), 28 R5 closure obligations (`CLOSED_LOCAL`), 60 PG rows consumed.
- Implementation: 60/60 PG runtime (`src/engine/pg-runtime.ts` + `pg-kit.ts`), GLB assets (`assets/generated`, `public/assets/generated`, `src/engine/assets.ts`), Benchmark A real-keyboard journey, Godot Benchmark B (`benches/windforge-godot`), Benchmark C sealed holdout (`benchmarks/sealed-holdout`, `src/games/sealed`), visual/performance oracle (`evidence/oracle-freeze.json`, `evidence/loop/r5/visual-oracle.json`, `gpu-profile.json`).
- R5 evidence root: `evidence/loop/r5/` (pg-consumption, procedural-assets, benchmark-a/b/c, gpu-profile, visual-oracle, golden-art, toolchain-probes, rights, closure, verify-raw, destructive-gap-tests, generator-parity, secret-scan).
- Optional nonblocking (not HOLD, not claimed PASS): external independent evaluation, J5/host signature/attestation, legal opinion, ruleset administration, store submission, online OSV lookup.
- Immutable: `v0.1.0`, `v0.1.1` tags/release assets and `AMBP/r4/` archive.

## Verification commands
```powershell
python -B scripts\check_ambp_parity.py
python -B scripts\verify_ambp.py --root . --out evidence\loop\r5\verify-raw.json
python -B scripts\test_mutations.py --root . --out evidence\loop\r5\destructive-gap-tests.json
python -B scripts\test_product_mutations.py --root . --out evidence\loop\r5\product-mutations.json
python -B scripts\verify_claims.py
python -B scripts\verify_rights.py
python -B scripts\secret_scan.py --root . --out evidence\loop\r5\secret-scan.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```
