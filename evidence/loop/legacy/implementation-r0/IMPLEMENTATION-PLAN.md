# APGGE Full Implementation PLAN

## Loop

`需求/測試 → 實作 → build/unit/E2E → RCA → 修補 → 回歸 → manifest/publish/readback`

## Stages

| Stage | Work | Exit |
|---|---|---|
| I0 | Goal/Plan/Task/DAG、依賴 pin、scaffold | npm lockfile, configs |
| I1 | 共用引擎：RNG、recipe、materials、geometry、audio、input、runtime、HUD | unit + browser |
| I2 | Breakwater Protocol | playable win/lose/retry/save |
| I3 | Windforge Ember Line | playable distinct art/gameplay |
| I4 | Signal Vault | playable distinct 2.5D tactics |
| I5 | Launcher + build + unit + Chrome E2E + screenshots + runtime evidence | 三遊戲真實 canvas 截圖 |
| I6 | AMBP integration、manifest、secret scan、commit/push/readback/CI | 遠端 match + CI success |

## Parallel Lanes

- MAIN：scaffold、engine core/runtime、integration、validation、publish。
- G1：Breakwater pure state + unit tests（disjoint `src/games/breakwater/state.ts`, `tests/unit/breakwater-state.test.ts`）。
- G2：Windforge pure state + unit tests（disjoint `src/games/windforge/state.ts`, `tests/unit/windforge-state.test.ts`）。
- G3：Holdout pure state + unit tests（disjoint `src/games/holdout/state.ts`, `tests/unit/holdout-state.test.ts`）。
- E1：procedural recipe catalog + PG registry + tests（disjoint `src/engine/recipes.ts`, `tests/unit/recipes.test.ts`）。
- QA1：review checklist / negative cases after build（read-only audit output under `evidence/implementation/review/`）。

Each lane writes only its declared files; Main merges and runs the full oracle.
