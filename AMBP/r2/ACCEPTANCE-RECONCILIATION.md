# AMBP R2 — Acceptance Reconciliation

> Claim ceiling: `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `host_authenticity_verified=false`.
> This file is an additive post-release audit overlay. `AMBP/r1/` and the compiled
> bundle remain frozen historical construction baselines and are not rewritten.

## 1. Why R2 exists

The previous session compiled AMBP r1 as a pre-implementation construction
baseline (all 122 acceptance cases `NOT_RUN`), then separately implemented and
published the APGGE 0.1.0 Three.js reference slice. R1 therefore still says
"game product NOT_RUN / public release not authorized", while the repository
contains `MAIN_PRIMARY_RELEASED_V0_1_0`. R2 reconciles that double truth without
forging acceptance.

## 2. Current truthful state

- APGGE 0.1.0 was the first product release; APGGE 0.1.1 is the current
  R2-hardened `MAIN_PRIMARY_RELEASED_V0_1_1` release.
- APGGE is a real, buildable, playable **Three.js reference slice** with
  three original web prototypes.
- It is **not** a full-scope AMBP implementation and does **not** satisfy the
  complete A/B/C benchmark definition, 60 consumed PG capabilities, six Oracle
  acceptance, 15 Hard Gates, formal rights, physical-GPU performance, or AES
  Mission Gate.
- The three web prototypes must not be labelled AMBP Benchmark B or C:
  Benchmark B requires an authorized Godot legacy Windforge remake; Benchmark C
  requires an externally sealed unseen game revealed after freeze.
- The 60 PG catalog in `src/engine/recipes.ts` is a deterministic numeric
  calculator catalog only. It is not consumed by game geometry/material/runtime
  and is not counted as 60 delivered procedural capabilities.
- Local receipts remain `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`.

## 3. Machine-readable status

| Projection | Rows | Purpose |
|---|---:|---|
| `requirements-status.tsv` | 35 | REQ-APGGE-001..035 truthful status, evidence and gap |
| `hard-gates-status.tsv` | 15 | HG01..HG15 truthful status, evidence and gap |
| `pg-status.tsv` | 60 | PG01..PG60 unconsumed numeric-calculator disposition |

Statuses are `PASS_LOCAL`, `PARTIAL`, `FAIL`, `NOT_VERIFIED`, or
`NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY`. `PASS_LOCAL` never means formal
acceptance, target-GPU verification, independent visual qualification, or J5.

## 4. Repairs completed in R2

1. HUD `PLAY AGAIN` and `RESTART` events now dispatch on `window`; all three
   games are exercised by real UI clicks in Chrome E2E.
2. Breakwater and Windforge save deserializers now reject semantic-invalid
   payloads; negative unit tests were added.
3. Breakwater save payload v2 preserves exact collected-cell visuals and keeps
   a legacy v1 fallback; `debug.load` and HUD load share the same validation.
4. Holdout capture feedback only fires on real state change; Windforge pulse VFX
   only fires when energy was actually consumed.
5. Rain, dust and starfield generation use seeded RNG; game-world files no
   longer use `Math.random()`.
6. E2E victory paths use real keyboard/HUD input for collection, repair,
   capture, turn-end, movement, mute, restart and replay; A/B positioning still
   uses QA teleport and is recorded as a boundary.
7. Claims were corrected in README/menu/reports; 60 PG is labelled unconsumed,
   no GPU 60 FPS claim remains, and Benchmark B/C labels were removed.
8. Toolchain table, SBOM/notices, asset manifest, GDD/Art Direction, fresh
   internal subagent review and r2 status projections were added.
9. Product-layer mutation suite added: five source mutations in temp copies must
   make the unit suite fail with the expected test reason.

## 5. Not repaired / not faked

The external and full-scope items in `RESIDUAL-HOLDS.md` remain open:
Owner license, formal rights/OSV, Godot Benchmark B, external sealed Benchmark
C, 60 PG runtime consumption, frozen Owner Target/Golden, calibrated blind
visual judge, physical target GPU 60 FPS, AES FSAR/Mission Gate, and external
provider qualifications.
