# R58 Lane A3 — AES／AES-CKRS 控制面、JIT／HARNESS／LOOP 與工具鏈治理審查

> 角色：R58 全棧審查 lane A3（唯讀產品與 canonical；唯一寫入本檔）  
> 審查快照：2026-12-23 23:43（+08:00）  
> 審查基線：APGGE v0.3.0／HANDOFF 所述 R6 控制面；R58 新工具鏈聲明為 AES 1.0.0／AMBP 2026.12.23-r14 + CKRS 0.7.0  
> 宣稱邊界：本檔為本地 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY` 研究與治理審查；不是正式 AES Mission acceptance、host attestation 或 APGGE 新版本驗收。

## 0. 總裁決

1. **APGGE v0.3.0 的「AES 0.11.0/r12 + CKRS 0.6.0」控制面只到版本／doctor readback，沒有到全棧 LOOP 實際閉合。** R6 已把舊 R4 複製收據換成 fresh readback，但 AES r12 `loop audit` 的失敗仍被保留下來並移至 control-plane boundary；APGGE 目錄本身也不是可直接通過 AES 全棧 Loop Audit 的 AES-shaped root。

2. **R58 宣稱的 AES 1.0.0/r14 目前不是已封裝、已提交、可稱為完成的版本。** 實體是 dirty 的 `research/aes-v1.0.0-fullstack-2026-12-23` 原始碼工作樹：HEAD 仍在 `v0.11.0` commit、大量 v1 模組未提交、`core/AES.lock.json` 自標 `PACKAGED_AND_INSTALL_VERIFIED_LOCAL_NOT_TAGGED`，指定的 `core/toolchains/r14-toolchain.json` 不存在，對 AES 自身執行 `aes loop status --root <AES>` 回 `FAIL_CLOSED`。R58 對 AES 只執行了 `version`／`doctor`，沒有把它當成已完整落地的控制面執行。

3. **CKRS 0.7.0 的 JIT 研究引擎確實已部分執行。** `brief`、`jit-init`、四個 exact lexical `search` 都有真實產物；`jit-state.json` 目前只完成 `O0`，`O1` 為 READY，`O2..O8` 為 PENDING；`evidence-verify`、`report-audit`、`ledger-summary`、`manifest-build`、`manifest-verify` 尚未執行，exhaustive 六個必要交付檔也都尚未落地。

4. **R58 的 operational HARNESS／LOOP／動態 DAG 是「宣告式控制文件」，不是可執行控制面。** `GOAL-CARD.json` 不符合 AES 1.0.0 `validate_goal_card`；沒有 AES `GoalBinding`、`PlanRevision`、activation、LaneMatrix activation、ExecutionGrant、LaneLease、effect ledger、round/strategy receipt。`harness-contract.json` 無任何程式消費；`DAG.tsv` 與 `task-list.tsv` 是靜態表，11 個 task 全為 `READY`，沒有 evidence refs、attempts、exit gate、reopen 狀態或 verifier。真正有狀態機的只有 CKRS `O0..O8`。

5. **基線凍結不精確。** R58 README／GOAL／PLAN 宣告基線為 `v0.3.0` commit `d815803...`，但 `apgge-head-sha.txt` 實讀為 `6e95cea...`（v0.3.0 後一個 readback docs commit），工作樹另有既有修改；`evidence/loop/r58/baseline/` 與基線 manifest 均不存在。R58 尚未建立可重現的 exact subject snapshot。

6. **本輪沒有實際執行 External-First／TRC／SBB／RCC／EDL／FSOC／Oracle Lock／FSAR／Mission Gate 的控制面流程。** 搜尋詞命中與 lane 報告不是這些能力的 consumer receipt。舊 `AMBP/acceptance/toolchain-coverage.tsv` 仍綁 AES 0.11.0/r12 與 CKRS 0.6.0/0.7.0 drift，Greenware、Material Maker、LYGIA、ThreeNative、Rapier、DeepSeek vision 等多數 provider 仍是 `REFERENCE_ONLY_NOT_TRIGGERED`，沒有 R58 新版 delta 取代它。

7. **DDL 沒有可執行定義。** 在 AES 1.0.0/r14 原始碼、CKRS 0.7.0 plugin-dist、三份規劃文件與 R58 控制檔中沒有名為 DDL 的契約、模組或命令；只有 SQL 的 `ddl` 變數與一般 decision records。任何把 DDL 列為「已實作」或「AES 能力已消費」的說法都不成立。

8. **R58 的宣稱上限必須降為「CKRS-backed local audit / remedy design」。** 只有在補齊 AES schema 相容、可重播工具身份、literal gates、CKRS `O1..O8` 與 manifest／report-audit 證據、native subagent 收據、red-team disposition 後，才可提升為「完成 R58 控制面審查」；在此之前不得寫成 AES-activated full-stack mission 或「AES 全棧已使用」。

---

## 1. APGGE v0.3.0／HANDOFF 的控制面現況（AES 0.11.0/r12、CKRS 0.6.0）

### 1.1 真實成立的部分

- `AGENTS.md:15-20`、`HANDOFF.md:18-26` 明確把控制面寫成 AES `0.11.0`／AMBP `2026.12.22-r12`、CKRS `0.6.0` 顯式 readback，並維持 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY` 與 `can_accept_mission=false` 邊界。
- R6 的 fresh 證據確實存在：`evidence/loop/r6/baseline/aes-version.json` 回 `0.11.0 / r12`；`aes-doctor.json` 回 `ckrs_live_binding.status=VERIFIED_READBACK`、observed/expected tree 都是 `0.6.0` 的 `6ec12a...`；`aes-profile.json` 顯示 M0–M4、single canonical writer、disjoint write scope 與 5 次 engineering loop／2 策略上限。
- R6 沒有再拿 R4 的舊收據冒充新 readback；這一點比 R5 明確改善。

### 1.2 真實限制

