# PLAN — APGGE 0.1.0 AES 全棧 LOOP R2

## 1. 方法

採 `JIT orchestration + HARNESS + LOOP + 動態 DAG`：

- **Goal**：native Codex Goal 綁定本任務；本目錄保存可審查 GoalCard。
- **JIT orchestration**：先以 capability registry 判斷必要能力；只有被
  trigger 的能力進入 active set，其餘明確標記 `NOT_TRIGGERED`、`DEFERRED`
  或 `BLOCKED`，不得假裝已消費。
- **HARNESS**：Main 是唯一 canonical writer；A6/A7/A8 子代理只寫
  `workstreams/loop-r2/` 的互斥範圍，回傳證據與 locator，不簽終態。
- **LOOP**：檢查 → 研究 → RCA → 最小修補 → 同 Oracle 回歸 → fresh review；
  同根因最多兩種策略，`UNKNOWN` 先對帳。
- **動態 DAG**：依賴、JIT trigger、review gate、rollback 均顯式；cycle、
  orphan、dangling dependency、缺 owner 或缺 acceptance 即 fail-closed。

## 2. 階段與 Exit Gates

| Stage | 目的 | 主要產物 | Exit gate |
|---|---|---|---|
| L0 Govern | 掛載 AES 全棧、讀 HANDOFF、鎖定來源與本輪任務 | `orchestration/loop-r2/*`, `evidence/loop/r2/mount-*` | 版本/樹/digest 可讀回；來源 hash 不變 |
| L1 Parallel Audit | A6 來源/AMBP、A7 實作/驗收、A8 工具鏈/治理並行審查 | `workstreams/loop-r2/A6*..A8*` | 每 lane 有 locator、finding、衝突、限制 |
| L2 Adversarial Loop | 破壞性缺漏、來源反向、回歸、飄移、需求覆蓋、防降級、可行性、Owner、阻斷/鏈路/殘留狀態 | `evidence/loop/r2/adversarial-*`, `AMBP/r2/*` | 每 finding 有 disposition；不得只靠報告自證 |
| L3 Repair & Regression | 對真實缺口做最小修補，保留 red→green | diff, tests, raw logs | build/unit/E2E/verify/mutations/secret/manifest 全綠 |
| L4 Independent Acceptance | 新上下文反查、manifest、push、remote readback | `AMBP/r2/*`, `evidence/github/*`, `DELIVERY-MANIFEST.json` | 遠端 SHA/tree/digest 與本地一致 |

## 3. 三條子代理 Lane（互斥寫域）

| Lane | 角色 | 主寫入範圍 | 必要交付 |
|---|---|---|---|
| A6 | Blueprint/source reverse reviewer | `workstreams/loop-r2/A6-*` | 三份來源與 AMBP 的覆蓋、飄移、衝突、缺口與 locator |
| A7 | Product/acceptance reviewer | `workstreams/loop-r2/A7-*` | APGGE 0.1.0 對 AMBP 的實作/測試/證據落差、破壞性案例、回歸風險 |
| A8 | Toolchain/governance reviewer | `workstreams/loop-r2/A8-*` | 工具/技術/選型/工作流/開源具名防降級、TRC truth、單一 Owner、阻斷/殘留狀態 |

## 4. 主要檢查面向

1. 來源反向檢查與需求覆蓋。
2. APGGE 0.1.0 對 AMBP 的實作完整性與宣稱一致性。
3. 破壞性缺漏測試與 mutation oracle。
4. 工具/技術/選型/工作流/開源項目具名、狀態、fallback、anti-degradation。
5. 單一 Owner、Main 唯一 writer、無第二 scheduler/runtime。
6. 內部衝突、阻斷、鏈路完整性、候選/PLANNED/runtime 缺口/HOLD 殘留。
7. 落地可行性、CI/遠端一致性、可重現與 LKG 回復。

## 5. Stop / Hold 規則

- 任何必要 gate 失敗：先記 red evidence，再 RCA/修補/重跑同 Oracle；
  不降低門檻、不用報告替代實跑。
- 無權限、無憑證、遠端衝突或外部未證：保留本地交付並明確標 `BLOCKED`／
  `HOLD`，不得猜測 PASS。
- 所有本地收據維持 `TEST_ENV_ONLY`／`STRUCTURAL_PASS_ONLY`。
