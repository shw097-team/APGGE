# APGGE R58 全棧審查 Lane A4 — 驗收、Oracle、Benchmark、證據與 v0.3.0 修補真實性

## 0. 審查範圍、基線與裁決

- 審查基線：`APGGE v0.3.0`，release commit `d815803fbdefef80da62ef976fc018e65bd138a2`；工作樹 HEAD `6e95cea` 為後續 readback/closeout 文件。
- 審查範圍：R6 全棧審查修補、`v0.3.0` 實證、`verify_r6.py`、`build_visual_oracle_r6.py`、Benchmark A/B/C、207 案 raw records、GATE/EVIDENCE index、R6 A3/A4 報告、`HANDOFF.md`、`CLOSEOUT.md`、`RELEASE-v0.3.0.md`。
- 權限與方法：唯讀。除本檔外未寫入任何檔案；未執行會改寫 canonical evidence 的 verifier、mutation 或 capture 腳本。已以唯讀 Python 重算索引 digest、統計 raw refs、核對 JSON 欄位與 script 控制流。
- 宣稱邊界：本報告是 R58 A4 本地審查材料，不是產品正式驗收、外部盲測、AES Mission acceptance 或新 release。

**總裁決：`LOCAL_REMEDIATION_REAL / ACCEPTANCE_CHAIN_NOT_FAIL_CLOSED / FORMAL_ACCEPTANCE_OPEN`。**

R6 與 `v0.3.0` 完成了多項真實本地修補，且顯著改善誠實度；但它沒有把「207 份 disposition records」升級為「207 份 per-case raw evidence」，也沒有讓 `verify_r6.py` 對視覺、Benchmark 與逐案狀態達成完整 fail-closed。原 `AMBP/acceptance` 的 current canonical tables 仍把 207 cases、57 requirements、15 hard gates 全標 `PASS_LOCAL`，並仍把必要的外部視覺/J5 條目列為 `OPTIONAL_NONBLOCKING`。因此 R6 overlay 是正確方向，但不是已遷移的單一真相。

---

## 1. R6 / v0.3.0 修補逐項鑑定

| 項目 | 證據 | 鑑定 |
|---|---|---|
| 60/60 PG live runtime consumers | `evidence/loop/r6/pg-consumption.json`；`verify_r6.py:203-223` 驗總數、IDs、live、unique digest、10/group、Material/Production live | **真實本地代碼修復**。仍是 capability 存在與 runtime instantiation 證據，不代表 60/60 已達審美或 GDD 效果。 |
| Seeded audio、engine+games determinism lint、P08 | `evidence/loop/r6/product-mutations.json` P08；`verify_r6.py:225-229` | **真實本地修復**。P08 已把非決定性注入列為 rejected mutation。 |
| Holdout/Sealed/Windforge save invariants、Breakwater collected-cell provenance、lifecycle/disposal、QA debug gating | `product-mutations.json` P01/P02/P04/P05/P07；`verify-r6.json`；`FINDINGS.tsv` R6-F08/F09/F21/F22 | **真實本地修復**。屬可測試產品邏輯，不替補美術、完整玩法與外部驗收。 |
| R6 visual oracle 重算 PNG 原始像素 | `scripts/build_visual_oracle_r6.py:41-160`；`visual-oracle.json` 含 5 個 `png-decode`、5 個 `json-metrics-match-raw`、5 個 `hash-bound` | **真實本地量測改善**。`build_visual_oracle_r6.py` 自行解 PNG、box-average、重算 luma/std/edge/colors；但這是量測腳本，不是獨立美術驗收，且 `verify_r6.py` 不重跑它。 |
| Candidate capture 與獨立 acceptance golden 分離 | `target-oracle.json:golden_policy`；`candidate-captures/index.json`；`visual-oracle.json:independent_visual_acceptance=false` | **標籤與角色分離成立；實質 Reference/Target/Golden 圖像三角未建立**。目前只有文字 art direction、數值 thresholds、candidate reference captures，沒有獨立的 Reference Art、Target Art 圖像與 Golden Art。 |
| Benchmark A real-keyboard + mutation instrumentation | `scripts/run_r6_journey.mjs`；`benchmark-a.json`；`benchmark-a-failure-retry-save.json` | **真實本地執行改善，仍屬 LOCAL_PARTIAL**。成功旅程 31.08 秒、310 key events、15 waypoints；失敗/重試/存讀另次 24.96 秒、89 keys。未達 600–1200 秒完整遊戲。 |
| Benchmark B legacy gameplay/save parity | `evidence/loop/r6/benchmark-b-legacy.json`；兩個 profile runs；`benches/windforge-godot/README.md` | **真實本地 gameplay/save contract 修復**。Godot 4.8 的 `LegacyState` 跑出 40/40 WF cases 與兩個 art profile 的 scene boot。這不是舊/新人類美術配對驗收，也不是完整可見場景逐段實玩證據。 |
| Benchmark C key/spec 移除與 `sealed=false` | `benchmark-c-audit.json`；`verify_r6.py:275-282`；`benchmark-c-browser-journey.json` | **真實本地安全硬化 + 誠實降格**。目前樹無 key/plaintext spec；builder 要求外部輸入；本地 production browser journey 47 keys、turn 12/26、score 375 通過。`sealed=false`、external custody 仍 open，故未達成原 unseen holdout 目的。 |
| OSV-Scanner / REUSE receipts | `osv-online-lookup.json` + `osv-online-scan.json`；`reuse-lint.json` + `reuse-lint-raw.json`；`verify_rights.py` | **真實本地工具收據**。raw JSON 存在，lockfile/raw digest 有檢核，OSV raw 含鎖定 package 清單；REUSE raw 含逐檔 copyright/license。它是 point-in-time 本地收據，不是法律意見、持續保證或外部認證。 |
| 207 案 raw records | `raw/INDEX.json`；`raw/AC-*.json`；`scripts/build_r6_raw_cases.py` | **降格記錄，不是 per-case raw evidence**。詳第 2 節。 |
| Canonical hard-gate/requirement/case closure | `AMBP/acceptance/cases.tsv`、`requirements.tsv`、`hard-gates.tsv`、`optional-external.tsv` | **未修復；仍與 R6 overlay 衝突**。見第 2.4 與第 5 節。 |
| R6 外部 gates | `AMBP/r6/EXTERNAL-GATES.md` | **多數仍 OPEN**：EXT-01/02/03/04/05/06/10；不能因本地結構檢查而關閉。 |

