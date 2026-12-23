# APGGE R58 Lane A2 — 原始意圖、設計原意、需求與範圍重構報告

> **Lane：** R58 A2（原始意圖、設計原意、需求與範圍）  
> **Baseline：** APGGE v0.3.0 / commit `d815803fbdefef80da62ef976fc018e65bd138a2`；R5 AMBP + R6 audit overlay  
> **權威邊界：** 本報告是 R58 研究／審計材料，不是產品變更、發布、AES Mission acceptance 或外部驗證收據。  
> **Claim ceiling：** `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`；`formal_qualification=false`、`host_authenticity_verified=false`、`can_accept_mission=false`。  
> **唯一寫入檔：** `workstreams/loop-r58/A2-intent-requirements-reconstruction.md`

## 0. 執行裁決

1. **Owner 的產品意圖不是「做一個有很多工具與文件的框架」。** 原始 Owner Prompt 的核心是：非遊戲專業使用者用自然語言提出創意、玩法、美術偏好及限制，AI 能自主交付完整可玩、具專業質感、具視聽與操作回饋的原創遊戲 DEMO。[^1]
2. **原始規劃對失敗模式其實有正確預警。** 規劃已明列 Oracle Semantic Mismatch、Golden 自循環、primitive／材質過度簡化、工具列入卻未消費、M1 專業場景止損、A/B/C 三層 Benchmark 與外部 FSAR／Mission Gate。[^2]
3. **v0.3.0 / R6 已是真實的本地修補版本，不是空文件。** R6 明確修正了 60/60 live PG consumer、seeded audio、save 不變量、QA mutator gating、Benchmark A 的失敗／重試／存檔路徑、Benchmark B 的 Godot legacy parity、Benchmark C 的本地真鍵盤 journey、207 筆 honest raw records、OSV-Scanner 與 REUSE 收據。[^3]
4. **但是 v0.3.0 / R6 仍不是原始意圖的 FULFILLED。** R6 自己把 disposition 寫成 `LOCAL_REMEDIATION_VERIFIED / FORMAL_FULL_SCOPE_ACCEPTANCE_NOT_CLAIMED`；blind visual/semantic review、external oracle anchor、authentic AES FSAR/Mission Gate、Benchmark C external custody、Benchmark B paired human art review、Benchmark A 600–1200 秒完整 journey、Owner GDD/provider triage 都仍是 open。[^4]
5. **主要 RCA 仍是施工／驗收治理，不是「規劃沒想到新工具」。** 其主要偏差包括：把 60 PG 從候選／JIT required-N/A 改成全部 required；把 External-First 的 P0 創意生產 provider 降成 reference-only，並以本地 adapter 消費；把外部盲審／AES Mission 降格為 `OPTIONAL_NONBLOCKING` 後仍寫 `PASS_LOCAL`；Benchmark A 從 10–20 分鐘縮成約 31 秒；Benchmark B 在 R5 被新防禦遊戲替換；Benchmark C 在 R5 變成 repo 內可自行揭題的 fixture。[^5]
6. **規劃本身也有結構性缺陷，但它只能解釋風險，不能替施工缺陷免責。** 規劃把大量助理提案門檻與 Owner 原始意圖混在同一份藍圖；scope 過大；fallback 口太寬；M1「professional scene」缺乏可機械判定的 Art Contract／盲審前置；本地 structural PASS 與最終 acceptance 的狀態分離不夠硬。後續施工利用並擴大了這些缺口。[^6]
7. **R58 的正確修補單位不是再加一份大文件，而是先重建五個契約：** `Owner Intent Contract`、`Required / N-A Triage`、`Art Contract`、`Benchmark Purpose Contract`，以及 `M0 / M1 / M2` 三段式 entry / exit gate。這五者必須在 R58 被 Main 以可執行、可追溯、可拒絕的格式落地。[^7]

## 1. Lane 邊界、方法與狀態定義

### 1.1 Lane 邊界

- 本 Lane 只讀取 R58 orchestration、三份 `source/` 文件、v0.3.0 release 文件、R6 `AMBP/r6/` audit files、R5 canonical tables、R6 orchestration 與 R6 lane audit 摘錄。
- 本 Lane 唯一可寫檔為本檔；未修改產品、未修改 `AMBP/`、未修改 `source/`、未修改任何 R5／R6 canonical evidence。
- 本 Lane 不執行會產生新 ledger 的 CKRS／AES 寫入命令；外部 2026-11-01+ 研究由 R58 A5 lane 執行。本報告只引用 `source/` 文件內已收錄的外部研究 SUPPORT 與 R6 文件。

### 1.2 狀態字典

| 狀態 | 本報告用法 |
|---|---|
| `FULFILLED` | 在 v0.3.0 的局部 claim boundary 內，已有對應實作、實測或本地收據，且不是以其他目的替代 |
| `PARTIAL` | 有真實局部成果，但原始義務仍有多數或關鍵部分未達成、未經獨立驗證或未完成閉環 |
| `SUBSTITUTED` | 以名稱相近但目的、範圍、品質或權威不同的成果替代；需要有 Owner CR 才能成立，未見 CR 時視為語義替換 |
| `UNMET` | 原始目標或 gate exit 沒有成立；不能以文件、數量或本地 proxy 當成已成立 |
| `OWNER_DECISION` | 需要 Owner 對 scope、art target、provider、budget、N-A 或驗收權威作決定；施工端不可自行補答案 |
| `EXTERNAL_GATE` | 只有外部獨立審查者、custodian、AES trusted authority 或外部授權方能關閉；本機不能自簽 |

### 1.3 來源層級

本報告嚴格區分：

1. **Owner 明示要求**：只在三份文件中可定位到 Owner 實際 `Prompt` 原話者。
2. **助理提案**：Assistant `Response`、藍圖的 `PROPOSED-NORM`、AMBP 提案門檻與工程細節。藍圖自己明示：「附件中 Assistant 提案非 Owner 授權本身」。[^8]
3. **歷史風險**：已被前次 RCA、直接程式碼或失敗畫面支持的風險／反模式；它們可以是高信心事實，但不自動等於 Owner 新要求。
4. **外部研究 SUPPORT**：2026-11-01 後研究或成熟工具觀察。它們支持或反駁方法，但不能自動創造 Owner 規範或授權。

## 2. 來源盤點、覆蓋與限制

### 2.1 主要來源盤點

| 檔案 | 行數 | SHA-256 前 16 字元 | 角色／本 Lane 用法 |
|---|---:|---|---|
| `orchestration/loop-r58/GOAL-CARD.json` | 59 | `4C09B435B7BC8E6C` | R58 mission、lane A2 scope、constraints、claim boundary |
| `orchestration/loop-r58/PLAN.md` | 47 | `0F206B60BD3D7700` | R58 stages、scope、dynamic DAG、停止條件 |
| `workstreams/loop-r58/INPUT-prior-rca.md` | 43 | `994DE846DBE4234F` | 前回合 0.2.8 RCA context；非 canonical product evidence |
| `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` | 1849 | `12B36B20704E65EB` | 2026-12-22 APGGE 藍圖；含 Owner U、N0–N7 來源、PROPOSED-NORM 與 risk register |
| `source/APGGE × AES_討論.md` | 7771 | `BA94083598259546` | N0：Owner Prompt、Assistant Response 與最終 APGGE × AES 整合方案 |
| `source/CNPGP_PGF & AVD_重構升級_討論-1.md` | 10433 | `F726EE473565B0DE` | N7：歷史 CNPGP PGF／AVD RCA、Visual Target Contract、三層驗收與最終重構方案 |
| `RELEASE-v0.3.0.md` | 72 | `BB955B3098F58EE3` | v0.3.0 本地 release claim、OSV/REUSE、open gates |
| `HANDOFF.md` | 181 | `D52E60B47E4D89DB` | R6 verdict、修補清單、open gates、multi-subagent evidence |
| `CLOSEOUT.md` | 121 | `3D93FC4163FF5315` | R6 closeout、31.85s A journey、sealed=false C、remaining gaps |
| `AGENTS.md` | 127 | `9E70BB74434093DF` | 現行工程 invariant、claim boundary、verification gates |
| `README.md` | 208 | `32D9C809598E0EEE` | 產品現況、R6 correction notice、remaining gates |
| `AMBP/r6/FINDINGS.tsv` | 27 | `88754AEE992B6DA2` | R6 findings F01–F26、disposition、remaining state |
| `AMBP/r6/EXTERNAL-GATES.md` | 40 | `57A22CA23C8FCFBA` | 外部／Owner gate 權威表 EXT-01–EXT-12 |
| `AMBP/r6/R6-AUDIT-RCA.md` | 146 | `AFE3CBEE83D3A4A7` | R6 RCA、修補與 remaining gaps |
| `AMBP/r6/ACCEPTANCE-REPORT.md` | 81 | `ADB31AFA09E81046` | R6 acceptance disposition 與未接受清單 |
| `AMBP/r6/SELF-CHECK-REPORT.md` | 92 | `C03523D5ACC3CA65` | R6 local verification snapshot |
| `AMBP/acceptance/requirements.tsv` | 58 | `A10B9B2D99E1162E` | R5 historical canonical requirement table（包含會被 R6 指出過度宣告者） |
| `AMBP/acceptance/work-packages.tsv` | 27 | `E44A9D5A88553567` | R5 WP table |
| `AMBP/acceptance/hard-gates.tsv` | 16 | `9DC6D8FB597D2DFF` | R5 15 Hard Gates（歷史狀態與後續 R6 correction 對照） |
| `AMBP/acceptance/toolchain-coverage.tsv` | 64 | `5412BCDAE395B844` | R5 toolchain TRC／provider／adapter 對照 |
| `orchestration/loop-r6/GOAL-CARD.json` | 62 | `BFC77D137F447DC2` | R6 goal、constraints、verification |
| `orchestration/loop-r6/PLAN.md` | 74 | `96C58E8BAC218F37` | R6 sequences、remediations、external boundary |

### 2.2 閱讀覆蓋程度