1. **doctor 不是全棧 LOOP。** AES 自身文件明定 doctor 為 read-only structural，無 host attestation／formal qualification；`aes-1.0.0-doctor.json:15-24` 的 CKRS 綁定也自標 `CLI_VERSION_AND_TREE_READBACK_NOT_ATTESTATION`。版本 readback 不能證 RCC、TRC、JIT、EDL、FSOC 全部通過。
2. **r12 loop audit 失敗未消失。** `AMBP/r6/FINDINGS.tsv:16`（R6-F15）與 `AMBP/r6/TRC-DELTA.tsv:4` 記錄：r12 loop audit 曾 `FAIL_CLOSED`，R6 把它列為 external/control-plane boundary，remaining state 仍是 `R5_TRC_TABLE_MIGRATION_AND_AES_LOOP_GAP_OPEN`。`workstreams/loop-r6/A2-toolchain-governance-audit.md:166` 記下 FSOC anchor/subject digest mismatch 的原始錯因。這是敞開的治理缺口，不是已修補。
3. **APGGE root 不是 AES loop root。** 以 AES 1.0.0 對 APGGE 根執行只讀 `aes loop status --root C:\Projects\Agent_Workspace\APGGE_Workspace`，回 `FAIL_CLOSED`，錯誤為 `PROFILE_MISSING`、`RCC_ERROR:CLOSURE_CASES_INVALID`、`TRC_ERROR:TRC_REGISTRY_MISSING`、`JIT_ERROR:JIT_DECISIONS_MISSING`、`EDL_ERROR:EDL_REPORT_MISSING`、`FSOC_ERROR:FSOC_SCOPE_MISSING`。AES `loop_audit.py:62-190` 硬讀 AES 形狀的 `core/profiles/aes-joint.json`、`AMBP/sources.json`、`AMBP/acceptance/cases.tsv`、`core/toolchains/r14-toolchain.json`、`evidence/r14/...`，APGGE 的 R5/R6 表不具此介面。
4. **TRC／SBB 沒有從 R5 遷移到新控制面。** `AMBP/acceptance/toolchain-coverage.tsv:2-6` 仍寫 AES 0.11.0/r12 與 CKRS 0.6.0／0.7.0 drift；`:51` 的 `WORK-01`（AES 全棧能力實際消費）仍是 `REFERENCE / REFERENCE_ONLY_NOT_TRIGGERED`；`:19-45` 的 Greenware、ThreeNative、Material Maker、LYGIA、Khronos validator、DeepSeek 等仍是 `REFERENCE_ONLY_NOT_TRIGGERED`。R6 只加 `AMBP/r6/TRC-DELTA.tsv`，沒有重建 canonical coverage／TRC ledger；這是歷史相容策略，但產品仍不具「工具已消費」的事實。
5. **R6 106/106 只是 R6 自己的 structural rubric。** `workstreams/loop-r58/evidence/baseline-verify-r6.txt` 重跑得 `STRUCTURAL_PASS_ONLY, 106/106`，但這只證明 R6 verifier 的欄位/檔案/hash 條目通過；它不證明 AES RCC/TRC/JIT/FSOC 全棧或外部盲審已完成。AGENTS/HANDOFF 的 remaining gates 與 `AMBP/r6/EXTERNAL-GATES.md:11-21` 明確保留 EXT-01/02/03/04/05/06/07/10。

### 1.3 對控制面現況的裁定

APGGE v0.3.0 的真正控制面狀態是：

- **AES 0.11.0/r12**：版本、profile、doctor 與 CKRS 0.6.0 tree readback 真實；**完整 AES LOOP 未通過**，RCC/TRC/JIT/EDL/FSOC 沒有在 APGGE root 實際閉合。
- **CKRS 0.6.0**：tree pin 真實，但 R6 只有 readback，沒有以 CKRS 0.6.0 建立並驗證新的 R6 研究 DAG；R6 證據是 auditor 產物與 verifier 檢查，不是 1:1 的研究編排收據。
- **AES 全棧要求**：在 APGGE 仍屬目標／邊界聲明，不是已落地事實。

---

## 2. 新版 AES 1.0.0/r14 + CKRS 0.7.0：能力真身與 R58 實際使用

### 2.1 工具身份真身（高信心）

#### AES 1.0.0 / r14

- 原始碼 API 回 `__version__ = "1.0.0"`、`AMBP_REVISION = "2026.12.23-r14"`（`AES_Workspace/AES/src/aes/__init__.py:3-5`）；`evidence/loop/r58/toolchain/aes-1.0.0-version.json` 與 `aes-1.0.0-doctor.json` 和它一致；doctor 的 CKRS live binding 在帶 `--ckrs-root` 的執行中為 `VERIFIED_READBACK`、tree `4da41...`（`:15-24`）。
- **但這不是乾淨的 1.0.0 release**：`AES` git HEAD 是 `v0.11.0` commit `6a11fa9` 上的分支 `research/aes-v1.0.0-fullstack-2026-12-23`；`git status` 顯示 38 個 tracked files 已修改、大量 v1 模組與 `v1/` tests 為 untracked；`core/AES.lock.json:4,20` 自標 `PACKAGED_AND_INSTALL_VERIFIED_LOCAL_NOT_TAGGED`，不是 tag／released。
- **自身工具鏈封閉失敗**：`core/AES.lock.json:229` 與 `core/profiles/aes-joint.json:191` 指向 `core/toolchains/r14-toolchain.json`，但該檔不存在（`core/toolchains` 只有 r10/r11/r12）。在 AES 根實跑 `python -B -m aes loop status --root <AES>` 得 `FAIL_CLOSED`：`TRC_REGISTRY_MISSING`、`RCC_CLOSURE_CASES_INVALID`、`JIT_DECISIONS_MISSING`、`EDL_REPORT_MISSING`、`FSOC_TRUST_ANCHOR_MISSING` 等。
- **封裝不一致**：`AES/plugin-dist/aes/plugin.json` 被改成 `version 1.0.0`，但 `plugin-dist/aes/runtime/src/aes/__init__.py` 實讀仍是 `0.11.0 / 2026.12.22-r12`；`AMBP/r14/FULL-SCOPE-ACCEPTANCE.json`、`AMBP/r14/SELF-CHECK-REPORT.md`、`evidence/r14/loop-audit.json` 不存在。R58 引用的是 source checkout，不是已驗證封裝 runtime。