---

## 2. Verifier、raw、Golden/Reference/Target、self-certification 審查

### 2.1 `verify_r6.py` 真正 fail-closed 的部分

`verify_r6.py` 對下列具有實際拒絕路徑：

- 必要檔案缺失/parse error：`load()` 直接失敗並回傳非零。
- `raw/INDEX.json` 的 207 個 record 自身 digest 重算：`verify_r6.py:129-155`。
- `EVIDENCE-INDEX.tsv` 的 canonical-LF digest/bytes 重算，以及 207 cases / 57 requirements exact-set：`verify_r6.py:164-200`。
- PG counts/IDs/live/unique digest/group distributions：`verify_r6.py:203-223`。
- `target-oracle.json` spec SHA 與 GPU screenshot raw SHA、candidate capture raw SHA：`verify_r6.py:225-248`。
- 某些狀態不可被改寫成錯誤宣稱，例如 `independent_visual_acceptance=true`、C `sealed=true`、PG world 40、B 39/40：8 個 R6 mutation 已證實會被拒。

### 2.2 仍未 fail-closed 的部分

#### A4-01 — 207 份「raw records」不是 207 份 raw evidence（BLOCKER）

數值核對：

- `raw/INDEX.json`：207 records；173 `LOCAL_STRUCTURAL_PASS`、3 `LOCAL_PARTIAL`、28 `EXTERNAL_GATE_OPEN`、3 `EXTERNAL_CUSTODY_OPEN`。
- 173 個 `LOCAL_STRUCTURAL_PASS` 的 `evidence_refs` **全部完全相同**：`evidence/loop/r6/verify-r6.json`、`evidence/loop/r6/verify-ambp-r5.json`、`AMBP/r6/SELF-CHECK-REPORT.md`。
- 全部 207 records 的 evidence refs 總共只有 **10 個唯一檔案**；181/207 records 只引用摘要、finding、self-check 或 external-gate 文件，沒有 case-specific 執行 artifact。
- `scripts/build_r6_raw_cases.py:33-89` 以 gate/req ID 排除分類，不是逐案執行或逐案 oracle；`verified_by` 固定寫成 `scripts/build_r6_raw_cases.py + scripts/verify_r6.py`，`record_sha256` 是 record JSON 自 hash。
- `verify_r6.py` 只重算 record 自 hash、檢查 ref 存在，不驗證所引用摘要真的支持該案的 `expected`。

