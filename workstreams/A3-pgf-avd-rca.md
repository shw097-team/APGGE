# A3｜PGF／AVD／Oracle RCA 專業工作流交付

> 角色：A3（PGF／AVD／RCA specialist，非 canonical 子代理）  
> 寫入範圍：僅 `workstreams/A3-pgf-avd-rca.md`。本文件不是 canonical AMBP，也不自簽驗收。  
> 證據邊界：本輪只讀 `GOAL.md`、`PLAN.md`、N7 與藍圖；未安裝或執行外部工具、未重跑 CNPGP、未取得原始 GPU／模型證據。全部外部主張均屬 `SOURCE_CLAIM／UNVERIFIED`，等待 AMBP 的 WP00/WP03/WP15 等 qualification 與正式 AES 收據。

## 0. 來源、定位與判定慣例

| 簡稱 | 路徑 | SHA-256 | 行數／定位 |
|---|---|---|---|
| N7 | `source/CNPGP_PGF & AVD_重構升級_討論-1.md` | `F726EE473565B0DE230094754BF2047472DC1FB5030FAF7CFE789D4E38EA802D` | 實際 10,433 行（以 LF 計）；本文件引用實際 1-based 行號 |
| BP | `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` | `12B36B20704E65EB7B1E1871E5C1A75C6723CD92FC8FED42C84EF85AF4774E00` | 1,849 行 |
| GOAL | `GOAL.md` | `8E7A3C962CE3EECDB0ED8AEC0764733D7233521594904B6C0EFFCFC631B2D363` | 任務目標／驗收 |
| PLAN | `PLAN.md` | `DE64C8BAA3FAB47C2E6D9D1631386831D65725291E2301FB690892D8F01B7BCD` | Lane 邊界／LOOP |

**先說明的兩個事實：**

1. 任務文字稱 N7 為 3,265 行；實際檔案是 10,433 行、290,108 字元、全 LF、無 CR。原因未查明，**不猜測**；本文件所有 locator 以實際檔案行號為準，並以 SHA-256 鎖定來源。
2. N7 是歷史 CNPGP 研究報告，不是 APGGE 的正式 AMBP。其「候選」「P0」「建議」均不可直接當 Owner 授權或已驗證能力；只可作為 AMBP 編譯輸入與衝突裁決來源。

**N7 的內部時間序與優先規則：** 報告中同一主題常先後反覆。最後的綜合裁決段落優先於前文，尤其：

- 早期 Saltline 優先方案曾把 AVD-LANE 視為「非必要、延後」（N7 L7497），後續重新裁決為「必須、JIT 獨立能力」（N7 L9082、L9136），最終版本保留 AVD 但採 **DeepSeek V4.1 Flash 統一施工及監督**（N7 L9243、L9812–L9827）。
- 早期 MiMo-Pro 為 AVD 優先候選（N7 L8412、L8606–L8617、L9084、L9166），最終裁決改為 **MiMo 不作必要依賴、不需專用 Adapter**（N7 L9243、L9825–L9827）。
- 因此本文件以「N7 最終裁決」為主，舊段僅作演進紀錄，不再作為 AMBP 的預設依賴。

**建議的 AMBP 編譯原則（PROPOSED）：** 不要新增第四套框架。把下列內容落入既有 AMBP 的 exact-case／requirement／evidence contracts；PGF 的是 **能力與 recipe 庫**、AVD 是 **角色權限模式**、Oracle 是 **驗收契約**、LOOP 由 AES 原生 RCC／EDL／Assure／RoundGuard 調度，皆不得自建第二個 scheduler、task store 或 registry。

---

## 1. Oracle Semantic Mismatch／Proxy Metric 的 RCA 因果鏈與修補規則

### 1.1 直接證據所顯示的語義錯配

N7 引用了 CNPGP `scripts/qa_execution_runner.py` 的舊程式片段；A3 本輪沒有重新 checkout／執行 CNPGP，因此以下屬 **N7 所引用的直接程式碼證據（SOURCE_CLAIM）**，不是 A3 重現的 runtime 證據。

| 被宣告的品質義務 | N7 所指實際 Oracle 邏輯 | 實際可證明的狹窄命題 | 不能證明的義務 | 裁決 |
|---|---|---|---|---|
| 沒有 Placeholder | `art.ok and assets.ok and len(golden entries) >= 6` | 兩份報告 OK、Golden 條目達門檻 | 畫面中是否仍有幾何代理物、缺件、重複或未完成資產 | Semantic Mismatch |
| 專業構圖 | `painted-frontier.contact_sheet` 存在且 Golden >= 6 | 有人引用 Contact Sheet、條目數足夠 | 主焦點、前中後景、比例、動線、角色與環境關係、構圖是否專業 | Proxy Substitution |
| 沒有美術瑕疵 | `assets.ok` 且每張 Golden 的 `distinct_sample_colors >= 24` | 非單色、有基本色彩變化 | 穿模、接縫、塑膠感、比例失衡、材質錯配、視覺破損 | Proxy Substitution |
| 視覺可讀性 | `"HudLabel" in main_gd`、`"font_outline_color" in main_gd`、指定截圖檔存在 | 原始碼含字串、檔案存在 | HUD 是否遮擋、敵人是否可辨、文字是否過載、實際戰鬥是否可讀 | Semantic Mismatch |
| HG08（Hard Gate） | `assets.ok and all(colors >= 24)` | 資產報告 OK、非單色 | 沒有 Placeholder／空白美術、專業完成度 | 最關鍵誤判；以代理指標充當 Hard Gate |
| 專業第一印象、產品視覺身份 | N7 表格列為語義錯配裁決，但未貼出對應程式片段 | N7 的觀察性裁決 | 真實第一印象／身份是否成立 | 保留為待補原始碼證據，不升級為已重現事實 |

來源：N7 L314–L438；RCA 總表 L421–L436。

### 1.2 完整因果鏈

1. **R1 原意工程化失真**：把「高品質插畫混合美術」壓縮為雙 Shader Profile，失去藝術方向、造型、場景與世界觀約束。
2. **R2 資產生產能力不足**：生成器主要輸出基礎幾何代理物，缺少具體語義、專屬材質、功能部件與藝術造型。
3. **R3 場景美術整合不足**：沒有以目標畫面驅動構圖、環境敘事、層次、照明與視覺分層。
4. **R4 Oracle 語義錯配**：以報告狀態、字串存在、圖片存在、採樣顏色數取代真正的視覺／語義判斷。
5. **R5 Golden Baseline 循環驗收**：候選畫面被自己鎖成 Golden，再以「Golden 存在」反過來證明品質。
6. **最終結果**：低品質畫面 + 高品質 PASS 宣告；不是 SHA／收據造假，而是**收據真實但命題無效**。

來源：N7 L503–L529；Golden 循環 L442–L500。

**證據強度必須分開標：** R4 有 N7 引用的直接程式碼證據；R5 有 Golden Index 來源綁定證據；R1–R3 有藍圖、Shader、報告與畫面觀察支持，但 N7 明言尚未做隔離因果實驗，不能宣稱已證明唯一根因或已取得正式 CKRS RCA 唯一根因收據（N7 L529、L7180–L7182、L7959–L7974）。

### 1.3 修補規則（MUST；PROPOSED to AMBP）

1. **OR-01 義務—可觀察—反例矩陣**：每個品質 case 必須明定 `obligation`、真正可觀察命題、證據類型、判定器、負向反例、決策權重與 authority。若 Oracle 只能證明代理命題，必須改為 `AUXILIARY_ONLY`，不可作為 pass 條件。
2. **OR-02 四類 Oracle 分離**：Technical（格式／UV／Rig／效能／檔案完整）、Semantic（物件身份／功能／視覺語義）、Aesthetic（構圖／造型／風格／完成度）、Comparative（與預先核准目標及 Anchor 的差距）各自陳述可證明與不可證明的範圍（N7 L1094–L1105）。
3. **OR-03 代理指標降級為輔助**：`distinct_sample_colors`、RGB distance、SSIM、圖片存在、字串存在、檔案 SHA、Contact Sheet 引用仍有技術與回歸價值，但**不得單獨通過任何美術／語義／構圖 Hard Gate**。
4. **OR-04 不可只抬高分數門檻**：N7 明言把 85 提高至 90／99 無效；先修 Oracle 語義，再校準分數（N7 L1071–L1077）。
5. **OR-05 實際 Build／Frame Binding**：每個證據必須綁 `build_digest`、commit/tree、oracle digest、場景、攝影機、解析度、seed、輸入序列、host/renderer profile；舊畫面、缺圖、SHA 不符、跨 build 重用一律 `STALE／INVALID`（N7 L8894–L8927；BP L450、L543）。
6. **OR-06 盲語義辨識**：先無名稱讓 reviewer 描述物件身份／用途／材質，再以契約比對；不可用物件名稱提示或要求猜專有名詞（N7 L1008–L1023）。
7. **OR-07 視覺硬缺陷不得被平均分抵銷**：核心角色／物件不可辨、大量 Placeholder、重大風格偏離、UI 使玩法不可讀、核心動態缺失、概念圖冒充 Runtime、審查證據與 build 不符 → `REJECT`；缺證據 → `HOLD`（N7 L5027–L5042、L6266–L6277）。
8. **OR-08 負向案例是 Oracle 准入門檻**：Windforge v0.2.1 等既有負例若被任何 judge 判為「專業美術完成」，該 judge 不得取得正式品質裁決資格；必須全部被新驗收拒絕（N7 L1115–L1127、L5054–L5069）。
9. **OR-09 Golden 只可事後准入**：先有核准 Target、再有真實 Build 比較、獨立審查與修補，通過品質驗收後才可鎖 Golden；不可由 maker 自己從候選畫面建立品質標準（N7 L479–L497、L10116–L10126）。
10. **OR-10 同 Oracle 紅→綠與非回歸**：缺陷修補前先在隔離版重現 red；最小 patch 後同一 Oracle 轉 green，同時保持其他 required cases 無退化；未改善即 revert，不得改 Oracle／Golden 取得綠燈（BP L313–L338；N7 L1195–L1205）。
11. **OR-11 獨立可見證據**：最終驗收由未參與施工的 reviewer／Assure 執行；必須有真實 Runtime 畫面與影片（適用時）。`independent_from_maker: true` 或同上下文自稱獨立不算證據（N7 L4947–L4960、L6281–L6294）。
12. **OR-12 Oracle 變更走獨立 CR 與重新凍結**：Oracle 缺陷屬 B3 類（generator／adapter／QA），必須獨立 change、重新 freeze、跑完整回歸與負測；不得與被測 patch 同 run 修改 Oracle 或降低門檻（BP L313–L323；N7 L10170–L10172）。

### 1.4 VHG01–VHG10 對 APGGE 現行 15 HG 的候選映射

N7 的 VHG01–VHG10 是**在既有 Hard Gate 下新增的子案例**，不是把 15 個 Hard Gate 增為 25 個（N7 L1079–L1092）。APGGE 已有自己的 HG01–HG15（BP L448–L468），不可直接沿用 CNPGP 舊 Q 編號；下表為 A3 候選映射，交由 PA-ASES Compiler 正式編譯。