#### CKRS 0.7.0

- `CKRS plugin-dist/ckrs/plugin.json:4` 為 `0.7.0`；`evidence/loop/r58/toolchain/ckrs-0.7.0-version.json` 回 `plugin_tree_sha256=4da41ade...`，`ckrs-0.7.0-plugins.json` 列出已載入 commands（含 `brief`、`jit-init`、`jit-advance`、`search`、`evidence-verify`、`report-audit`、`manifest-verify`），是真實可執行 plugin-dist。
- **但不是 committed／tagged 0.7.0**：`AES-CKRS` git HEAD 仍在 tag `v0.6.0` commit `1323841`，`git diff` 只有 `plugin-dist/ckrs/plugin.json` 的版本字串由 `0.6.0` 改為 `0.7.0`，另有一個 untracked `releases/ckrs-0.7.0-skills-plugin.zip`；研究 JIT/report-audit 程式在 `HEAD` 已存在。它不是 0.7.0 commit/tag，其「tree hash」是 dirty plugin-dist 的內容樹 hash。
- 因此新工具鏈身份只能標為 `LOCAL_CANDIDATE_TREE_READBACK`；不能標為正式發佈版已安裝。

### 2.2 R58 真正執行到哪裡

| 控制面項目 | 已落地證據 | 真實狀態 |
|---|---|---|
| AES 版本／doctor | `evidence/loop/r58/toolchain/aes-1.0.0-version.json`、`aes-1.0.0-doctor.json` | **已執行，readback-only**；只證原始碼 API 版本與 CKRS tree binding |
| CKRS 版本／plugin commands | `ckrs-0.7.0-version.json`、`ckrs-0.7.0-plugins.json` | **已執行**；plugin command 載入無錯 |
| CKRS Brief | `evidence/loop/r58/ckrs-run/brief.json`（524 行，exhaustive，11 維度） | **已執行**；`research_mode=exhaustive`，預算全為 `PROJECTED_NOT_ENFORCED`／`ADVISORY` |
| CKRS JIT register | `evidence/loop/r58/ckrs-run/jit-state.json` | **已初始化**；只有 `O0=DONE`，`O1=READY`，其餘 PENDING；`triggered=false`、`gaps=[]` |
| CKRS search | `.../searches/{acceptance-gaps,intent-requirements,runtime-art-gameplay,toolchain-governance}/query-ledger.json` | **已執行 4 次精確 lexical（ripgrep）查詢**，每次 status=`LIMITED`；不是 QMD/hybrid，也不是語義覆蓋證明 |
| CKRS evidence-verify／report-audit／manifest | 無 | **未執行**；`report-audit.json`、`query-summary.json`、`delivery-manifest.json`、exhaustive 六必要交付檔全缺 |
| AES strict Goal／Plan／activation | 無 | **未執行且不相容**；見 §3 |
| AES RCC／TRC／JIT-seven-duty／EDL／FSOC | 無 | **未執行**；舊 APGGE R5/R6 表不能代替 |
| AES operator/web intake | 無；只有 A5 尚待產出 | 快照時 web 來源未 materialize；`operator-fed` 僅在 scope 宣告 |

### 2.3 新版 AES 1.0.0/r14 實際提供的能力（程式碼存在）

- `src/aes/jit_v1.py:27-64`：七項 duty（Context、Skill、Harness、Trajectory、ToolRealization、Verification、Evolution），每 task exact-set；要求 invocation／consumption receipts、digest chain，Harness／Trajectory 必須綁 `NATIVE_CODEX`（`:1-11`）。
- `src/aes/sbb_v1.py`：SBB decision record validation、fit-gap、consumer receipt、dual consumption、install grant；`src/aes/tools_v1.py`＋`tool_realization.py`：TRC obligation／receipt／anti-degradation；`src/aes/closure.py`：RCC projection／ledger verify；`src/aes/loop_audit.py`：DOP/RCC/TRC/JIT/EDL/FSOC 整合 structural audit；`src/aes/orchestrator.py`：activate/ticket/grant/verify/result/reviewer accept；`src/aes/binding_v1.py`：live version matrix；`src/aes/governance_v1.py`：CR／owner decision／CEE policy／ruleset／governance overhead。
- **限制**：這些是 candidate 原始碼，不是已驗證封裝；R58 未執行其中任何治理鏈。`loop_audit.py:62-190` 甚至要求 AES root 的特定檔與 r14 registry，對 APGGE root 直接 `FAIL_CLOSED`。

### 2.4 CKRS 0.7.0 已載入能力（程式碼存在）

- 研究 JIT：`jit-init` → `O0..O8`，缺口才加入 `O1b/O3b`，O6 只有 trigger 才可 DONE（`ckrs_runtime/jit.py:16-67,306-368`）。
- `report-audit`：檢查要求的 dimensions、locator count、來源檔名覆蓋率、explicit file:line 邊界；限制明定「filename mentions, not substantive reading／does not prove semantic truth」（`ckrs_runtime/audit.py:257-437`）。
- `evidence-verify`：四軸 `provenance/independence/semantic_alignment/challenge`；材料級 `VERIFIED` 需 ≥2 獨立來源＋quote-bound semantic_alignment＋非空 challenge；operator-fed 不可升格 direct fetch（`ckrs_runtime/r5_contracts.py`、skills 契約）。
- `manifest-build/verify`：相對路徑 SHA-256／bytes、missing/unlisted/drift/path safety；`ledger-summary`：由所有 query-ledger 重算。

---

## 3. 原規劃／AES 全棧要求 vs R58 的逐項符合度

### 3.1 對照表

