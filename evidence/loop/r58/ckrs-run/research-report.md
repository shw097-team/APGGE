# APGGE R58 全棧審查修補研究報告

## Summary

**高信心度裁決：APGGE v0.3.0 與 R6 HANDOFF 已把 R5 的假完成、自我循環驗收、Benchmark 目的替換與 CI 漂移修正到較可信的本地結構水準；但它沒有完成 APGGE 的原始產品目標，即「以自然語言意圖自主交付專業美術、完整可玩、具完整視聽與操作回饋的遊戲 DEMO」。**

本次以 AES 1.0.0 / AMBP 2026.12.23-r14 與 CKRS 0.7.0 執行研究與審查；APGGE 被審基線為 v0.3.0（release commit `d815803`，工作樹 `6e95cea` 為 release readback/closeout）。新工具鏈讀回成功，但 APGGE 目前仍載明 AES 0.11.0 / CKRS 0.6.0，顯示控制面版本與新能力尚未遷移。

v0.3.0 真正的本地成果是：OSV-Scanner 2.8.0 online lookup、REUSE 6.3.0 compliance、106/106 R6 structural verifier、44 個單元測試、60/60 PG runtime consumers、Benchmark B 的 40/40 WF gameplay/save parity、Benchmark C 本地真鍵盤 browser route、Benchmark A 失敗／重試／存讀 journey、raw PNG 重算、remote protection 與 canonical-LF evidence index。這些都有真實執行內容，應保留。

但下列核心目標仍未完成：M1 professional art vertical slice、External-First 美術工具實際消費、600–1200 秒 Benchmark A、Benchmark B 舊／新美術配對盲審、Benchmark C 外部 custodian/unseen、Reference/Target/Golden 圖像分離、校準 blind visual/semantic judge、Owner GDD/PG required-N/A/provider triage、authentic AES FSAR/Mission Gate。`verify_r6.py` 的 106/106 只到摘要與選定 digest 的 fail-closed；207 份 raw records 是 disposition records，不是 207 份 case-specific raw evidence。

因此 R58 的正確處置不是再發一個「hardening」版本，而是先以 Owner CR 把 v0.3.0 定位為「誠實的本地原型／研究移交」，再執行 M1 Art Vertical Slice → M2 完整玩法 → M3 Benchmark A/B/C → M4 外部驗收的單向 gate。

產品主報告另見 `deliverables/APGGE-R58-ART-PLAYABILITY-RCA.md`；本報告的 evidence/control-plane 材料只作輔因與驗收工具，不以 audit 工程量代替低美術／低可玩性的產品 RCA。

## Timeline

- 2026-11-01 至 2026-12-23：外部研究窗口；論文與工具均只作 SUPPORT，不取代 Owner 意圖或本地資格。
- 2026-12-23：APGGE v0.2.8 / v0.2.9 修正 R6 的 canonical-LF evidence index、Benchmark C 本地 browser route、remote branch protection；v0.3.0 關閉 OSV/REUSE 本地工具收據。
- 2026-12-23：R58 審查以 AES 1.0.0 / AMBP r14 與 CKRS 0.7.0 執行；已建立 Goal、PLAN、TASKS、HARNESS，執行 CKRS exhaustive brief 與動態 JIT DAG，並派出 A1-A5 五個並行子代理 lanes。
- 2026-12-23：Main 重跑非破壞性基線：44/44 unit、tsc exit 0、verify_r6 106/106、claims PASS_LOCAL、rights PASS_LOCAL_STRUCTURAL。

## Intent

### original_intent

Owner 的原始目的是：非遊戲專業 Owner 只需提供自然語言創意、玩法及美術偏好，Agent 就自主完成高品質程序化圖形、遊戲玩法、完整視聽、操作體驗與可玩遊戲 DEMO 的生產及交付（`file:blueprint.md:8-29`）。這不是「建立一套有更多 registry、receipt、cases 的框架」，而是把實際遊戲做出來。

資料法位與判定：Owner 意圖、權利/安全/scope/預算優先；外部 SUPPORT 只能影響排序，不能覆寫 Owner 畫面要求；必要能力不接受「完成度、文件數、工具數」替代（`file:blueprint.md:51-93`）。