| VHG | 子案例 | APGGE 對應 HG（候選） | 接受的最小可觀察證據 |
|---|---|---|---|
| VHG01 | Placeholder Detection | HG08 Placeholder；必要時 HG09 | 真畫面中主體／場景無重大代理物；盲辨識 + 人工／已校準 reviewer |
| VHG02 | Object Recognition | HG08；HG09 | 關鍵角色、敵人、資源、機械可由無名稱辨識辨認其身份／用途 |
| VHG03 | Target Art Alignment | HG10 Art Direction；HG09 | 與凍結 Target／Visual Contract 的方向、造型語言、色彩腳本相符 |
| VHG04 | Character Identity | HG08；HG10 | 主角與重要 NPC 有可辨識輪廓、服裝、職業／功能特徵；不依賴頭頂文字 |
| VHG05 | Material Identity | HG09；HG10 | 木、石、金屬、布、磨損等材質有可辨別表面與光照反應 |
| VHG06 | Scene Composition | HG09；HG10 | 主焦點、前中後景、遮擋、視覺動線成立 |
| VHG07 | Environment Completion | HG08；HG09 | 場景非工程 Blockout／空白地面；完成度達到核准範圍 |
| VHG08 | UI Occlusion | HG09；HG11（適用時） | HUD 不遮擋主要戰鬥／導航資訊，文字與圖示可讀 |
| VHG09 | Dynamic Art | HG11；HG09 | 動態動畫、VFX、過場無重大破損、穿模、閃爍或節奏脫節 |
| VHG10 | Golden Admission | HG10；HG13；HG14 | 未通過獨立品質審查不得更 Golden／Oracle／holdout；凍結與版本證據完整 |

> 注意：N7 所列「舊 HG08、Q02、Q06、Q07、Q08、Q12」是 CNPGP 的歷史編號（N7 L10114），不可直接搬成 APGGE 的 HG 編號。

---

## 2. Reference／Target／Golden 分離與 freeze

### 2.1 四種工件必分離（其中 Regression Baseline 為 AMBP 建議補件）

| 工件 | 定義 | 可以用來證明 | 不可以用來證明 | 變更／凍結 |
|---|---|---|---|---|
| Reference Art | 外部合法觀察的品質／技術典範，如 Saltline 的技術水準或合法授權參考 | 外界已達到的風格／技術層級、材質與構圖觀察 | 本專案已達標；不可做像素級複製目標 | 先鎖來源 URL／授權／版本／SHA；不可直接搬程式／素材（N7 L9981–L10005、L10313） |
| Target Art／Visual Target Contract | Owner 或授權人預先核准的原創目標，含世界觀、鏡頭、造型、材質、構圖、色彩、UI、負向參考、效能限制、驗收方式 | 本專案應往哪裡做、什麼算偏離 | 實際 Runtime 已達成；不可當已完成畫面 | **正式生產前凍結**；13 欄位見 N7 L934–L954；任何改動須新 CR／revision |
| Golden Art | 已通過獨立方品質驗收的**真實 Runtime Build 畫面** | 一個已驗收品質實例、可做後續回歸與能力重用錨點 | 未來的其他 build／場景會自動合格；不可由候選自己產生並自證 | 只在獨立驗收後准入；綁 build／camera／seed／env／oracle；不可自動更新（N7 L489–L497、L10116–L10126） |
| Regression Baseline（建議新增） | 任一已驗收運行行為的基准截圖／影片／狀態，**可能仍低於 Golden Art 品質** | 防止未來修改造成非預期退化 | 不可當品質目標或「專業美術完成」證據 | 可針對已知缺陷標 `KNOWN_DEFECT`；與 Golden Art 分檔，避免把「回歸基准存在」當品質通過 |

**為何要拆 Regression Baseline：** N7 一方面指出 Golden 的來源綁定適合做回歸基准（L463–L467），另一方面又要求 Golden 必須先通過品質審查（L10124–L10126）。兩句都成立的前提，是鏡像回歸基准與品質 Golden 不是同一個東西；AMBP 應用不同 artifact kind 與不同准入閘門。

### 2.2 freeze manifest 欄位（候選；需併入既有 AMBP schema，不另建契約）

BluePrint 已建議 frozen pack 保存來源權利、image hash、camera／seed／env／scene／input trace 與 case IDs（BP L249、L543）。N7 也要求視覺目標契約含 Camera、Shape、Semantics、Composition、Color、UI、Negative References、Runtime Constraints、Acceptance Cases（N7 L936–L954）。合併後候選 manifest：

```json
{
  "artifact_kind": "REFERENCE | TARGET | GOLDEN_ART | REGRESSION_BASELINE",
  "artifact_id": "<stable namespaced id>",
  "source_ref": "<repo/commit/path or owner-brief token>",
  "rights_ref": "<license/authorization evidence id; must be non-null before use>",
  "image_sha256": "<64 hex>",
  "build_digest": "<applicable to GOLDEN_ART / REGRESSION_BASELINE>",
  "commit_tree": "<40 hex tree + commit>",
  "runtime_profile": "<three-web | godot-native | other frozen profile>",
  "camera_contract": {"position": [], "rotation": [], "fov": 0, "resolution": []},
  "scene_digest": "<recipe/scene source + seed + parameter digest>",
  "env_digest": "<tool lock + env digest>",
  "input_trace_ref": "<real journey trace if gameplay frame>",
  "oracle_digest": "<frozen oracle/rubric version>",
  "review_case": "<exact acceptance case id>",
  "reviewer_context_ref": "<fresh independent context receipt>",
  "review_verdict": "APPROVED | REJECTED | HOLD",
  "approved_by": "<Owner for TARGET; independent Assure/authorized reviewer for GOLDEN_ART>",
  "approved_at": "<timestamp>",
  "reuse_scope": "<allowed scenes/engines/style ranges>",
  "invalidation_triggers": ["target_change", "oracle_change", "camera_change", "seed_change", "renderer_change", "source_rights_change"]
}
```

以上是候選欄位，不宣稱已是 AES／APGGE 既有 schema。正式編譯時必須先讀現行 AMBP／Domain Contract，再做最小增量（N7 L9804–L9806）。

### 2.3 freeze 與失效規則

1. **TARGET 必須先於量產**：不得先生成漂亮圖再反推目標；也不得做一張無法由實際攝影機、資產預算、玩法轉化的概念圖（N7 L952–L954）。
2. **REFERENCE 不等於 TARGET**：Reference 是品質／技術參照；Target 必須原創，避免直接複製 Saltline 或第三方受保護內容（N7 L10001–L10005）。
3. **GOLDEN 只在通過審查後准入**：maker 的候選截圖、吸引力概念圖、未審查的 contact sheet，均不得以 Golden 名稱升格。
4. **任何 freeze 變更皆帶 revision**：Target／Oracle／Golden／runtime profile 任一改變，受影響的證據失效，需新 exact-case 與回歸；不可在 patch 中偷改 target／Golden／oracle。
5. **append-only 與可回滾**：保留前版本與 rollback pointer；不得覆寫歷史 Golden 或刪除 red 證據。

來源總覽：N7 L442–L500、L920–L955、L10116–L10126；BP L249、L311–L340、L450、L543。

---

## 3. PGF L1–L5 與 PG01–PG60 完整映射

### 3.1 PGF 五層與價值邊界

| 層 | 責任 | 主要內容 | AMBP 原則 |
|---|---|---|---|
| **L1 Mature Native & External Providers** | 成熟引擎、原生 API、外部工具／函數庫 | Godot、Three.js、Blender、Material Maker、LYGIA、FastNoiseLite、成熟 SDF／圖形函數 | 盡量 REUSE；不自製通用渲染器／引擎（N7 L9521–L9547） |
| **L2 Graphics Functions** | 可執行圖形學函數 | Bevel、Extrude、Sweep、Noise、SDF、PBR、Scatter、IK、材質通道、光照、後處理 | PG01–PG59 主要駐留此層；缺的才寫最小 adapter／algorithm |
| **L3 Procedural Visual Recipes** | 以美術語義組合 L2 的可重用配方 | Weathering Metal、Wet Ground、Hand-painted Rock、Industrial Machine、Painterly Environment | CNPGP／APGGE 的工程價值核心；必綁參數、Seed、Provider、Right、Visual Target、驗收案例 |
| **L4 Parametric Asset Families** | 由 recipe 參數化延伸的資產家族 | 工業機械、模組建築、角色、植被、地形、道具 | 檢查代表樣本、異常變體與範圍，不為每個資產重寫演算法 |
| **L5 Game Visual Composition** | 完整遊戲場景、攝影機、構圖、風格、UI、動態 | 實際遊戲畫面；由 L4 家族＋L3 recipes＋燈光／環境／動態構成 | 最終以真實 Runtime＋AVD／Assure 驗收，不由能力名稱或數量判定 |

來源：N7 L9517–L9549；價值鏈「成熟函數 → 語義結構 → 美術配方 → 資產家族」L9771–L9773。

### 3.2 生成時機：Code-Native Production，Hybrid Generation Timing

N7 不要求所有資產每幀重新計算；以程式碼為生產來源，按效能／品質決定時機（N7 L9551–L9571）：

| 時機 | 適合工作 |
|---|---|
| Build-time Procedural | 高細節 Mesh、UV、Rig、材質烘焙 |
| Load-time Procedural | 場景建構、變體、關卡初始化 |
| Runtime Procedural | 天氣、動態材質、動畫、VFX |
| GPU Procedural | Noise、表面細節、光照、粒子 |
| Cached Procedural | 成本高的重複內容 |

**邊界：** Saltline 式「Fully procedural runtime」只應作為技術對標 A 的目標 profile；APGGE 全部遊戲不應被硬性要求全 runtime 重新生成（N7 L7873–L7879、L9563–L9569）。

### 3.3 PG01–PG60 與 BP 附錄 A 的 crosswalk

**重要：N7 與 BP 的 PG 編號不是同一套語義。** N7 的 PG01–PG60 為其後期 PGF 重構版（N7 L9579–L9675）；BP 附錄 A 沿用 N0 較早版的 60 項命名（BP L902–L967）。同號不同義、同義不同號情況很多，AMBP 必須用 namespaced stable key（例：`pgf.n7.PG18` 與 `apgge.legacy.PG16`），禁止只以 `PGxx` 作跨文件 join。

下表欄位：`N7 ID`、`N7 能力`、`PGF 層（主要）`、`N7 優先重用工具`、`BP 附錄 A 對應`、`差異判定`。N7 名稱／工具來源：L9583–L9675；BP 對照：L908–L967。

