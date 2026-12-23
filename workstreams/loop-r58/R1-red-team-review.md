# APGGE R58 獨立紅隊審查 R1

- 審查範圍：僅依指定 5 份文件（deliverable、R58-CURRENT-STATE、R58-ACCEPTANCE-CONTRACT、A1、A4）；未重跑產品測試或外部搜尋。
- 審查時間：快速唯讀紅隊審查。
- 限制：本報告不構成正式產品／AES Mission acceptance；只評估交付物之論證一致性、證據強度與可執行性。

## Verdict

**LIMITED**

核心診斷、責任歸因與「先回到 M1 professional art vertical slice、不得把本地結構綠燈當品質」的方向正確，且對外部 gate 與 v0.3.0 的保留大致誠實。但本交付物仍不足以作為「完整可執行全域方案」直接放行，主要因三項 blocker/high 問題：v0.3.0 防造假能力被過度肯定、17,704/13,868 manifest 失真未被列為 blocking 修補、R6 overlay 被提議成為 current truth 卻仍含 173 個 provisional/misclassified pass。另有 M1/M3B 驗收可被低門檻滿足、外部 gate 缺少操作化責任、命令介面與時程尚未落地等問題。

## R1 findings

### R1-F01 — OVERCLAIM：v0.3.0 的 tamper resistance 被寫成已修好「不能再用假證據」| Severity: HIGH
- **Evidence**：deliverable:9 稱 R6/v0.3.0「修好了『不能再用假證據把 APGGE 說成完成』」；deliverable:5 宣稱 boundary 又承認只是 local structural。A4:48-79 明列：`verify_r6.py` 不重跑 PNG builder、A/B/C 核心結果仍讀 summary 欄位、raw status 可以一致改寫、coherent summary+index replacement 未被 8 個 mutation 覆蓋；A4:198-208 說 207 raw records 不是 raw evidence、canonical tables 仍衝突。
- **Impact**：讀者會把「selected-digest/schema fail-closed」誤讀為「整條 acceptance chain fail-closed」，重演本案要解決的 Oracle Semantic Mismatch。
- **Required fix**：改寫為「R6 收窄了多條造假路徑；acceptance chain 仍未完整 fail-closed，不能宣稱防偽完成」。同時在 R58 verifier 需求加入：raw status 升級、summary+hash 一致替換、各 case evidence index 一致替換、coherent tamper 的負測，並將 `independent_verifier_recompute` 設為 release blocker。

### R1-F02 — BLOCKER 證據缺陷未進 blocking 工作項：13 GLB 實際 17,704 triangles vs manifest 13,868，tower 3,836 vs 0 | Severity: HIGH（實務上 blocker）
- **Evidence**：deliverable:20、R58-CURRENT-STATE:36-40、A1:53-71 都記錄 13 個 GLB 每檔 1 mesh/1 material/0 texture/0 animation/0 skin；A1 解析 POSITION/index 得 17,704，`ASSET-MANIFEST.json` 寫 13,868，且把 3,836 triangles 的 `blender_hero_tower` 記成 0。R58-ACCEPTANCE-CONTRACT 未把此列為 M1 前置修補。
- **Impact**：manifest 不是可信的資產基線；任何 triangle budget、provenance、asset family acceptance 或 M1 comparison 都可能建立在錯誤資料上。且 17,704 目前只來自 A1 敘述，R1 未見隨附 per-file parse raw/digest。
- **Required fix**：R58-0/1 前新增 blocking 工作 `fix_asset_manifest`：以固定版本 GLB parser 逐檔重算 mesh/material/triangle/texture/animation，保存 raw JSON、parser hash、檔案 SHA，改寫 manifest，並讓 verifier 對 mismatch fail-closed。修正前 ASSET-MANIFEST 只能標 `INVALID_FOR_ACCEPTANCE`，不得進入 M1 證據鏈。