| 控制面要求 | 原規劃／AES 1.0 定義 | R58 實物 | 裁定／Gap |
|---|---|---|---|
| GoalCard／Native Goal | 必要 GoalCard 含 `goal_id/mission_id/objective/acceptance_ref/scope_ref/source`；main 唯一 writer；v2 需 GoalBinding | `orchestration/loop-r58/GOAL-CARD.json` 自訂 schema，缺 `acceptance_ref/scope_ref/source` | **FAIL_SCHEMA**：直接呼叫 AES 1.0 `validate_goal_card` 得 `GOAL_CARD_INVALID: goal_card.acceptance_ref 必須是非空字串`；不是 AES 合法 GoalCard |
| PLAN／ExecPlan | AES `validate_plan` 要 `plan_id/goal_id/plan_version/status/change_reason`，每 task 要 `id/lane/write_scope/expected`；append-only `PlanRevision` | `PLAN.md` 為敘事 Markdown；`task-list.tsv` 欄位為 `task_id/stage/title/depends_on/owner/write_scope/expected/state` | **NOT_BOUND**：無 ExecPlan JSON、無 lane 欄、無 revision/digest、無 CAS；`DAG.tsv` 11 row 唯一且無環，但只是普通 TSV |
| Activation／LaneMatrix／HostReceipt | AES activation 驗 GoalCard＋ExecPlan＋LaneMatrix＋HostReceipt＋CKRS binding；AES r12 profile 另要求 M2–M4 的 host receipt | 只有 `harness-contract.json` lane 名稱與 `GOAL-CARD.parallel_subagent_execution` | **未執行**：無 `host_receipt`、無 LaneMatrix、無 activation、無 state.db |
| ExecutionGrant／LaneLease／effect | grant 每次執行前新鮮檢查；stable effect id；UNKNOWN 先 reconcile；rollback | 無 grant／lease／effect receipt、無 state.db | **未執行**；「不可重試 UNKNOWN」只出現在契約文字，無機器檢查 |
| 多子代理並行 | A1–A5＋R1；child read-only、disjoint write scope、Main 唯一 writer；native spawn/wait receipts | GOAL 要求 A1–A5＋R1；本 lane A3 實際在運行；快照時 disk 只有 `INPUT-prior-rca.md` 與 Main 的 baseline evidence，A1/A2/A4/A5/R1 未落檔 | **部分／證據不足**：任務分派真，但無 native spawn/return receipt；不能由 GOAL 文字證明 5 lane 並行 |
| CKRS Research DAG | CKRS 0.7.0 `O0..O8` executable；`O1b/O3b` 由 O4 gap 動態加入；`O6` trigger 才跑 | `brief.json`＋`jit-state.json`；O0 DONE，O1 READY，O2–O8 PENDING | **部分**：真正 executable JIT DAG，但目前只完成初始化與 O0；後續 O1–O8 未完成 |
| AES JIT 七 duty | `jit_v1.py` per-task exact set（Context/Skill/Harness/Trajectory/ToolRealization/Verification/Evolution）＋invocation/consumption receipts | 無 routing decisions、無 task_features、無 receipt | **未執行**：R58 文字上的「JIT」只是 CKRS 研究 DAG，不是 AES 1.0 JIT 七 duty |
| HARNESS | 可執行的契約消費、exit gate、timeouts、sandbox/isolation、receipt、retry/per-root-cause 限制；或 AES `Harness` duty 綁 NATIVE_CODEX | `harness-contract.json` 只有 JSON 欄位描述與 3 個 round policy 數字；無程式讀取、無 hook/exit code | **僅列名**：無 executable harness；把它稱為「HARNESS 已實作」不成立 |
| LOOP | 失敗 gate 重開 task；3 delivery rounds／5 engineering loops 分層；同根因策略≤2；不新增 scheduler | `PLAN.md:35-36` 說「failed gate reopens task」；`task-list.tsv` 全部 READY；無 round state／reopen log | **僅列名**：沒有 loop state machine、沒有實際 round counter、沒有 task reopen 證據；只有 CKRS O-loop 是真 |
| RCC | `closure.py` 需求→能力→任務→DAG→AC→raw exact-set；contract digest/plan revision；fail-closed | 無 AES closure contract/ledger；APGGE R5/R6 `cases.tsv`/verifier 不是 AES RCC schema | **未執行**；`aes loop status --root APGGE` 回 `RCC_ERROR:CLOSURE_CASES_INVALID` |
| TRC | 1) preflight、pin、probe、實際 consume、rollback；2) qualified≠active，active 需 consumer receipt；3) current table 要更新 | 僅 AES version/doctor 與 CKRS version/plugins readback；沒 TRC r14 registry；舊 `AMBP/acceptance/toolchain-coverage.tsv` 仍 AES0.11/CKRS0.6 | **部分 readback，非 TRC 完成**：CKRS tree 有讀回、AES 版本有讀回；沒有 r14 TRC obligation/consumer receipt；舊 provider 仍 REFERENCE_ONLY |
| SBB | 選前評估 fit-gap／candidate／pin／license／authority／consumer／rollback；不可靜默換工具 | R58 無 SBB decision record；只有被動版本讀回與 A5 待研究 | **未執行**；外部工具／新控制面選型沒有 SBB-LI record |
| EDL／LOOP A+B | 真實缺陷→RCA→修補→同 Oracle 回歸→量測；LOOP A 遊戲改善、LOOP B 能力改善 | R58 是 audit，不修產品；`stop_conditions` 要求紅隊未解 critical 不得完成；尚無 EDL report | **範圍外（audit-only）／未執行**；不能以 R6 歷史證據冒充 R58 EDL |
| FSOC／Oracle Lock／FSAR／Mission Gate | 凍結 scope/oracle、external anchor、獨立 FSAR、Mission Gate；不能以 local PASS 稱正式接受 | R58 明確 `claim_boundary` 不作 formal acceptance；無 FSOC/FSAR/Mission | **未執行且邊界正確**：R58 沒有越過 claim ceiling；但治理上仍缺 scope freeze 的可驗證 digest |
| 基線凍結 | 固定 exact commit＋樹 digest＋dirty state＋不可變 snapshot；後續讀同一 snapshot | 宣告 `d815803`；實讀 HEAD `6e95cea`；工作樹有 M 修改與 R58 untracked；無 baseline manifest | **FAIL_FREEZE**：基線不唯一；需在 R58-00 補 exact subject snapshot 或把宣告改為 `6e95cea + dirty overlay` 並記 hash |
| 版本對齊 | AES 1.0.0/r14＋CKRS 0.7.0 版本／tree／plugin identity 清楚、doctor／loop 可重播 | AES source `1.0.0` 但 plugin-dist runtime `0.11.0`、dirty、r14 toolchain 缺、loop FAIL；CKRS 0.7.0 只有 dirty plugin.json bump，HEAD 仍 v0.6.0 | **FAIL_ALIGNMENT**：version readback 真，但 release/pin identity 不成立；R58 需把工具標為 local candidate tree |
| 證據門禁 | 材料 claim 有 exact locator、raw output、exit、hash；來源獨立性與 challenge 分軸；report-audit 覆蓋檢查 | 4 個 lexical query-ledger 為 `LIMITED`；無 evidence-verify；無 report-audit；無 source-manifest；無 reverse-audit；無 query-summary | **未完成**：CKRS search 只證明找過候選 locator，不證明 semantic truth |
| Owner CR／authority | scope/benchmark/必要 gate/外部 provider 變更需 Owner CR；不得自動降 scope | GOAL 有 Owner=user、claim boundary；無 CR register／Owner decision receipt；A5 未落檔 | **不足**：無正式 CR 記錄與 owner decision disposition；需把「audit-only、external gate open」寫成 audited decision register |
| Artifact ownership | Main 唯一 canonical writer；child 單一報告；不可同時寫同一路徑 | `README/GOAL/harness-contract` 已指定 Main、A1–A5、R1 分工；本 A3 只讀且只寫本檔 | **成立（以本次 lane 觀察）**；但缺 per-artifact ownership table 與 snapshot hash；並行期間 Main 修改 canonical 檔案可造成 lane 讀到漂移基線 |
| Round／effect 上限 | 3 delivery rounds、5 engineering loops、2 strategies/root cause、UNKNOWN 先 reconcile | `harness-contract.json:36-40` 只寫 `max_main_integration_loops=5`、`max_strategies_per_root_cause=2`、`unknown_effect_retry=false`；無 state/counter | **僅政策文字**；未分層 delivery/research/rework，`state=ALL READY` 無 attempts |
| Rollback | 每次 external tool／control-plane adoption 有 rollback ref；候選失敗可撤回 | `GOAL-CARD` 只提保留歷史、不動產品；無工具回滾 receipt、無 baseline restore script/commit | **不足**：至少需記 AES0.11/r12＋CKRS0.6 為 fallback，並把 R58 產物隔離在未 commit 層 |