| N7 ID | N7 能力 | PGF 層 | 優先重用工具（N7） | BP 附錄 A 對應 | 差異判定 |
|---|---|---|---|---|---|
| PG01 | 參數化基礎幾何 | L2 | Blender、Godot、Three.js | BP PG01 Parametric Primitive Modeling | 1:1 |
| PG02 | 倒角及圓滑邊緣 | L2 | Blender Bevel Modifier | BP PG02 Bevel & Chamfer | 1:1 |
| PG03 | 輪廓擠出 | L2 | Blender、Three.js ExtrudeGeometry | BP PG03 Extrusion & Inset | 1:1；BP 另含 Inset |
| PG04 | 旋轉曲面 | L2 | Blender Screw、Three.js LatheGeometry | BP PG04 Lathe & Revolve | 1:1 |
| PG05 | 曲線掃掠 | L2 | Blender Curve、Three.js TubeGeometry | BP PG05 Sweep & Loft | 1:1 |
| PG06 | Boolean／CSG | L2 | Blender Boolean、Godot CSG | BP PG06 Boolean & CSG | 1:1 |
| PG07 | SDF 幾何 | L2 | 成熟 SDF 函數、Geometry Nodes | BP PG07 SDF & Implicit Modeling | 1:1 |
| PG08 | 細分及曲面平滑 | L2 | Blender Subdivision | BP PG08 Surface Deformation | **位移**：BP PG08 是表面變形，不是細分 |
| PG09 | 重複及模組化結構 | L2→L3/L4 | Geometry Nodes、Array Modifier | BP PG23 Modular Architecture、PG51 Instancing | 部分／跨層；非同一幾何功能 |
| PG10 | Mesh 合併及最佳化 | L2 | Blender、meshoptimizer | BP PG10 Topology & Mesh Optimization | 部分；BP 未明示 merge |
| PG11 | Perlin／Simplex Noise | L2 | FastNoiseLite、成熟 Shader 函數 | BP PG12 Noise & Fractal Patterns | 拆分：BP PG12 之一 |
| PG12 | Fractal Noise／FBM | L2 | LYGIA、Material Maker | BP PG12 Noise & Fractal Patterns | 拆分：BP PG12 之一 |
| PG13 | Voronoi／Cellular | L2 | Material Maker、Noise 函數 | — | **新增／缺口** |
| PG14 | Domain Warping | L2 | 成熟 Noise 函數庫 | — | **新增／缺口** |
| PG15 | PBR 材質 | L2 | Godot、Three.js、Blender | BP PG11 PBR Material Construction | 1:1（BP 名稱較窄） |
| PG16 | Roughness／Metallic | L2 | Material Maker | BP PG15 Roughness／Metallic／AO | 部分；BP 另含 AO |
| PG17 | Normal／Height／Bump | L2 | Blender、Material Maker | BP PG14 Normal & Height Generation | 1:1 |
| PG18 | Weathering／Rust／Wear | L2→L3 | 材質圖、程序化 Mask | BP PG16 Wear & Weathering + PG17 Rust／Dirt／Wetness | 合併 |
| PG19 | Triplanar Mapping | L2 | Godot、成熟 Shader | —（BP PG09 僅相鄰投影） | **新增／缺口** |
| PG20 | 程序化 Texture／Decal | L2→L3 | Canvas、Material Maker、Blender | BP PG13 Albedo + PG18 Decal & Label（+ PG19 部分） | 合併／拆分 |
| PG21 | 地形及高度場 | L2→L3/L4 | Godot、Terrain3D | BP PG21 Terrain Generation | 1:1 |
| PG22 | 地表材質分層 | L2→L3 | Terrain3D、Shader | —（BP PG22 Biome 非同義） | **新增／缺口** |
| PG23 | 道路及曲線網路 | L2→L3/L4 | Curve3D、Blender Curve | BP PG27 Road & Path Generation | 1:1 |
| PG24 | 建築模組化 | L2→L3/L4 | Geometry Nodes、參數化場景 | BP PG23 Modular Architecture | 1:1 |
| PG25 | 場景物件分布 | L2→L3/L5 | MultiMesh、Geometry Nodes | BP PG26 Scatter & Distribution | 1:1 |
| PG26 | Poisson／空間採樣 | L2 | 成熟採樣算法 | BP PG26 Scatter & Distribution | 部分；BP 未列 Poisson |
| PG27 | 植被及樹木生成 | L2→L3/L4 | Sapling、Geometry Nodes | BP PG25 Vegetation Generation | 1:1 |
| PG28 | 岩石及自然物件 | L2→L3/L4 | Noise、Mesh Modifier | — | **新增／缺口** |
| PG29 | 水體及波浪 | L2→L3/L5 | 引擎原生 Shader、成熟水體方案 | BP PG37 Water & Reflections | 部分；BP 含 reflections |
| PG30 | 空間布局及碰撞約束 | L2→L4/L5 | Godot Physics、導航及空間查詢 | BP PG28 Level Layout + PG30 Collision & Navigation Geometry | 合併 |
| PG31 | 直接光照 | L2 | 引擎原生 Light | BP PG31 Direct & Indirect Lighting | 部分；BP 含間接光 |
| PG32 | 環境光及天空 | L2 | WorldEnvironment、Sky | BP PG32 Environment Lighting + PG35 Atmospheric Sky | 合併 |
| PG33 | 陰影及接觸陰影 | L2 | 引擎原生 Shadow | BP PG33 Shadow Rendering | 1:1 |
| PG34 | Ambient Occlusion | L2 | SSAO、材質 AO | BP PG34 Ambient Occlusion | 1:1 |
| PG35 | Reflection | L2 | ReflectionProbe、SSR | BP PG37 Water & Reflections | 部分；BP 與水體耦合 |
| PG36 | Fog／Atmosphere | L2 | Godot Fog、成熟 Shader | BP PG36 Fog & Volumetric Effects | 1:1 |
| PG37 | Bloom／Glow | L2 | 引擎原生 Post-processing | BP PG39 Bloom & Post-processing | 1:1 |
| PG38 | Tone Mapping／曝光 | L2 | 引擎原生功能 | BP PG38 Tone Mapping & Color Grading | 部分；BP 含色彩分級 |
| PG39 | 色彩分級 | L2 | Color Adjustment、LUT | BP PG38 Tone Mapping & Color Grading | 部分 |
| PG40 | NPR／Painterly | L2→L3 | Toon、Hatching、投影材質 | BP PG20 NPR & Painterly Materials | 1:1 |
| PG41 | Skeleton／Rig | L2→L3/L4 | Blender、Rigify、Godot | BP PG42 Skeleton & Rigging | 1:1 |
| PG42 | FK／IK | L2→L3 | 引擎及 Blender 原生能力 | BP PG46 IK & Attachment | 部分；BP 為 IK |
| PG43 | 程序化步態 | L2→L3/L4 | IK、曲線、動畫狀態 | BP PG47 Procedural Motion | 部分 |
| PG44 | 動態關節及次級運動 | L2→L3/L4 | Skeleton、Spring 系統 | BP PG47 Procedural Motion | 部分；BP 未明示次級運動 |
| PG45 | Animation Blending | L2→L3 | AnimationTree | BP PG45 Animation Blending | 1:1 |
| PG46 | Animation Retarget | L2→L3 | Blender、Godot | — | **新增／缺口** |
| PG47 | Particle Effects | L2→L3/L5 | GPUParticles3D | BP PG48 Particle Effects | 1:1 |
| PG48 | Trail／Ribbon | L2→L3/L5 | Curve、Mesh、Particle | — | **新增／缺口** |
| PG49 | 動態 Shader Effects | L2→L3/L5 | Godot Shader、LYGIA | —（BP PG50 相鄰） | **新增／缺口** |
| PG50 | 程序化環境動態 | L2→L3/L5 | Wind、Rain、Dust、Wave | BP PG49 Dynamic Weather | 1:1 |
| PG51 | Instancing | L2（支撐 L4/L5） | MultiMesh、InstancedMesh | BP PG51 Instancing & Batching | 1:1 |
| PG52 | LOD | L2（支撐 L4/L5） | Blender、Godot、meshoptimizer | BP PG52 Level of Detail | 1:1 |
| PG53 | Frustum／Occlusion Culling | L2（支撐 L4/L5） | 引擎原生功能 | BP PG53 Culling & Spatial Queries | 部分；BP 含 spatial queries |
| PG54 | Texture Atlas | L2（支撐 L4/L5） | Blender、Canvas、Pillow | BP PG19 Texture Atlas & Tiling | 1:1 |
| PG55 | UV Generation | L2（支撐 L4/L5） | Blender | BP PG09 UV Generation & Projection | 1:1 |
| PG56 | Geometry Validation | L2（支撐 L4/L5） | glTF Validator、Trimesh | — | **新增／缺口** |
| PG57 | Deterministic Seed | L2（支撐 L4/L5） | 現有 PRNG／引擎能力 | BP PG56 Deterministic Generation | 1:1 |
| PG58 | Runtime Capture | L2（支撐 L4/L5） | Godot、Playwright、FFmpeg | BP PG58 Runtime Visual Capture | 1:1 |
| PG59 | Visual Regression | L2（支撐 L4/L5） | Screenshot、影像差異工具 | BP PG59 Visual Regression | 1:1 |
| PG60 | Procedural Recipe Reuse | L3–L5 | AAF-CN、GPCR、AIKD | — | **新增／缺口**；屬重用治理與能力層 |

**反向殘差（BP 有、N7 無直接一對一；AMBP 不得靜默丟掉）：**

| BP 能力 | 性質 | 在 N7 的處理 | AMBP 必補 |
|---|---|---|---|
| BP PG08 Surface Deformation | 幾何變形 | 被 N7 PG08（Subdivision）位子佔用，無明示對應 | 保留為 PGF 子能力或 recipe 輸入；不可當細分 |
| BP PG13 Albedo Generation | 材質通道 | 部分散入 N7 PG15／PG20 | 明定 Albedo 通道與 PBR 邊界 |
| BP PG22 Biome Generation | 環境／生態分區 | N7 PG22 是地表材質分層，非同義 | 另立 recipe／family 能力，不混號 |
| BP PG24 Industrial Asset Families | L4 家族 | N7 作為 recipe 例子，非 PG01–60 單項 | 綁 L4 family contract |
| BP PG29 Environmental Storytelling | L5 場景敘事 | N7 未獨立列 PG | 綁 L5 場景／視覺敘事契約 |
| BP PG31 間接光 | 光照 | N7 PG31 只列直接光 | 明列 indirect/GI 子能力 |
| BP PG40 Camera & Visual Composition | L5 構圖 | N7 未列 PG，主要由 L5／AVD 審查 | 綁 Visual Target Contract 與 HG10 |
| BP PG41 Parametric Character Modeling | L4 家族 | N7 無一對一 PG | 保留 L4 character family |
| BP PG43 Skinning & Weighting | 蒙皮權重 | N7 未明列 | 補入角色管線與技術 Oracle |
| BP PG44 Animation Clips | 動畫片段 | N7 PG45 只涵蓋 blending | 補入 clip 製作／播放／回歸 |
| BP PG50 Interaction Feedback VFX | 互動回饋特效 | N7 PG49 只涵蓋動態 Shader | 補遊戲事件→VFX→知覺回饋鏈 |
| BP PG54 Texture Compression | 壓縮 | N7 未明列 | 綁 runtime 資產預算與 TRC |
| BP PG55 Asset Caching | 快取 | N7 L2 未獨立列；生成時機有 Cached | 補 cache key／失效／重現契約 |
| BP PG57 Multi-view Asset Review | 多視角審查 | 由 AVD／多視角品質證據吸收，未列 PG | 綁多視角截圖與抽樣計畫 |
| BP PG60 GPU Performance Profiling | GPU 效能量測 | N7 要求效能證據但未列 PG | 綁目標硬體、p50/p95/p99、GPU 計時 |

**建議的穩定鍵：** `pgf.n7.PGxx` 作為 PGF 能力庫 ID；`apgge.req.PGxx` 作為 APGGE 原需求 ID；用 crosswalk 表做多對多關聯，不急著把兩套 60 項合併刪項。N7 也明言 60 項是候選能力分類、不是全量安裝義務（N7 L9677–L9679）；AMBP 可要求 **60 項全部有映射、owner、狀態與防降級**，但每個遊戲依 JIT 選 required／NA／DEFER，不能把「有映射」冒充「全部已 qualified 或全部必須安裝」。

### 3.4 L3–L5 的最小配方契約（候選）

N7 L9781–L9806 的 recipe 範例欄位：`recipe_id`、`capability_refs`、`provider_refs`、`parameters`、`generation_phase`、`visual_target_ref`、`acceptance_ref`、`license_ref`、`reuse_scope`。這只是候選，不可另建重複 schema；應先讀 AAF-CN／GPCR 現行欄位，再最小擴充。已驗收能力應另存：Algorithm／Code、Parameters／Seed、Dependencies、Visual Target、Actual Render、Accepted Range、Negative Examples、AVD Findings、Performance、Provenance／License、Reuse Scope（N7 L8576–L8594）。

---

## 4. AVD-LANE：職責、隔離、模型路由、盲辨識、負例與校準

### 4.1 角色定位與十二項職責

AVD-LANE（Art & Visual Director）是**責任與權限契約**，不是新外掛、不是永久 Agent、不是第二控制面；N7 明言不新增第九個常駐美術 Skill 或第四個 AES 核心外掛（N7 L4483–L4495、L4553–L4559、L9955–L9975）。