### R1-F03 — BLOCKER 內部矛盾：提議把含 provisional/錯誤分類的 R6 overlay 直接當「當前真相」| Severity: BLOCKER
- **Evidence**：deliverable:102 說「單一 CURRENT-ACCEPTANCE.tsv：R5 tables 移 history；R6/R58 overlay 成為當前真相」。但 A4:50-60、A4:100-108、A4:180-185 明列：207 筆是 disposition records，173 個 LOCAL_STRUCTURAL_PASS 共用同 3 個摘要、全部只有 10 個唯一檔；`AC-BENCH-A/B`、`AC-WP07/WP18/WP20` 等在已知目的未達或 внешний art open 下仍標 pass；R5 canonical tables 仍 207/57/15 全綠且 optional-external 仍錯誤降格。
- **Impact**：若直接把 R6 overlay 當 current truth，會把 173 個 provisional、部分錯誤分類的 pass 正典化，等於另一套假綠燈。
- **Required fix**：改成明確三段遷移：(1) R5 `AMBP/acceptance` 與 `optional-external` 立即封存為歷史且阻擋 active consumer；(2) R6 overlay 亦不得直接正典化，先依 immutable obligation matrix 將 A/B、WP07/WP18/WP20 及 173 pass 重分類／凍結為 `UNCLASSIFIED_PENDING_REVIEW` 或 `LOCAL_PARTIAL`；(3) 只有由 per-case raw artifact 重推導的 R58 truth 才可成為單一 current truth。新增 M0 truth-migration gate 與 demo 負測（舊表仍被讀、status 被升級時必須 FAIL）。

### R1-F04 — 驗收條件仍可被低階成果滿足：M1 只要求「2/3 偏好新於 v0.3.0」，未定義專業美術絕對門檻 | Severity: HIGH
- **Evidence**：deliverable:76、R58-ACCEPTANCE-CONTRACT:24 只有「至少 2/3 qualified blind reviewers prefer M1 over v0.3.0 pairwise」與 0 critical placeholder；「qualified」「blind」未定義，沒有 absolute rubric、calibration、reviewer independence/conflict 檢查，也沒有 placeholder negative corpus 的接受/拒絕率。v0.3.0 是 primitive baseline，比它好不等於達 professional art。
- **Impact**：只要做得比已失敗 baseline 略好即可通過 M1，M1 名為 professional gate 實為 relative-improvement gate；也允許 agent/候選自選 reviewer 或無人校準。
- **Required fix**：M1 改為「絕對專業門檻 + pairwise 僅作診斷」：Owner 簽 Art Contract 與固定鏡頭 Target/違禁例；blind reviewer 資格、利益衝突、盲化與紀錄由 Owner/外部指定；以校準過的 placeholder/低質/目標三類 corpus 驗證 reviewer 與 judge；絕對 rubric 各軸門檻 + 0 critical defect 才 PASS；禁止 candidate 自簽 Golden/reviewer receipt。

### R1-F05 — M2/M3A/M3B 驗收不足以保證原始目的：5 人 median、tutorial 4/5、B 只「visibly distinct」| Severity: HIGH
- **Evidence**：R58-ACCEPTANCE-CONTRACT:33-39 要求 5 位 playtest 中 4/5 完成 tutorial、median 600-1200 秒；未要求完成完整遊戲、未界定範圍與分佈。deliverable:85-88 同樣只寫 median 與 tutorial。M3A:48-51 只寫「fun/clarity/control/presentation axes pass」，無數值、量表、樣本量。M3B:59-64 只要求兩 profile「visibly distinct」及 old/new paired review；但 A1:163-171、A4:125 指出現況兩 profile 只換 5 個 palette 色值，M3B 未明文禁止 palette-only、未要求 3 區不同的實體場景 art、具名角色/敵人 mesh family、動畫/VFX/UI 或完整 scene 實玩。
- **Impact**：M3B 可在沒有美術重製下以「色彩不同 + 偏好審查」被解釋為通過；M2 可讓多數人完成很短流程但 median 落在 600–1200 秒；M3A 的 fun/clarity 判準不可重播、不可爭議處理。
- **Required fix**：
  1) M2 明確為 M3A 的同一 candidate game（避免重做），要求 5/5 完成完整 journey（不只是 tutorial）、至少 4/5 落在 600–1200 秒，並報告每位時間、失敗重試、提示次數、退出/卡死；
  2) M3A 定義 5 點 rubric、各軸最低中位數、樣本量、獨立 reviewer/playtester 結構、失效與重試處理；
  3) M3B 寫明最低美術交付：3 區不同環境 art、具名 actor families 非 Box/Crystal placeholder、NPR/PBR、動畫/VFX/UI、同鏡頭 old/new 對照、real-time 完整 playthrough；明文禁止 palette-only 或 headless scene boot 當美術完成。