### 設計原意（design_intent）

原始設計要求 External-First：首版 Three.js / TypeScript / Vite / WebGL2；Greenware/Kiln 作優先資產候選，Blender + Geometry Nodes + Python + GLB 作成熟保障；Material Maker / LYGIA 作 PBR/Shader 生產；ThreeNative 作模板/資產/Playtest 供體；Rapier 作條件式物理；不自研 renderer/physics/geometry kernel/material editor/agent orchestrator（`file:discussion.md:5256-5344`）。`file:cnpgp-pgf-avd.md:195-237` 更明確指出：AI Code-Native 不等於 Code-Only Art，美術可由 Blender、AI 圖像、授權素材、程序化材質與成熟工具生產，Code-Native 限制的是控制方式，不是資產來源媒介。

M1 必須先產出「真正具備專業美術表現的場景」；若 M1 未達標，不進入大量能力/工作包/多遊戲擴張（`file:discussion.md:7410-7421`）。`file:cnpgp-pgf-avd.md:10130-10219` 再次要求先做 Art Vertical Slice、不以 registry/AVD 數量替代圖形技術能力，並保留固定美術基線與每輪新增的真實畫面缺陷。

### requirements

不可混淆的驗收契約：

1. 美術：原始 A/B/C 視覺目標、Reference/Target/Golden 分離、盲視覺與語義審查、負向 placeholder corpus；不得以顏色數、luma、edge energy、檔案存在取代（`file:blueprint.md:448-468`）。
2. 玩法：Benchmark A 需 10–20 分鐘工業探索／設備任務／挑戰（`file:blueprint.md:438-446`）；需有失敗/重試/存讀/重玩，不能把幾十秒成功路徑當完整遊戲。
3. Benchmark B：保留 CNPGP Windforge 3 區、3 資源、3 修復、3 升級、Boss、extraction、save schema v2；重製雙美術 profile、做 old/new 風格與玩法 paired review，不是做新的小遊戲（`file:discussion.md:7185-7235`）。
4. Benchmark C：外部 custodian 封存、freeze 早於 reveal、candidate 不能讀 key/spec、不可 retune；本地模擬不是 unseen（`file:blueprint.md:443-445`）。
5. 控制面：AES 唯一控制面，Goal/Plan/Subtask/worktree/resume；TRC Named/Selected 不等於 Installed/Qualified/Consumed；同一 root cause 最多兩種策略、LOOP 有上限（`file:blueprint.md:405-436`）。
6. 技術路線：程序化圖形能力（幾何、材質、世界、光照、動態、效能）必須先建立並被實際場景消費；AVD/agent 可作監督，不能代替圖形學能力（`file:cnpgp-pgf-avd.md:9523-9743`）。

## 痛點（pain_points）

1. **畫面語義不足**：v0.3.0 的美術主力仍是 Three.js 基礎幾何、12 種 256px CanvasTexture；13 個 GLB 全為單 mesh/單 material、0 texture/0 animation/0 skin，依容器實際解析共 17,704 triangles，而 `ASSET-MANIFEST.json` 寫 13,868 並把 3,836-triangle Blender tower 記成 0；素材來源多為 primitive builder，並非已規劃的高辨識工業資產家族或成熟 PBR/NPR 管線。
2. **External-First 只到清單**：`AMBP/acceptance/toolchain-coverage.tsv` 的多數外部圖形工具仍是 `REFERENCE_ONLY_NOT_TRIGGERED`；`ASSET-MANIFEST.json` 顯示 13 GLB、無匯入外部美術，與 original planning 的 provider 資格化與實際消費有明顯距離。
3. **玩法內容長度不足**：R6 Benchmark A 成功 `journey_seconds` 為 31.08 秒，失敗/重試/存讀另次 wall time 為 25.36 秒（raw timestamps；CLOSEOUT 歷史摘要 31.85s 非同一量測）；與 600–1200 秒完整遊戲需求差一個內容量級。
4. **驗收 proxy 仍未成為品質 Oracle**：`verify_r6.py` 只重算部分 digest/summary，視覺 PNG 重算在 builder 而非 verifier；Benchmark A/B/C 核心結果仍由摘要讀取，沒有獨立重播 trace。
5. **證據語意膨脹**：`raw/INDEX.json` 的 207 份 records 多數共用 3 個 aggregate 摘要，全部只有 10 個唯一 evidence refs；`raw record` 不是 per-case raw execution evidence。
6. **Canonical truth 雙軌**：`AMBP/acceptance/cases.tsv`、`requirements.tsv`、`hard-gates.tsv` 仍大量 PASS_LOCAL；R6 overlay 已記錄矛盾，但沒有正式遷移，消費者仍可能讀到舊真相。
7. **控制面與工具版本漂移**：APGGE AGENTS/README/HANDOFF 仍以 AES 0.11.0 / CKRS 0.6.0 為現況；AES 1.0.0 / CKRS 0.7.0 已在本機可讀取並 live bind PASS，但未進 APGGE 控制面。
8. **範圍與 fallback 逃生門**：60 PG × 15 HG × 207 cases × 3 benchmark × 多 provider 並行，讓施工反覆被收據、規範和 release 工程拉走，M1 的失敗反而未成為停工點。