裁決：`record_sha256` 只能證明「這份 disposition JSON 沒被改」，不能證明「該案有 raw 執行證據」。這是 R6 最大證據語意缺口。

#### A4-02 — 逐案狀態可被一致改寫而不被 verifier 發現（HIGH / tamper gap）

`verify_r6.py:151-157` 僅要求：

- status 屬於四個合法集合；
- 三種非通過狀態的計數都大於 0；
- 總和 207。

它不把每案 status 對回不可變 obligation mapping，也不要求 `raw record.status == EVIDENCE-INDEX.status == frozen disposition` 的 exact mapping。`EVIDENCE-INDEX` 也只檢查 status 是否在合法集合。將某一案的 raw record 與 index status 同步改成 `LOCAL_STRUCTURAL_PASS` 並重算兩個 digest，仍保留其他 open cases 時，這個 verifier 的相關檢查無法拒絕。現有 8 個 mutation 沒有測這個情境。

#### A4-03 — 高階 Benchmark 與視覺結果仍由摘要欄位驅動（HIGH）

- **Visual**：`verify_r6.py:241-248` 只讀 `visual-oracle.json` 的 `verdict/passed/checks_passed/checks_total` 與 candidate capture hash；它不重跑 `build_visual_oracle_r6.py`，也不重算 PNG metrics。PNG 重算真實存在於 builder，但不是 verifier 的獨立重算。若同步替換 candidate captures 與 index hash、保留 summary，verifier 缺少 raw-metric 重算與 index-digest 綁定。
- **Benchmark A**：`verify_r6.py:249-265` 讀 `real_input_only`、`teleport_used`、`direct_state_mutation`、`keyboard_only_navigation`、`mutation_audit`、`final_state`、`restart_state`、`key_events`、`waypoints`、`events`。`run_r6_journey.mjs` 的 instrumentation 是真實改善，但沒有 raw per-key trace、frame/state hash、run digest 或獨立 replay；`script_no_shortcut` 只是三個字串的靜態搜尋。
- **Benchmark B**：`verify_r6.py:267-274` 只讀 `profile_runs` 的 `run_ok/exit_code/scene_boot_ok`；JSON 內雖有 `stdout_sha256`，且 `evidence/loop/r6/benchmark-b-legacy-*.txt` 有 stdout，但 verifier 不重算此 hash，也不綁定 Godot binary hash 或 contract 原文 hash。
- **Benchmark C**：`verify_r6.py:283-307` 讀本地 journey summary booleans/計數；沒有逐鍵 raw trace 或重播。因 C 明確標示 `sealed=false`，這只能算 local route smoke 的摘要驗證，不是 unseen 驗收。

裁決：`verify_r6.py` 的 fail-closed 深度到「結構與摘要自洽」，沒有到「獨立重算全部 raw 並重播」。

### 2.3 Golden / Reference / Target 分離

已成立：

- `candidate_can_create_independent_acceptance_golden=false`；
- `candidate-captures/` role 為 `SEPARATE_REFERENCE_CAPTURE_NOT_INDEPENDENT_ACCEPTANCE`；
- `independent_visual_acceptance=false`；
- `target-oracle.json` 綁 `docs/R5-ART-TARGET.md` 的 canonical-LF SHA。

未成立：

- `reference_art` 只列 R5 freeze/assessment/acceptance 文件的 hash，沒有 Reference 圖像或 Owner 授權的視覺對照集；
- `target_art` 是文字 art direction + 11 個數值 thresholds，沒有固定鏡頭 Target 圖像、語意 rubric 或盲測配對材料；
- 沒有獨立 Golden Art；所謂 golden directory role 只是角色標記；
- `frozen_before_r6_capture=true` 是自我欄位；`verify_r6` 不看 git ancestry、外部時間戳或 protected tag，無外部不可變 anchor；
- 無校準 judge、A/A、swap、negative placeholder corpus，也無 severe defect recall。

裁決：目前是「candidate captures 不再被叫作 acceptance golden」的真實降格，不是 Reference/Target/Golden 三角驗收體系完成。

### 2.4 Canonical truth 尚未遷移，仍殘留全綠宣稱（BLOCKER）

