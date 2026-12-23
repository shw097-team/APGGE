# PLAN — APGGE × AES Full-Stack LOOP

> Historical AMBP-compilation plan. The R2 audit plan/task-list/DAG is under
> `orchestration/loop-r2/`; current status is in `AMBP/r2/`.

## 0. 方法

採 `JIT orchestration + HARNESS + LOOP + 動態 DAG`：

- **JIT orchestration**：依工作包 exact capability needs 才把研究、工具、
  視覺評審、GPU/CI/授權工作加入 active set；未觸發項保持 `DEFER`/`N/A`
  並有理由，不建立空目錄或安裝清單。
- **HARNESS**：Main 唯一 canonical writer；子代理只能寫入互斥的
  `workstreams/` 範圍；每個效果帶輸入 digest、輸出 digest、owner、狀態。
- **LOOP**：`編寫 → 結構/破壞性檢查 → 來源/RCA 研究 → 修補 → 回歸 → 驗收`，
  同根因最多兩策略；`UNKNOWN` 先對帳，不盲重試。
- **動態 DAG**：WP 依賴、JIT trigger、review gate、rollback 構成 DAG；
  任何 cycle、orphan、dangling edge、缺 owner、缺 acceptance 即 fail-closed。

## 1. 施工階段

| Stage | 目的 | 主要產物 | Exit gate |
|---|---|---|---|
| S0 Mount & Govern | 掛載並讀回 AES 0.11.0/r12（Owner 最新指定）、CKRS/Blueprint Compiler，鎖定來源、Owner、權限 | `evidence/toolchain/aes-r12-*`, `orchestration/goal-card.json`, `sources.json` | 版本/樹/digest 可讀回；來源 hash 一致 |
| S1 Parallel Discovery | 五條 lane 並行抽取藍圖、討論、PGF/AVD、AES 全棧、驗收/威脅 | `workstreams/A1..A5*.md` | 每 lane 有 locator、決策、衝突與 limitations |
| S2 Compile Full AMBP | 將語義整合為四 PACK、OpenSpec、acceptance、contracts、DAG | `AMBP/MASTER-BLUEPRINT.md`, `AMBP/blueprint/*`, `AMBP/bundle/*` | 全量內容、no placeholder、digest 可重算 |
| S3 Adversarial Audit | 破壞性缺漏、來源反向、覆蓋、防降級、可行性、治理、衝突、閉環 | `AMBP/r1/*`, `scripts/test_mutations.py` | 正向 PASS；突變全 fail-closed；RCA/修補/回歸紀錄 |
| S4 Acceptance & Publish | 結構驗收、manifest、secret scan、Git init/push、remote readback | `evidence/github/*`, `DELIVERY-MANIFEST.json` | 本地全綠；遠端 SHA/內容/digest 一致 |

## 2. Parallel Lanes（動態調整）

| Lane | 角色 | 主寫入範圍 | 交付 |
|---|---|---|---|
| A1 | Blueprint extractor | `workstreams/A1*` | 主軸需求、架構、WP/HG/PG/CR、來源 locator |
| A2 | Discussions synthesizer | `workstreams/A2*` | 歷史決策、衝突裁決、被拒方案、工具選型 |
| A3 | PGF/AVD/RCA specialist | `workstreams/A3*` | 五層、60 能力、Oracle 缺陷、雙 LOOP、AVD/視覺監督 |
| A4 | AES/toolchain/automation specialist | `workstreams/A4*` | AES r12 control plane、TRC/JIT/RCC/EDL/FSOC、單一 owner、無人值守 |
| A5 | Adversarial/acceptance reviewer | `workstreams/A5*` | 破壞性測試、威脅、權利、CI、治理過重與衝突清單 |

## 3. Regression / RCA loop

1. `scripts/verify_ambp.py` 驗證正向 bundle 與全量覆蓋。
2. `scripts/test_mutations.py` 在暫存副本建立破壞性突變，要求每個突變被拒。
3. 任何失敗：記錄 red evidence → RCA → 最小修補 → 重跑正向與全部突變。
4. 只有 0 failed / 0 unexpected pass 才進入 S4。

## 4. 單一 Owner / Main

- Owner：用戶；只由 Owner 決定權利、付費、公開發佈及產品範圍變更。
- Main：本 session 的唯一 canonical writer，合併所有 lane、更新 AMBP、簽出
  bundle digest 與 delivery manifest。
- 子代理：唯讀來源；不得發佈、不得修改 canonical AMBP、不得自簽 acceptance。
- Reviewer：fresh read-only context 審查；只提供 evidence，不寫終態。

## 5. 發佈安全

- GitHub token 只由本機憑證檔在記憶體/環境讀取，不寫入 argv、log、repo。
- push 前執行 secret scan；push 後 readback commit SHA、tree、bundle digest。
- 若 token 缺失/權限不足/網路阻斷，保留本地完整交付與 `BLOCKED` 證據。

> **Historical note (2026-12-23)**: this root PLAN records the earlier full-
> stack LOOP plan. The current AMBP R4 upgrade/closure plan and tasks are in
> `orchestration/loop-r4/` and `AMBP/r4/`; stages remain sequencing only and
> never replace final full-scope acceptance.