## Goals

1. **M1 Art Vertical Slice**：先只做一個可辨識的工業場景；至少 5–8 個高辨識 asset family；每個 family 有可重建幾何、PBR/NPR 材質、UV、LOD/collision、license、runtime consumption；固定 camera/光照 capture；外部／獨立 reviewer 盲測；舊 v0.3.0 對新 slice 明顯偏好。
2. **M2 Complete Playable Slice**：單一遊戲 10–20 分鐘完整旅程；有 tutorial、探索、資源/設備、挑戰、失敗/重試、存讀、重玩、音訊與 game feel。
3. **M3 Benchmark A/B/C**：A 600–1200 秒完整 journey；B 保留 legacy gameplay/save 並有雙美術 old/new paired review；C 有外部 custody 與 unseen package。
4. **M4 Cross-game reuse**：至少兩個 different consumer 真正使用同一 asset family/provider，產出跨遊戲 digest 與非特化證據。
5. **M5 Authorized Delivery**：外部/法務/正式 AES Mission acceptance 取得後才宣稱 full-scope accepted；本地只留 TEST_ENV_ONLY。

## Findings

### F1 — R6/v0.3.0 修補是真實的

60/60 PG live consumers、seeded audio/determinism、save invariants、lifecycle、QA gating、Benchmark B legacy gameplay/save parity、C key/spec 移除、OSV/REUSE 本地真工具收據，都有實際程式與 raw evidence。`verify_r6.py` 有效的 fail-closed 檢查覆蓋必要檔案、digest、PG counts、部分 status/ban，以及 8 種 mutation；不應將 R6 全盤抹黑。

### F2 — v0.3.0 沒有修美術與玩法核心

對 release diff 的讀回顯示 v0.3.0 主要是 OSV/REUSE、rights、docs 和 release readback；沒有新增遊戲內容或專業美術管線。`package.json` runtime 依賴仍只有 `three`；`ASSET-MANIFEST.json` 只有 13 個 generated GLB（實際 17,704 triangles、每檔 1 mesh/1 material/0 texture/0 animation/0 skin）；`src/engine/materials.ts` 是 Canvas 2D 紋理噪聲/條紋；`src/engine/geometry.ts` 是 primitive 幾何。60/60 PG 是 live sample grid 中的展示物件，不是 60 項 shipped production feature。故「產品級美術」「完整遊戲」未被實現。

### F3 — 207 raw records 的語意缺口

A4 lane 唯讀重算：173 個 LOCAL_STRUCTURAL_PASS 的 `evidence_refs` 共用 `verify-r6.json`、`verify-ambp-r5.json`、`SELF-CHECK-REPORT.md`；207 records 共只用 10 個唯一檔案。`record_sha256` 只證 disposition JSON 未被改，不證該案 raw 已執行。這是阻斷級缺口（A4-B01）。另 `verify_r6.py` 未抓 raw/index status 一致升級、視覺 summary+candidate 替換、A 摘要自報 no-shortcut、B stdout hash 造假、canonical table 雙軌衝突（A4-H01/A4-M01）。

### F4 — Benchmark 目的仍被縮小