| ID | 職責 | 必要產出 |
|---|---|---|
| AVD01 | 美術原意理解 | 視覺意圖、不可偏離項目 |
| AVD02 | 視覺基線鑑定 | 合格／拒絕／待定 + 具體原因 + 證據 |
| AVD03 | 美術語義拆解 | 物件、輪廓、材質、構圖、層次 |
| AVD04 | 技術美術轉譯 | Visual-to-Code：可施工的演算法／配方規格 |
| AVD05 | SBB 技術選擇 | 成熟輪子、REUSE／ADAPT／BUILD_DELTA 決策 |
| AVD06 | 基礎能力設計 | 候選 Code、Shader、函數、配方 |
| AVD07 | 試產畫面審查 | 真實 Runtime 畫面的缺陷、區域、嚴重度 |
| AVD08 | 修補指導 | 具體修補方向／候選 patch 範圍，不可只說「加細節」 |
| AVD09 | 能力升格建議 | 可供獨立 Assure 驗收的可重用能力證據 |
| AVD10 | 大量生產抽查 | 變體／異常樣本的風格與語義一致性 |
| AVD11 | 整體畫面監督 | 場景、UI、VFX、動態可讀性 |
| AVD12 | 美術知識沉澱 | 成功配方、失敗模式、負例與參數範圍 |

來源：N7 L4563–L4582。十二項責任可承接在既有 Skills／WP，不得另建永久 LANE（N7 L6011–L6026）。

**AVD 的最終權限紅線：** AVD 可設計、可審查、可提修補，但**不得自行簽最終工程接受**；最終接受屬 AES／Assure，重大原意／授權／預算衝突屬 Owner（N7 L9820–L9823、L4580–L4582、L4950–L4959）。

### 4.2 maker／reviewer 隔離

| 角色 | 可讀 | 產出／權限 | 禁止 |
|---|---|---|---|
| Maker／工程施工（Flash） | 核准 Target、研究、現有 Capability、程式碼、實際畫面 | 候選 recipe／patch、自檢報告、測試 | 不可改 frozen Target／Oracle／Golden／holdout；不可自簽最終接受 |
| AVD-Design（Flash 技術美術） | 原意、參考、研究、現有函數庫、Runtime | 演算法／配方建議、候選 patch、技術美術規格 | 不可繼承自己設計的自我評價當 Review 證據 |
| AVD-Review（Flash、fresh context） | **只**讀 frozen Target、rubric／Oracle、真實 Runtime frame／video、build digest | 盲辨識、結構化 finding、缺陷嚴重度、REJECT／HOLD | 不讀 maker 自評、不讀 AVD-Design 推理歷史；不可自行最終接受 |
| AES／獨立 Assure | 全部 raw evidence、contract、qualification、rollback | 正式工程接受／拒絕；trust binding | 不可用結構性文件檢查冒充正式 runtime 驗收 |
| Owner | 原意、授權、預算、重大衝突 | 批准美術方向／Target、裁決範圍／成本／權利 | 不要求逐個 shader 參數或每個 commit 審查 |

**隔離規則：**

1. 同一模型可以兼施工與監督，但必須是**不同上下文、不同工作階段、不同輸入集合**；AVD-Review 不繼承 AVD-Design 的推理歷史與自我評價（N7 L9829–L9844）。
2. 同模型不同 context 只能降低自我確認偏誤，**不能消除共同盲點**；因此保留 Owner 美術基線確認、確定性技術檢查與 AES／Assure（N7 L9844、L8528）。
3. 最終驗收者必須未參與該次施工；`independent_from_maker=true` 單欄不是證據（N7 L4947–L4960、L6281–L6294）。
4. Reviewer 若未取得實際圖片／影片而給高分 → `HOLD：Missing Visual Evidence`（N7 L1126）。
5. 同一模型上下文污染、重用舊分數、或把 `suspected_cause` 當 RCA：該 review invalid，不可計入 acceptance。

### 4.3 模型與路由（最終版優先）

**N7 最終政策（Owner 指定方向）：** `Main`、工程施工、程序化技術美術設計、AVD 獨立視覺監督均採 **DeepSeek V4.1 Flash**；CKRS 用宿主已授權模型／工具；確定性驗證用原生工具；最終接受 AES／Assure；重大美術原意由 Owner（N7 L9243、L9812–L9823）。MiMo-Pro 不再列預設 Provider，也不需要專用 Adapter（N7 L9825–L9827）。

| Route | 執行者 | 使用時機 | 邊界／防降級 |
|---|---|---|---|
| **T0** | 確定性原生工具，不用 LLM | 編譯、Hash、glTF／UV／bounds、幾何驗證、License、截圖蒐集、效能、回歸 | 若工具未 qualification → NOT_RUN／BLOCKED，不用 LLM 印象替代 |
| **T1** | DeepSeek V4.1 Flash | 大量施工、配方參數延伸、程式碼修改、測試與一般自檢 | Maker 角色；不得自簽 Review；不得改 Oracle／Golden |
| **T2** | DeepSeek V4.1 Flash，fresh AVD-Review context | 新方向、新配方、新家族、場景整合、品質退化、修補停滯、交付前 | 只讀 frozen target＋真畫面；不得繼承 T1 自評；無視覺證據即 HOLD |
| **T3** | Owner／AES 正式裁決；必要時經授權的高能力模型／替代 Provider | 新風格重大歧義、高難度演算法瓶頸、AVD／Maker 判斷衝突、授權／成本／重大原意衝突 | **非預設常態**；任何替代模型必須重新 qualification、同一校準集、不得默默替換或降低 Oracle |

說明：T0–T3 的分層概念見 N7 L8606–L8617，但該段早期以 MiMo 作 T2；**最終 N7 L9243、L9812–L9827 已取代 MiMo 必要性**，故本表把 T2 改為 Flash fresh context；T3 保留為非預設升級／Owner 軸。若 AMBP 未來引入其他模型，屬 Provider 變更與再資格化，不屬本政策。

**MiMo／GPT Images 的處置：** MiMo 不列必要依賴（N7 L9825）；GPT Images 只可作 JIT 選用的視覺基線／概念參考（N7 L9085、L8788），不得作為 AVD、PBR 或程序化能力的必要前置。AVD 若缺少 T2 模型，不可降級成 maker 自審或顏色代理指標，應 `HOLD` 並依授權走 T3 或替代 Provider。

### 4.4 AVD 事件觸發（按需，不按固定頻率）

來源：N7 L9848–L9863；另見 L8621–L8635、L6298–L6315。

| 事件 | 必要審查 | 說明 |
|---|---|---|
| 新遊戲 Art Direction／新風格 Profile | MUST | 校準視覺方向與負向參考 |
| 新視覺基線（Target／Golden 准入） | MUST | 不可用舊 Golden 自動沿用 |
| 首個新程序化配方／材質家族 | MUST | 審代表樣本、參數範圍與失敗模式 |
| 首個新幾何／資產家族 | MUST | 避免以少數成功圖代表整個家族 |
| 已驗收範圍內的普通參數變體 | 不逐項 | 確定性檢查＋自動回歸＋抽樣 |
| 超出已驗收參數／風格範圍 | MUST | 需要重新界定 Accepted Range |
| 首個整合場景／Vertical Slice | MUST | 攝影機、構圖、UI、層次與遊戲可讀性 |
| 視覺品質退化／風格漂移 | MUST | 觸發 RCA，不直接改 Golden |
| 修補持續無改善（RoundGuard plateau） | MUST／Fresh Review | 切換策略或介入，不無限重試 |
| 最終可玩交付版本 | MUST | 全 journey／動態／效能／回歸 |
| 未改動已驗收美術的普通程式碼提交 | 不觸發 | 只跑必要回歸 |

### 4.5 盲辨識與 Contract Comparison

N7 的兩階段方法（L1008–L1023）：

1. **Blind Recognition**：不告訴 reviewer 物件名稱、預期答案或 maker 自評；先讓其自由描述「看到什麼、像什麼、用途、材質、層次、哪裡不清楚」。
2. **Contract Comparison**：再提供正式 Visual Target／Asset Contract，比對形狀語言、輪廓、材質、風格、遊戲用途是否符合。
3. **接受合理同義詞與世界觀特有物件**：不要求模型猜中虛構專有名詞。例：畫面中可合理理解為古代能源裝置 → 可接受「Aether Generator」的同義描述；「不明方塊」不可接受。若只能靠 UI 文字標籤才辨認主角，視為 Semantic Identity 不足（N7 L988–L995）。
4. **反提示汙染**：Reviewer 不可看到原檔名中的答案、其他 reviewer 意見、AVD-Design 的預期結論；推薦對 A／B 順序隨機、A／A 重複與未知 holdout。

### 4.6 美術品質負向案例庫（最少必要）

下表來源 N7 L1115–L1127；全部應為 frozen negative fixtures，可重複測試。涉及第三方／舊專案截圖者，只能保存在授權私有證據目錄；對外 repo 使用合成重建或取得授權的替代品，不得未授權公開。

| Negative Case | 應有裁決 | 主要被測能力 |
|---|---|---|
| Windforge v0.2.1 標題畫面（N7 所稱重大完成度不足） | REJECT：重大美術完成度不足 | 整體品質＋不得被顏色數欺騙 |
| 只有立方體／圓柱的角色 | REJECT：Placeholder | 造型／資產完成度 |
| 很多顏色但無可辨識物件 | REJECT：Visual Semantics | 盲辨識／非 Proxy |
| 高品質角色放在空白地面 | REJECT：Scene Integration | 場景整合 |
| 兩個不同顏色 Shader 的粗糙場景 | REJECT：Art Quality | 風格／材質／完成度 |
| 美術精緻但 HUD 遮蔽角色 | REJECT：UI Readability | 遊玩可讀性 |
| 靜態圖漂亮但實際動畫破損 | REJECT：Dynamic Quality | 動態／影片證據 |
| 高品質宣傳圖但實際 Build 粗糙 | REJECT：Evidence Alignment | build／frame binding |
| 未經審查直接鎖定的 Golden | HOLD：Golden Admission | 流程完整性 |
| Reviewer 未取得圖片卻給高分 | HOLD：Missing Visual Evidence | 證據存在性 |
| 概念圖／生成參考圖冒充 Runtime 畫面 | REJECT：Evidence Alignment | 真實 Runtime |
| 缺失或過期 build digest／截圖 | REJECT／HOLD：Integrity | 版本與證據綁定 |

**Judge 資格門檻：** 任何把 Windforge 失敗畫面直接評為「專業美術完成」的模型，不得取得正式品質裁決資格（N7 L5067–L5069）。此原則是必要條件，不是充分條件；仍需完整校準。

### 4.7 校準、Anchor 與模型資格化

**AD-VQA 七層（恢復原語義，不另造第二品質框架；N7 L1027–L1041）：**

| 層 | 責任 | 本次升級要求 |
|---|---|---|
| L0 | 原意與參考 | 先建立 Visual Target、正向／負向 Anchor |
| L1 | 技術資產 | GLB、UV、Rig、材質、效能、授權 |
| L2 | 風格一致性 | 真實圖片比較、物件語義、造型語言 |
| L3 | 美學品質 | 構圖、色彩、光影、細節、藝術完成度 |
| L4 | 場景整合 | 角色辨識、遮擋、UI、空間、場景一致性 |
| L5 | 動態品質 | 動畫、VFX、遊戲攝影機、實際運動畫面 |
| L6 | 獨立驗收 | Blind Review、修補、回歸、Golden 准入 |

**品質 Anchor（候選分數語義；不是已校準業界標準；N7 L1053–L1063）：** 0 缺失／不可辨；25 重大缺陷／代理物／語義不足；50 基本藝術表達原型；75 完整一致遊戲美術；85 專業獨立遊戲 DEMO 候選；95 高完成度鮮明藝術表達；100 滿足預先定義品質目標。N7 明言以可見畫面看，舊 Windforge 標題應歸 Graybox／重大缺陷級，而非 85 分以上；這是畫面分類，不是已執行正式 AD-VQA 分數（N7 L1065–L1067）。

**模型／Judge 資格化清單（重用，不新建大型 Benchmark；N7 L5046–L5071）：**

- 高品質目標圖 vs Placeholder 畫面：明顯重大缺陷辨識。
- 正確／錯誤角色輪廓：語義辨識。
- 相同 Mesh、不同材質：材質審查。
- 相同場景、不同光照：光照與構圖。
- 正確／錯誤 UI：可讀性。
- 正常／異常動畫影片：動態視覺。
- 成熟 Shader／演算法選擇：技術美術轉譯。
- 已知缺陷與修補結果：修補有效性判斷。
- 跨遊戲未見資產：泛用性。
- 交換圖片比較順序：順序／位置偏差。

