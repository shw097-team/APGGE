# A4 — AES 0.11.0/r12 全棧、工具鏈與無人值守自動化審計

> 角色：A4（非 canonical 子代理工作稿；Main 已依 Owner 最新指令以 AES 0.11.0/r12 覆核）。
> 證據邊界：`TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY` / `host_authenticity_verified=false`。

## 1. 現行控制面

- Canonical control plane：`AES 0.11.0 / AMBP 2026.12.22-r12`
  (`C:\Projects\Agent_Workspace\AES_Workspace\AES`)。
- `python -B -m aes version` → `version=0.11.0`,
  `ambp_revision=2026.12.22-r12`, profile `aes-joint`。
- `python -B -m aes doctor --root .` → profile / AMBP bundle / version 均 ok；
  AMBP bundle digest `532f425b870fd474fb3af29e3d22c66d1c5b4f029209f5f7bd2b59555366dc9c`。
- `aes plan validate` 對 APGGE GoalCard + ExecPlan projection 回 `ok=true`、
  19 tasks T00–T18、0 warnings。
- `aes capability registry` 與 `aes profile show` 已取得並存於
  `evidence/toolchain/aes-r12-*.json`。
- `aes loop status` 在本機回 `FAIL_CLOSED`（FSOC anchor/raw-set/tree mismatch）；
  不把它宣稱 PASS，也不把 AES structural readback 當 APGGE 遊戲產品接受。

## 2. 工具鏈事實與未決 HOLD

- CKRS 版本 `0.7.0`、plugin tree
  `5419ce27e6eb5779fcafdb7d91f585e83d0dc8855af962ffb55fb73e483d7e46`。
  AES r12 `doctor --ckrs-root <0.7.0>` 實跑 `BINDING_MISMATCH`、exit 1，
  因 profile 期望產品 pin `0.6.0` / tree `6ec12a4d...`；列 WP00 Owner 決策。
- Blueprint Compiler 0.5.0 為 skill/四 PACK 契約，本機可執行編譯器為
  `pa-ases 0.1.0`；真實 compile/bundle-info 可重算 digest。0.5.0 executable
  runtime 不在本機，且 runtime 額外輸出已宣告的 `discovery.json`（7 檔含
  `bundle.json`，skill 文件說 6 檔）。不改 compiler 輸出，不冒充 0.5.0 runtime 已存在。
- Python `3.11.9`、Git `2.53.0` 與 AES r12 pin 相符；Node `24.19.0` 與 r12 pin
  `24.24.0` 不同，WP04/CI 必須明確 lock。
- GitHub CLI 不在本機；本次 repo 發佈使用 GitHub REST 與記憶體憑證，秘密不入
  repo/log/argv。

## 3. AES 全棧能力消費矩陣

| AES 能力 | APGGE 消費 | 留下證據 |
|---|---|---|
| Native Goal / Plan / PlanRevision | 目標、M0–M5、WP DAG、PlanRevision | GoalCard/Plan validate、DAG digest |
| Native Subagent | A1–A5 read-only 研究車道 | 封閉 workstream 檔案、Main merge |
| Native Worktree / Resume | 未來隔離修補與 resume | worktree/commit/checkpoint receipt |
| Blueprint Compiler | 四 PACK + bundle + DAG | compiler output、bundle-info |
| CKRS | 來源研究、技術調查、證據/RCA | query ledger、locator、limitations |
| OIRP / AIKD | 意圖重建、知識沉澱 | atoms/mapping/reuse refs |
| SBB-LI | Search-Before-Build/Reuse-First | candidate/fit-gap/why-reject/decision |
| TRC | 工具 named→pinned→probed→consumed→rollback | probe/consumer/rollback/license |
| JIT | trigger-based capability routing | per-task exact-set decision |
| RCC / FSCL / FSOC | requirement→capability→task→case 全閉合 | closure contract/ledger/coverage |
| Oracle Lock | freeze Target/Oracle/cases/holdout | immutable scope/oracle digest |
| EDL | red→patch→same Oracle green→regression | paired before/after manifest |
| FSAR | fresh read-only independent review | reviewer receipt/findings |
| LKG / rollback | 候選切換與回滾 | tested restore + digest |
| Mission Gate | trusted runner + same-digest acceptance | authentic Mission receipt only |
| CEE | 描述性比較 | no superiority claim/gate |

APGGE 不可重造這 16 項；只保留遊戲 domain contract、recipe、asset、QA evidence 與 adapter。

## 4. JIT / HARNESS / LOOP / Dynamic DAG

- **權威 vs 投影**：AES state DB / grant / lease / effect / acceptance 是唯一權威；
  `DAG.tsv`、`task-list.tsv`、`workstreams/` 只是可重建投影，不是第四 runtime。
- **HARNESS**：Main 唯一 canonical writer；A1–A5 只寫各自 `workstreams/*`，互斥 scope；
  正式 game 施工 lane 必須用 AES r12 的合法 `implementer/researcher/reviewer/verifier_readonly`
  role、≤4 lanes、worktree/base_commit 與 disjoint write scope，並取得 grant/lease。
- **JIT**：每 task 對全部能力產生 INVOKED/DEFER/NOT_TRIGGERED/BLOCKED/SKIPPED_BY_POLICY；
  未觸發需 trigger basis，不得變相刪除全量義務。
- **LOOP**：作者→結構/破壞性檢查→研究/RCA→修補→同 Oracle 回歸→驗收；同根因最多兩策略；
  UNKNOWN 先 reconcile，NOT_APPLIED 只一次重試。
- **Dynamic DAG**：task id 唯一、依賴存在、無 cycle/orphan/dangling；PlanRevision append-only；
  scope 變更走 versioned CR；Main 單一 merge。
- **無人值守停止條件**：憑證/權利/Owner 決策缺失、版本/digest/鏈路不符、grant/lease 失效、
  budget/time/attempt 到頂、無新證據停滯、視覺/GPU/rights gate 未證時自動 `HOLD/BLOCKED` 並保存
  checkpoint 與剩餘 cases；不得無限重試或人工隱形按鈕。

## 5. 不可宣稱 PASS

- 本任務完成的是 AMBP 編譯與結構自檢，不是遊戲產品、GPU、視覺 judge、A/B/C、FSAR 或 Mission
  已接受。
- AES doctor/version/plan ok 只證明相應結構可讀；AES loop status 仍 FAIL_CLOSED，不能稱
  integrated AES loop PASS。
- CKRS/Compiler/Node/provider 未通過各自 qualification 前只能保持 `HOLD/NOT_RUN`。
