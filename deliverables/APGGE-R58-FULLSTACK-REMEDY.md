# APGGE R58 全棧審查修補與全域可執行解決方案

> **產品主報告：** 針對 APGGE 0.2.8 低美術／低可玩性與原始規劃/意圖的 RCA，主文見
> `deliverables/APGGE-R58-ART-PLAYABILITY-RCA.md`。本檔是配套的治理、證據與
> milestone 支撐方案，不應取代產品 RCA。

**版本基線：** APGGE v0.3.0（`d815803`）；工作樹 `6e95cea` release readback  
**研究控制面：** AES 1.0.0 / AMBP 2026.12.23-r14 source candidate readback；CKRS 0.7.0 local candidate plugin tree（tree `4da41ade...`）；AES activation 未啟用，見 `evidence/loop/r58/toolchain/TOOLCHAIN-LOCK.json`。  
**宣稱邊界：** 本方案是本地 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY` 審查與施工計畫；不宣稱外部盲審、外部 custodian、authentic AES Mission acceptance 或新版本已完成。CKRS `evidence-verify` 結果為 `LIMITED`、兩個 material claims 均 `INSUFFICIENT`（Owner 規劃語料屬單一 origin）；report-audit 僅為覆蓋 heuristic。

## 1. 最終裁決

**R6/v0.3.0 收窄了多條造假路徑並把若干虛假完成降格為 OPEN；但 acceptance chain 尚未完整 fail-closed，也沒有修好「APGGE 是否真的做出專業可玩的遊戲」。**

v0.3.0 的真實成就是 OSV/REUSE、106/106 structural verifier、44/44 unit、60/60 PG runtime consumer、Benchmark B 40/40 gameplay/save parity、Benchmark C 本地 browser route、Benchmark A failure/retry/save、canonical-LF index 與 remote protection。這些必須保留。

但原 APGGE 契約仍未完成：M1 professional art scene、External-First 美術工具實際消費、600–1200 秒 Benchmark A、B 舊／新美術 paired review、C 外部 custodian unseen、Reference/Target/Golden 分離、校準 blind judge、Owner GDD/PG triage、real AES FSAR/Mission Gate。

## 2. R6/v0.3.0 修補與剩餘缺口

| 項目 | v0.3.0 狀態 | R58 裁決 |
|---|---|---|
| 60 PG live consumers | 真修到 60/60 runtime objects；但係 `createPgRuntimeWorld` 的 10×6 sample grid，部分 Material/Production 是 proxy/展示物件，不是 shipped game production | 保留為 capability integration，不列入產品美術／玩法完成 |
| GLB / manifest | 13 個 GLB 實際容器共 17,704 triangles（每檔 1 mesh / 1 material / 0 texture / 0 animation / 0 skin）；manifest 記 13,868 並把 3,836-triangle Blender tower 記 0 | 先修 manifest/verifier；美術仍 primitive-first |
| Determinism / save / lifecycle | 真修，有單元／mutation | 保留 |
| Visual raw PNG recompute | builder 真有重算；候選 capture 不再自稱 Golden | 只關閉 proxy metric blindness，未關閉 HG08–HG10 |
| Benchmark B gameplay/save | 40/40 WF cases、save v2、雙 profile scene boot | gameplay parity 完成；美術 paired review 仍 OPEN_OWNER |
| Benchmark B art | 兩 profile 共用 27×27 arena、主要 Box/Crystal、僅 5 個 palette 值不同、26 meshes | 不可稱 art remake；需三段 zone art、actor family、NPR/PBR、paired review |
| Benchmark C | key/spec 移除、`sealed=false`、本地 10.70s / turn 12/26 route | 安全硬化完成；external unseen 仍 OPEN |
| Benchmark A | 31.08s `journey_seconds` success（3 cells/3 breakers/2 hazards/1 gate，stability 全程 100、timeRemaining 275）＋25.36s failure/retry/save wall time | 真輸入 smoke；600–1200s 完整內容、進度與挑戰仍未達 |
| OSV / REUSE | 真工具收據、95 packages、1067 files | point-in-time local receipt；不是法律認證 |
| 207 raw records | 207 disposition records | 不是 207 份 case-specific raw evidence；173 pass 共用 3 摘要，全部只引 10 檔 |
| Canonical truth | R5 tables 仍 207/57/15 全綠，與 R6 overlay 衝突 | 必須單一真相遷移 |
| Control plane | APGGE docs 仍 pin AES 0.11 / CKRS 0.6 | 需 Owner CR 遷到 AES 1.0/r14 + CKRS 0.7 |
| R58 新工具鏈真身 | AES r14 source 是 dirty candidate、缺 r14 registry、自身 loop FAIL_CLOSED；plugin-dist runtime 仍 0.11.0；CKRS 0.7 是 dirty plugin tree | 只能標 local candidate readback；不得宣稱已 activated / released |

## 3. 三份規劃文件重建的不可談判契約

1. 非遊戲專業 Owner 以自然語言取得完整可玩、專業質感、視聽與操作回饋充足的遊戲，不是文件／registry／收據本身。
2. External-First／Reuse-First；不自造 renderer/physics/geometry kernel/material editor/orchestrator；外部工具要 pin→probe→consume→negative→rollback。
3. Code-Native 是控制方式，不是 Code-Only Art；可使用成熟授權美術工具、AI 圖像、Blender／Material Maker／LYGIA 等，惟權利需明示。
4. 先做 M1 professional art vertical slice；M1 失敗就停止擴張。
5. Benchmark A/B/C 各保原目的；本地 proxy 不可取代外部 unseen、blind review 或完整遊戲。
6. `LOCAL_STRUCTURAL_PASS` 永不等於 visual/playability/formal acceptance。
7. 控制面是薄控制，不是第二 runtime；AES/CKRS 版本、scope 與 Oracle 變更需 Owner CR。

## 4. 根因

1. **M1 stop-loss 未執行**：先補能力／verifier／release，再準備補美術。
2. **External-First 退化成 adapter-first**：primitive/Python/Canvas 成為主產品管線；成熟工具只列名。
3. **Oracle semantic mismatch**：存在性、計數、摘要、pixel proxy 被誤當品質。
4. **Scope 膨脹與 fallback 逃生門**：60 PG、15 HG、207 cases、三遊戲、多 provider，使主線被行政工程吞噬。
5. **Canonical truth 與控制面漂移**：R5 tables／R6 overlay 並存；新 AES/CKRS 未接入。
6. **Raw evidence 語意膨脹**：207 筆 disposition records 共用極少摘要，record 自 hash 被誤讀為 case-specific 執行證據。

## 5. 可執行全域方案（R58-0 → R58-5）

### R58-0 Owner Decision Gate（1–2 日）

落地：

- `docs/R58/OWNER-DECISIONS.md`（依 `workstreams/loop-r58/R58-OWNER-DECISIONS.md` 逐項簽核）；
- `docs/R58/INTENT-CONTRACT.json`；
- `docs/R58/PG-REQUIRED-NA-TRIAGE.tsv`；
- `docs/R58/ART-CONTRACT.json`；
- `docs/R58/PROVIDER-AND-RIGHTS-POLICY.md`；
- AES 1.0.0/r14 + CKRS 0.7.0 **Owner CR** 與 AMBP 重編計畫。
- **Blocking asset baseline fix：** 以固定版本 GLB parser 逐檔重算 mesh/material/triangle/texture/animation，保存 raw JSON、parser hash、檔案 SHA；將 `ASSET-MANIFEST.json` 從 13,868/0 修正為容器實際 17,704/3,836，並令任何 mismatch fail-closed。修正前 manifest 標 `INVALID_FOR_ACCEPTANCE`。
- **Truth migration：** (1) 立即封存 R5 `AMBP/acceptance` 與 `optional-external`，阻擋 active consumer；(2) R6 overlay 不得直接正典化，先將 173 provisional pass 與 `AC-BENCH-A/B`、`AC-WP07/WP18/WP20` 等凍結／降為 `UNCLASSIFIED_PENDING_REVIEW` 或 `LOCAL_PARTIAL`；(3) 只有由 immutable obligation matrix + per-case raw artifact 重推導的 R58 truth 才可成為單一 `CURRENT-ACCEPTANCE`。
- **External dependency register：** `R58-EXTERNAL-DEPENDENCY-REGISTER.tsv` 必須逐列綁定 EXT-01/02/03/04/05/06/10 的 owner/authority、receipt、current state、unblock condition、not-in-agent-control；C 與 AES Mission 不排入 agent 可承諾工期。

**工具身份前置工作：** 先記錄 `TOOLCHAIN-LOCK.json` 的 commit / dirty / tree / release state；AES 必須補齊 r14 toolchain registry、plugin-dist runtime 版本與 `loop audit`，CKRS 0.7.0 必須產生可追溯 commit/tag；未完成前所有 manifest 標 `LOCAL_CANDIDATE_TREE_READBACK`，不得自稱 released。R58 的 GOAL-CARD 已以 AES `validate_goal_card` 通過 `PORTABLE_GOAL`，但 `aes_activation=NOT_ACTIVATED_PORTABLE_GOAL_ONLY`，不冒充 AES GoalBinding／Grant／Lease。

Exit M0：Owner 明示 OD-01..10；資產 manifest 修正且 truth migration 負測通過；external dependency register 存在；任何未簽或 blocker 未關即停止 M1–M5 與任何 release。

### R58-1 M1 Art Vertical Slice（1–2 週）

範圍只做一個工業場景：

- 5–8 個高辨識 asset family；每 family 有 recipe/seed/license、GLB/PBR maps、UV、LOD/collision、runtime consumer。
- P0 成熟工具：Blender + Geometry Nodes/Python、Material Maker、LYGIA、Three.js；P1 候選：ts23d、three-js-asset-studio、threejs-generator、Godot-AI-GameDev-Framework、game-asset-engineering-toolkit；逐一 TRC。
- 固定三 view、兩光照、HUD 開關、clay/normal/wire 診斷 capture。
- 至少 3 位 Owner/外部指定的合格 non-maker blind reviewers；利益衝突揭露、候選順序隨機；先用 placeholder/低質/目標三類 calibration corpus 校準（critical placeholder 全拒、12-item 校準 ≥80% 一致）；A/A、swap、無效票重審。
- **絕對專業門檻：** 5-point anchored rubric 的 semantic clarity、shape/silhouette、material identity、lighting/composition、UI readability 各軸 median ≥4/5、任何軸不得 <3、critical defect = 0；與 v0.3.0 pairwise 偏好僅作診斷，不作通關替代。
- 修改／參考圖像權利與 provenance 完整；candidate 不能自行寫 Golden。

Exit：M1 pass 才可進 R58-2；fail => 停止並只修 M1。

### R58-2 Complete Playable Slice（2–3 週）

只做 **M3A 同一款** Benchmark A candidate，避免另做 disposable prototype：

- 10–20 分鐘完整 journey；tutorial、explore、3 類挑戰、3 資源/狀態、3 upgrades/tools、5 敵人/障礙類型、3 zone/room type、Boss 或 extraction、ending、failure/retry、F5/F9 save/load、replay。
- 12–20 個 event-synced SFX、環境音、1–2 音樂層、移動加速/減速、命中/修復回饋、UI transition。
- 5 位非施工者 playtest：**5/5 完成完整 journey**（不只 tutorial），至少 4/5 的時長落在 600–1200 秒；逐人記錄時間、失敗、重試、提示次數、退出與不可恢復狀態。
- 5-point fun/clarity/control/presentation rubric：clarity 與 controls 至少 4/5 評分 ≥4，fun 與 presentation median ≥4，任何軸 median <4 即 fail；不得以總分抵銷。
- 音訊/控制/game feel 可由事件 trace 重播；不只 screenshot 或 key count。

Exit：M2 pass 才可進 R58-3；fail 保留 `LOCAL_PARTIAL`。

### R58-3 Benchmark A/B/C（A/B 本地部分 2–4 週；C 與 AES Mission 為外部前置，不承諾 agent 工期）

- **A**：完整 600–1200s；成功、失敗、retry、save/load、replay、不同 seed；per-key trace/state hash 可獨立 replay；zero mutators。
- **B**：保留 40/40 WF + save v2；最低 art remaster 為 3 個視覺不同 zone、具名 actor/enemy families 取代 Box/Crystal、NPR/PBR、animation/VFX/UI、同鏡頭 old/new captures 與 real-time full playthrough；明文禁止 palette-only（5 色 swap）或 headless scene boot 當 art acceptance。Owner/qualified blind reviewer 依 M1 同校準規則。
- **C**：外部 custodian 在 repo 外封存 key/spec/package；freeze 早於實作／reveal；candidate 無 leakage/retune；外部 unseen evaluator。
- 三項不可互相替換；任一 open 就保持 open。

### R58-4 控制面、證據與工具鏈（與 R58-1..3 並行）

- AES 1.0.0/r14 + CKRS 0.7.0 Owner CR；重編 AMBP bundle（不手改 digest）；更新 AGENTS/README/HANDOFF。
- **Truth migration 3 段：** R5 tables 封存歷史且 active consumer 被封鎖；R6 provisional pass/錯誤分類先 quarantine，不直接當 current truth；只有由 per-case raw artifact + immutable obligation matrix 重推導的 R58 `CURRENT-ACCEPTANCE.tsv` 才可成為單一當前真相；要有舊表仍被讀、status 升級、summary 重複、current-vs-raw drift 的 fail-closed demo 負測。
- Raw execution artifact 與 disposition record 分開：每 case 有 argv/exit/stdout/stderr/input/output SHA；aggregate 只作索引。
- Verifier 必須重算 raw PNG、A/C trace replay、B stdout/tool/contract hash、全部 derived digest；加入 coherent tamper。
- Toolchain：DOP 定 purpose、SBB 選 provider、TRC 做 pin/probe/consume/negative/rollback、JIT 只按 trigger 啟用。
- LOOP 上限 5；同 root cause 最多 2 策略；任何 HOLD 不升 release。

### R58-5 Cross-game Reuse and Delivery

- 一個 verified asset family/provider 至少被兩個遊戲實際消費；跨遊戲 digest、非特化證據。
- 只有 M1–M4 全部 pass 且外部 receipt 齊備，才可宣稱 full-scope accepted；在此之前 v0.3.x 只能標 local prototype/research handoff。
- 私有交付包需要 clean install、offline play、LKG rollback、remaining-gates receipt；公開／法務／商店另由 Owner 決定。

## 6. 待施工命令介面（非目前已存在）

以下為 R58 實作 session 必須新增／資格化並附 owner、schema、exit/rollback 的命令，不是目前已落地；`workstreams/loop-r58/R58-WORK-PACKAGES.tsv` 提供 task→gate→artifact→command→rollback 對照。

```powershell
# R58 control & evidence
python -B scripts\verify_r58_truth.py --root . --out evidence\loop\r58\truth-audit.json
python -B scripts\verify_r58_raw_evidence.py --root . --out evidence\loop\r58\raw-evidence.json