A 的成功與失敗 journey 是真實輸入，但成功 `journey_seconds` 僅 31.08s，失敗/重試/存讀 wall time 25.36s，不滿足 600–1200s；B 40/40 是 gameplay/save parity，不是美術重製；C 是 local fixture，不是 external unseen。`AMBP/r6/EXTERNAL-GATES.md` 也誠實列出 EXT-01/02/03/04/05/06 仍 OPEN。

### F5 — 新控制面可接，但 APGGE 尚未接

本次 AES 1.0.0 / AMBP r14 的 `source + CKRS root` doctor 回報 `ckrs_live_binding` 為 VERIFIED_READBACK、`v1_live_bindings PASS`；CKRS 0.7.0 tree 為 `4da41ade...`。APGGE 現行 AGENTS/README/HANDOFF 仍寫 AES 0.11.0 / CKRS 0.6.0，顯示新版本還未進入 APGGE 的 authority stack；此缺口應在 R58-0 以 CR 明確處理，不能以舊版資料冒充新 LOOP。

### F6 — 新工具鏈本身的 release 邊界不成立

本機 AES 1.0.0/r14 是 dirty source checkout，plugin-dist runtime 仍回 0.11.0，缺少 r14 toolchain registry，且對 AES 根執行 loop 為 FAIL_CLOSED；CKRS 0.7.0 是 dirty plugin-dist tree，但 HEAD 仍 v0.6.0。R58 因此只把它們記為 `LOCAL_CANDIDATE_TREE_READBACK`；已用 AES `validate_goal_card` 驗 R58 GOAL-CARD（`PORTABLE_GOAL` 通過），但 `aes_activation=NOT_ACTIVATED_PORTABLE_GOAL_ONLY`，沒有冒充 AES GoalBinding／Grant／Lease。精確身份記在 `evidence/loop/r58/toolchain/TOOLCHAIN-LOCK.json`。

### F7 — 驗收結構仍有雙重真相與摘要信任

`AMBP/acceptance/cases.tsv`、`requirements.tsv`、`hard-gates.tsv` 仍大量 PASS_LOCAL；R6 overlay 與 R5 canonical tables 並存。`verify_r6.py` 只選定摘要/digest fail-closed，視覺 metric 重算在 builder 不在 verifier，A/B/C 核心結果仍以摘要欄位為主。A4 lane 的 coherent tamper/status-upgrade 缺口與 R5 full-PASS 殘留必須在 R58 以單一 current truth、raw recomputation 與 negative tests 修補。

## Comparison

### v0.3.0 vs original planning

- Three.js/TS/Vite/CI/本地證據：已採用，且比原計畫更工程化；但 external provider → qualified → consumed 的美術鏈未建立。
- `v0.3.0` 的 60/60 consumer：比 R5 的 40/60 真實，但仍不等於「professional scene / full playable game」。
- `v0.3.0` 的 raw PNG/OSV/REUSE/verify_r6：是可信度的進步；與玩家感受、玩樂性無關。
- `v0.3.0` 的 Benchmark B gameplay/save：是真正補回 legacy contract 的重要修復；但仍缺 blind art comparison。
- `v0.3.0` 的 Benchmark C 本地 browser route：是「誠實降格 + local smoke」，不是外部 unseen。

### 2026-11-01 後外部研究

外部檢索只能作 SUPPORT：

- 3D GameDev Arena（arXiv 2611.24073，2026-11-18）显示 108 tasks/14 genres，程式檢查、playtest、玩家偏好是分開軸。
- GameAtlas（2611.36351，2026-11-26）需要 8 stages/91 可驗證任務，旗艦模型在 visual coding/spatial reasoning 仍不足。
- 3AGameFactory-GameBench（2612.01413，2026-12-01）表明 standalone asset 好不等於完整遊戲。
- PlayCompass（2611.36378）與 Playfulness as Feedback（2611.33457）支持 evolving visual rubric、真實 playtest feedback。
- GameEvoBench（2612.28293）強調需求演進與行為保留；GRACE-Bench（2612.34164）用 Godot tasks 測 gameplay/integration/runtime/visual feedback。
- GameAnything（2611.29238）強調 replay、critic feedback、experience memory；GameCrafter（2612.31544）以 screenshots/clips/input logs 評 gameplay、visual、boss combat；Coding4Games（2611.31974）指出 self-testing 與失敗修復有落差。
- 2026-11+ 候選工具包括 threejs-generator、three-js-asset-studio、ts23d、Godot-AI-GameDev-Framework、game-asset-engineering-toolkit、mcp-game-asset-forge、AssetForge、PCG-AI、easy-props；搜尋結果沒有成熟度/留存/授權證據，全部只到 CANDIDATE。
- A5 對齊後的候選工具清單為 threejs-generator、three-js-asset-studio、ts23d、Godot-AI-GameDev-Framework、game-asset-engineering-toolkit、mcp-game-asset-forge、AssetForge、PCG-AI、easy-props；搜尋摘要不提供成熟度/留存/維護成本，不能升 ACTIVE。