- `AMBP/acceptance/cases.tsv`：207/207 `state=PASS_LOCAL`。
- `AMBP/acceptance/requirements.tsv`：57/57 `state=PASS_LOCAL`。
- `AMBP/acceptance/hard-gates.tsv`：HG01–HG15 全部 `PASS_LOCAL`。
- `AMBP/acceptance/optional-external.tsv`：OPT-01 independent evaluation、OPT-02 J5/host attestation、OPT-04 protected branch、OPT-06 OSV 仍寫 `OPTIONAL_NONBLOCKING`；其中 OPT-04/06 已由後續本地措施變更，但 OPT-01/02 的必要 gate 性質仍被錯誤降格。
- `AMBP/r6/EXTERNAL-GATES.md` 明確說這些外部項目不得以 R5 optional 表替代；但沒有 canonical table migration，任何直接讀 `AMBP/acceptance` 的消費者仍會得到 R5 全綠真相。

裁決：R6 overlay 與 `AMBP/acceptance` base 並存形成雙真相。`R6-F20/F24` 的 `OPEN_RECORDED` 沒有真正 closure。

### 2.5 Helper / 測試自我證明

- `test_r6_mutations.py` 有真正把 repo copy 到 temp 並跑 `verify_r6.py`，所以 8/8 不是單純紙上布林；但 8 個 mutation 只覆蓋：independent claim、PG 40、capture bytes 未 rehash、C key、C sealed、product mutation 7、GPU screenshot hash、B 39/40。
- 未覆蓋：raw status 升級、summary+hash 一致替換、visual-oracle summary 與 candidate index 一致替換、Benchmark A report 自報 no-shortcut、Benchmark B stdout hash 不一致、canonical table 衝突、helper 自身輸出替換。
- 207 raw records 的 `verified_by` 指向生成器與 verifier 的組合，這是穩定字串，不是獨立角色分離。

裁決：8/8 證明八個特定 tamper 會拒絕；不證明整套 acceptance 防篡改。

---

## 3. Benchmark A/B/C 是否仍偏離原始目的

| Benchmark | R6 本地成果 | 與原始目的的差距 | 裁決 |
|---|---|---|---|
| **A — Breakwater industrial exploration** | 31.08 秒成功、310 key events、15 waypoints、3 cells/3 breakers、KeyR restart；另有 24.96 秒 hazard loss→retry→F5/F9 save/load，production mutators=0 | 原始要求 600–1200 秒完整遊戲、完整工業探索旅程、進度/失敗/重試/存讀/重玩與完整視覺/音效/運動回饋；目前 31 秒流程只是核心 loop smoke，未具有完整遊戲內容與節奏。 | **LOCAL_PARTIAL / 原始目的未達成**。`AC-REQ-047` 已標 partial，但 `AC-BENCH-A` 仍標 `LOCAL_STRUCTURAL_PASS` 且只引用共用摘要，屬分類不一致。 |
| **B — CNPGP Windforge legacy remake** | Godot 4.8 `LegacyState`；40/40 WF cases；兩個 art profiles 各 41 checks（40 + scene boot）；save v2、3 zones、repair、boosts、boss、extraction、determinism | 已修回 legacy **gameplay/save contract**；但 `BOOT-LEGACY-SCENE` 只證 TITLE/phase 與 mesh_count=26；沒有舊/新人類配對美術比較、固定鏡頭截圖、完整 scene 實玩或 Owner art acceptance。 | **玩法/save 目的已本地修復；美術/舊新配對目的仍 OPEN_OWNER**。`AC-BENCH-B` 和 `AC-WP18` 仍標 `LOCAL_STRUCTURAL_PASS` 與事實不一致。 |
| **C — sealed unseen holdout** | 本地 `sealed=false`；key/plaintext spec 已從 current tree 移除；builder 要外部輸入；5 個 unit tests；production browser journey 47 keys、turn 12/26、score 375、rest/save-load/reload/replay | 原目的要求 unseen package、獨立 custodian、freeze 早於 reveal、candidate 無 key/spec、零 leakage/tuning；目前仍是 pre-known local fixture，freeze/reveal 同秒；v0.2.0 歷史原始碼 ZIP 仍保存當年的泄漏證據。 | **未達成 sealed/unseen 目的；僅達成誠實降格與本地安全硬化**。EXT-04 仍 OPEN。 |