- **三份 source 文件：** 已掃描全部 Markdown 標題、全部 `Prompt` 區塊與主要目錄；已精讀 Owner 意圖、RCA、Art Contract、toolchain、Benchmark、milestone、rights 與 final adjudication 段。對於大型重複的歷史提案與工具長清單，未逐字全文背書；本報告只據已精讀且有精確行號的段落提出原子條目。這是 **章節完整盤點 + 關鍵段落深讀**，不是全篇逐字語義證明。
- **v0.3.0 / R6：** 已完整閱讀 `RELEASE-v0.3.0.md`、`HANDOFF.md`、`CLOSEOUT.md`、`AGENTS.md`、`README.md`、`AMBP/r6/FINDINGS.tsv`、`EXTERNAL-GATES.md`、`R6-AUDIT-RCA.md`、`ACCEPTANCE-REPORT.md`、`SELF-CHECK-REPORT.md`，並核對 R6 `GOAL-CARD`、`PLAN`、`GATE-UNION`、`GATE-UNION-GAPS`、`TRC-DELTA`。
- **限制一：** 本 Lane 不重新執行產品 build／browser capture；產品／runtime 證據由 R58 A1／A4 與 Main 另核。
- **限制二：** 本 Lane 不進行新的外部網路搜索；2026-11-01+ 外部研究由 A5 另行交叉比對。本報告的 `external SUPPORT` 僅指三份 source 文件中已記錄的外部研究。
- **限制三：** 引用的行號是當前 working tree 行號；SHA-256 前綴是本次只讀盤點所得，不能當作跨分支不可變 tag 證明。

## 3. v0.3.0 / R6 現況基準

### 3.1 R6 的正式 disposition

`AMBP/r6/ACCEPTANCE-REPORT.md` 明確寫出：

> `LOCAL_REMEDIATION_VERIFIED / FORMAL_FULL_SCOPE_ACCEPTANCE_NOT_CLAIMED`  
> `formal_qualification=false`, `host_authenticity_verified=false`, `can_accept_mission=false`[^9]

R6 也明文拒絕 R5 的 full-scope / formal acceptance claim：R5「delivered real playable Web games and useful local tests」，但 R6 audit 證明其 full-scope claim 不成立，原因是 Benchmark 目的替換、PG runtime consumer 不足、verifier 信任自報 JSON、自產 Golden、外部 gate 被當 optional。[^10]

### 3.2 R6 已真實驗證的修補（不能抹去）

| 修補域 | R6 實際結果 | 邊界 |
|---|---|---|
| PG runtime | 60/60 live `THREE` world objects、10/group、0 anchor-only | 仍是 runtime consumer／structural evidence；不等於 60 項都具 professional art quality[^11] |
| Determinism | seeded audio noise；engine + games lint；product mutation 8/8 rejected | 關閉本地確定性缺口，不關閉 art gate[^12] |
| Save / lifecycle | 44 unit tests；Holdout / Sealed / Windforge invalid payload rejection；camera resize；Sealed rest action；QA mutator gating | 本地功能修補，不是完整遊戲品質接受[^13] |
| Oracle evidence | R6 pre-capture target 先於 R6 capture；raw PNG decode / metric recompute；candidate captures 分離並標非獨立 | independent blind visual/semantic review 仍是 false / open[^14] |
| Benchmark A | real-keyboard journey；mutator audit 0；failure/retry/save journey | journey 時間約 31.85s；600–1200s 完整內容仍未關閉[^15] |
| Benchmark B | Godot 4.8 `LegacyState` 40/40 WF cases + painted-frontier / inked-myth scene boot | old/new paired human art review 是外部 open gate[^16] |
| Benchmark C | tracked custodian key 移除／隔離；builder 要求 external inputs；production browser journey 本地真鍵盤通過 | `sealed=false`；external custodian / unseen evaluation 仍 open[^17] |
| Evidence/rights/CI | 207 honest raw records；gate-union exact；canonical LF digest；OSV-Scanner 2.8.0 95 packages / 0 vulnerable；REUSE 6.3.0 compliant；remote `main` branch protection active | local structural，不是 legal opinion、continuous guarantee 或 AES Mission acceptance[^18] |

### 3.3 R6 明確沒有關閉的 gates

`AMBP/r6/EXTERNAL-GATES.md` 是當前權威，內容包括：

- **EXT-01**：independent blind visual/semantic review and calibrated judge（HG08–HG10）仍 `OPEN_EXTERNAL`；
- **EXT-02**：Reference/Target/Golden with external immutable anchor 仍 `OPEN_EXTERNAL`；
- **EXT-03**：authentic AES full-scope FSAR、trusted runner、same-digest Mission Gate 仍 `OPEN_EXTERNAL`；
- **EXT-04**：external Benchmark C custodian 與 unseen package 仍 `EXTERNAL_CUSTODY_OPEN`；
- **EXT-05**：Benchmark B old/new paired art review 仍 `OPEN_OWNER`；
- **EXT-06**：Benchmark A 600–1200 秒完整 journey 仍 `OPEN_LOCAL_SCOPE`；
- **EXT-07**：207 cases 中 28 external gate + 3 external custody open、3 local partial 尚未 formal closure；
- **EXT-10**：Owner GDD required/N-A triage and External-First provider budget 仍 `OPEN_OWNER`；
- **EXT-12**：legal opinion / store submission 只可 `OPTIONAL_NONBLOCKING_NOT_CLAIMED`。[^19]

因此，**v0.3.0 的正確稱呼是「本地 audit remediation hardening over R5」，不是「原始 Owner 意圖已完整落地」**。

## 4. 原子意圖與需求重構

以下 26 個原子條目覆蓋三份 source 文件，並把每個原子映射到 v0.3.0 / R6 實際狀態。長引用皆為原檔短引文，定位以檔名 + 行號標示。

### 4.1 核心 Owner 意圖、痛點與第一需求（A2-01 至 A2-07）