## 反證（counterevidence）

- APGGE v0.3.0 的確有真實遊戲循環、真鍵盤輸入、真 Chromium 截圖、真 Godot headless execution、真 GLB、真 OSV/REUSE 工具收據；不是假造。
- R6 成功把 R5 的「207 PASS_LOCAL」改為帶 external open/partial 狀態的 207 disposition records；這是公開承認限制的進步。
- 2026-11+ 外部研究不是全盤否定 agentic game creation；它反而支持 APGGE 的 multi-stage、playtest feedback、visual rubric、real engine tests 方向。真正缺口是 APGGE 尚未把方向落實為 M1/完整遊戲的可靠執行。

## Root Cause

1. **M1 stop-loss 未執行**：規劃把 M1 professional scene 設為早期止損，實際先補能力、verifier、receipt、release；M1 失敗沒有停止後續。
2. **External-First 退化成 adapter-first**：規劃允許同 Oracle fallback，但未要求 owner 對長期 fallback 作 CR；primitive / Canvas / Python GLB builder 成了主供應，成熟工具沒有被 procurement/probe/consume。
3. **Oracle semantic mismatch**：以檔案存在、59/60 counts、PNG metrics、摘要 JSON 代表品質；沒有真正 blind reviewer、audience playtest、難度/節奏/進度/回饋 measurement。
4. **Scope explosion**：一次打開 60 PG、15 HG、207 cases、3 benchmark、多 provider，造成主線偏離；R58 必須切成單一 vertical slice。
5. **控制面版本與 canonical truth 漂移**：R6 overlay、R5 canonical tables 並存，新 AES/CKRS 未接入，令「当前真相」依讀者而異。

## Recommendation

1. **R58-0 Owner Decision Gate**：先簽 Owner Intent/Art Contract、60-PG required/N-A triage、Benchmark scope、provider budget/rights，以及 AES 1.0.0/CKRS 0.7.0 升級 CR。
2. **R58-1 Art Vertical Slice**：只做一個工業場景，5–8 asset families，Blender Geometry Nodes/Python + Material Maker/LYGIA（或其他通過 TRC 的候選）產出，真正 import GLB/PBR 到 runtime；固定三 camera、燈光、diagnostic captures；獨立 blind pairwise review；M1 HOLD 就停止後續。
3. **R58-2 Complete Playable Slice**：單一款 10–20 分鐘，tutorial/探索/挑戰/失敗重試/存讀/重玩/音訊/game feel；至少 5 位非施工者 playtest；依 telemetry 修正，不以 31 秒 journey 替代。
4. **R58-3 Benchmark A/B/C**：A 600–1200s；B 40/40 + paired old/new art；C 外部 custodian 與 unseen；每一項缺失都維持 OPEN，不做 optional。
5. **R58-4 證據與控制面**：raw record 分離 raw execution evidence；verifier 重算所有 derived digest、replay trace、PNG metric、Godot stdout/tool hash；canonical tables 單一真相；整合 AES/CKRS、DOP/TRC/SBB/RCC；每次 loop 最多 5 iterations，單一 root cause 最多 2 strategies。
6. **R58-5 交付**：只有所有 mandatory gates accepted 才版本標記 full-scope；否則只可標 local prototype / research handoff；保留 rollback/LKG，不修改舊 immutable tags。

## Reverse Audit