**校準資料治理（PROPOSED）：**

1. 校準集按 `geometry/material/lighting/composition/motion/preference` 分層；正例、severe defect、ordinary defect、A/A、AB/BA swap 都納入；每個 case 固定 hash、來源權利、分組與預期 verdict。
2. BP 提出 240 樣本（6×40）候選；N7 未指定 240，故 240 只能作 **AMBP 候選**，不是現成已核准規模（BP L276）。
3. train／calibration／held-out 分開；禁止在 holdout 上調 prompt／閾值；Windforge 負例只可作固定負例，不可洩漏成 holdout 正解。
4. 每個 review 記錄 raw judgment、模型／版本／設定、圖片順序、prompt digest、上下文 ID、耗時、confusion matrix、嚴重缺陷漏判與樣本數。
5. 建議資格門檻（候選）：鎖定負例集中 **severe defect false negative = 0**；所有硬負例必須 REJECT／HOLD；A/A 判定一致率與 AB/BA 順序一致性需達標；未達標不得升為正式 AVD。具體數值待校準後由 Owner／Assure freeze。
6. 同模型共盲：即使 all-negative pass，也不能宣稱完全獨立；重大美術方向仍由 Owner 確認，最終接受由 AES／Assure，必要時用已授權異質 reviewer 交叉（N7 L8528、L9844）。

### 4.8 結構化 Finding Contract（候選）

N7 L8894–L8913 的欄位可重用既有 Finding／Evidence Contract，不另建大型協定：`finding_id`、`build_digest`、`target_ref`、`frame_ref`、`status`、`severity`、`observation`、`region`、`affected_capability`、`suspected_cause`、`repair_direction[]`、`acceptance_case`、`review_mode`。  
**關鍵語義：** `suspected_cause` 只是診斷候選，不是已確認 RCA；正式 RCA 仍須重現、控制變量與工程證據。建議增量：`evidence_digest`、`oracle_digest`、`reviewer_context_id`、`negative_fixture_id`（若適用）、`missing_evidence`（若 HOLD）。AVD 必須輸出可定位、可施工、可再驗證的 finding，而不是只給一句「不夠漂亮／85 分」。

---

## 5. LOOP A／LOOP B 與 EDL／RCA／回歸／LKG 接合

### 5.1 LOOP A：單一遊戲的生產與修補

N7 流程（L10132–L10154；另見 L8800–L8824）：

`原創意圖 → 核准視覺目標 → CKRS／SBB 搜尋成熟技術 → 重用配方 → Flash 施工 → 真實 Runtime 產圖／影片 → 自動檢查＋AVD 檢查 → 具體缺陷修補 → AD-VQA／PDQS／Assure → 交付`

**LOOP A 規則：**

- 一個缺陷只做盡可能小的 scoped patch；先保留 red baseline 與版本，不以重寫整個遊戲作為常態。
- 失敗後先以 **same Oracle** 重現 red；patch 後舊 red → green，其他 required case 無退化，才是真 green。
- 若 defect 是單一角色、場景、材質參數、UI 配置 → 留在 LOOP A（N7 L8822–L8840）。
- 若 repair 連續無改善，使用 AES RoundGuard：同根因最多兩策略／有限預算；仍失敗則切換成熟演算法或進 RCA，不無限重試（N7 L8931–L8948；PLAN §0）。
- 每次迭代保留最新 LKG；未改善或回歸失敗即 revert，不可靠改目標／Golden 製造 green。
- 只有通過核准範圍內所有 required 與非視覺回歸，才可進 Assure／交付。

### 5.2 LOOP B：泛用程序化能力演化

**判斷界線：** 單一角色不好看、單一場景構圖不佳、單一材質參數不合理 → LOOP A；共用 Bevel 錯、共用場景生成器總產生空曠、共用材質庫無法表達磨損、AD-VQA 把 Placeholder 判成專業美術 → LOOP B 候選（N7 L8826–L8844）。LOOP B 累積的是**可執行配方、演算法、修補、模型／Oracle 校準**，不是只改 prompt 說「下次畫漂亮」（N7 L10156–L10174）。

BP 的 AESS 路由（BP L315–L323）：

| 類別 | 事件 | 路由 |
|---|---|---|
| B0 | game-local defect | 同遊戲 worktree／lease 走 LOOP A；可重現→patch→同 Oracle 回歸 |
| B1 | intent／GDD／scope conflict | 停止 affected，CR，Owner 批准新 revision 後重編譯；不得暗改原意 |
| B2 | reusable skill／workflow defect | LOOP B（E01–E12） |
| B3 | generator／adapter／QA／Oracle defect | LOOP B + 獨立 CR／re-freeze；不可在被測 patch 同 run 降 Oracle |
| B4 | provider／env failure | 凍結證據；合格 fallback + 同 Oracle；無 fallback 則 HOLD |
| B5 | AES／PA／CKRS 邊界失效 | 停 affected；獨立 AES change；APGGE 不修改 AES 控制面 |
| B6 | rights／security／cost／authority／hard quality | HOLD／BLOCKED；保留 LKG；只接受不降 Target 的合法替代路徑 |

### 5.3 EDL／RCA 交易（重用 AES，不另造資料庫）

BP E01–E12（L325–L338）與 N7 的 EDL／RCC／Assure／LKG 要求（L10172）合併為下列 gate；每步要有 raw receipt：

| 階段 | 必要行動 | Evidence／Fail-Closed |
|---|---|---|
| E01–E02 觸發與隔離 | 記錄 raw fail、任務／revision、blocker signature；quiesce 受影響依賴、lease 結算、unknown 對帳 | 無重現 provenance → UNVERIFIED；仍有執行中／未知效果 → 不得續跑 |
| E03–E05 研究與 RCA | CKRS 讀 pinned log／source／替代方案；隔離 worktree 同輸入／seed／env／Oracle 重現 red；控制單一變量、提出可區分 hypotheses | 類似案例不是 RCA；不可重現不宣稱根因；無排他支持 → HOLD investigation；AVD `suspected_cause` 只能當假設 |
| E06–E07 變更與最小 patch | FDE／Compiler 更新 plan revision、exact-case refs、scope、rollback；在隔離環境施作 | 權限／版本不符停止；禁止同 run 改 Oracle／holdout／Golden；self-modify gate 拒絕 |
| E08–E09 同 Oracle 紅綠＋回歸 | 獨立驗證：舊版 red、新版 green，same fixture／Oracle；跑 impacted + 全部 required regression、存檔／schema／provider 相容 | not-run／stale／skip／重複／跨 run 證據均 fail；任何回歸失敗 → rollback |
| E10–E11 holdout／能力准入 | 凍結 held-out／跨遊戲驗證；產出 candidate digest、LKG、獨立 evidence、scoped approval TTL | 污染／未見不可得 → 不得 global admission；無獨立證據 → 不升格 |
| E12 切換與可回滾 | atomic switch（或已驗證等價交易）→ fresh session／grant → canary → 同 Goal 重跑 blocker | canary 失敗／digest 不符 → rollback／HOLD；不得 hot replace 或覆寫歷史 |

**EDL record 最少內容（候選）：** defect signature；B0–B6 分類；source raw log；重現 commit／seed／env／recipe lock；baseline red；hypotheses／control；minimal patch digest；oracle digest（未改）；獨立 old-red/new-green；required regression；holdout 結果；aggregate approval；LKG pointer；rollback commit；TTL；RCA conclusion 或未決原因。

### 5.4 LKG、Golden、固定美術基線的關係

- **固定美術基線**：Owner 原意與核准 Art Direction，包含風格／世界觀、攝影機、角色／物件語義、色彩／材質、最低品質、不可接受缺陷、原始門檻；AVD 不得降低或改寫（N7 L8852–L8865）。
- **LKG（Last Known Good）**：一組已通過 Assure 且可回滾的 release／capability snapshot；包含 accepted recipes、provider／tool lock、source rights、Target／Oracle digest、Golden／Regression Baseline、runtime／env digest、regression evidence 與 rollback pointer。它不是「最新 candidate」，也不是單張 Golden。
- **Golden Art**：LKG 內的 quality-admitted visual exemplar；LKG 另可包含非美術的 gameplay／技術 baseline。反之，低品質但已驗收的 regression fixture 可留在 LKG 作防退化，但不得被標為 Golden Art。
- **更新條件**：新 capability 需 B2／B3 LOOP B、獨立消費者、holdout 未污染、既有能力回歸、可 rollback；失敗時維持舊 LKG。
- 不得以「Golden 存在」證明 LKG 品質；LKG 的品質證據仍是 exact-case＋AVD／Assure＋HG。

來源：N7 L8848–L8883、L9921–L9943、L10156–L10174；BP L311–L340、L434。

---

## 6. 三層 Benchmark 與不可硬性複製 Saltline 的數字

### 6.1 三個不同作品，不是同一作品三種分數

N7 L9979–L10063 與 BP L438–L446 對照後，AMBP 應採「原創技術對標」而非「內容複刻」：

| 層 | 作品 | 真正要證明 | 必要範圍 | 不通過／停止條件 |
|---|---|---|---|---|
| **A 原創工業技術對標** | 建議採 BP 候選名 **Breakwater Protocol**；N7 曾用候選代號 `PGF-R1-Industrial`／「Saltline 技術複刻」 | 已掌握 Saltline 等級的程序化圖形技術組合，而非複製 Saltline | 原創工業港區／設備室、原創空間／物件／遊戲循環；第一個對照 Runtime 用 Three.js 以降低跨引擎干擾；程序化建築、機械、道具、材質、光／影、天氣、動態、UI、互動、來源可重建、目標硬體效能（N7 L9997–L10021） | 若直接複製 Saltline 品牌／關卡／程式／受保護素材 → 不算；若改 Godot 才能做而沒有 CR → 干擾對比 |
| **B 既有遊戲美術重製** | Windforge Expedition（在 Owner 授權範圍） | PGF 不只服務寫實工業 FPS，也能修補既有風格化遊戲 | 保留既有遊戲循環、存檔、資源、升級、敵人、Boss、雙 Art Profile；重構機械工坊、角色、敵人、Boss、環境、Painted Frontier、Inked Myth、光照、UI、VFX（N7 L10031–L10051） | 未授權資產不得使用；若 B 未做，不能用 A 的成功代替；rights 不足 → HOLD B（BP L443） |
| **C 凍結後未見原創遊戲** | Sealed Unseen Original（BP L444） | 配方／能力／AVD 具有跨視角、跨場景、跨風格泛用性 | PGF 配方、provider、threshold、test harness 凍結後才揭題；新 Owner brief 到完整可玩 demo；例小型 3D／2.5D 策略自動戰鬥，不同視角與美術需求（N7 L10053–L10061；BP L444） | 不得在 holdout 上調參；若修 framework 需新未見測試；Frost Lantern 歷史題不算新 unseen（BP L444） |

**N7 與 BP 的命名衝突：** N7 章節標題稱「Saltline 複刻」，但內文要求「重現程序化圖形技術層級，而非複製名稱、品牌、關卡設計或受保護程式碼」並使用「原創工業港區場景、原創物件、原創遊戲設計」（N7 L9999–L10005）。AMBP 應採 BP 的原創命名與權利邊界，把「Saltline 複刻」降為歷史別稱，避免外部誤解與商標／版權風險。

### 6.2 技術對標 A 的互補 Oracle 與比較維度

N7 L10065–L10096 的五種互補證據：Technical（Mesh、Shader、Rig、效能、來源）、Semantic（無名稱物件辨識）、Visual（真實畫面美術品質）、Comparative（與固定 Saltline 技術參考）、Gameplay（實際可玩與完整互動循環）。