總結：R6 把 A/B/C 從「錯誤冒充」改成「較誠實的本地成果」，這是重要進展；但只有 B 的 gameplay/save contract 是真正補回原目的，A 的內容深度、B 的美術配對、C 的外部 unseen custody 都沒被關閉。

---

## 4. R58 驗收原則

### 4.1 可觀測且逐案綁定

1. 每個 mandatory case 必須有 case-specific artifact：command、argv、exit code、run timestamp、tool/binary hash、stdout/stderr raw file、input/output path、digest、oracle 判定。
2. 共用 aggregate summary 可以作索引，不得作 173 案各自唯一的 `evidence_refs`。
3. `raw record` 必須與 raw execution artifact 分開命名；只有 disposition 的檔案不得計入 raw evidence count。
4. `EVIDENCE-INDEX` 的 digest graph 必須從 case 指向該案 raw，再指到 aggregate；不能以 raw record 自 hash 當終點。

### 4.2 可重播

1. Benchmark A/C 保存 per-key/turn trace（key、time、before/after state hash、action result），由獨立 replay 工具重放；`key_events` 整數與 `waypoints` 摘要不能代替。
2. Benchmark B 重新從 pinned Godot binary 執行，verifier 重算 stdout/stderr hash、contract hash、tool version 與 binary hash。
3. 視覺 capture 保存 viewport、renderer、camera/state、build digest；verifier 從 raw PNG 重算並與仲裁者結果分離。

### 4.3 防篡改

1. 所有 gate 狀態由 immutable obligation mapping + raw evidence 推導，不由 generator 硬編碼分類；變更 mapping 需 Owner CR。
2. Verifier 至少重算：raw→derived digest、status mapping、PNG metrics、B stdout hash、A/C trace replay。
3. 新增負向測試：raw status 升級、summary+index 一致替換、candidate capture/index 一致替換、A report 自報 no-shortcut、B stdout hash 假造、canonical table 全綠衝突，每一項都必須 `FAIL_CLOSED`。
4. 本地 receipt 保持 `TEST_ENV_ONLY`；正式 Mission acceptance 只接受外部受控 trusted runner/FSAR/same-digest binding。

### 4.4 分數不可抵銷的 hard gates

1. HG01–HG15 每道都是否決門，不得以平均分、總 case 數、PASS_LOCAL 比例或高達成率抵銷任一 blocker。
2. 一個 gate 只有在該 gate 的所有 mandatory cases 都已達對應 acceptance 等級且 raw evidence 可重算時才算通過。
3. 不可把外部必要 gate 移至 optional，也不可用本地 proxy 覆蓋 HG08–HG10、HG15 或 FINAL。
4. 狀態語意分離：`EVIDENCE_PRESENT`、`LOCAL_STRUCTURAL_PASS`、`OWNER_ACCEPTED`、`EXTERNAL_VERIFIED`、`MISSION_ACCEPTED` 不得混用；`LOCAL_STRUCTURAL_PASS` 永不等於 gate accepted。
5. `can_accept_mission=false` 時，HG15/WP22/FINAL 不得顯示 PASS/CLOSED；只能是 `NOT_ACCEPTED / OPEN_EXTERNAL`。

### 4.5 角色分離與 Owner/External 決策

| 決策/角色 | 必須由誰決定 | 不可由誰替代 |
|---|---|---|
| GDD、PG required/N-A、美術方向與 Reference 權利 | Owner | maker、local generator、R5 optional 表 |
| 完整 Benchmark A 內容與 600–1200 秒範圍 | Owner | 本地 timeline 或 31 秒 smoke |
| Benchmark B 舊/新雙美術配對 acceptance | Owner + 合格視覺 reviewer | Godot headless 40/40 |
| Benchmark C unseen package、freeze/reveal 與 key custody | 外部獨立 custodian | candidate repo、本地 simulated custodian |
| 盲視覺/語意 judge 與 calibration | 合格獨立 reviewer/judge | candidate、pixel proxy、self-check |
| 正式 AES FSAR、trusted-runner、same-digest Mission Gate | 外部 AES/host authority | 本地 `verify_r6.py`、self-sign |
| 外部法律意見/商店送審 | Owner/外部，可 optional | 不得冒充已完成 |

R58 的最終接受條件必須是「所有 mandatory gates 各自 accepted，且 Owner/external decision receipts 都存在」，不是 `106/106` 或 `207 records`。

