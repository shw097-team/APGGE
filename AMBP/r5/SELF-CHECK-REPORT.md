# APGGE AMBP R5 — Self-Check Report

> Revision: `2026.12.23-r5-apgge-ambp`  
> Bundle digest: `cd6e599615315e72ef9937130ca94eea56b590104327ea963db0cd3da4d040fd`  
> Content digest: `282618b11069466f977c9718417782aabfca189cb642db37a7eafff2ee801018`  
> Claim ceiling: `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `host_authenticity_verified=false`; `can_accept_mission=false`.

## Canonical set
- Requirements: 57 (`REQ-APGGE-001..057`); old 43 preserved + 14 R5.
- Exact acceptance cases: 207, all `PASS_LOCAL`; R5 closure cases `AC-R5-F01..F28`.
- R3/R4 obligations: 28 (`R3-F01..F28`) with closure receipts `evidence/loop/r5/closure/R3-Fxx.json` (`CLOSED_LOCAL`).
- Stage convergence: 7 rows (`M0..M5`, `FINAL`), all `PASS_LOCAL`, `full_scope_required=true`, `allowed_partial_scope_claim=false`.
- Hard Gates: 15 `PASS_LOCAL` local evidence; Work Packages: 26 `PASS_LOCAL`; PG rows: 60 `CONSUMED` and `REQUIRED_CONSUMED`.
- Toolchain coverage: 63 rows; TRC: 19 rows; receipt contracts: 7; optional nonblocking external items: 6; R5 evidence index: `AMBP/r5/evidence-index.tsv`.

## Executed verification summary
- 60/60 PG runtime consumption (`src/engine/pg-runtime.ts`, `src/engine/pg-kit.ts`; 40 runtime world objects across games).
- Deterministic GLB pipeline: 12 stdlib GLBs + 1 Blender 5.3.1 headless bmesh GLB, imported at runtime (`src/engine/assets.ts`); all game captures show assets loaded and 60/60 PG consumed.
- Unit tests: 38 passed (7 files incl. PG runtime 8 tests, sealed holdout 4 tests).
- Build: TypeScript + Vite PASS.
- Chrome E2E: 68 assertions / 9 screenshots PASS (SwiftShader smoke); hardware GPU capture: 48/48 visual-oracle checks PASS.
- Benchmark A real-keyboard journey: won, all 3 breakers, restart reset, 304 key events, 15 waypoints, no teleport/direct-state (`evidence/loop/r5/benchmark-a.json`).
- Benchmark B: Godot 4.8 headless project 10/10 checks (`evidence/loop/r5/benchmark-b.json`).
- Benchmark C: sealed holdout freeze-before-reveal, commitments verified, 4/4 unit tests (`evidence/loop/r5/benchmark-c.json`).
- Hardware profile: ANGLE NVIDIA GeForce GTX 1080 Direct3D11; p50 16.7 ms / p95 16.8 ms; cold ready <= 3.9 s; 0 errors (`evidence/loop/r5/gpu-profile.json`).
- Toolchain probes: Blender 5.3.1, Godot 4.8, FFmpeg 8.1, Chrome hardware consumed locally (`evidence/loop/r5/toolchain-probes.json`).
- Rights: MIT repository license, 95 npm packages with known licenses, 13 generated GLBs exact-set, no imported third-party assets (`evidence/loop/r5/verify-rights.json`).
- Claims lint PASS_LOCAL; secret scan CLEAN (495 files, 0 findings) + missing deny-file negative fixture exit 2.
- Generator parity: `GENERATOR_PARITY_PASS`, 0 changed files (`evidence/loop/r5/generator-parity.json`).
- `verify_ambp.py`: `STRUCTURAL_PASS_ONLY`, 1,986/1,986 checks, errors 0 (`evidence/loop/r5/verify-raw.json`).
- Structural mutations: 85/85 rejected with expected reason (`evidence/loop/r5/destructive-gap-tests.json`); product mutations: 7/7 rejected (`evidence/loop/r5/product-mutations.json`).

## Boundary
Local structural/hardware-GPU evidence only; not formal product release, not external legal certification, not AES Mission acceptance or host attestation. External independent evaluation/J5/host signature are OPTIONAL_NONBLOCKING. v0.1.0/v0.1.1 tags and release assets unchanged; R4 archive digest `f112ae8923eb8980c9fcf0d11fe5a474531ac59b97dbc507dd702b9a36843f55`.