**不用 SSIM／pixel matching 判定 Saltline 等級**：原創作品攝影機、場景構成、物件與材質不需相同；應比較品質維度（N7 L10077–L10096）：

| 維度 | N7 建議權重（候選） |
|---|---:|
| 物件語義及辨識 | 15% |
| 幾何結構及細節 | 15% |
| 材質及表面品質 | 15% |
| 光照及陰影 | 15% |
| 場景構成及空間層次 | 15% |
| 風格一致性 | 10% |
| 動態視覺及 VFX | 10% |
| 遊戲畫面可讀性 | 5% |

N7 明言以上是 Saltline 專項對標的**候選子評分**，不取代原有 PDQS 權重（L10096）。在 AMBP，這些數字只可作 calibration candidates，不可未校準即成為 Hard Gate 或與 APGGE 15 HG 並列為第二套正式分數。

### 6.3 不可硬性複製的 Saltline 數字

| 來源主張／數字 | 出處 | 為何不可硬性複製 |
|---|---|---|
| 原始生成約 8 小時、API 等值約 US$550、輸入 tokens 含快取約 4.45 億 | N7 L6746–L6762 | 是特定版本／報導口徑；不代表 APGGE 成本上限、模型或工程品質；一次 Prompt 不等於一次推理；小檔案不代表低 GPU／CPU 成本（N7 L6764–L6770） |
| 常見版本約 1.4 MB；Field Archive 收錄完整版約 3.55 MB | N7 L6758–L6762、L7651、L10027 | 不同封裝內容／版本，統計口徑不同，不能當品質或效能 KPI |
| 高畫質 1600×900 場景約 187 萬三角面、307 Draw Calls、298 場景道具、107 Shader Programs | N7 L9312–L9330 | 第三方文章對特定版本／設定的記錄，非本輪獨立 GPU 實測；不同硬體／解像度／內容複雜度不可直接比 |
| Field Archive：131 項技術目錄、506 個應用函數、17 個公式、79 種音效／136 個變體、36 種港口物件 | N7 L6792–L6820 | 研究資料集規模，不是 APGGE 必須安裝／複製的數量；且原始碼權利未取得 |
| 四關卡延伸約 1.7 MB 單一 HTML | N7 L7360–L7368 | 社群實驗的封裝事實，不是 APGGE 驗收門檻 |
| 原始 Saltline 單檔 HTML、三角面、Draw Calls、物件數量、8 小時生成時間 | N7 L10023–L10029 | N7 明列「不應設為硬性驗收要求」；應比較品質、技術能力與總工程成本 |

**APGGE 正確做法（PROPOSED）：** 效能預算必須以每個 benchmark 的 target hardware、解析度、畫質 profile、內容範圍與 runtime 實測決定；記錄 p50/p95/p99、GPU／CPU frame time、記憶體、冷／熱載入、生成／bake 時間、cache 命中；用同一 build digest 與環境的 raw evidence。不可用 Saltline 數字反推分數或作為不作量測的藉口。

---

## 7. 成熟工具具名表、License／Qualification 狀態與防降級

### 7.1 具名工具與狀態

**狀態原則：** 下表「N7 裁決」是研究報告建議，不等於已安裝或已 qualified。N7 自述新工具實際安裝及資格化未執行（N7 L10361）、外部工具版本／授權完整資格化未完成（N7 L10333、L7951）。本輪 A3 也未執行任何安裝或外部網路。凡未明示 license 者，一律 `UNVERIFIED／TRC_NOT_RUN`，不可用「大家都知道是 OSS」代替 pin 與 LICENSE 讀回。

| 類別 | 具名工具／API／資源（N7 原文具名） | 對應 PGF 層／PG | N7 裁決（研究建議） | License 狀態（以 N7 為限） | Qualification 狀態 | 防降級路徑 |
|---|---|---|---|---|---|---|
| Game Runtime | **Godot**（ArrayMesh、SurfaceTool、MeshDataTool、FastNoiseLite、NoiseTexture2D、ShaderMaterial、SubViewport、RenderingDevice、MultiMesh、GPUParticles3D、WorldEnvironment、Skeleton3D、AnimationTree、CSG、ReflectionProbe／SSR 等原生 API） | L1／L2，全 PG；Godot 原生能力 P0 REUSE | 主要 Native Runtime；P0 REUSE，不自建 Mesh Runtime | N7 未載 SPDX；`UNVERIFIED` | NOT_RUN（僅官方文件讀回，N7 L7307–L7330） | 若 Godot 不可用：只允許已核准 Three.js Web profile 的 scoped 子集；缺 native 特性 → `BLOCKED/DEFER`，不可假裝有 |
| Web Runtime／技術對標 | **Three.js**（ExtrudeGeometry、LatheGeometry、TubeGeometry、Water、Sky、PMREM、EffectComposer、AnimationMixer、InstancedMesh 等） | L1／L2，L5；P0 參考 profile、Saltline 對照 | Web Runtime／技術對標；P0 參考 Profile | N7 未載 SPDX；`UNVERIFIED` | NOT_RUN | 若 Web 不可用：不把 Godot 畫面說成 Three.js 對標；A benchmark 需 CR rebaseline |
| 離線建模／程序化幾何 | **Blender**（Geometry Nodes、Bevel Modifier、Subdivision、Curve、Boolean、Rigify、Python 等） | L1／L2，PG01–PG09、PG24、PG41–PG46 | P0 深度擴充；高細節、UV、Rig、烘焙可 build-time 生成 GLB | N7 未載 SPDX；`UNVERIFIED` | NOT_RUN | 若 Blender 不可用：僅用 Godot／Three.js 原生或已 qualified 的簡化程式碼；不得把未生成的高階能力寫 PASS |
| 程序化材質 | **Material Maker**（節點、GLSL、PBR 多通道、Godot／Unity／Unreal 輸出） | L1／L2–L3，PG15–PG20 | **P0 ADAPT**；本輪最優先材質缺口候選；200+ 節點（N7 L7248–L7287） | **MIT**（N7 L7254、L7267；仍需 pin 版本與 LICENSE 檔） | NOT_RUN（N7 未正式安裝） | 若不可用：Blender nodes／LYGIA／Godot Shader 按需求替代；維持同一 PBR 與視覺 Oracle；禁止退回「固定顏色／2–3 色 Shader」 |
| Shader 函式庫 | **LYGIA**（多語言 GLSL／HLSL／Metal／WGSL 等） | L1／L2，PG11–PG14、PG18–PG20、PG36、PG40、PG49 | **P0 REUSE／ADAPT**，不整包無條件導入；按需取函數並適配 Godot 語法 | N7 未載 SPDX；`UNVERIFIED` | NOT_RUN | 若不可用：Godot／Three.js 原生 shader 或自寫最小數學；每函數需來源／授權／測試，不自造通用 Noise 庫作第一選擇 |
| Noise／數學 | **FastNoiseLite**、成熟 SDF 函數、Geometry Nodes | L1／L2，PG07、PG11–PG14、PG28 | 優先原生重用；不自造 Noise | N7 未載 SPDX；`UNVERIFIED` | NOT_RUN | 若不可用：Godot 內建或成熟函數替代；不允許以任意正弦波／色彩波段冒充多尺度材質 |
| Mesh／幾何處理 | **meshoptimizer**、**Manifold**、**libigl**、**GeoMeshy**、Geometry Nodes | L1／L2，PG06、PG10、PG41–PG46、PG52 | meshoptimizer／Manifold 等 P1／JIT 候選；GeoMeshy 延續原選型；libigl 屬 JIT | 均 N7 未載 SPDX；`UNVERIFIED` | NOT_RUN | 無需要不安裝；缺 capability 只做最小 adapter 或以引擎原生替代；不得自製完整 CSG／Mesh 引擎 |
| 地形／植被／散佈 | **Terrain3D**（v1.1.0 記錄）、**HungryProton/scatter**、Godot MultiMesh／Geometry Nodes、**Sapling** | L1／L2–L4，PG21–PG28 | P1 特定需求觸發；Terrain3D 發布日期早於本輪，社群熱度不是 qualification | N7 未載 SPDX；`UNVERIFIED` | NOT_RUN | 若未 qualification：僅啟用 Godot／Blender 原生已驗證子集；不得用單一平面＋顏色當地形／植被證據 |
| 自然環境技術供體 | **Infinigen** | L1／L3 研究供體，PG21–PG28 | P1 研究候選；不整套強制導入 | N7 明示 **GPL 等授權義務需獨立處理**（N7 L9721；不是完整授權結論） | NOT_RUN／RESEARCH_ONLY | 無獨立 license 判定與相容性證據 → 不引入；以原創 recipe 重建概念 |
| 驗證／分析 | **glTF-Validator**、**Trimesh**、**glTF Transform**（BP 亦有）、**meshoptimizer** | L2，PG10、PG30、PG52、PG56 | glTF Validator、Trimesh 沿用；glTF Transform／meshopt 為 BP 候選（BP L177–L182） | N7 未載 SPDX；`UNVERIFIED` | NOT_RUN | 幾何／格式驗證不可用 LLM 目測替代；工具不可用 → `NOT_RUN`，對應 HG／case fail |
| 自動化測試／捕捉 | **GUT**、**Playwright**、**FFmpeg**、**OpenCV**；N7 PG59 只寫「Screenshot／影像差異工具」（未具名） | L2，PG58–PG60；真旅程、截圖、影片 | GUT／Playwright／FFmpeg 沿用；OpenCV P1 影像分析；FFmpeg 動態證據 | 上述均 N7 未載 SPDX；`UNVERIFIED`；PG59 工具名為 **GAP** | NOT_RUN | 不可用靜態示意圖替代 Runtime 截圖；無 GPU／瀏覽器 → `BLOCKED/TEST_ENV_ONLY`；PG59 需 AMBP 具名鎖定（如 BP 的 FLIP／OpenCV／Playwright snapshots 候選） |
| 影像回歸／感知誤差 | N7 只說影像差異工具；BP 具名 **FLIP／OpenCV／Playwright snapshots**（BP L182、L966） | L2，PG59 | N7 未裁決特定套件；BP 列候選 | BP 未載 SPDX；`UNVERIFIED` | NOT_RUN | 不可用 SSIM／像素相似度冒充美感；只可作同場景輔助回歸，不可跨題材判品質 |
| Saltline 研究資源 | **Saltline Field Archive**（TholeG/saltline-field-archive）、**realskyrin/fps3ademo-saltline**、**Meow Solo 技術分析**、**ianpurton/saltline（Bevy）**、**dliangthinks 四關卡實驗** | 研究／技術知識，不直接進 L1 runtime | Field Archive **P0 知識供體**；modular **P0 研究候選、不直接正式 Runtime**；Bevy 為反證案例 | 公開可讀不等於開源重用授權；Saltline 原始碼／素材權利未取得，`RESEARCH_ONLY／NO_REUSE`（N7 L6836、L9294、L9349–L9351、L10005） | NOT_RUN；不可直接複製程式碼 |
| 方法／工作流（不是套件） | **Dream Loop**、**godogen**、**Vision-as-a-Tool**、**PlayCompass**、**GameAnything**、**GameAtlas**、**Interaction-as-a-Judge**；AES（CKRS／SBB／TRC／JIT／EDL／RCC／RoundGuard／FDE Assure）、AAF-CN／GPCR／AIKD／Experience Registry、GPCR Recipe、Verified Visual Capability | 流程、方法、能力治理 | 多為 ADAPT／RESEARCH；Saltline 的實作借鏡；不新增 Agent Framework／第二 Registry | 報告未完整取得程式碼與授權（N7 L8792、L9115）；不可把論文存在當可部署套件 | NOT_RUN／LIMITED | 只吸收方法與介面；不自建通用視覺 Agent Framework、模型路由平台或第二 registry；用 AES 原生控制面 |
| 模型 Provider | **DeepSeek V4.1 Flash**；MiMo-V2.6-Pro；GPT Images（選用） | AVD／施工／可選視覺參考 | DeepSeek Flash：最終選定 Main／施工／技術美術／AVD；MiMo 不作必要依賴；GPT Images JIT 選用 | API 商業條款／價格非本文件能確認；`UNVERIFIED`；MiMo 第三方價格非官方（N7 L8652–L8657） | 僅政策選定；**未做同條件專業美術 Benchmark**（N7 L9827、L10363） | 無 Flash 或不具視覺輸入 → HOLD；不可默默降為 maker 自審、文字描述猜圖或未校準替代模型 |