---

## 5. Acceptance debt（依 blocker / high / medium 排序）

| ID | 等級 | 未結事項 | 關閉所需 evidence | rollback / 撤回條件 |
|---|---|---|---|---|
| **A4-B01** | **BLOCKER** | 207 raw records 不是 per-case raw evidence：173 pass 共用同 3 個摘要，181/207 無 case-specific artifact，全部只有 10 個唯一 ref | 每案 exact raw artifact 與 digest；raw record/raw evidence 分離；逐案 evidence matrix 與 verifier 重算；刪除或降格 aggregate-only refs | 立即把 `raw records` 改稱 `disposition records`，將 173 案降為 `EVIDENCE_INDEXED_ONLY`，停止宣稱 207 案 raw closure。 |
| **A4-B02** | **BLOCKER** | Canonical truth 雙軌：`cases.tsv` 207/207、`requirements.tsv` 57/57、`hard-gates.tsv` 15/15 全 `PASS_LOCAL`；`optional-external.tsv` 仍把必要外部 gate 列 optional | 以 R6 truth 重建或封存 R5 canonical tables；單一 authoritative pointer；CI exact-match gate-union/status/optional；Owner CR 處理 scope | 保留 R5 為 immutable archive，所有現行讀取端改讀 R6 overlay；在遷移前禁止任何 full-scope/final claim。 |
| **A4-B03** | **BLOCKER** | 外部必要 gates 未完成：EXT-01 盲視覺/語意、EXT-02 外部 immutable anchor、EXT-03 authentic AES FSAR/Mission、EXT-04 Benchmark C custodian、EXT-05 B 配對美術、EXT-06 A 600–1200 秒 | 各 gate 的外部 receipt：judge 校準與盲測、external anchor、trusted runner/FSAR/same-digest Mission receipt、custodian package、Owner/reviewer 配對、完整 A playtest | 任一外部 receipt 缺失即維持 `FORMAL_FULL_SCOPE_NOT_ACCEPTED`；不得用本地 PASS_LOCAL 替代，也不得以分數平均抵銷。 |
| **A4-B04** | **BLOCKER** | 逐案狀態分類過寬：`AC-BENCH-A/B`、`AC-WP07/WP18/WP20` 等在已知目的未達/外部美術未達下仍 `LOCAL_STRUCTURAL_PASS`，且只引共用摘要 | 由 obligation matrix 逐案重算狀態；每案列明 missing obligation；CI 檢查 status 與 gate/external mapping 一致 | 凍結 173 provisional pass，全部改 `UNCLASSIFIED_PENDING_REVIEW`，直到逐案 mapping 完成。 |
| **A4-H01** | **HIGH** | `verify_r6.py` 對 A/B/C/vision 只信任 summary；PNG 重算在 builder 不在 verifier；A 無 raw key trace；B stdout hash 不驗；coherent tamper 未覆蓋 | Verifier 重跑/重算 raw、hash chain 與 replay；加入上述 coherent tamper 負向測試；A/C trace 檔；B stdout/tool/contract hash 檢核 | 撤回「fully fail-closed」措辭，只保留「schema/digest/selected-status fail-closed」。 |
| **A4-H02** | **HIGH** | Benchmark A 只有 31.08 秒成功 loop 與 24.96 秒失敗流程，未達 600–1200 秒完整工業探索目的 | 完整 A 內容、進度/挑戰/失敗/重試/存讀/重玩、固定 profile playtest 與完整 journey raw trace；Owner scope 核准 | 永久標 `LOCAL_PARTIAL`；`AC-BENCH-A` 不得再標 local pass。 |
| **A4-H03** | **HIGH** | Benchmark B 美術目的與舊/新配對 review 未完成；`BOOT-LEGACY-SCENE` 只證 headless TITLE/mesh_count | 舊/新兩套固定鏡頭 capture、雙 art profile 視覺評分規格、Owner/reviewer 盲配對回執；完整 scene 可玩 journey | 保留「gameplay/save parity PASS_LOCAL」；撤回任何 B 美術 acceptance 暗示，`AC-BENCH-B` 降 partial。 |
| **A4-H04** | **HIGH** | Reference/Target/Golden 只有角色標籤與數值 thresholds，無 Reference/Target 圖像、無獨立 Golden、無 calibrated blind judge | Owner 批准 art contract 與 reference 權利；固定鏡頭 Reference/Target/Golden 集；blind judge、A/A、swap、negative placeholder corpus；外部回執 | 把目前 74/74 限定為 `LOCAL_STRUCTURAL_METRIC_SMOKE`；停止以它宣稱視覺品質或 HG08–HG10。 |
| **A4-M01** | **MEDIUM** | 8 個 mutation 沒有覆蓋 raw status 升級、summary+hash 一致替換、A no-shortcut 自報、B stdout hash、canonical conflict | 擴充 mutation corpus 至上述每類，並強制每項預期錯誤原因與非零 exit | 在覆蓋完成前，把 mutation 結果標為 partial adversarial coverage。 |
| **A4-M02** | **MEDIUM** | `target-oracle.json` 無 git ancestry / protected tag / external timestamp anchor；只靠 status 字串與 `audited_base_commit` | 外部或受保護 anchor；target commit/blob 與 capture commit 的 ancestry 驗證；capture run digest | 將 target freeze 標 `LOCAL_UNANCHORED_FREEZE`，不接受其作正式 blind judge 前置。 |
| **A4-M03** | **MEDIUM** | OSV/REUSE 是 point-in-time 本地收據，不能證明持續無漏洞或法律合規 | 排程重掃與 fresh receipt、工具 binary/version pin、時間戳、raw digest；Owner 明示非法律意見 | 撤回「永久/持續合規」任何暗示，保留 local point-in-time advisory。 |
| **A4-M04** | **MEDIUM** | `EVIDENCE-INDEX` 只 hash 到 disposition raw record，未沿 graph 驗證其 evidence_refs 的 raw 內容 | 二層 digest graph：case→raw artifact→derived summary；verifier 遞迴重算；終止節點只能是 raw artifacts | 在 graph 修復前，禁止把 evidence index 的 207/57 計數當 closure 數。 |