### 3.2 明確矛盾

1. **「AES 1.0.0/r14 已使用」矛盾**：`GOAL-CARD` 與 `harness-contract` 宣告 AES 1.0.0/r14；但 AES 自己 `loop status` 為 FAIL_CLOSED，且 R58 只執行 `version/doctor`，無任何 AES plan/orchestration/LOOP receipt。版本字串可讀不代表控制面可用。
2. **「HARNESS／LOOP」矛盾**：檔案名與 PLAN 文字稱 HARNESS／LOOP，但無程式消費、無 gate exit、無 task state 更新；`task-list.tsv` 11 列都是 READY。可執行的是 CKRS 研究 DAG，不是 R58 工作 DAG。
3. **「基線凍結」矛盾**：README/GOAL 的 `d815803` 與實際 `6e95cea` 不同；`apgge-git-status.txt` 未含當前 pre-existing 修改；baseline manifest 不存在。兩者不可能同時是 exact freeze。
4. **「多子代理並行」證據矛盾**：任務表要求 A1–A5 並行；快照時 disk 無 A1/A2/A4/A5 檔，也無 native spawn/return 收據。文字要求不等於已執行證據；本 A3 進程存在只能證明 A3 被派發。
5. **「external research」覆蓋矛盾**：`brief.json`/`scope.json` 宣告 operator-fed web root（`:26`）與 2026-11-01 至 2026-12-23 時間窗，但快照時沒有 `operator-fed-intake`、web capture 或 A5 報告。在此前不能說外部研究已納入。
6. **「model/工具 hotness」不矛盾**：R58 是審查 session，不負責安裝新工具；但把「版本讀回」寫成「工具鏈已使用」才是 claim drift。

### 3.3 過度設計與 Harness Tax 風險（已觀察，不是假設）

- **雙 DAG 重複**：CKRS `O0..O8` 有真實狀態機；R58 `DAG.tsv` 另有 11 任務 DAG 但無狀態欄位。兩者沒有 task mapping、沒有共享 evidence ref，形成兩套義務真相。Main 需要手動維持，會出 stale／「已寫報告但 JIT 仍 PENDING」不同步。
- **控制文件先行、研究產物滯後**：快照已有 6 個 orchestration 控制檔＋brief（15 KB）＋jit-state（10 KB）＋4 個 query ledger，但 `O1` 仍未 DONE，6 個 exhaustive 必要交付檔為 0。這是典型的治理表面積先於可消費成果；對 A3 範圍是 Harness Tax。
- **預算欄位只有投影**：brief 有 6 類 budget（wall/token/cost/retry/subagent/experiment），但全部 `PROJECTED_NOT_ENFORCED`／`ADVISORY`；scope 另重複一份 limit；harness 又重複 subagent/lane/round 政策。三個來源不一致（例如 CKRS subagent limit 10 vs lane 名單 6），沒有任何 runtime enforcement。
- **自訂 schema 複製 AES 概念**：`GOAL-CARD` 自寫 owner/canonical_writer/lanes/constraints，但不含 AES 必要欄位與 digest；等於重造一個無法被 AES 解析的 GoalCard。這是「形式借用 AES，實質繞開 AES schema」的 overhead，不是有效 HARNESS。
- **Markdown 代替 plan state**：`PLAN.md` 與 `task-list.tsv` 不可被 `validate_plan` 消費；`PLAN.md:30-36` 同時說明 CKRS DAG 與 R58 DAG，責任重疊。應保留一份機器可驗證據，其他只做投影。
- **過度宣告「full-stack」**：把「AES version/doctor + CKRS brief/lexical search」命名為 AES full-stack LOOP，將使後續團隊對已完成治理量產生錯誤判斷；這是本次最實質的 Harness Tax（管理訊號失真）。

---

## 4. 特定能力：哪些有實作、哪些只是列名／reference-only