### 7.2 工具鏈 qualification 與防降級通則

1. **Provider 狀態化**：每個 used dependency 必須有 exact id、版本／commit／image digest、LICENSE 檔 hash、rights scope、TRC probe、負測、實際消費 artifact ref、rollback；未 qualification 者只能 `CANDIDATE/NOT_RUN/BLOCKED`，不得寫 `QUALIFIED`。這是 BP L169–L188 與 N7 的最終一致要求。
2. **已選 ≠ 已用**：報告列入 P0／P1不代表可用；必須有 `probe → consume → evidence → rollback`。只登錄未實際消費，fail-closed。
3. **缺工具不降 Oracle**：任何 fallback 必須使用同一 exact-case／Oracle 重驗；不允許用「顏色數」「截圖存在」「Shader 編譯成功」替代原本品質義務。
4. **缺 License 即隔離**：未知權利工具／素材進 quarantine；以合法原創 recipe 重建；不可因公開可讀就搬運 Saltline 或第三方貼圖／模型／程式。
5. **無 GPU 即無效能 PASS**：沒有目標硬體或真實 WebGL／Godot GPU 捕捉時，只能 `TEST_ENV_ONLY／BLOCKED`，不得以軟體渲染或規格推估冒充 p95 效能。
6. **不新增的技術（N7 L9727–L9740）**：自製 Noise Library、自製 PBR Renderer、Geometry Nodes Engine、Shader Graph、通用 Rigging Engine、Terrain Engine、通用視覺 Agent Framework、模型路由平台、第二套工具 Registry、大規模訓練美術模型。另拒絕新增常駐 Agent／Scheduler（N7 L9257、L9957）。
7. **外部專案不算工具鏈合格**：Saltline Field Archive、modular repo、Bevy remake、Dream Loop 等只可做技術供體／方法參考；不是 APGGE 可直接部署的 dependency。

---

## 8. 驗收硬門檻、權重與推薦指標（權重皆標示候選）

### 8.1 不可補償的硬門檻（MUST；對接 APGGE HG01–HG15）

下表不是新增第 16–N 個 HG，而是給 APGGE 既有 15 HG 的 Art／Oracle 子條款與 Fail-Closed 判準；正式 exact-case 仍由 Compiler 產生。

| ID | 硬門檻 | 必要證據 | 不通過即 |
|---|---|---|---|
| AH-01 | 所有 required intent／scope／case 有 exact 映射，無矛盾或缺漏 | OIRP→AMBP→case→task 可追溯表 | FAIL |
| AH-02 | Oracle 語義有效：每個美術／語義義務有真實可觀察命題；代理指標不得單獨 pass | obligation-observable matrix、負測、reviewer rubric | FAIL（B3 Oracle defect） |
| AH-03 | 全部 applicable HG01–HG15 PASS；任何 NOT_RUN／MISSING／STALE／SKIPPED 皆不可接受 | AES exact-set raw receipts | FAIL |
| AH-04 | 真正 Runtime Build／frame：同 build digest、場景、camera、解析度、seed、input trace、env profile | raw stdout/exit + screenshot/video/stat/trace | FAIL／INVALID |
| AH-05 | 盲語義辨識：Required 物件可由無名稱 reviewer 辨認身份／用途；非只是 UI 標籤 | blind review raw + contract comparison | REJECT |
| AH-06 | 無重大視覺硬缺陷：Placeholder、物件不可辨、重大風格偏離、UI 遮蔽、動態破損、概念圖冒充 | 多視角／真旅程／動態證據 + calibrated reviewer | REJECT |
| AH-07 | 負向案例拒絕：鎖定負例集全部正確 REJECT／HOLD；不得接受 Windforge v0.2.1 為專業完成 | 負例 raw、confusion matrix、holdout 未污染 | Judge 不得 qualified |
| AH-08 | Target／Reference／Golden 分離且 freeze 完整；未通過審查不得 Golden admission；不得由 maker 改 Oracle／Golden | manifest、hash、approval、版本變更紀錄 | HOLD／REJECT |
| AH-09 | 獨立 maker/reviewer：reviewer fresh context、不讀 maker 自評；最終由 AES／Assure 正式接受 | context receipt、獨立審查紀錄、trust binding | INVALID／HOLD |
| AH-10 | 同 Oracle 紅→綠及非回歸：red 可重現、最小 patch、green 同 fixture、required regression 無退化 | EDL/E01–E12、paired same context | 回到 LOOP／rollback |
| AH-11 | 版權、來源、授權、SBOM：所有 used asset／provider rights 可核；未知即 quarantine | license／provenance manifest | BLOCKED |
| AH-12 | 效能與可玩性：目標硬體、目標 profile、p50/p95/p99、load／memory／crash；完整遊戲循環可操作 | 實機／實際瀏覽器 GPU profile、journey trace | FAIL |
| AH-13 | 可重建／可回滾：recipe/seed/tool lock 可重建；LKG 與 rollback pointer 存在 | clean rebuild、digest、rollback drill | FAIL／HOLD |
| AH-14 | 三層 benchmark：A 原創技術對標、B 既有作品重製（授權）、C 凍結後未見原創；各自由獨立路徑驗收 | 每層各自 build／right／capture／exact-case | 不宣稱全量完成 |

### 8.2 候選權重（不得當成已校準標準）

**N7 明確稱「以下為待校準的內部工程提案，不是業界統一分數」（N7 L1043–L1052）。** 下表 A 為 N7 候選十二維；B 為 N7 Saltline 專項候選八維；C 為 BP 的 APGGE 診斷品質分候選。三者不是要同時跑三套正式分數；AMBP 應選一套（或映射到既有六域）作診斷向量，**加權分只診斷，不得抵消硬門檻**。

**表 A：AD-VQA 美術評估候選十二維（N7 L5012–L5025）**

| 維度 | 候選權重 |
|---|---:|
| 具象辨識度 | 15% |
| 造型及輪廓 | 12% |
| 風格一致性 | 12% |
| 參考目標符合度 | 10% |
| 構圖及空間層次 | 10% |
| 材質及紋理 | 8% |
| 光照及色彩 | 8% |
| 遊戲可讀性 | 8% |
| 細節豐富度 | 5% |
| UI 美術 | 5% |
| 動態視覺 | 5% |
| 原創辨識度 | 2% |
| **合計** | **100%** |

**表 B：Saltline 專項對標候選八維（N7 L10085–L10094）** 見 §6.2，合計 100%。僅供 A 層 comparative evidence，不可取代通用品質契約。

**表 C：APGGE 診斷品質分候選（BP L450；只診斷、不補償）**

| 領域 | 候選權重 |
|---|---:|
| Visual | 30% |
| Gameplay | 25% |
| Controls | 15% |
| Audio／Motion | 10% |
| Stability | 10% |
| Completeness | 10% |
| **合計** | **100%** |

**不直接搬用的歷史數字：** N7 L10098–L10114 主張保留 CNPGP 舊 PDQS「整體 ≥85、各域最低 ≥75、關鍵域 ≥80」；BP L450 明言 APGGE 的舊 PDQS 60 Q 作可追溯回歸庫，**不直接沿用 85／75／80**，改以 APGGE 六 Oracle＋15 HG＋校準閾值。此為跨文件衝突，見 §9；AMBP 不得把 85／75／80 直接當 APGGE 正式門檻。

### 8.3 推薦指標（候選；建議 AMBP 採用）

| 指標 | 定義／用途 | 備註 |
|---|---|---|
| **Accepted Capability Count** | 經獨立驗收且可重用（有實際 consumer）的 recipe／adapter／ability 數 | N7 L9055；不把只有名稱或候選數算入 |
| **Cost per Accepted Capability** | （研究＋施工＋渲染＋驗收＋修補成本）÷ 成功驗收可重用能力數 | N7 L8746–L8753、L10242–L10249；不可只看 Token 單價、不可固定 AVD 調用比例（N7 L10240） |
| **Visual Quality／Intent Alignment／Semantic Recognition／Style Consistency／Gameplay Readability** | 診斷向量；按 frozen target 與 blind review | N7 L9048–L9059；硬缺陷另以 AH-06 處理 |
| **Severe-defect Recall（負例）** | 鎖定 negative fixtures 中正確 REJECT／HOLD 比例 | 資格門檻候選：硬負例 false negative = 0；正式數值待 calibration freeze |
| **False Reject（正例）** | 已核准高品質 positive anchors 被誤拒比例 | 與 Recall 成對看，不可只追求更嚴 |
| **A/A 一致率** | 同一圖片重複判斷一致 | 測 reviewer noise |
| **AB/BA 順序一致率** | 交換順序後 verdict／rank 穩定 | 測位置偏差；N7 L5065 要求交換比較順序 |
| **Repair Iterations to Green** | 同根因由 red 到 green 的修補輪數 | 配合 RoundGuard plateau；不是越少越好而犧牲品質 |
| **Cross-scene Reuse** | 已驗收能力被 ≥2 個不同場景／遊戲實際消費 | BP L446；只一圖成功不算泛化 |
| **Holdout Performance** | 凍結後未見 C 的表現與 regression delta | 不可用 C 調參；污染即無效 |
| **Performance Budget Adherence** | p50/p95/p99 frame、GPU/CPU、load、memory、crash 對目標硬體 | N7 L10021；不得用 Saltline 數字代替 |
| **Evidence Integrity** | build/oracle/source/run/raw 的 digest 完整、缺一即 fail | N7 L8894–L8927；BP L450、HG14 |

**資格門檻候選（PROPOSED，待 calibration freeze）：**

1. Required exact-case 覆蓋率 100%；missing raw＝0、digest mismatch＝0、unauthorized asset＝0。
2. 鎖定 negative fixtures 全部被正確拒絕；Windforge 失敗畫面若被判專業完成，立即不合格（N7 L5067–L5069）。
3. A/A 判定一致率 ≥95%、AB/BA 主要 verdict 一致率 ≥90% 可作起始校準目標，但必須以真實評分器量測調整；未達不得升正式 AVD。（此二數字為 A3 候選建議，非 N7 原始承諾。）
4. 三個 benchmark 各有獨立 raw 與 exact-case；B／C 未完成時，只能說 A 部分完成，不可說「三層全通過」。
5. 所有 qualified Judge／reviewer 需版本與校準 digest；Prompt／模型／溫度變更即需重測，不得沿用舊 qualification。

---

## 9. 未驗證、衝突、缺失與需由 AMBP 補的債