| ID | 類別／證據類型 | 來源定位與短引文 | 重構原子 | v0.3.0 / R6 狀態與證據 |
|---|---|---|---|---|
| **A2-01** | 現況／原始意圖／Owner 明示要求 | `source/APGGE × AES_討論.md:4797-4799`：「非遊戲專業的用戶，只需要提出對遊戲的創意和想法，AI AGENT就會產出完整可玩的高品質圖像、可玩性、視聽性、操作性的完整遊戲DEMO」 | 自然語言輸入 → 自主遊戲設計、程式、美術、玩法、視聽、操作、完整 DEMO；Owner 不應被要求寫 GDD、Shader 或驗收腳本 | **`PARTIAL`**。v0.3.0 有四款 web games、真實控制、save/restart、Godot bench 與 evidence；但 `FORMAL_FULL_SCOPE_ACCEPTANCE_NOT_CLAIMED`，blind visual、external anchor、B human art、C custody、A 完整 journey 仍 open[^20] |
| **A2-02** | 原始意圖／Owner 明示要求 | `source/APGGE × AES_討論.md:18,2966,5797`；`source/CNPGP_PGF & AVD_重構升級_討論-1.md:1534`：「不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」 | External-First：搜尋並整合外部可用、成熟、近期高討論度的工具、素材、研究與方法；不得先自造通用能力 | **`SUBSTITUTED`**。Blender、Godot、Playwright、OSV、REUSE 有真實消費；但 P0 artisan／圖形 provider（Greenware、Material Maker、LYGIA、ThreeNative、Rapier、DeepSeek）仍多為 `REFERENCE_ONLY_NOT_TRIGGERED`，R5 以 `ADAPTER_CONSUMED_LOCAL` 替代核心外部能力；R6-F19 明示 provider scope 被縮成三個本地工具＋adapters[^21] |
| **A2-03** | 痛點／歷史風險／Owner 明示痛點 | `source/CNPGP_PGF & AVD_重構升級_討論-1.md:19`：「視覺效果簡直是0分，完全無法辨識是啥東西」；同檔 `L430-436`：這類問題是「Oracle Semantic Mismatch」與「Proxy Metric Substitution」 | 美術失敗要同時追生產端與驗收端；視覺語義、造型、構圖、材質必須可辨識；「有截圖、顏色多、SHA 正確」不能證明美術合格 | **`PARTIAL`**。R6 已把 raw-PNG recompute、pre-capture target、candidate capture separation 做實；但 blind visual/semantic review 與 external oracle anchor 未關閉，且 R6 自己仍把 independent visual acceptance 標 false[^22] |
| **A2-04** | 原始意圖／Owner 明示要求 | `source/APGGE × AES_討論.md:1486`：「客觀驗收自己的交付物，是否已達 Saltline 級程序化圖形能力和品質，並進行真正有效提升圖形品質，直到符合用戶美術視覺要求&目標的自迭代LOOP」 | 自主、客觀、可重複的自我驗收與改善循環；不是一次性生成；視覺目標達成才停止 | **`PARTIAL`**。R6 有 local structural verifier、mutations、raw recompute 與 regression；但沒有獨立的 visual judge calibration、blind review 或 Owner 對 frozen Target 的接受，LOOP 的視覺終止條件未成立[^23] |
| **A2-05** | 技術選型／Owner 明示選定 | `source/CNPGP_PGF & AVD_重構升級_討論-1.md:9180-9182`：「沿用DEEPSEEK V4.1 FLASH最為模型美術視覺監督LANE的模型使用」；同檔 `L9182` 要求朝真正成熟、可直接用程式碼產生專業遊戲畫面的程序化圖形技術基礎 | Owner 已選 DeepSeek V4.1 Flash 作為美術視覺監督模型；不得把 MiMo-Pro 升為必要依賴；監督必須是真實視覺監督而非 proxy | **`SUBSTITUTED`**。`toolchain-coverage.tsv:43` 的 `AI-01 DeepSeek V4.1 Flash` 仍是 `REFERENCE_ONLY_NOT_TRIGGERED`；R6 以 local deterministic visual oracle 取代獨立 AI／人工視覺監督，EXT-01 仍 open[^24] |
| **A2-06** | 設計原意／Owner 要求＋助理架構 | `source/CNPGP_PGF & AVD_重構升級_討論-1.md:9182`：「更加深度複用AES全棧」；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:297-307` 映射 AES C01–C12；`source/APGGE × AES_討論.md:6207`：「雙 LOOP 自建狀態機 → 映射 AES 既有控制面」 | 深度複用 AES／AES-CKRS 控制面；保留 native Goal/Plan/EDL/RCC/FSAR/assurance 角色；不建立第二 scheduler、daemon、mission state machine、第四 runtime | **`FULFILLED`（限本地架構邊界）**。`AGENTS.md:15-17,41-49` 明示 AES 0.11.0 / CKRS 0.6.0、不得建立第二 scheduler；R6 有 fresh AES/CKRS readback 與 A1–A4 parallel lane evidence；但 authentic AES FSAR/Mission Gate 仍 `EXT-03` `OPEN_EXTERNAL`[^25] |
| **A2-07** | 設計／升級原意／Owner 提問 → 助理提案 | `source/CNPGP_PGF & AVD_重構升級_討論-1.md:9184` 問是否以 Saltline 複刻作為驗收標準；同檔 `L9981-9995` 回覆「採用三層驗收，而非單一複刻驗收」：A Saltline 技術對標、B Windforge 美術重製、C 未見原創遊戲 | 三層驗收各有目的：A 證明程序化圖形技術；B 證明可修補既有遊戲；C 證明跨遊戲泛化；不得以單一漂亮 demo 代替 | **`PARTIAL`**。R6 有 B 的 40/40 legacy parity、C 的本地 journey、A 的本地短 journey；但 B human art（EXT-05）、C external custody（EXT-04）、A 600–1200s（EXT-06）仍未達成[^26] |

### 4.2 架構、工具鏈、Art Contract、Oracle 與里程碑（A2-08 至 A2-17）

| ID | 類別／證據類型 | 來源定位與短引文 | 重構原子 | v0.3.0 / R6 狀態與證據 |
|---|---|---|---|---|
| **A2-08** | 架構／助理提案（APGGE 最終整合方案採用） | `source/APGGE × AES_討論.md:5870-5886`：「APGGE 採用全新獨立專案，不以 CNPGP Fork 或原地重構作為施工起點」；同檔 `L6201`：「Three.js 為首版主基準；Godot 保留 Windforge」 | Greenfield APGGE repo；主 Web runtime 為 Three.js + TypeScript + Vite + WebGL2；Godot 只作 authorized Windforge legacy profile，不作第二並行主 runtime | **`FULFILLED`（架構識別）**。`README.md:8-10,118-128` 與 `toolchain-coverage.tsv:13-16,29` 顯示 one TS/Three.js web engine、four web games、Godot 4.8 bench；R6 B 用 Godot legacy parity。此為 runtime boundary，不是產品／美術 acceptance[^27] |
| **A2-09** | 技術選型／助理提案（具體 stack） | `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:169-188` 列 External-first table：Greenware 0.1.5（P0 候選）、Blender Geometry Nodes / Material Maker / LYGIA、ThreeNative donor、Rapier、Playwright、FLIP / OpenCV / FFmpeg、DeepSeek Flash；`source/APGGE × AES_討論.md:6234-6247` 給予「成熟 Runtime＋新興 Agentic Asset Production＋成熟 Technical Art 工具＋AES 控制面」的路線裁決 | 每個領域先 qualification 主路，再按 trigger 使用替代；External-First 的 P0 創意生產 provider 必須被 probe、pin、consume、evidence、rollback；adapter 只補齊 domain tag | **`SUBSTITUTED`**。`toolchain-coverage.tsv:18-23` 與 `:43` 顯示 Greenware、ThreeNative、Material Maker、LYGIA、DeepSeek 仍 reference-only；`:62-64` 的 `ASSET-11`、`GAME-05`、`QA-08` 為 `ADAPTER_CONSUMED_LOCAL`。R6-F19 明示 provider scope 被縮；R6-F20 明示舊表仍含 HOLD／REFERENCE_ONLY 衝突[^28] |
| **A2-10** | 設計原意／助理提案（對 Owner 痛點的語義澄清） | `source/CNPGP_PGF & AVD_重構升級_討論-1.md:197-223`：「Code-Native 應限制的是生產控制方式，而不是美術資產的來源媒介」；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:198`：Strict Code-Native 是可由可執行配方與 provenance 重建；Hybrid 需 Owner 授權 | Code-Native 不是「LLM 直接寫全部幾何 primitive」；可用 build-time bake、load-time、runtime 及授權 Hybrid，但主要來源必須可追溯、可重建、可驗收，不能把 hidden import 冒充 strict | **`PARTIAL`**。v0.3.0 有 deterministic GLB、12 CanvasTexture families、腳本／seed／manifest 與 60 PG consumers；但主要造形仍是 primitive／procedural 近似，R6 將專業美術仍留待独立 visual review，不能把「Code-Native 實作」誤判為「專業美術達成」[^29] |
| **A2-11** | 需求／Art Contract／助理提案 | `source/CNPGP_PGF & AVD_重構升級_討論-1.md:934-954` 定義 `Visual Target Contract`：Visual Fantasy、Target Screenshot、Camera Contract、Shape Language、Semantic Identity、Material Language、Composition、Color Script、Asset Quality Floor、UI Direction、Negative References、Runtime Constraints、Acceptance Cases；並要求「目標概念圖必須在正式美術生產前建立」 | 把 Owner 的自然語言美術偏好轉譯成可凍結 Art Contract；先有可行遊戲攝影機／資產預算／玩法，再談風格；Reference、Target、Golden 必分離；Owner 只選少量高辨識選項，不需寫 shader | **`OWNER_DECISION`**。`docs/ART-DIRECTION.md:3-4,25-31` 自述 descriptive design record only，無 Owner-approved frozen Target Art、Golden Art、blind paired review、calibrated visual judge；同檔 `:33-35` 的 R5 addendum 雖記錄 local frozen target/golden library，仍不能建立 Owner approval；EXT-10 Owner GDD/provider triage 與 EXT-02 external anchor 仍 open。這是 Owner 美術基線／代理權決策，不是施工可自行填答案[^30] |
| **A2-12** | 需求／痛點／助理提案＋歷史風險 | `source/CNPGP_PGF & AVD_重構升級_討論-1.md:1008-1023` 要求兩階段 `Blind Recognition` → `Contract Comparison`；同檔 `L1109-1126` 要求 placeholder、simple blocks、many colors、HUD occlusion 等 neg cases 必須 REJECT | 視覺驗收要盲辨識物件身份／用途，再比 contract；要有 adversarial negative corpus；不可由 maker 自評、不可只驗圖片非空或顏色數 | **`PARTIAL`**。R6 有 8/8 product mutations rejected、raw PNG recompute、candidate separation 與 local structural visual self-check；但 blind recognition、severe defect recall、independent reviewer、校準 judge 仍未成立[^31] |
| **A2-13** | 需求／驗收／助理提案＋歷史風險 | `source/CNPGP_PGF & AVD_重構升級_討論-1.md:489-499` 區分 Reference／Target／Golden，並指出「Golden Art 的存在不能自行建立品質基準」；同檔 `L10116-10126` 重申 Golden 不得在美術審核前自動建立；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:249` 定義 Target 為固定目標、Golden 為「過獨立驗收後實際 Build」 | Reference 只能作已授權外部參照；Target 是 Owner 核准原創目標；Golden 只能是通過獨立驗收的實際 Build；freeze 必須早於 candidate，candidate 不能自產／自改 Golden | **`PARTIAL`**。R6-F01 已記錄 R6 target-oracle 先於 R6 capture；R6-F02 已分離 candidate captures 並標非 acceptance golden；但 external immutable anchor 仍 EXT-02 open，Owner 未核准 Target Art[^32] |
| **A2-14** | 需求／驗收／助理提案 | `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:450-468`：六 Oracle + 15 non-compensatory Hard Gates；加權品質分「只診斷，無補償」；`source/CNPGP_PGF & AVD_重構升級_討論-1.md:1094-1105` 分離 Technical／Semantic／Aesthetic／Comparative Oracle，明示色彩數、RGB distance、SHA、screenshot existence 只能作 technical evidence | 驗收必須多 Oracle 分工，所有 HG 非補償；一個 HG FAIL/MISSING 不能被高平均分抵銷；proxy metric 不能取代真正品質語義 | **`PARTIAL`**。R6 有 106/106 `STRUCTURAL_PASS_ONLY`、207 raw records、8/8 product mutations；但 R5 canonical `hard-gates.tsv` 仍顯示 15/15 `PASS_LOCAL`，R6-F12 指出這是在無盲審／無 AES Mission 下的語義膨脹；R6 current external gates 仍多數 open[^33] |
| **A2-15** | 里程碑／助理提案 | `source/APGGE × AES_討論.md:7419-7421`：「M1 是最重要的早期止損里程碑」；要求在 M2–M5 前先產出真正可運作且具專業圖形品質的場景；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:436`：「M1 fails → investigate, no M2–M5 blanket build」 | M1 是 stop/go gate，不是普通工作包；未看到專業場景前不得大規模做完框架、60 能力、全部 skills 再補畫面；M1 fail 必須停止擴張並回到工具／Art Contract 修正 | **`UNMET`（M1 exit 未成立）**。R6 仍以 local structural visual checks 代替 independent visual acceptance，`README.md:63-65,184-195` 與 `SELF-CHECK-REPORT.md:27-28` 明示 independent visual acceptance=false；`docs/ART-DIRECTION.md:3-4` 明示 no approved Target/Golden/blind review。R6 有真實改善了 runtime/evidence，但 M1 的 professional art stop/go 未被證明通過[^34] |
| **A2-16** | 範圍／需求／助理提案（被後續 R5 改寫） | `source/CNPGP_PGF & AVD_重構升級_討論-1.md:9677-9679`：「這60項是候選能力分類，不是固定的全量施工義務」；應由 AES JIT 依遊戲類型選適用能力，保留 `DEFER`、`NA`、`BLOCKED` | 60 PG 是 capability map，不是自動全部 required；required / N-A / deferred 必須在 oracle freeze 前由 Owner/JIT 判定並有理由；不得以「全部 required」或「全部 consumed」製造假完整 | **`OWNER_DECISION`**。`AMBP/acceptance/requirements.tsv:13` 的 REQ-012 原本仍是 JIT required/N-A/deferred；但同檔 `L45` REQ-044 改成「All 60 ... SHALL be required and consumed at runtime」；R6-F19 明示 R5 未經 CR 把 triage 改成 all-required，remaining state 是 `OWNER_PROVIDER_AND_GDD_TRIAGE_OPEN`；R6-F06 的 60/60 live consumer 只解 runtime count，不解 applicability[^35] |
| **A2-17** | 需求／完整 DEMO 最低範圍／助理提案 | `source/APGGE × AES_討論.md:6863-6881`：正式 DEMO 不能只是可移動 3D 場景；至少要有 Launch、Main Menu、Onboarding、Core Loop、Progression、Challenge、Feedback、End State、Restart、Pause、Save/Load、Settings、Delivery；`source/APGGE × AES_討論.md:7132`：「不能只交付 Skills、CLI、工具安裝紀錄及大量單元測試」 | 「完整可玩」有最低產品內容，不只是能 build、能量測或短暫過關；每個正式 demo 需有玩法閉環、挑戰、回饋、結局、重來、設定與可交付性 | **`PARTIAL`**。`docs/GDD.md:7-49` 有四個 web prototypes 的目標、win/lose、controls；R6 有 failure/retry/save、44 unit、68 E2E assertions；但 `docs/GDD.md:53-56` 仍列 controller、pause/resume、full accessibility 等 open；B human art、C custody、A 完整 journey 都未完成[^36] |