- 反向檢查 1：所有 v0.3.0 改動是否只是舊 docs？不是；OSV/REUSE receipts、verify_r6 106、release readback、CI 都是真的，但不能當成遊戲品質。
- 反向檢查 2：R6 是否只是「文件承認失敗」？不是；60/60 PG、save/determinism、Benchmark B/C local routes 有代碼與執行證據；承認失敗與真實修補並存。
- 反向檢查 3：外部研究是否證明立刻採用某工具即成功？否；最新研究反而顯示 coding agent 在 visual/spatial/playability 仍弱，需真 playtest 與視覺回饋 harness；工具僅 SUPPORT。

## Conflicts

- `AMBP/acceptance` 的 207/207 PASS 與 `AMBP/r6/EXTERNAL-GATES.md` 的 OPEN 衝突；現階段須以 R6 overlay 的 honesty 為讀取優先，直到 canonical migration 完成。
- APGGE AGENTS/HANDOFF 記錄 AES 0.11.0/CKRS0.6.0，本次實際已驗證 AES 1.0.0/CKRS0.7.0；必須以 CR 更新，不允許兩個版本真相並存。
- `ASSET-MANIFEST.json` 的「procedural material families」是 12 個 Canvas palettes，和規劃所說 PBR/NPR/material maker 不是同一能力等級。

## Gaps

- G1: 外觀與玩法目標的 Owner GDD/Art Contract 未固定。
- G2: M1 professional scene 尚未存在。
- G3: External 成熟美術工具的實際 consumption/qualification 未建立（主要仍 reference-only）。
- G4: Benchmark A 完整內容未建。
- G5: B old/new 美術配對與 external reviewer 未完成。
- G6: C external custodian/unseen 未完成。
- G7: 外部 blind visual/semantic review、external oracle anchor、authentic AES FSAR/Mission Gate 未完成。
- G8: raw records 到 raw evidence 的回路、canonical truth migration、verifier 全量 recompute 未完成。
- G9: AES 1.0.0/CKRS 0.7.0 未接入 APGGE 控制面。

## Evidence

- 原始規劃：`source/file:blueprint.md:8-93`、`:405-500`；`source/file:discussion.md:5256-5344`、`:7058-7124`、`:7397-7461`；`source/file:cnpgp-pgf-avd.md:195-300`、`:9523-9743`、`:10130-10219`。
- v0.3.0/R6：`RELEASE-v0.3.0.md`、`HANDOFF.md`、`CLOSEOUT.md`、`AMBP/r6/R6-AUDIT-RCA.md`、`AMBP/r6/FINDINGS.tsv`、`AMBP/r6/EXTERNAL-GATES.md`。
- 本地驗證：`workstreams/loop-r58/evidence/baseline-unit.txt`、`baseline-verify-r6.json`、`baseline-verify-claims.txt`、`baseline-verify-rights.txt`。
- 工具鏈：`evidence/loop/r58/toolchain/aes-1.0.0-doctor.json`、`ckrs-0.7.0-version.json`。
- 本次審查：`workstreams/loop-r58/A4-acceptance-evidence-audit.md`；其他 A1/A2/A3/A5 報告隨並行 lane 寫入同目錄。
- 並行 lane 詳情：`workstreams/loop-r58/A1-product-art-gameplay-audit.md`（GLB 容器 17,704 triangles、60 PG 是 sample grid、31.08s A、palette-only B）、`A2-intent-requirements-reconstruction.md`（26 個 Owner atom 與 10 個 scope 變更）、`A3-control-plane-toolchain-audit.md`（AES/CKRS candidate tree、GOAL_CARD 修正前無效、loop FAIL_CLOSED）、`A4-acceptance-evidence-audit.md`（207 disposition records、雙真相、summary trust）；`A5-external-research-2026-11plus.md` 由外部研究 lane 產生。

## Limitations

本報告的本地收據為 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY`；`formal_qualification=false`、`host_authenticity_verified=false`、`can_accept_mission=false`。外部 2026-11+ 資料來自 web_search 摘要、連結與公開計畫敘述，未取得逐頁全文、全部工具實裝、license/version/rollback 證明；所有外部研究只到 SUPPORT/CANDIDATE。A1-A5 subagent lanes 與 A4 的完整審查並行進行，最終交付以 Main 彙整與 CKRS audit 為準。
