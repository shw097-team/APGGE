# PLAN — APGGE AMBP R5 Full-Scope Implementation LOOP

Method: JIT orchestration + HARNESS + LOOP + dynamic DAG.

## Stages
| Stage | Purpose | Outputs | Exit gate |
|---|---|---|---|
| R5-0 | Mount AES full stack + baseline + archive r4 | `orchestration/loop-r5/`, `evidence/loop/r5/`, `AMBP/r4/compiled-bundle-r4/` | baseline verify + toolchain readback |
| R5-1 | Parallel lanes: PG runtime, GLB assets, Benchmark B Godot, AMBP R5 design | disjoint files under `src/engine`, `assets/generated`, `benches/windforge-godot`, `workstreams/loop-r5` | lane outputs exist + pass local checks |
| R5-2 | Main integrates runtime PG consumption into games/materials/geometry/audio + GLB import | `src/games/`, `src/engine/`, `tests/`, evidence | unit + build + E2E green; 60/60 PG consumed |
| R5-3 | Benchmark A/C, visual/temporal/performance oracle, hardware-GPU profile, rights/claims/CI | `benchmarks/`, scripts, evidence | real captures + freeze + oracle evidence |
| R5-4 | Upgrade AMBP generator/verifier/tables/docs to R5, real compile, mutations | `AMBP/`, `scripts/`, `docs/`, `README.md`, `AGENTS.md` | verify_ambp R5 green + 100% mutations |
| R5-5 | Manifest, package, secret scan, commit/push, remote readback, closeout | `DELIVERY-MANIFEST.json`, `evidence/github/r5-*`, control pack results | remote readback + immutable tags + clean tree |

Stages sequence only; final scope is complete mandatory union and cannot be reduced by any stage. External independent evaluation/J5/host signature are OPTIONAL_NONBLOCKING, never HOLD.


## Completion (2026-12-23)
All R5-00..R5-10 tasks DONE. AMBP `2026.12.23-r5-apgge-ambp` promoted `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION` locally; see `RESULTS.md` and `evidence/loop/r5/verify-raw.json`.