### R1-F06 — 外部 gate 與角色責任未操作化；R58-3 的 2–4 週時程無資源前提 | Severity: HIGH
- **Evidence**：deliverable:94-97、R58-ACCEPTANCE-CONTRACT:56-76、90-99 要求外部 custodian、qualified reviewer、authentic AES trusted-runner/FSAR/Mission receipt，但未列 EXT-01/02/03/04/05/06/10 的逐項映射、未指定 Owner 提供 reviewer/custodian 的時間與責任、無 C 外部 package 取得程序、無 AES authority 啟動前置。deliverable:92 卻把 A/B/C 全放在 2–4 週；R58-CURRENT-STATE:62-65 又確認 AES r14 自身 loop FAIL_CLOSED、plugin-dist 仍 0.11.0。
- **Impact**：方案把不可由施工 agent 控制的外部權威當成同一個工程 sprint 可完成，時程不可信；C 與 M5 無法由現有 worktree 關閉。
- **Required fix**：新增 external dependency register，逐項列 EXT-ID → owner/authority → required receipt → current state → unblock condition → not-in-agent-control 標記；將 C/M5/AES acceptance 標為外部前置，未取得前保持 OPEN 且不排入可承諾工期。2–4 週僅作 conditional planning estimate，並移除對 C/AES 的完工暗示。

### R1-F07 — 「可執行命令介面」是應新增的未來介面，不是當前已落地；任務 ownership/失敗回滾未閉環 | Severity: MEDIUM
- **Evidence**：deliverable:116 明文「目前 v0.3.0 尚未有此完整介面」；deliverable:118-137 的命令（verify_r58_truth.py、verify_r58_raw_evidence.py、verify_r58_m1.py、run_r58_benchmark_a.mjs 等）未在所審文件證明存在，亦未列每個任務的 owner、輸入、輸出、attempt 上限、gate exit code、LKG/rollback 參照。R58-ACCEPTANCE-CONTRACT 有 gate criteria 但無 task→gate→artifact→command 對照表。
- **Impact**：交付物被稱「完整可執行」，實際只是計畫命令，執行者仍需自行設計 verifier、trace 格式、artifact 路徑與失敗分類，容易再度產生「有表格無執行」。
- **Required fix**：將文件定位為「已審查的計畫／待施工契約」，或補齊可執行骨架：每 gate 對應 scripts/module path、命令、輸入輸出 schema、owner、依賴、attempt/rollback、negative test、CI hook。命令不可執行前不得稱「已落地可執行」。