| 能力 | 工具真身有沒有？ | R58 有沒有消費？ | 裁定 |
|---|---|---|---|
| **External-First** | 這不是單一程式，是規劃原則；三份原規劃與 `GOAL-CARD` 都寫明；APGGE coverage 有 provider 矩陣 | R58 只搜尋詞（`External-First` 查詢）與 A5 待辦；沒 provider 選擇、probe、consume | **產品：未達成；R58：只列名／研究待辦**。Greenware 等仍 `REFERENCE_ONLY_NOT_TRIGGERED`；R58 audit-only 可接受「本輪不實作」，不可假稱已達成 |
| **TRC** | AES `tools_v1.py`＋`tool_realization.py`＋r14 registry 契約存在；但 AES r14 registry 檔不存在 | R58 只有 AES/CKRS `version/doctor` 讀回；無 TRC obligation、consumer receipt、rollback；舊 `trc-ledger.tsv` 是 R5 | **工具能力：程式存在但自身未閉合；R58：未實作 TRC，僅 readback** |
| **SBB** | AES `sbb_v1.py` 與 planning 的 SBB-LI 角色存在 | 無 SBB decision、無 fit-gap、無 consumer receipt | **未實作／未消費**；僅文字角色 |
| **JIT** | CKRS 0.7.0 `O0..O8` JIT DAG 真實；AES `jit_v1.py` 七 duty 真實 | CKRS `jit-init` 已跑、O0 DONE；AES 七 duty 無 routing、無 invocation/consumption | **CKRS JIT：已實作但只完成 O0；AES JIT：未消費；HARNESS 字樣不是 JIT receipt** |
| **RCC** | AES `closure.py` 存在；需 AES sources/cases/ledger schema | 無 closure contract、無 ledger、無 `aes closure verify`；R6 207 cases 不是 AES RCC | **未實作／未消費** |
| **DDL** | 無獨立契約/模組/命令；AES/CKRS/三份 planning/R58 均無 DDL 定義（只有 SQL `ddl` 變數與一般 decisions） | 無 | **不存在此能力；不可列為實作或 reference**。若要保留此名，Main 必須先把它定義為 SBB／control_ledger 的具體 schema，否則從名詞表刪除 |
| **evidence-verify** | CKRS 0.7.0 已實作（四軸、>=2 獨立 origin、semantic alignment、challenge） | 無執行、無 receipt | **工具：已實作；R58：未執行** |
| **report-audit** | CKRS 0.7.0 已實作（dimension、locators、source inventory、strict coverage；明定非語義真值） | 無 `report-audit.json` | **工具：已實作；R58：未執行** |

---

## 5. 可執行控制面 Remediation

以下由 Main／Owner 在 R58 或下一明確授權 session 執行；A3 僅提出，不寫其他檔案、不修改 AES/CKRS。

### R-01 版本與信任邊界對齊（P0）

1. **AES**：將目前 dirty 的 v1 原始碼樹先記錄為 `AES_LOCAL_CANDIDATE_TREE`（記錄 `git HEAD=6a11fa9`、branch、dirty 檔清單、檔案樹 digest）；要稱 `AES 1.0.0/r14 released` 之前，Main 必須完成 commit/tag，且令 `plugin-dist/aes/runtime/src/aes/__init__.py`、`plugin-dist/aes/plugin.json`、`core/AES.lock.json`、`pyproject.toml`、profile 全部一致，同時產生並驗證 `core/toolchains/r14-toolchain.json` 與 `aes loop audit` 成功。否則所有 R58 文字只能寫 `AES 1.0.0/r14 source readback only; loop audit FAIL_CLOSED`。
2. **CKRS**：將 0.7.0 dirty plugin-dist 的 tree hash（`4da41...`）標為 `LOCAL_CANDIDATE_TREE`；要稱正式 0.7.0，建立 commit/tag 並把 plugin manifest 變更納入版本證據。保留 v0.6.0 tag 與舊收據不可改寫。
3. **工具 identity 收據**：`evidence/loop/r58/toolchain/TOOLCHAIN-LOCK.json` 記 `name`、`version`、`commit`、`tag`（可空）、`dirty`、`tree_sha256`、command、cwd、exit、stdout/stderr hash、canonical invocation。AES doctor 命令必須帶 `--ckrs-root <plugin-dist>`；現行 harness-contract 的 invocation 沒有參數，直接重播會得到 `ckrs_live_binding: checked=false/NOT_PROVIDED`，不能通過 live binding。
4. **Rollback**：保留 AES 0.11.0/r12 與 CKRS 0.6.0 tree `6ec12a...` 作已發布回退點；新樹失敗時回復該 pin，不覆寫任何歷史 tag／ZIP。

**驗收**：`aes-1.0.0-doctor.json` 的 live binding 在合約命令可重播為 `VERIFIED_READBACK`；AES 自身 `loop status` 不再因缺 r14 registry／decisions／EDL 而 FAIL（或清楚標 `AES_LOOP_NOT_READY` 並禁止「AES full-stack」宣稱）。

### R-02 若宣稱 AES-managed，必須通過 AES schema 與 activation（P0）

1. `orchestration/loop-r58/GOAL-CARD.json` 補齊 `acceptance_ref`、`scope_ref`、`source`（無 host receipt 時用 `PORTABLE_GOAL`），以 AES 1.0 `validate_goal_card` 實際回 `ok`。
2. 建立機器可讀 `ExecPlan`（`plan_id`、`goal_id`、`plan_version`、`status`、`change_reason`、`tasks[]`）；每 task 必有 `id`、`lane`、`write_scope`、`expected`、`depends_on`。以 `python -B -m aes plan validate` 驗證；由 `task-list.tsv`／`DAG.tsv` 作唯讀投影，避免雙真相。
3. 需要 claim AES activation 時，依 AES 1.0 執行 `plan bind-goal` / `plan import-native` → `orchestrate activate`（M2，附 GoalBinding、PlanRevision、LaneMatrix、HostReceipt）→ 發 ticket → `orchestrate grant`；child lane 執行前 `orchestrate verify-grant`，任何 DENY 立即停。沒有這些 receipt 時，R58 的正式狀態只能標 `CKRS_BACKED_AUDIT_NOT_AES_ACTIVATED`。
4. **Rollback**：activation／grant 失敗時不寫 effect；保留前置 `Portable GoalCard` 與人工審查記錄，不使用自簽 PASS。