# M1 art slice
npm run art:slice:build
npm run art:slice:test
node scripts\run_art_slice_capture.mjs
python -B scripts\verify_r58_m1.py --root . --out evidence\loop\r58\m1-verify.json

# Complete gameplay / Benchmark A
npm run gameplay:slice:test
node scripts\run_r58_benchmark_a.mjs
python -B scripts\verify_r58_benchmark_a.py --root . --out evidence\loop\r58\benchmark-a.json

# Benchmark B/C
godot --headless --path benches\windforge-godot --script res://tests/run_legacy_headless.gd
node scripts\run_r58_benchmark_b_capture.mjs
python -B scripts\verify_r58_external_custody.py --root . --out evidence\loop\r58\custody.json
```

## 7. 立即停止條件與回滾

- M1 未過：停止 M2–M5，不上版、不宣稱 art。
- M2 未過：A 保持 LOCAL_PARTIAL；不新增 Benchmark 版本敘事。
- B 無 paired review：只可稱 gameplay/save parity，不稱 art remake。
- C 無 external custodian：只可稱 local simulated fixture，不稱 sealed/unseen。
- Verifier 未抓 coherent tamper：撤回「fully fail-closed」，只留 selected-digest structural pass。
- 新 provider 未 TRC：不列 Active，不計 External-First 完成。
- 控制面版本不一致：停止 release，先以 Owner CR 修正版本／bundle／docs。
- 工具鏈 source／plugin-dist 版本不一致：只可寫 local candidate readback，不得宣稱 1.0.0/r14 或 0.7.0 已正式發佈。

## 8. 成功定義

APGGE 的真正成功不是 `106/106`、`60/60`、`207 raw records` 或四個版本標籤，而是：

1. 看得到一個人工 reviewer 願意稱其具專業辨識度的場景；
2. 一個非施工玩家可以在不看手冊的情況下玩完 10–20 分鐘遊戲；
3. A/B/C 各自達成原始目的，外部／Owner gate 有真實 receipt；
4. 程式、配方、授權、工具身分、raw trace 與 rollback 可重播；
5. 上述證據不由 candidate 自製 Golden、自簽 reviewer 或單一摘要充當。

在這五點成立前，APGGE v0.3.0 的正確標籤是「可信的本地原型與研究移交」，不是完成產品。