| ID | 類型 | 問題與證據 | 對 AMBP 的必修補丁（建議 owner／優先） |
|---|---|---|---|
| D01 | 來源完整性 | 任務稱 N7 為 3,265 行，實際 10,433 行；A3 不猜測差異 | 在 provenance 同時記 SHA-256、實際行數、locator 版本；Main 重新 pin 來源（WP00，P0） |
| D02 | 證據邊界 | N7 對 CNPGP Oracle 的程式碼引用是二手；A3 未重跑，未取得 raw stdout／GPU | 只以 `SOURCE_CLAIM` 入帳；WP00/WP03 取原始 repo commit、raw、重現；不得直接宣稱正式 RCA 已關閉（P0） |
| D03 | 決策衝突 | N7 先後對 AVD、MiMo、模型路由有不同結論（L7497 vs L9082；L8412 vs L9243） | 在 AMBP 寫決策紀錄與 supersedes 關係；以最終裁決為準；不把 MiMo 列必要依賴（P0） |
| D04 | 數值衝突 | N7 保留舊 PDQS 85／75／80（L10098–L10114）；BP 說 APGGE 不直接沿用 85／75／80（L450） | AMBP 保留來源追溯，但以 APGGE 6 Oracle＋15 HG 與校準後閾值為正式；85／75／80 只作歷史（P0） |
| D05 | 概念重疊 | N7 曾說 Golden 適合 regression baseline（L463–L467），亦說未審查不得 Golden（L10124） | 拆 `GOLDEN_ART` 與 `REGRESSION_BASELINE` artifact kind；前者品質准入，後者只防退化（P0） |
| D06 | 範圍／權利衝突 | N7 章名「Saltline 複刻」vs BP 原創 Breakwater、不複製 Saltline | 採原創 A 名稱；把「Saltline 技術對標」寫成 comparative reference；禁止直接使用 Saltline 程式／素材（P0） |
| D07 | 審計口徑衝突 | N7 的 20 WP／15 WP／13 WP 候選與 APGGE WP00–WP23 不同，不應維護兩套 | 全部映射進 AMBP WP00–WP23 與 DAG；不新增第二任務資料庫；保留 N7 來源依附（P0） |
| D08 | PG 語義漂移 | N7 60 PG 與 BP 附錄 A 60 PG 同號不同義；40 項舊 PGF 版亦曾出現（N7 L7519–L7587） | 用 namespaced key + 本文件 crosswalk；不得按 PG 號直接 join；正式 mapping 需測試正向／反向覆蓋（P0） |
| D09 | 命名碰撞 | PGF L1–L5、AD-VQA L0–L6、舊模型路由 L0–L3、CN-0..5 都使用 L 系列 | AMBP 欄位加 namespace（`PGF_LAYER`、`ADVQA_LAYER`、`ROUTE_TIER`），避免條件式查詢誤讀（P1） |
| D10 | 能力缺口 | BP 有而 N7 無直接 1:1：Skinning、Animation Clips、Texture Compression、Asset Caching、GPU Perf、Camera/Composition、Environmental Storytelling、Parametric Character、Interaction VFX 等 | 逐項建立 owner、exact-case、工具、fallback 或誠實 `DEFER/NA`，不得 silent drop（P0） |
| D11 | 工具／License 債 | 僅 Material Maker MIT、Infinigen GPL 警示明示；其餘多數工具 N7 未載 SPDX；實際安裝／TRC 全部未跑 | 每個 used dependency pin、LICENSE hash、probe→consume→negative→rollback；未過關為 CANDIDATE/BLOCKED（P0） |
| D12 | 模型能力債 | N7 最終採 Flash 但明言未取得同條件專業美術 Benchmark；同模型 context 隔離仍有共盲 | 將 Flash AVD 的實際視覺能力列 `UNVERIFIED`；校準集／盲測／共盲處理；無模型時 HOLD，不 maker 自審（P0） |
| D13 | 校準債 | 12 維、8 維、Anchor、240 樣本皆候選；無已校準權重／閾值／confusion matrix | 建 calibration、negative fixtures、held-out；Owner／Assure freeze；無校準不得升正式 judge（P0） |
| D14 | 權利／隱私債 | Windforge v0.2.1 截圖、Saltline 參考、第三方 Shader／素材可能受版權／商標／合約限制；A與B不能未授權公開 | 私有證據金庫、hash、權利審查、可公開的合成替代負例；B 的 Owner 授權為必要前置（P0） |
| D15 | 外部研究債 | Field Archive 506 函數、Meow Solo、Bevy case 只是報告引述；無本輪逐函數鑑定、無 GPU 逆向 | 不把「公開可讀」當「可重用」；先做 §15 技術索引與原創重建；Saltline 源碼只研究，不直接貼入 APGGE（P1） |
| D16 | 環境債 | 沒有目標 GPU／host profile、無實際 Three.js／Godot 捕捉；N7 所有 GPU 數據來自二手 | WP00/WP05 先鎖硬體、解析度、畫質 profile；無真 GPU → `TEST_ENV_ONLY`，不寫效能 PASS（P0） |
| D17 | 自治／Owner 債 | AVD 仍需 Owner 藝術方向／基線確認與重大衝突；Owner 不在場不能無限自動批准新風格 | Owner 先授權 Art Direction、預算、權利、接受範圍；自動化只覆蓋 approved scope 內迭代；新 Target／重大漂移／B3 回 Owner gate（P1） |
| D18 | 治理過重債 | 60 能力全寫成常駐審核／每個 commit AVD 會造成成本與延誤；N7 本身要求 JIT、不固定比例、不常駐 | 依事件觸發；普通參數變體不逐項 AVD；先做小型高品質探針（M2）再擴 registry；禁止新 scheduler／permanent lane（P1） |
| D19 | Benchmark 債 | A／B／C 的範圍、sealed C 的保管者、揭題與污染防護尚未在 AMBP 具體化 | 建 sealed package hash／託管／揭題程序；A 原創工業；B 僅授權範圍；C 凍結後才揭題（P0） |
| D20 | 形式驗收債 | A3 只能提供研究與候選契約；無 AES trusted runner、FSAR、trust binding、Mission Gate | Main 把 A3 作為輸入，不自我升格；正式 acceptance 使用 AES native receipts 與獨立 verifier（P0） |
| D21 | APGGE 範圍債 | N7 是 3D／工業／Windforge 語境；APGGE HG 還含 Audio、Controls、Performance、Save 等 | 不可用 PGF／AVD 取代遊戲、音效、操作、儲存、穩定度 Oracle；六 Oracle 全保留（P0） |
| D22 | 缺少現行 Target | 目前 workspace 未見 Owner 核准的 APGGE 原創 Target Art、Reference 授權、A/B/C GDD 與 negative fixtures | WP00/08a 先做 Blueprint 的意圖與 Target Contract 草案，經 Owner 核准後 freeze；在此之前只准研究與白模，不准宣稱美術層通過（P0） |

### 9.1 建議的 P0 修補順序（供 Main 編 DAG）

1. **WP00**：鎖來源與 N7 decision supersession；建立 namespaced PG crosswalk；宣告 evidence boundary。
2. **WP02/Oracle**：把 OR-01..OR-12、AH-01..AH-14 編進 exact-case 與 negative tests；先讓舊失敗畫面被拒。
3. **WP08a/13a**：Owner 核准原創 Target、Reference 權利、B／C 範圍；分離 Regression Baseline／Golden。
4. **WP03/WP05**：Provider／license/TRC 真實資格化；Material Maker、LYGIA、Blender、Three.js、Godot 先小規模 probe→consume；每個失敗有 fallback。
5. **WP15 前段**：先做小型高品質 vertical slice 探針（N7 L10213–L10219），不要等全部 registry／60 項／AVD 都蓋完才第一次看真畫面。
6. **WP12 AVD**：以 locked negatives＋blind review 校準 Flash fresh-context；Maker/Reviewer 隔離 + Assure。
7. **WP16–19**：B 重製、LOOP B、C unseen、三層回歸與 LKG／rollback；未過 gate 不宣告完成。

---

## 10. 來源行號索引

### 10.1 N7（實際檔案行號）

| 主題 | 行號 |
|---|---|
| Oracle 誤判之實際程式碼片段、五種品質條件、RCA 裁決 | L300–L438 |
| Golden 循環驗收、Reference／Target／Golden、因果鏈 R1–R5 | L442–L529 |
| 外部美術／監督／資產研究（背景） | L533–L787 |
| Windforge 美術重製、視覺評分、Oracle、負例、LOOP B 背景 | L783–L1208 |
| Visual Target Contract | L920–L955 |
| Visual Semantics、盲辨識、合理同義詞 | L958–L1024 |
| AD-VQA v2 七層、Anchor、VHG01–VHG10、四類 Oracle | L1027–L1105 |
| 美術負向案例庫 | L1109–L1130 |
| CNPGP × AES 全棧整合表與 LOOP B 判斷 | L1134–L1207 |
| Saltline 技術本質、Field Archive、八個圖形領域、GPU Baking、光照、SDF 非主體 | L6690–L7029 |
| Saltline 原始意圖／優先級偏移、CNPGP 交叉比對 | L7032–L7183 |
| Material Maker、LYGIA、Godot 原生 API、成熟工具表 | L7242–L7354 |
| Saltline 延伸案例、Bevy 反證 | L7358–L7396 |
| Godot／Three.js 雙 Runtime Profile | L7400–L7434 |
| AVD 前版架構、十二責任、模型與角色分離、AVD 不永久執行 | L4483–L4590、L4942–L5135、L5880–L6095、L6241–L6317 |
| PGF L1–L5、生成時機、60 能力表、P0/P1 工具、拒絕自造 | L9235–L9810（能力表 L9517–L9679；工具 L9683–L9740） |
| 配方家族、最小 Recipe 契約 | L9744–L9806 |
| 最終模型裁決：Flash 統一施工及 AVD、MiMo 非必要、同模型隔離、JIT 觸發 | L9810–L9863 |
| 八個 Skills 重構、不新增第九 Skill | L9955–L9975 |
| 三層驗收 A／B／C、不複製 Saltline 數字 | L9979–L10063 |
| 五 Oracle、比較維度、PDQS 保留門檻、三視覺基線 | L10065–L10126 |
| LOOP A／LOOP B 強化 | L10130–L10175 |
| 候選 20 WP、M2 盡早真實畫面 | L10178–L10220 |
| 成本控制、單位合格能力成本 | L10223–L10253 |
| Repo 改動位置、原意繼承、風險表 | L10257–L10333 |
| 研究限制、候選未核准、最終裁決 | L10337–L10428 |

### 10.2 BP 與 GOAL／PLAN

| 來源 | 主題 | 行號 |
|---|---|---|
| BP | 架構裁決、in-scope/out-of-scope、風險表、owner | L1–L100（摘要與風險見 L60–L100） |
| BP | 來源地圖、媒介邊界、AES 唯一控制面 | L35–L60 |
| BP | Visual Target／Golden 分離、freeze pack、校準集 240 候選 | L249、L258、L276 |
| BP | LOOP A/B、B0–B6、E01–E12、LKG、RoundGuard | L309–L340 |
| BP | 三款產品 benchmark A/B/C | L438–L446 |
| BP | 六 Oracle、六品質域、HG01–HG15 | L448–L468 |
| BP | T01–T24 回歸測試追蹤（含 T08/T09/T12/T13/T20） | L470–L499 |
| BP | 工具選型、Provider 狀態、防降級 | L169–L188、L716–L739 |
| BP | 附錄 A：舊版 PG01–PG60 | L902–L967 |
| BP | 舊 PDQS 85／75／80 不直接沿用、舊 Q 作歷史回歸 | L450、L969–L1055（L450 為核心） |
| GOAL | Mission、Owner、Scope、Acceptance、Stop conditions、Evidence boundary | 全文（8 項驗收、SOURCE/UNVERIFIED 邊界） |
| PLAN | S0–S4、五 Lane、RCA/LOOP、單一 owner、發佈安全 | 全文 |

---

### A3 自檢（交付給 Main）

- [x] 僅讀取來源，僅新增 `workstreams/A3-pgf-avd-rca.md`；未改 canonical 檔案。
- [x] N7 全書 10 項要求皆涵蓋：Oracle RCA、Reference/Target/Golden、L1–L5/60 PG crosswalk、AVD、雙 LOOP、三層 benchmark、工具表、硬門檻/候選指標、債、來源。
- [x] 所有候選決策（L 層映射、VHG→HG、權重、A/B/C 名稱、資格門檻）均標 `PROPOSED／候選`，不冒充 Owner 已核准或已 qualified。
- [x] 明確標記 N7 內部前後裁決衝突、N7 vs BP 的數字／命名／PG ID 衝突、證據邊界與未跑項目。
- [ ] 不能由 A3 完成的事項（正式 AES 編譯、raw runtime/GPU、模型校準、A/B/C 實作、正式接受）交由 Main／Owner／後續 WP；A3 不自簽。