### R-03 凍結精確基線（P0）

1. 以 `git rev-parse HEAD` 與實測握手把宣告基線改成實讀值：目前為 `6e95cea...`（若 Owner 要求以 `v0.3.0` release commit 為準，就把 `d815803...→6e95cea...` 的 11 檔 docs 變更明列為允許 overlay，不能口頭混合）。
2. 建 `evidence/loop/r58/baseline/SUBJECT-SNAPSHOT.json`：包含 commit、tree hash、dirty path/status、untracked R58 目錄排除規則、每個被讀 canonical 檔案 SHA-256、時間；若可，唯讀 copy 到 `workstreams/loop-r58/snapshot/` 或使用 git worktree／archive。紀錄 pre-existing `APGGE_0.2.5_一鍵啟動.html` 修改是否列為 baseline，並保證 lane 讀同一快照。
3. **驗收**：所有 lane 引用的行號與 hash 對同一 snapshot；Main 重跑 `git diff --exit-code`／manifest 驗證無漂移。

### R-04 將 HARNESS／DAG 縮成最小可執行且不造第二 scheduler（P1）

1. 保留 CKRS `O0..O8` 為唯一研究狀態機；R58 任務表只作投影，新增欄位 `state`（READY/ACTIVE/DONE/BLOCKED）、`gate_id`、`acceptance_ref`、`rollback_ref`、`last_attempt`、`evidence_refs`，或完全由 AES PlanRevision 生成。
2. 建立只讀 verifier（可為 `scripts/verify_r58.py`，由 Main 在授權下新增）：檢查 DAG acyclic、task owner/write scope、所有 required output 存在與 hash、CKRS O0–O8 狀態、report-audit 與 manifest 驗證、red-team finding 無 OPEN_CRITICAL、claim boundary。它只讀 receipt，不另建 scheduler。
3. 將 `harness-contract.json` 縮成實際被 verifier 消費的欄位：每個 gate 的 command、expected exit、evidence path、timeout、retry cap、rollback；移除未消費的裝飾欄位。三個 limit 來源合併：`max_engineering_loop_iterations=5`、`max_delivery_rounds=3`、`max_strategies_per_root_cause=2`；另列 `max_ckrs_gap_rounds`，不得再出現互相矛盾的 `subagent=10 vs lanes=6` 無消費註記。
4. **Harness Tax 對策**：R58 只產出一份 Main canonical 整合報告＋A1–A5/R1 必要 lane 報告＋CKRS exhaustive 必要 artifacts；不再複製同義的 GOAL/PLAN/README 控制敘事，將所有狀態放在機器可驗檔案，敘事引用它。

### R-05 補齊 literal required gates 與 Owner CR（P1）

以下 gate 必須逐項有 exit／receipt，任何一項缺即封鎖後續 stage：

- **G0 Tool & baseline identity**：R-01、R-03 通過；dirty tree 已標記。
- **G1 Authorization**：Owner 授權與 scope/claim ceiling 落地；無 CR 不擴 scope。
- **G2 Native lanes**：A1–A5＋R1 檔存在，native spawn/return receipt 或明確 `LOCAL_NON_ATTESTED` 記錄；write scope 不相交。
- **G3 CKRS research closure**：`O0–O8` 完成（或 `BLOCKED` 明列）；`search` ledger 標明 `exact_lexical/LIMITED`；`evidence-verify` 對高風險 claims 執行（無兩獨立來源時回 `INSUFFICIENT`，不得填 VERIFIED）；`report-audit`（strict）與 `manifest-verify` ok。
- **G4 Tool governance**：R58 的 AES/CKRS 狀態不是 readback 冒充 qualified；TRC/SBB 若要使用新版本，提供 obligation/receipt/rollback；否則明寫 `NOT_TRIGGERED_IN_AUDIT_ONLY_SESSION`。
- **G5 Product baseline truth**：非變動重驗（build/unit/E2E/R6 verifier/claims/rights）有 raw 與 exit；不把 106/106 寫成外部接受。
- **G6 Red-team / contradiction**：R1 review 與 Main disposition 存在；所有 hard contradiction 要嘛修正 receipt、要嘛記 Owner decision／OPEN，不得靜默結案。
- **G7 Delivery**：`deliverables/APGGE-R58-*` 與 `workstreams/loop-r58/*` 有 manifest／hash；task/DAG 最終狀態非全 READY；無 `O` 節點仍 PENDING 卻宣稱完成。

**Owner CR register**：Main 在 `workstreams/loop-r58/OWNER-DECISIONS.tsv`（需授權）或最終報告內列 CR-ID、決策、影響的 requirement/benchmark、Owner、日期、rollback；至少涵蓋：AES dirty candidate 是否可作 R58 控制面、CKRS 0.7.0 tree 是否可採、外部工具/Greenware/provider 是否啟動、R58 是否只做 audit 不修產品。任何 scope 變更不得在 lane 內自行改寫。

### R-06 未來實作 session 的 External-First／TRC／SBB 對策（R58 後）

1. 在實作 session 開始前，依 SBB-LI 為 Greenware／Blender／Material Maker／LYGIA／ThreeNative 等建立一份 `SBB_DECISION`（候選、fit-gap、pin、license、authority、consumer、rollback、why-reject）；不要把 SBB 候選升為 Active。
2. 對每個實際採用的外部 provider 建 TRC receipt：command/argv、cwd、exit、observed version、executable sha256、input digest、consumer artifact digest、rollback command。只有「實際用於 build→asset→runtime」才算 Active／Consumed；`REFERENCE_ONLY_NOT_TRIGGERED` 不得用來宣稱 External-First 完成。
3. 保留舊 `AMBP/acceptance/toolchain-coverage.tsv` 為 R5 歷史；新增現行版本的 delta/registry（例如新 AMBP revision 的 `toolchain-coverage`／`trc-ledger`），在 verifier 中檢查新表 ID、state、evidence 與 rollback，避免 R5/DELTA 拼接成為現行真相。
4. External-first 與 R58 審查分開：本 session 只判「現行 provider 未消費」與設計可執行補救，不能在本 session 假裝已安裝工具。