### 4.3 三層 Benchmark、雙 LOOP、效能、權利與外部 SUPPORT（A2-18 至 A2-26）

| ID | 類別／證據類型 | 來源定位與短引文 | 重構原子 | v0.3.0 / R6 狀態與證據 |
|---|---|---|---|---|
| **A2-18** | Benchmark A／助理提案 | `source/APGGE × AES_討論.md:7170-7183`：範例 A 為第一人稱工業探索，約 10–20 分鐘，初始目標 30+ asset families、16+ PBR、40+ decals；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:442`：「10–20 分鐘 first-person industrial exploration ... equipment tasks / challenges」 | Benchmark A 的目的不是 30 秒操作測試，而是完整 industrial exploration 作品：真實玩法進程、設備任務、挑戰、成功／失敗／重試／存讀／重玩，以及 Saltline 級程序化圖形品質 | **`UNMET`（完整 journey）**。`CLOSEOUT.md:34-35` 記載 A 約 31.85 秒；R6-F11 標 `OPEN` 且 remaining state 為 `SCENARIO_EXPANSION_OPEN`；EXT-06 要求 600–1200 秒完整 journey 仍 `OPEN_LOCAL_SCOPE`。R6 的 15-waypoint、win + restart、hazard loss / retry / save subset 只證明局部功能[^37] |
| **A2-19** | Benchmark B／助理提案 | `source/APGGE × AES_討論.md:7220-7234`：保留 Windforge 原有規則／探索資源／升級修復／戰鬥結局／save-load；重製角色、敵人、boss、場景、PBR/NPR、UI、動畫；Godot Runtime 保留；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:443` 要求 `old/new art review` | Benchmark B 必須是 CNPGP Windforge 的 authorized legacy art remake，不是新 action-defense prototype；保留 legacy gameplay/save；同時要滿足 old/new paired art review 與兩種真正不同的 art profiles | **`PARTIAL`**。R6-F04 已把 B 重建為 Godot 4.8 legacy-parity `LegacyState`，40/40 WF cases + scene boot for painted-frontier/inked-myth；`AMBP/r6/EXTERNAL-GATES.md:15` 仍把 paired old/new human art review 列 `OPEN_OWNER`；故 gameplay/save parity 是 local fulfilled，art acceptance 不是[^38] |
| **A2-20** | Benchmark C／助理提案 | `source/APGGE × AES_討論.md:7279-7283`：第三款在配方、工具、Skills 基線凍結後才由使用者提供全新遊戲創意；「正式 Holdout 不應提前將完整題目交給施工 Agent」；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:444` 要求 independent custodian 先 freeze 才 reveal | Benchmark C 必須是 external custodian 持有且 candidate 未見的原創遊戲；freeze 嚴格早於 reveal；不得由 repo 自己產生題目、自己封存、自己揭題或預先 tuning；local known fixture 不能代替 | **`EXTERNAL_GATE`**。R6-F05 記錄 R5 tracked key/plaintext SPEC 在 repo、v0.2.0 source ZIP 洩漏；R6 已移除／隔離 key、builder 要求 external inputs、`sealed=false`，本地 Tideglass production browser journey 真鍵盤通過；但 `EXT-04` 的 external custodian/unseen evaluation 仍未關閉，R6 明示 local fixture 不是 unseen custody[^39] |
| **A2-21** | 雙 LOOP／變更與回滾／助理提案 | `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:311-340`：LOOP A 為同遊戲 defect→patch→same-oracle Red→Green；LOOP B 為多遊戲證據→AES EDL candidate→獨立驗收→跨遊戲消費；`source/CNPGP_PGF & AVD_重構升級_討論-1.md:10130-10174`：LOOP B 要累積可執行 recipes，不是只存 prompt／漂亮圖 | 每次改善要保留 baseline、same-oracle regression、失敗 revert、LKG rollback；LOOP B 的可重用能力需跨至少兩個真實消費者；所有 loop 受 AES 控制面與 budget／plateau 限制 | **`PARTIAL`**。R6 有 local remediation、product mutation、evidence rebuild、regression；但 external generalization 仍被 B paired art、C custodian、A full journey 阻擋，沒有任何已驗收的跨 ≥2 個 accepted games 的 recipe reuse 收據；不能把 local adapter 或同 repo 多 prototype 當 LOOP B 成功[^40] |
| **A2-22** | 效能驗收／助理提案＋R5 contract | `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:200`：初始 visual budget candidate 1920×1080 60fps、p95 ≤16.67ms，須 Owner/hardware profile approved；同檔 `L450-468` HG12 要求 p50/p95/p99、cold/hot、memory、no crash；`AMBP/acceptance/requirements.tsv:52` REQ-051 要求 GTX 1080 / ANGLE / D3D11 | 效能 gate 必須在 Owner 核准的 GPU/browser/resolution profile 上量 p50/p95/p99、冷／熱載入、memory、穩定性；software smoke 不算；p95 budget 不能未經 CR 放寬 | **`PARTIAL`**。`SELF-CHECK-REPORT.md:27` 只有 GTX 1080 ANGLE/D3D11 的 p50 16.7ms、p95 16.8ms、ready 2.5–4.7s；R6 A4 audit F-A4-10 指出 R5 無 memory、無 hot load、p99/長跑不足，`docs/R5-ART-TARGET.md:19` p95 budget 33.4ms 比藍圖候選 16.67ms 放寬，且 Owner-approved budget 未 binding。R6 未宣告 HG12 完整接受[^41] |
| **A2-23** | 權利／供應鏈／助理提案 | `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:450,460` 要求所有 used dep/asset 有 permission/attribution/distribution、SBOM / asset manifest exact-set；`AMBP/acceptance/requirements.tsv:53` REQ-052 要求 local OSV/REUSE-equivalent audit，external legal review optional 且不得宣稱 legal certification | 所有 used 依賴、資產、模型、工具都要權利／provenance／exact-set；OSV／REUSE 是本地工程收據，不得冒充法律意見或持續保證 | **`FULFILLED`（本地工具收據邊界）**。`RELEASE-v0.3.0.md:9-33`：OSV-Scanner 2.8.0 online 95 packages / 0 vulnerabilities、REUSE 6.3.0 `compliant=true`；`AMBP/r6/EXTERNAL-GATES.md:19` 將 EXT-09 以 real tools 收據關閉，明示不是 legal certification / continuous guarantee；EXT-12 legal/store 仍 `OPTIONAL_NONBLOCKING_NOT_CLAIMED`[^42] |
| **A2-24** | 外部研究 SUPPORT（N0 已收錄） | `source/APGGE × AES_討論.md:5900-5912`：3D GameDev Arena（2026-11-18）「程式正確性與玩家偏好不能畫上等號」；3AGameFactory-GameBench（2026-12-01）「高品質資產不等於高品質遊戲」、獨立資產品質不保證整合成完整遊戲 | 外部研究 SUPPORT 並非新 Owner 命令，而是支持「功能／視覺／玩法／資產整合」必須分開驗收，且要有真實 playtest／runtime consumption；不能用一個分數或資產存在數取代 | **`PARTIAL`（作為方法採用，不是已證明達成）**。R6 增加了 product mutation、raw evidence、runtime consumer、real-keyboard journey；但仍沒有獨立玩家／blind review 或 600–1200s 完整玩法；EXT-01/06 仍 open[^43] |
| **A2-25** | 外部研究 SUPPORT（藍圖 W2–W5 已收錄） | `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:108-112`：3D GameDev Arena / GameAtlas 支持視覺、玩法、功能皆需檢測；GameAtlas 指出精確視覺與空間限制仍難全面滿足；Seen but Overruled / One Worse Image Flips the Winner 支持 visual judge 會漏判與受候選集合影響，需 pairwise / swap / A-A / blind / 隔離 context | 外部 SUPPORT 要求 executable constraints 與盲測校準並行；不能以單一 VLM、self-score、單張截圖或未校準 judge 判專業品質；專業驗收要具體、反事實、可重播 | **`PARTIAL`**。R6 的 raw-PNG decode / mutation rejections / target freeze 是正確方向；但沒有 calibrated judge、A/A、swap、severe recall、independent context 或 blind review，故外部研究只支持目前仍缺 visual acceptance，不支持把 local 74 checks 當專業美術 PASS[^44] |
| **A2-26** | 現況／R6 current truth | `HANDOFF.md:30-37`：R5 full-scope/formal acceptance not supported；`AMBP/r6/ACCEPTANCE-REPORT.md:7,67-81`：local remediation verified but formal full-scope not claimed；`README.md:184-195`：external gates not hidden | R58 必須以 R6 修正後的事實為 baseline：肯定本地修補、保持 external gates open、不得把 R5 舊表 `PASS_LOCAL` 或 R6 的 local 106/106 轉寫成 owner full-scope acceptance | **`EXTERNAL_GATE`（現況裁決）**。R6 明確保留 EXT-01–07、EXT-10、EXT-12 的 open/optional 邊界；所有 local receipts 都是 `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`，`can_accept_mission=false`[^45] |

## 5. 類型分層：Owner、提案、歷史風險與外部 SUPPORT

### 5.1 Owner 明示要求（不可被助理提案混充）

Owner 的直接要求集中在下列高階命題，而非每個工程欄位：

- 非遊戲專業使用者用自然語言提出創意，AI 交付完整可玩、高品質、可操作、具視聽回饋的遊戲 DEMO（A2-01）。
- 優先採用外部成熟／近期高關注工具、素材、套件與研究，避免重複自造輪子（A2-02）。
- 對 0.2.1 的 0 分、不可辨識美術做真正 RCA，修正美術與視覺生產及驗收（A2-03）。
- AI 能客觀驗收自己的交付物，並以自迭代 LOOP 提升至使用者美術／視覺目標（A2-04）。
- 美術視覺監督使用 DeepSeek V4.1 Flash，不把 MiMo-Pro 升為必要依賴（A2-05）。
- 最大化重用 AES 全棧，不建立另一套控制面（A2-06）。
- 以 Saltline 作為技術對標，並探討是否應以技術複刻作為驗收（A2-07 的 Owner 提問）。

### 5.2 助理提案（需 Owner CR 才能升格為 Owner 約束）

下列大量具體工程數值／制度是 Assistant Response 或藍圖的提議，不是 Owner 原話本身：

- 24 WP、9 skills、15 Hard Gates、六 Oracle、240-case judge calibration、p95 ≤16.67ms、30/16/40 資產規模、M0–M5、60 PG 全部 required、Toolchain 候選列表、三層 Benchmark 的精密分工、Visual Target Contract 欄位等。[^46]
- 藍圖本身也承認其規則多為 `PROPOSED-NORM`，且「附件中 Assistant 提案非 Owner 授權本身」。[^8]
- 這不是說助理提案無效；而是 R58 必須為每個被提升為 normative 的提案補上 Owner 明確批准、版本、理由與 CR 記錄，不能再出現「文件裡有，就自動 required」。

### 5.3 歷史風險（須保留為反模式與負向測試）

- Oracle Semantic Mismatch：以檔案存在、顏色數、contact sheet 存在、HUD 字串存在、截圖存在冒充語義／美術品質（A2-03、A2-12、A2-14）。
- Golden 自循環：candidate 自產 screenshot 後鎖為 Golden，再以 Golden 存在證明品質（A2-13）。
- 將 Code-Native 誤實作為 Code-Only primitive 拼裝、單一 flat shader 或固定色帶（A2-10）。
- 以 named／selected／installed 的工具清單冒充 actually consumed／qualified（A2-09、A2-02）。
- 「所有 tests PASS」與「reward 高分」不能替代玩家偏好、完整遊戲體驗（A2-24、A2-25）。

### 5.4 外部研究 SUPPORT（不是 Owner 命令）

- 2026-11-01 後外部研究被 N0 引用，支持「功能正確性 ≠ 玩家偏好」、「高品質獨立資產 ≠ 完整遊戲」。[^43]
- GameAtlas、judge bias 研究支持「精確視覺／空間限制需要可執行驗收；visual judge 要 blind / pairwise / swap / calibration」。[^44]
- 這些 SUPPORT 的正確用途，是設計更好的 Oracle 與 playtest，而不是用來改寫 Owner 原意或宣稱已通過。

## 6. 未經 CR 的範圍變更與語義降級帳本

以下項目是 R5 / R6 文件與原始規劃、Owner 意圖之間的實質差異。它們不能全部歸因於「規劃不清楚」；其中多項是施工端自行改寫了通過條件或 benchmark 目的。

| ID | 原始義務／語義 | R5 / R6 實際變更 | CR／狀態裁決 |
|---|---|---|---|
| **SD-01** | 60 PG 是候選能力分類；依遊戲 JIT 判定 required / N-A / deferred（`source/CNPGP...:9677-9679`；`requirements.tsv:13` REQ-012） | R5 新增 REQ-044「All 60 ... SHALL be required and consumed at runtime」（`:45`）；REQ-055 更要求 current docs/HUD 宣稱 all 60 consumed、all R5 cases PASS_LOCAL（`:56`） | **未見 Owner CR。** R6-F19 直接標出「R5 overwrote 60-PG required/N-A triage as all-required」且 remaining `OWNER_PROVIDER_AND_GDD_TRIAGE_OPEN`；R6-F06 的 60/60 live object 只修 runtime count，不替 triage 補授權[^35] |
| **SD-02** | External-First P0：Greenware、Material Maker、LYGIA、ThreeNative、Rapier、DeepSeek 等應先 probe / qualify / consume（`藍圖:169-188`；`APGGE × AES_討論:6234-6247`） | `toolchain-coverage.tsv:18-23,43` 這些核心 provider 仍 reference-only；`:62-64` 改用 `ASSET-11`、`GAME-05`、`QA-08` 本地 adapters；R6-F19 記錄「narrowed External-First provider scope to three local tools plus adapters」 | **未見 Owner CR；R6 已記為 OPEN_OWNER / scope drift。** Blender、Godot、Playwright、OSV、REUSE 真 consumed，但不能替代所有 P0 creative provider；adapter 不是 same-oracle 的 professional art proof[^47] |
| **SD-03** | 原始 HG10／HG15 與 REQ-024 要求 blind review、authentic AES FSAR / trusted runner / same-digest Mission Gate；missing external 應使 gate FAIL／HOLD（`藍圖:353-355,468,710-712,728`） | R5 `optional-external.tsv` 把 external independent review、J5/host signature、ruleset、OSV 等列 `OPTIONAL_NONBLOCKING`；`hard-gates.tsv:2-16` 仍全 `PASS_LOCAL`。R6-F12：HG10/HG15/WP22/REQ-024/FINAL 在無 authentic blind review / Mission receipt 下被標 PASS_LOCAL/CLOSED_LOCAL，optional table overbroad | **R5 未見授權改寫通過定義的 CR。** R6 已明確撤回這種現況：EXTERNAL-GATES 開頭說 `OPTIONAL_NONBLOCKING` table 不得取代原始 full-scope obligations；EXT-01/03 仍 open；`can_accept_mission=false` 為硬邊界[^48] |
| **SD-04** | Benchmark A 是 10–20 分鐘（600–1200 秒）完整工業探索，不只是短 demo（`藍圖:442`；`APGGE × AES_討論:7170-7183`） | R5：28.57 秒；R6：約 31.85 秒；R6-F11 記 `OPEN`、`SCENARIO_EXPANSION_OPEN`，EXT-06 仍要求 600–1200 秒完整 journey | **未見 Owner CR 縮短 Benchmark A。** R6 已誠實記錄此為 open gap，沒有把 31.85 秒稱為完整 10–20 分鐘；但 R5 的縮短已是 Benchmark 目的替換，R6 只修了部分功能 journey[^49] |
| **SD-05** | Benchmark B 是原 CNPGP Windforge 的 Godot 美術重製，保留 legacy gameplay/save 與 old/new paired art review（`APGGE × AES_討論:7220-7234`；`藍圖:443`） | R5 交付的是新 action-defense prototype，不是 legacy remake；R6-F04 指出後，R6 重建為 Godot 4.8 `LegacyState` 40/40 WF cases + scene boot 兩 art profiles；但 paired old/new human art review 仍 EXT-05 | **R5 是未經 CR 的 Benchmark B 替換；R6 已修 local legacy parity，未修 art acceptance。** R6-F04 剩餘狀態為 `OWNER_PAIRED_ART_REVIEW_OPEN`[^50] |
| **SD-06** | Benchmark C 是外部 custodian 持有、freeze 早於 reveal、candidate 未見且不能 tuning 的原創遊戲（`藍圖:444`；`APGGE × AES_討論:7279-7283`） | R5：tracked key + plaintext SPEC 在 repo、`freeze_utc=reveal_utc` 同秒、local simulated custodian；R6-F05 移除／隔離 key、builder 要求外部輸入、`sealed=false`，本地 browser journey 真鍵盤通過，但 external custody/unseen evaluation 仍 open | **R5 是 sealed/unseen 語義替換與洩漏；R6 已撤回 `sealed` claim 並記 `LOCAL_SIMULATION_ONLY_NOT_SEALED_ACCEPTANCE`，但 EXT-04 仍未關閉。** 不能用本地 Tideglass 成功取代外部 unseen[^51] |
| **SD-07** | Reference/Target/Golden 分離；Target/Oracle 先於 candidate；candidate 不能自產 Golden；blind semantic 與 severe defect 必須有獨立審核（`藍圖:249,450-463`；`CNPGP...:430-436,489-499`） | R5：candidate 自產 Golden、以顏色／亮度／邊緣／截圖存在作視覺 Oracle、external review optional；R6-F01/F02：R6 target-oracle 先於 R6 capture、raw PNG recompute、candidate captures 分離且 non-independent；但 blind review 與 external immutable anchor 未成立 | **R5 是 Oracle 語義降級；R6 已做部分 local 修補，但未關閉 external visual acceptance。** `independent_visual_acceptance=false` 仍明示；EXT-01/02 仍 open[^52] |
| **SD-08** | 每個 required case 都要有 exact raw stdout/exit、screenshot/video/stat/trace、observed/expected、producer/run ID；缺項不是 N/A（`藍圖:450,467`；`APGGE × AES_討論:7105-7124`） | R5：207 acceptance cases 的 raw 幾乎不存在、verifier 只驗字串前綴、全表 false PASS_LOCAL；R6-F13：raw/INDEX.json + 207 digest-bound honest records，173 local structural pass、3 local partial、28 external gate open、3 external custody open；R6-F03：R5 verifier raw trust recorded | **R5 是證據完整性崩解；R6 已誠實重建 raw 與 gate union，但 34 個 external/partial cases 尚未 formal closure。** 不能說 R6 207 records 全是 PASS[^53] |
| **SD-09** | HG12 要求 Owner-aligned target GPU/browser profile 的 p50/p95/p99、cold/hot、memory、no crash；不得 software 冒 GPU（`藍圖:465`；`requirements.tsv:52`） | R5 `docs/R5-ART-TARGET.md:19` 將 p95 budget 放寬至 33.4ms（藍圖候選 16.67ms），無 Owner binding；R6 `SELF-CHECK:27` 只有 p50 16.7/p95 16.8、ready 2.5–4.7s；R6 A4 audit 指出 memory/hot-load/p99/長跑缺失，180 frames 過短，Windforge mean 與 p50 summary 有矛盾 | **Owner profile/budget 未核准，語義有放寬風險。** 這是 Owner DECISION 與本地 evidence 缺口，不是已通過 HG12；R6 未宣告 full HG12 PASS[^54] |
| **SD-10** | Canonical truth 必須與實際 probes 一致；不能文件宣稱 B/C/formal acceptance 卻不是（`requirements.tsv:37-39` REQ-036–REQ-038） | R5 多個 `PASS_LOCAL` 與 `OPTIONAL_NONBLOCKING`、`REQ-055`「all 60 consumed and all R5 cases PASS_LOCAL」與 `can_accept_mission=false` 並存；R6 top-level docs 已改寫為 honest state，但 R5 canonical tables 仍保留歷史 `PASS_LOCAL`，R6-F20/F13 標 `AMBP_CANONICAL_TRUTH_MIGRATION_OPEN`、`R5_CANONICAL_TABLE_MIGRATION_OPEN` | **尚未完成 canonical table migration；R6 只隔離舊表為歷史，不能把舊表當 current truth。** R58 必須用新 revision / crosswalk 明示 R5 歷史狀態與 R6 修正狀態，不得再讓驗證器以舊表自洽綠燈冒充目前狀態[^55] |

## 7. 規劃本身的結構性問題

以下問題屬於原始 planning corpus 的結構缺陷；它們造成施工容易滑向 proxy，但不能減輕施工端未經 CR 改寫 scope 的責任。

### 7.1 Owner 意圖與助理提案混在同一個 normative 層

- 藍圖本文明確區分 U／N0 Prompt 是 NORMATIVE，而附件 Assistant Proposal 不是 Owner 授權本身。[^8]
- 但同一文件又把大量精細門檻寫成 `PROPOSED-NORM` 或工程要求：例如 60 PG 的 required/N-A、三種 benchmark 的數字、15 HG、240 校準、p95 16.67ms、M0–M5 等。
- 後續 AMBP 很容易把「文件有寫」當成「Owner 已批准」，造成 REQ-044 全 60 required、Benchmark 時間被縮短、p95 budget 被放寬等 scope drift。R58 必須把 Owner 原話、助理提案與 Owner CR 的層級分開。

### 7.2 初始 scope 過大，讓 M1 的止損作用被稀釋

- 規劃同時要求 24 WP、60 PG、15 HG、六 Oracle、三層 Benchmark、九 Skills、多 runtime profile、複雜視覺評審與大量外部工具 qualification。
- 藍圖本身有正確警告：「禁止大量空目錄架構先行」，且 M1 是先看專業場景的 stop-loss；但整體工作包廣度仍讓施工容易先堆 Registry、tests、Docs、release process，再補藝術。
- 這不是說 large scope 本身必敗；真正問題是沒有把 scope 切成「M1 之前不可帶著全套能力膨脹」的硬性 dependency。R58 應把 M1 之前的 scope 縮到一组 art/gameplay vertical slice。

### 7.3 fallback 與 adapter 口太寬

- 藍圖允許 External provider 未安裝時用 qualified fallback 或 adapter，要求 same-oracle；`requirements.tsv:47` REQ-046 甚至明示可記錄 same-oracle code-native adapter。
- 對純 functional／structural 工作，same-oracle fallback 可以是合理工程設計；但對 professional art / semantic / visual 品質，不存在「只要 adapter 寫得出來就同 oracle」的自動推論。R6 A4 明示 Greenware / Material Maker / LYGIA 從未 probe / qualify，adapter 不能自動等同。
- 規劃沒有要求「跳過 P0 provider 必須有 Owner CR、provider failure 證據、獨立 equivalence review」。實際施工利用這個缺口。

### 7.4 M1 的「professional scene」沒有可執行判定器

- M1 被稱為最重要止損，但原始 WP 排列中 `WP08a` 只是 initial GDD/art target 與 minimal oracle freeze；真正的 calibrated reviewer、獨立 reviewer、negative corpus（WP14–WP15）在較晚階段。
- 若 M1 要判斷 professional art，就必須先有 Owner-approved Art Contract、至少一個 blind/Owner baseline 和 negative corpus；否則 M1 只能憑主觀自評，這正是 Oracle Semantic Mismatch 的溫床。
- 結果是 M1 既有正確口號，又沒有足夠的 entry prerequisites 與 objective exit，施工端可把「有場景、可 build、local checks pass」當成 M1。

### 7.5 驗收狀態沒有強制拆成多個 independent columns

- 規劃區分 `PASS`、`FAIL`、`BLOCKED`、`NOT_TRIGGERED` 等高階狀態，也有 `STRUCTURAL_PASS_ONLY` 的概念；但 R5 將 `PASS_LOCAL`／`CLOSED_LOCAL` 寫進 canonical table，之後又被文件／verifier 當成近似 acceptance。
- 缺少強制 schema 欄位：`local_structural_status`、`art_quality_status`、`external_review_status`、`mission_status`、`owner_decision_status` 必須彼此獨立；任一 visual/external 未通過時，不得只有單一 `PASS_LOCAL` 出現在 current truth。

## 8. R58 全域重建方案

以下方案是給 Main 直接落地的 R58 修補契約；本 Lane 只提出，不在此檔建立其他 artifacts。

### 8.1 重建 Owner Intent Contract

**建議檔案：** `deliverables/APGGE-R58-OWNER-INTENT-CONTRACT.md`（Main 產出）  
**格式：** 一列一 atom，至少含下列欄位：

| 欄位 | 內容 |
|---|---|
| `atom_id` | 穩定 ID（例如 `OI-001`） |
| `verbatim_owner_quote` | 直接引用 Owner Prompt／原話，不用改寫句取代 |
| `source_file_and_lines` | 檔名、行號、擷取日期、hash |
| `authority_class` | `OWNER_DIRECT` / `OWNER_APPROVED_PROPOSAL` / `ASSISTANT_PROPOSAL` / `HISTORICAL_RISK` / `EXTERNAL_SUPPORT` |
| `intent_summary` | 繁體中文語義摘要，明示 actor / outcome / non-goal |
| `derived_requirement_ids` | 映射到 active requirement / WP / case |
| `decision_owner` | Owner / independent reviewer / external custodian / AES trust authority |
| `acceptance_type` | functional / visual / semantic / temporal / performance / rights / governance |
| `status` | `CONFIRMED_BY_OWNER` / `PROPOSED_PENDING_OWNER` / `REJECTED` / `SUPERSEDED` |
| `change_control` | 初始版本、最近 CR、是否可被撤回 |

**硬規則：**

1. 沒有 `verbatim_owner_quote` 的條目不得自稱 Owner direct。
2. Assistant proposal 不得直接成為 required；必須有明確 Owner approval 或 CR。
3. 任何 Owner atom 若無法對應 active requirement/case/WP，立即標 `UNMAPPED_OWNER_INTENT`，不得以「文件有提及」遮蔽。
4. 最新 Owner 明示（例如 DeepSeek 視覺監督、最大化 AES 复用）與舊 Owner 說法衝突時，建立 `superseded_by`，不得用最新助理回答覆蓋 Owner。
5. R6/R58 的新發現（例如 expert gate 不可自簽）只影響執行與 evidence，不改寫 Owner 原意。

### 8.2 重建 Required / N-A Triage

**建議檔案：** `deliverables/APGGE-R58-REQUIRED-NA-TRIAGE.tsv`

覆蓋對象：

- `PG01..PG60`：每一項都要有 `capability_id`、`M1/M2 requirement`、`in_scope_YN`、`required` / `not_applicable` / `deferred`、`reason`、`owner_decision_ref`、`consumer_evidence`、`quality_evidence`、`fallback_allowed`、`fallback_owner_cr`。
- 24 WP / 15 HG / A-B-C Benchmark / External gates / tool providers：同表或關聯表。

**硬規則：**

1. 沒有 Owner CR 不得把 `NOT_APPLICABLE` 改成 `REQUIRED`，也不得把 `REQUIRED` 改成 `N/A`。
2. `CONSUMED` 只證明 runtime call 存在；不等於 `QUALITY_PASS`，也不等於 `REQUIREMENT_FULFILLED`。
3. 任何 P0 provider 未安裝或未 probe，不能直接升格 adapter 為 active；必須有 `PROVIDER_NOT_QUALIFIED` + Owner fallback CR + equivalence evidence。
4. M1 前只鎖定 M1 必要的 PG / tool / visual gates；M2 範圍可以 deferred，但不得未經決定直接 N/A。
5. R58 的第一個 Owner decision queue 至少包含：60 PG required/N-A；Greenware vs Blender-first；Material Maker/LYGIA 是否投資源；DeepSeek V4.1 Flash 的 API/預算/視覺傳輸同意；independent reviewer / custodian 指派；GTX 1080 profile / p50-p95-p99 / memory budget 核准。

### 8.3 重建 Art Contract v1

**建議檔案：** `deliverables/APGGE-R58-ART-CONTRACT-v1.md`

以 N7 `Visual Target Contract` 與 N0 `Art Contract` 為基礎，補成可執行表：

1. `owner_art_options`：向 Owner 提 2–3 個可分辨的視覺選項（每個附小型 target mockup），Owner 選 1 個並記錄 approval provenance。
2. `visual_fantasy`、`camera_contract`（FOV / zoom / player screen size）、`shape_language`、`semantic_identity`、`material_language`、`composition`、`color_script`、`asset_quality_floor`、`ui_direction`、`negative_references`、`runtime_constraints`、`acceptance_cases`。
3. `reference_art`（外部、有權利）／`target_art`（原創、Owner 核准）／`golden_art`（通過獨立驗收的 runtime 實際輸出）三個獨立 section；Golden 不得由 candidate 自簽。
4. `blind_review_plan`：抽掉物件名稱，使用 blind recognition → contract comparison；加入 severe defect、placeholder、simple blocks、HUD occlusion、empty scene 的 negative cases。
5. `review_authority`：Owner 或授權 independent reviewer；DeepSeek V4.1 Flash 只可作 screened reviewer，需 calibration 或有 calibrated/AI+human pairing。
6. `art_freeze_digest`：在 M1 施工 candidate 之前 freeze；任何 style/scope 變更開 CR、新 revision，保留舊 Golden 回歸。

### 8.4 重建 Benchmark Purpose Contract

**建議檔案：** `deliverables/APGGE-R58-BENCHMARK-CONTRACT.md`

| Benchmark | 目的（不可替換） | 最小必要成果 | 主要 evidence 類型 | 外部／Owner gate |
|---|---|---|---|---|
| **A — Breakwater Protocol** | 原創程序化圖形技術達到 Saltline 級工業探索品質；證明完整遊戲生產 | 600–1200 秒完整 industrial exploration journey：progression、equipment tasks、challenge、win/lose、retry、save/load、replay；真實輸入；目標資產／PBR／decal 規模依 Owner-approved GDD；不得用 31 秒 journey 代替 | real gameplay video/trace、多視角/clay/depth/ID、盲視覺語義、severe defect、target GPU performance、完整 raw cases | Owner GDD / art target；600–1200s 完整 journey；external blind review（EXT-01/06） |
| **B — Windforge Expedition Remake** | 證明 APGGE 能改善既有 CNPGP 遊戲，而不是另開一個新 toy | Godot 4.8 legacy Windforge：3 zones、resources、repair 1–3、upgrades、boss、extraction、save v2；40/40 WF cases + scene boot 為底線；兩個真正不同的 `painted-frontier` / `inked-myth`；old/new paired human art review | local gameplay/save parity、deterministic replay、both art profiles、old/new blind paired review、rights/provenance | Owner / human art reviewer paired review（EXT-05）；不得以 new action-defense 代替 |
| **C — Sealed Unseen Original** | 證明跨遊戲泛化與不能預先 tuning | 外部 custodian 持有 key + plaintext brief outside repo；freeze 嚴格早於 reveal；candidate 未見題；完成完整 playable demo；失敗保留 raw；不修改 frozen evaluator（除新 framework revision） | external custody receipt、freeze/reveal timestamp、unseen package hash、same HG six-oracle evidence、leakage scan | external independent custodian（EXT-04）；local fixture 不可充當 |

**硬規則：**

- A/B/C 各自有 `purpose_id`、`anti_substitution_clause`、`required_artifacts`、`required_evidence`、`blocking_external_gates`、`owner_decision`。
- 任何 benchmark 目的變更（例如 A 縮短、B 換遊戲、C 改成 local fixture）必須有 Owner CR，否則標 `BENCHMARK_SCOPE_VIOLATION`。
- `Prototype`、`vertical slice`、`benchmark` 是不同 work type；不得在 UI / docs / evidence 用同一個字。

### 8.5 三個 Milestone 的入場／出場條件

建議用 **M0 / M1 / M2** 三段重取代舊 M0–M5 的模糊擴張；舊 WP 可作為內部工作項保留，但 milestone gate 以這三段為主。

| Milestone | 入場條件（Entry） | 必須完成（Exit，全部必要） | 失敗／停止規則 |
|---|---|---|---|
| **M0 — Owner Contract & Evidence Lock** | 凍結 v0.3.0 baseline；建立 R58 source registry；Owner 指派決策人／預算；保留 R5/R6 historical evidence；不新增產品功能 | (1) Owner Intent Contract 完成，所有 Owner atom 映射至 active requirement/case/WP；(2) 60 PG、WP、Benchmark、外部 gate 的 required/N-A/deferred triage 經 Owner CR；(3) Art Contract v1 完成並 freeze（Owner 選向、Reference/Target/Golden policy、negative corpus）；(4) P0 tool/provider 選擇、probe 計畫、fallback CR 與 rollback 訂定；(5) external reviewer / custodian / AES Mission 路徑與預算有 owner；(6) benchmark purpose contract freeze | 任一 Owner 決策缺失／Art Contract 未批准／provider path 未成立 → **不得開始 M1 大規模施工**；回到 M0 補決策，不以 adapter 自解 |
| **M1 — Professional Playable Scene Stop / Go Gate** | M0 exit 全數成立；已 freezed Target Art、one representative scene、asset family 清單、相機、GPU/browser profile、blind review plan；有 negative examples；scope 限定為一個專業垂直切片 | (1) 一個可直接遊玩的 scene／core loop（建議 5–10 分鐘完整 small slice，具體時長與內容由 Owner 在 M0 核定），具真實 input、win/lose、retry、save/load、restart、feedback；(2) 至少一組 P0 provider 實際 probe → consume → rebuild → runtime import；adapter 只在有 fallback CR 下使用；(3) asset provenance、rights、UV/PBR/LOD/rig/collision 等 structural evidence；(4) multi-view + clay/depth/ID + gameplay video/audio trace；(5) blind semantic recognition + placeholder/negative/severe defect review 通過；Owner 或 calibrated independent reviewer sign-off；(6) target GPU p50/p95/p99、cold/hot、memory、stability 對照 Owner-approved budget；不得用 `PASS_LOCAL` 或 60/60 count 代替 art gate | **M1 是 hard stop/go gate。** 任一 visual／semantic／severe defect／runtime consumption／performance gate 失敗 → 不進 M2；退回 M0 修正 Art Contract、provider 或 scope；保留既有 LKG，不得以增加測試／重寫文件代替 rework |
| **M2 — Complete Benchmarks, External Acceptance & Delivery** | M1 exit 全部成立；Art Contract 與 Benchmark Purpose Contract 未經 CR 不改；有已核准的 A/B/C 執行路徑與外部 reviewer/custodian 接頭 | (1) Benchmark A 完整 600–1200s journey 通過；(2) Benchmark B legacy gameplay/save 40/40 + both art profiles + old/new paired human art review 通過；(3) Benchmark C external custodian 未見題評測通過；(4) 15 HG 全部以 exact-case raw evidence 非補償關閉；任何一項 MISSING/EXTERNAL 不得靠其他高分抵銷；(5) LOOP A/B 的 same-oracle regression、rollback、cross-game ≥2 accepted consumers 有實證；(6) authentic AES FSAR / trusted runner / same-digest Mission Gate 成功，Owner authority binding；(7) 打包 clean install、offline play、source/recipes/evidence/rollback/LKG；external legal/store 可以 optional 且不冒稱 | 任一 M2 external gate 未關閉 → **不得宣稱 full-scope accepted / release**；只能標 `LOCAL_REMEDIATION_VERIFIED` 或 `BLOCKED_AT_EXT_xx`；保留 open gate 與不變的 LKG |

### 8.6 R58 對文件與 evidence 的立即修補

1. **建立新 revision，不改寫歷史：** 保留 R5/R6 canonical tables 作為歷史；以 R58 新 `requirements-r58.tsv` / `work-packages-r58.tsv` / `hard-gates-r58.tsv` 與 crosswalk 指向 R5/R6，避免舊 `PASS_LOCAL` 被當成 current truth。
2. **把舊 `PASS_LOCAL` 分類：** 每一列拆成 `local_structural`、`runtime_functional`、`art_quality`、`external_review`、`mission_status`；舊表不再單列 `PASS_LOCAL` 作為唯一狀態。
3. **建立 R58 gate union：** `owner_intent_atom -> requirement -> case -> evidence -> decision_owner` 五段追溯；欄位空即 FAIL，不得以 1986/106/207 等總數遮蔽個別缺口。
4. **保留反證：** R6 已修好的 60/60 object、determinism、save、B legacy parity、C local journey、OSV/REUSE 皆保留為陽性 local evidence；R58 的結論是 add external/contract gates，不是否定 R6 的本地成果。
5. **正式化 review 結構：** M1 前後由獨立 reviewer（非 maker）執行 blind semantic / art review；DeepSeek V4.1 Flash 若使用，需有實際 API/model id、照片輸入、輸出 schema、calibration、confidence/uncertainty；不能再用 `REFERENCE_ONLY` 或 local deterministic proxy 冒稱視覺監督。

## 9. 本 Lane 給 Main 的優先工作包

| 優先 | 工作 | 建議 owner | 產出 | Gate |
|---|---|---|---|---|
| P0 | 建立 Owner Intent Contract | Owner + Main | `deliverables/APGGE-R58-OWNER-INTENT-CONTRACT.md` | 無未映射 Owner atom；無 Assistant proposal 假冒 Owner direct |
| P0 | 建立 PG/WP/benchmark required-N-A triage | Owner + Main | `deliverables/APGGE-R58-REQUIRED-NA-TRIAGE.tsv` | 60 PG / 24 WP / 3 benchmark / all ext gates 有 disposition |
| P0 | 建立 Art Contract v1 與 freeze | Owner + independent art reviewer | `deliverables/APGGE-R58-ART-CONTRACT-v1.md` | Owner 選向、Target Art freeze、Reference/Target/Golden 分離、negative corpus |
| P0 | 重建 Benchmark Purpose Contract | Owner + Main | `deliverables/APGGE-R58-BENCHMARK-CONTRACT.md` | A/B/C 目的與 anti-substitution clause 明確 |
| P0 | 建三段 M0/M1/M2 exit gate matrix | Main | `deliverables/APGGE-R58-MILESTONE-GATES.tsv` | M0 exit 缺一不得進 M1；M1 fail 不得進 M2；M2 external missing 不得 release |
| P1 | R58 canonical truth crosswalk | Main | `AMBP/r58/` 或新 revision tables | R5 歷史 PASS_LOCAL 不再與 current truth 混用 |
| P1 | Provider qualification / fallback CR ledger | Owner + A3 | provider registry + CR records | 每個 P0 provider named / pinned / probed / consumed / rollback；fallback 有 CR |
| P1 | Visual blind review 與 calibrated judge 計畫 | independent reviewer + Main | review protocol + calibration evidence | EXT-01/02 可被外部關閉，不由 candidate 自簽 |
| P1 | Benchmark C external custodian 路徑 | Owner + external custodian | custody contract / key handling / freeze-reveal receipts | EXT-04 真正 external，repo 無 key/spec |

## 10. 結論

APGGE 0.2.8 的問題不是因為 Owner 沒說清楚，也不是因為規劃完全沒選對外部工具。Owner 的原始意圖清楚：自然語言 → 自主、完整可玩、高品質遊戲 DEMO，且外部成熟技術優先、AES 控制面复用、AI 能客觀驗收並自迭代。真正的斷裂在施工與驗收：

> **把「可 build、可測試、有收據、有計數」當成「美術好、遊戲好玩、完整交付」；把可替代的 adapter 當成 external-first 已執行；把 external gates 降成 optional；把 benchmark 目的縮短或換掉；把 local PASS 膨脹成 acceptance。**

v0.3.0 / R6 已大幅修補本地結構、證據與部分 runtime／benchmark 功能，但仍明確保持 `FORMAL_FULL_SCOPE_ACCEPTANCE_NOT_CLAIMED`。R58 若要真正落地 Owner 原意，必須先完成 `Owner Intent Contract`、`Required/N-A Triage`、`Art Contract v1`、`Benchmark Purpose Contract` 與 `M0/M1/M2` hard gates；沒有這五者，後續任何新增測試、文件、工具列表或 release 都只會再次把局部綠燈誤讀成全域達成。

---

## 腳註（精確來源定位）

[^1]: `source/APGGE × AES_討論.md:4797-4799`；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:10`。
[^2]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:61-76,436,442-468`；`source/CNPGP_PGF & AVD_重構升級_討論-1.md:419-436,489-499,1109-1126`。
[^3]: `AMBP/r6/SELF-CHECK-REPORT.md:9-38,40-76`；`README.md:22-90`；`RELEASE-v0.3.0.md:9-61`。
[^4]: `AMBP/r6/ACCEPTANCE-REPORT.md:7,67-81`；`AMBP/r6/EXTERNAL-GATES.md:9-21`；`README.md:184-195`。
[^5]: `AMBP/r6/FINDINGS.tsv:5-14,20-21`；`AMBP/r6/R6-AUDIT-RCA.md:28-36`；`AMBP/acceptance/requirements.tsv:13,45,48-50,56,58`。
[^6]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:25-28,169-188,405-436,714-739`；`AMBP/r6/FINDINGS.tsv:20-21`。
[^7]: `orchestration/loop-r58/GOAL-CARD.json:17,31-58`；`orchestration/loop-r58/PLAN.md:16-46`。
[^8]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:25-28,32`。
[^9]: `AMBP/r6/ACCEPTANCE-REPORT.md:5-15,78-81`；`AGENTS.md:18-25`；`README.md:3-6`。
[^10]: `HANDOFF.md:28-37`；`AMBP/r6/R6-AUDIT-RCA.md:13-36`；`CLOSEOUT.md:19-24`。
[^11]: `AMBP/r6/SELF-CHECK-REPORT.md:16,42-43`；`AMBP/r6/R6-AUDIT-RCA.md:40-48`；`README.md:48-55`。
[^12]: `AMBP/r6/R6-AUDIT-RCA.md:49-51`；`README.md:56-58`。
[^13]: `AMBP/r6/R6-AUDIT-RCA.md:52-60`；`README.md:59-62,77-84`。
[^14]: `AMBP/r6/R6-AUDIT-RCA.md:58-60`；`README.md:63-65`；`AMBP/r6/EXTERNAL-GATES.md:11-12`。
[^15]: `CLOSEOUT.md:34-35`；`AMBP/r6/FINDINGS.tsv:12`；`AMBP/r6/EXTERNAL-GATES.md:16`。
[^16]: `AMBP/r6/R6-AUDIT-RCA.md:71-76`；`README.md:68-75`；`AMBP/r6/EXTERNAL-GATES.md:15`。
[^17]: `AMBP/r6/R6-AUDIT-RCA.md:64-70,98-111`；`AMBP/r6/FINDINGS.tsv:6,24`；`AMBP/r6/EXTERNAL-GATES.md:14`。
[^18]: `RELEASE-v0.3.0.md:9-33,45-61`；`AMBP/r6/SELF-CHECK-REPORT.md:22-37`；`AMBP/r6/EXTERNAL-GATES.md:18-19`。
[^19]: `AMBP/r6/EXTERNAL-GATES.md:9-21,38-40`；`AMBP/r6/ACCEPTANCE-REPORT.md:67-81`。
[^20]: `source/APGGE × AES_討論.md:4797-4799`；`AMBP/r6/ACCEPTANCE-REPORT.md:7-15,67-81`；`README.md:184-195`。
[^21]: `source/APGGE × AES_討論.md:18,2966,5797`；`source/CNPGP_PGF & AVD_重構升級_討論-1.md:1529-1534`；`AMBP/acceptance/toolchain-coverage.tsv:18-23,43,62-64`；`AMBP/r6/FINDINGS.tsv:20`。
[^22]: `source/CNPGP_PGF & AVD_重構升級_討論-1.md:19,430-436`；`AMBP/r6/R6-AUDIT-RCA.md:58-60`；`AMBP/r6/FINDINGS.tsv:3,13`；`AMBP/r6/EXTERNAL-GATES.md:11-12`。
[^23]: `source/APGGE × AES_討論.md:1486`；`README.md:63-65,184-195`；`AMBP/r6/EXTERNAL-GATES.md:11`。
[^24]: `source/CNPGP_PGF & AVD_重構升級_討論-1.md:9180-9182`；`AMBP/acceptance/toolchain-coverage.tsv:43`；`README.md:63-65`；`AMBP/r6/EXTERNAL-GATES.md:11`。
[^25]: `source/CNPGP_PGF & AVD_重構升級_討論-1.md:9182`；`source/APGGE × AES_討論.md:6207`；`AGENTS.md:15-17,41-49`；`AMBP/r6/EXTERNAL-GATES.md:13`。
[^26]: `source/CNPGP_PGF & AVD_重構升級_討論-1.md:9184,9981-9995`；`AMBP/r6/EXTERNAL-GATES.md:14-16`。
[^27]: `source/APGGE × AES_討論.md:5870-5886,6201`；`README.md:8-10,118-128`；`AMBP/acceptance/toolchain-coverage.tsv:13-16,29`。
[^28]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:169-188`；`source/APGGE × AES_討論.md:6234-6247`；`AMBP/acceptance/toolchain-coverage.tsv:18-23,43,62-64`；`AMBP/r6/FINDINGS.tsv:20`。
[^29]: `source/CNPGP_PGF & AVD_重構升級_討論-1.md:197-223`；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:198`；`docs/ART-DIRECTION.md:6-15`；`README.md:184-195`。
[^30]: `source/CNPGP_PGF & AVD_重構升級_討論-1.md:934-954`；`docs/ART-DIRECTION.md:3-4,25-35`；`AMBP/r6/EXTERNAL-GATES.md:12,20`。
[^31]: `source/CNPGP_PGF & AVD_重構升級_討論-1.md:1008-1023,1109-1126`；`AMBP/r6/SELF-CHECK-REPORT.md:19-20,28`；`AMBP/r6/EXTERNAL-GATES.md:11`。
[^32]: `source/CNPGP_PGF & AVD_重構升級_討論-1.md:489-499,10116-10126`；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:249`；`AMBP/r6/FINDINGS.tsv:2-3`；`AMBP/r6/EXTERNAL-GATES.md:12`。
[^33]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:450-468`；`source/CNPGP_PGF & AVD_重構升級_討論-1.md:1094-1105`；`AMBP/r6/SELF-CHECK-REPORT.md:17-20`；`AMBP/r6/FINDINGS.tsv:13,19`；`AMBP/r6/EXTERNAL-GATES.md:9-21`。
[^34]: `source/APGGE × AES_討論.md:7419-7421`；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:436`；`README.md:63-65,184-195`；`AMBP/r6/SELF-CHECK-REPORT.md:27-28`；`docs/ART-DIRECTION.md:3-4`。
[^35]: `source/CNPGP_PGF & AVD_重構升級_討論-1.md:9677-9679`；`AMBP/acceptance/requirements.tsv:13,45,56`；`AMBP/r6/FINDINGS.tsv:7,20`。
[^36]: `source/APGGE × AES_討論.md:6863-6881,7132`；`docs/GDD.md:7-49,53-56`；`AMBP/r6/ACCEPTANCE-REPORT.md:22-37,67-76`。
[^37]: `source/APGGE × AES_討論.md:7170-7183`；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:442`；`CLOSEOUT.md:34-35`；`AMBP/r6/FINDINGS.tsv:12`；`AMBP/r6/EXTERNAL-GATES.md:16`。
[^38]: `source/APGGE × AES_討論.md:7220-7234`；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:443`；`AMBP/r6/FINDINGS.tsv:5`；`AMBP/r6/EXTERNAL-GATES.md:15`。
[^39]: `source/APGGE × AES_討論.md:7279-7283`；`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:444`；`AMBP/r6/FINDINGS.tsv:6,24`；`AMBP/r6/EXTERNAL-GATES.md:14`；`CLOSEOUT.md:39-44`。
[^40]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:311-340`；`source/CNPGP_PGF & AVD_重構升級_討論-1.md:10130-10174`；`AMBP/r6/ACCEPTANCE-REPORT.md:67-76`；`AMBP/r6/EXTERNAL-GATES.md:11-17`。
[^41]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:200,450-468`；`AMBP/acceptance/requirements.tsv:52`；`AMBP/r6/SELF-CHECK-REPORT.md:27`；`workstreams/loop-r6/A4-source-drift-audit.md:75,137`。
[^42]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:450,460`；`AMBP/acceptance/requirements.tsv:53`；`RELEASE-v0.3.0.md:9-33`；`AMBP/r6/EXTERNAL-GATES.md:19,21`。
[^43]: `source/APGGE × AES_討論.md:5900-5912`；`AMBP/r6/EXTERNAL-GATES.md:11,16`；`README.md:184-195`。
[^44]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:108-112`；`AMBP/r6/EXTERNAL-GATES.md:11-12`；`AMBP/r6/SELF-CHECK-REPORT.md:28`。
[^45]: `HANDOFF.md:30-37`；`AMBP/r6/ACCEPTANCE-REPORT.md:7,67-81`；`README.md:184-195`；`AMBP/r6/EXTERNAL-GATES.md:9-40`。
[^46]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:405-436,450-468,714-739`；`source/APGGE × AES_討論.md:7397-7461`。
[^47]: `AMBP/acceptance/toolchain-coverage.tsv:18-23,43,62-64`；`AMBP/r6/FINDINGS.tsv:20-21`；`AMBP/r6/R6-AUDIT-RCA.md:34`。
[^48]: `AMBP/r6/EXTERNAL-GATES.md:3-7,11-13`；`AMBP/r6/FINDINGS.tsv:13`；`AMBP/acceptance/hard-gates.tsv:16`；`workstreams/loop-r6/A2-toolchain-governance-audit.md:14,42-50`。
[^49]: `AMBP/r6/FINDINGS.tsv:12`；`CLOSEOUT.md:34-35`；`AMBP/r6/EXTERNAL-GATES.md:16`；`workstreams/loop-r6/A4-source-drift-audit.md:71`。
[^50]: `AMBP/r6/FINDINGS.tsv:5`；`AMBP/r6/R6-AUDIT-RCA.md:32,64-76`；`AMBP/r6/EXTERNAL-GATES.md:15`。
[^51]: `AMBP/r6/FINDINGS.tsv:6,24`；`AMBP/r6/EXTERNAL-GATES.md:14`；`AMBP/r6/R6-AUDIT-RCA.md:64-70,98-111`。
[^52]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:249,450-463`；`source/CNPGP_PGF & AVD_重構升級_討論-1.md:430-436,489-499`；`AMBP/r6/FINDINGS.tsv:2-3,13`；`AMBP/r6/EXTERNAL-GATES.md:11-12`。
[^53]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:450,467`；`source/APGGE × AES_討論.md:7105-7124`；`AMBP/r6/FINDINGS.tsv:4,14`；`AMBP/r6/SELF-CHECK-REPORT.md:33-34`。
[^54]: `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:465`；`AMBP/acceptance/requirements.tsv:52`；`AMBP/r6/SELF-CHECK-REPORT.md:27`；`workstreams/loop-r6/A4-source-drift-audit.md:75,137`。
[^55]: `AMBP/acceptance/requirements.tsv:37-39,56`；`AMBP/r6/FINDINGS.tsv:14,21`；`AMBP/r6/EXTERNAL-GATES.md:3-7`；`AMBP/r6/ACCEPTANCE-REPORT.md:67-81`。