---

## 6. R58 A4 最終裁決

1. **R6 本地修補是真實的，但不是正式驗收。** PG、determinism、save、lifecycle、PNG decode、C key 移除、B legacy contract、A failure/retry/save、OSV/REUSE 收據均有真實內容。
2. **207 raw records 是 disposition records，不是 207 份 raw evidence。** 173 local pass 共用同 3 個摘要檔；全部 207 案只有 10 個唯一證據檔；這是 blocker。
3. **`verify_r6.py` 只到摘要/選定 digest 的 fail-closed。** 視覺 PNG 重算在 builder、不在 verifier；A/B/C 的核心結果仍依賴自報摘要；coherent tamper 與 raw status 升級沒有被覆蓋。
4. **Reference/Target/Golden 只完成標籤降格，未完成實質分離。** 沒有 Reference/Target 圖像、沒有獨立 Golden、沒有 calibrated blind judge；HG08–HG10 仍外部 open。
5. **Canonical tables 仍全綠並與 R6 overlay 衝突。** `AMBP/acceptance` 的 cases/requirements/hard-gates 仍全 `PASS_LOCAL`，必要外部項目仍在 optional 表；雙真相必須先撤回。
6. **Benchmark A 仍偏離原始目的。** 31.08 秒完整 loop 與失敗/重試/存讀不能取代 600–1200 秒完整遊戲；`AC-BENCH-A` 的 local pass 標記錯誤。
7. **Benchmark B 已補回本地 gameplay/save parity，但美術配對與 scene 可玩性證據仍缺。** 40/40 WF cases + scene boot 是真實進展，不是舊/新美術驗收。
8. **Benchmark C 已誠實降格，仍未達成 unseen/sealed 目的。** key/spec 已移除、`sealed=false` 正確；外部 custodian 與 unseen package 仍 blocker；v0.2.0 歷史泄漏事實保留。
9. **最終接受必須 fail-closed：** `can_accept_mission=false`、`formal_qualification=false`、`host_authenticity_verified=false` 時，HG15/WP22/FINAL 只能 `OPEN_EXTERNAL / NOT_ACCEPTED`，不得以 106/106、74/74、40/40 或 207 records 取代 Owner/外部 receipt。

**A4 高信心度結論：`LOCAL_REMEDIATION_REAL` 成立；`FORMAL_ACCEPTANCE_OPEN` 成立；R6/0.3.0 尚未具備原 APGGE 全域正式驗收條件。**