### R-07 證據、網路與信任邊界（P1）

1. CKRS 外部研究：A5 取得 web 內容時用 `operator-fed-intake` 或已授權 U1 GET；輸出標 `OPERATOR_FED_NOT_DIRECT_FETCH`／`NOT_APPLIED`，不能升格獨立 direct source；每個外部 claim 需 URL／日期／摘錄／source_quality，且與本地來源分開。
2. 所有 material claim 按 CKRS 四軸分列：`provenance`（檔案 SHA+locator）、`independence`（主體去重）、`semantic_alignment`（quote-bound 真正檢查）、`challenge`（有 trigger 且有實際候選）；沒有做到就填 `NOT_PERFORMED`／`NOT_TRIGGERED`／`INSUFFICIENT`，不可合併成模糊的 VERIFIED。
3. `report-audit` 只作覆蓋率檢查，報告不得把它寫成語義真值；最終報告保留 limitation：source coverage 是檔名提及 heuristic，不證明全文語義。
4. R58 最終狀態：`TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY`；AES `can_accept_mission=false`；FSAR/host attestation 無外部證據時一律 `NOT_CLAIMED`。

### R-08 Rollback／失敗處置（P0）

- R58 是目前未追蹤的 local overlay；所有新產物都在 `orchestration/loop-r58/`、`workstreams/loop-r58/`、`evidence/loop/r58/`、`deliverables/APGGE-R58-*`。若 G0–G7 未過，狀態改 `LIMITED` 或 `BLOCKED`，不得寫 `COMPLETE`。
- 下一實作 session 必須以封存 baseline commit／tree 為 revert 點；新工具 candidate 失敗回退 AES 0.11.0/r12 與 CKRS 0.6.0，保留原 tag／ZIP 不改寫。
- 任何 UNKNOWN effect 先 reconcile，不以重送覆蓋；任何未記錄 owner 的檔案不作 canonical 變更；child lane 只讀基線與寫單一指定檔。

---

## 6. 本 Lane 最重要判決（給 Main 合併）

1. **AES 1.0.0/r14 不是已閉合版本**：dirty source、plugin-dist runtime 仍 0.11.0、缺 r14 toolchain、自身 loop audit FAIL_CLOSED；R58 只有 version/doctor readback。
2. **R58 GOAL-CARD 不是合法 AES GoalCard**：`validate_goal_card` 直接失敗；無 GoalBinding/PlanRevision/activation/grant/lease/effect。
3. **R58 真正使用的只有 CKRS 0.7.0 的 brief + jit-init + 4 次 lexical search**；O1 尚未 DONE，evidence-verify/report-audit/manifest 尚未執行。
4. **R58 operational DAG/HARNESS 是宣告式文件**：11 tasks 全 READY；無 verifier、無 round/attempt/rollback 執行狀態；不能稱 executable HARNESS／LOOP。
5. **基線宣告與實讀不一致**：`d815803` vs `6e95cea`，且無 baseline manifest；R58 的 exact 可重播性尚未成立。
6. **TRC/SBB/RCC/JIT七能力/DDL 未在 R58 實踐**：舊 R5 coverage/ledger 不能代替新控制面；DDL 在工具與規劃中根本沒有定義。
7. **CKRS 0.7.0 tree hash 真實但非 committed/tagged release**：CKRS repo HEAD 仍 v0.6.0，0.7.0 只是 plugin.json dirty bump；AES 亦然，兩者必須標 local candidate tree 而非正式 release。
8. **結案前必須補的控制最小集**：精確 baseline snapshot、工具 commit/tree/dirty lock（含 `--ckrs-root` 可重播命令）、AES 合法 Goal/Plan 或明示非 AES-activated、literal gates 映射、CKRS O0–O8 完成、evidence-verify/report-audit/manifest 驗證、native lane receipts、R1 red-team disposition；未達前只准 `LIMITED`。

---

### 附：主要證據定位

- APGGE R6 控制面邊界：`AGENTS.md:15-25,56-77`；`HANDOFF.md:18-26,106-116`；`AMBP/r6/TRC-DELTA.tsv:2-7`；`AMBP/r6/FINDINGS.tsv:16`；`AMBP/r6/EXTERNAL-GATES.md:11-21`。
- APGGE R5/R6 toolchain 現況：`AMBP/acceptance/toolchain-coverage.tsv:2-6,19-63`；`AMBP/acceptance/trc-ledger.tsv:2-20`；`workstreams/loop-r6/A2-toolchain-governance-audit.md:127-186`。
- R58 控制文件：`orchestration/loop-r58/GOAL-CARD.json`；`PLAN.md:16-56`；`harness-contract.json:7-40`；`task-list.tsv:2-12`；`DAG.tsv:2-12`。
- R58 工具／研究證據：`evidence/loop/r58/toolchain/aes-1.0.0-version.json`；`aes-1.0.0-doctor.json:15-24`；`ckrs-0.7.0-version.json`；`ckrs-0.7.0-plugins.json`；`evidence/loop/r58/ckrs-run/brief.json:1-90,239-307`；`jit-state.json`；`searches/*/query-ledger.json`。
- AES 1.0.0 原始碼與限制：`AES_Workspace/AES/src/aes/__init__.py:1-13`；`AES_Workspace/AES/core/AES.lock.json:4,20,92-94,229`；`AES_Workspace/AES/core/profiles/aes-joint.json:6-14,191`；`AES_Workspace/AES/plugin-dist/aes/runtime/src/aes/__init__.py`；`src/aes/orchestration.py:435-447`；`src/aes/loop_audit.py:62-190`；`src/aes/jit_v1.py:27-64`。
- 原規劃要求：`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:6,68-91,167-188,299-307,410-422`；`source/APGGE × AES_討論.md:855-874,3003,5710-5715,5727-5734`；`source/CNPGP_PGF & AVD_重構升級_討論-1.md:2704-2738,8184-8198`。