### R1-F08 — R58-0 未進入驗收契約 gate；M1 的 Owner 決策前置無 fail-closed 入口 | Severity: MEDIUM
- **Evidence**：deliverable:54-67 有 R58-0 Owner Decision Gate（OD-01..10、PG triage、Art Contract、toolchain CR）；R58-ACCEPTANCE-CONTRACT:14 起 gates 從 M1 開始，沒有 M0；M1 criterion 把 Owner art target approval 混入 L3+L4 gate。deliverable:65 又承認 AES r14 只是 portable GOAL-CARD、未 activated。
- **Impact**：若 Owner 未簽 triage/Art Contract/工具政策，施工仍可宣稱進入 M1；R58-0 的 exit 與 stop 沒有可驗證 gate ID。
- **Required fix**：在 acceptance contract 新增 M0 gate（required level L0/L4 owner receipt），列出 OD-01..10 逐項 receipt、PG required/N-A 凍結、Art Contract/Target 權利、provider policy、AES/CKRS 身分決策；M0 fail_action = 停止 M1–M5 與任何 release。M1 保留 Owner art target approval 作為 M0 前置引用即可。

## 過度承諾 / 遺漏 / 內部矛盾檢查

- **過度承諾**：deliverable:9「不能再用假證據」與 A4 coherent tamper 未解矛盾；deliverable:20 已列 manifest 失真但未列 blocking 工作；deliverable:92-97 把需外部權威的 A/B/C 全納 2–4 週不可信；deliverable:116 自承命令尚未存在，標題卻稱「全域可執行方案」。
- **遺漏**：M0 gate；EXT-01/02/03/04/05/06/10 完整追蹤；GLB manifest 修正與 parser raw；173 provisional pass 凍結與 obligation matrix；reviewer 資格／盲測協議／校準；M3B 實體 art 重製最低內容；R58-2 是哪一個遊戲；M4 具體重用對象與跨遊戲 acceptance；工具鏈 dirty candidate 到 released 的實際負責人與完成定義。
- **內部矛盾**：deliverable:102「R6/R58 overlay 成為當前真相」vs A4 R6 overlay 仍有 provisional/misclassified pass 與 canonical 雙軌；deliverable:5 宣稱 limitation 與 deliverable:9 絕對防偽措辭不一致；R58-ACCEPTANCE-CONTRACT 的 M1 以 pairwise preference 為主 vs deliverable:155-159 宣稱專業辨識度；R58-0 存在但 acceptance gates 無 M0。

## Acceptable limitations

以下屬可接受且已被文件明示，不列為 blocker（但必須在後續版本保持）：

1. 本交付物是本地 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY` 研究／審查，不是正式產品驗收、外部盲測或 authentic AES Mission acceptance；R58-CURRENT-STATE:7、deliverable:5 已明示。
2. AES 1.0.0/r14 source candidate 是 dirty、缺 registry、自身 loop FAIL_CLOSED；CKRS 0.7.0 是 local candidate plugin tree；未宣稱已 activated/released，只作 readback。此限制闡述清楚。
3. Benchmark A/B/C 的本地成果只可作 smoke／parity／local route：A 31.08 秒、B 40/40 為 gameplay/save parity、C `sealed=false`；deliverable:23-26 與 A1/A4 一致地保持 OPEN，沒有強稱原始目的達成。
4. OSV/REUSE 只作 point-in-time local receipts，不是法律認證或持續無漏洞保證；deliverable:27 已正確標示。
5. 無外部 reviewer、custodian、authentic AES FSAR 時不得關閉外部 gate。A4:164-174 角色表正確；方案只是尚未把責任與程序操作化，非假稱已完成。
6. 時程若明確標為 conditional estimate 且先決外部依賴、資源與 Owner 簽核，可接受；目前未標，需按 R1-F06/F07 修正。

## 結語

R1 裁決為 **LIMITED**：本方案的 RCA、v0.3.0 真實／未完成二分、M1 優先、A/B/C 原始目的與外部 gate 不可代償等主軸值得保留；但必須先修正 R1-F01–F03 三項 blocker/high 證據與治理問題（防偽措辭、manifest 失真 blocking、R6 overlay 不得直接正典化），再把 M1/M2/M3B 驗收改成不可被相對改善或 palette-only 滿足的絕對門檻，並補外部責任 register、M0 gate 與實際命令/ownership。未修正前，只能作為「研究灰色審查意見與待施工計畫」，不得宣稱完整可執行全域方案已可放行。
