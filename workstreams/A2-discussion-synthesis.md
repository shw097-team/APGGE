# A2 — APGGE × AES 討論文件綜整

> 角色：A2（非 canonical 討論彙整子代理）。本檔只彙整來源，不宣告 canonical AMBP、正式驗收或產品 PASS。
> 主來源：`C:\Projects\Agent_Workspace\APGGE_Workspace\source\APGGE × AES_討論.md`（7,771 行；SHA-256 `ba9408359825954690cc0a637a79bce734cb09ece60138634a3b543e3299bd71`）。
> 證據邊界：以下裁決均為討論文件內的**提案／候選／裁決文字**；除特別標明外，皆屬 `DISCUSSION_ONLY / NOT_RUN / UNVERIFIED`，不得升級為正式 PASS。本文聚焦 L5788–7771，並回溯全檔相關段落。

## 1. 最新 Owner 意圖與原始意圖演變

### 1.1 演變鏈

| 時間／出處 | Owner 要求 | 意圖增量 |
|---|---|---|
| 21:39，L9–30 | 以 `CODEX + DEEPSEEK V4.1 FLASH` 研究 Saltline 成熟程序化圖形技術、工具與複刻方法；優先外部成熟共識、不自造輪子。 | 原始錨點是「Saltline 級程序化圖形」與指定模型組合；「複刻」指技術能力，不是取得受保護內容的授權。 |
| 22:12，L1478–1496 | 要求 AI Agent **客觀驗收自身交付物**是否達 Saltline 級，並用真正有效的自迭代 LOOP 改善到使用者美術目標。 | 從「能生成」升級為「能驗證、能自主改善」。 |
| 22:34，L2948–2968 | 100% 外部技術／工具／素材優先，忽略 CNPGP×AES 的歷史包袱，進行無歷史包袱重構。 | External-First 與去除歷史耦合。 |
| 22:43，L4118–4133 | 客觀鑑定 PGF／AVD 重構文件是否有可抽取價值，抽取整合並交付 Saltline 級原創遊戲。 | 從全盤忽略轉為「選擇性抽取」，保留有效領域資產。 |
| 23:25，L4789–4806 | 可另建獨立「AI 程序化圖形技術遊戲引擎」，重新命名、採用專業術語，仍最大化搭配 AES；並再次明示原始意圖（L4799）。 | 新產品獨立成立；保留非專業使用者無痛產出完整遊戲的初衷。 |
| 23:40，L5788–5799 | 整合整篇討論，提出完整展開、可執行的 `APGGE × AES` 方案。 | 收斂為最新全域 APGGE 工程整合方案（L5848 起）。 |

### 1.2 最新 Owner 意圖（彙整）

- 非遊戲專業使用者只給自然語言創意、玩法與美術偏好，AI Agent 自主交付**完整可玩、高品質的原創遊戲 DEMO**，涵蓋圖像、玩法、視聽、操作性與完整遊戲循環（L5862–5866、L6861–6881、L7758–7766）。
- APGGE 採 **Greenfield 獨立新專案、External-First、AES 唯一工程控制面、Code-Native 程序化圖形、自主品質改善、三層泛化驗收**（L5868–5885、L7683–7700）。
- 不以 Skills、Provider、文件、規格或工具數量當成功指標；成功標準是可實際交付好看、好玩、好操作的成品（L7764–7766）。
- 保留「Saltline 技術標竿」精神，但最新方案轉為**原創作品 + 美術重製 + 未見原創遊戲**三層證明，而非複製 Saltline 作品本身（L7128–7293）。

> 邊界：最新 Owner prompt 是要求完整方案；其後 L5848–7771 的內容是助手提出之**候選工程方案**，原文自認尚非正式 Compiler 編譯、Owner 核准或工程接受的 AMBP（L7703–7724）。本次「AES 全棧 LOOP」的 Owner 正授權才是後續升格來源。

## 2. 採用／拒絕／降級／延後決策表

| 主題 | 決策 | 內容 | 行號 |
|---|---|---|---|
| 產品路線 | **採用** | APGGE 獨立 Greenfield 新專案；CNPGP 僅選擇性抽取，不 Fork／不原地改名升級。 | L5870–5885、L6200、L7685–7688 |
| 工程控制面 | **採用** | AES 為唯一控制面；Native Codex 提供 Goal/Plan/subagent/worktree；不建第二 Scheduler／Mission State Machine。 | L5879、L6313–6325、L6996、L7507–7509 |
| 外部技術策略 | **採用** | External-First／Reuse-First；只補遊戲領域整合，不重造通用引擎或 Agent 基礎設施。 | L5922–5930、L7511–7517、L7760–7762 |
| 主圖形 Runtime | **採用** | Three.js + TypeScript + Vite + WebGL2；以 Stock Three.js 為穩定基準。 | L3239、L3251–3255、L6041、L6240、L6074 |
| ThreeNative | **降級為候選** | 優先複用 Starter / Scene Loop / Input / Physics / Terrain / MCP / Playtest；不把其自有 Renderer 設為強制依賴。 | L6022–6043、L6241、L7690 |
| Greenware | **P0 候選，非鎖定** | 0.1.5 優先驗證的 Agent 程序化資產工作台；須過 GW01–GW12 才准入。 | L5998–6004、L6242、L6548–6611、L7691 |
| Blender／Material Maker | **採用為成熟保障** | 保留 Blender DCC/Geometry Nodes/Rig 與 Material Maker 建置期 PBR 材質；不因 Greenware 而廢除。 | L6002、L6243、L6611、L7692 |
| 自研引擎／工作台 | **拒絕** | 否決自研底層圖形引擎、自建 AAF-CN 資產工作台、通用資產 SDK、自建大型 Provider Registry。 | L5872、L5996、L6202–6203、L7688 |
| 模型角色 | **採用最新分工** | Codex 負責工程施工/整合/修補；DeepSeek V4.1 Flash 負責美術方向與獨立視覺監督；AES 最終接受。 | L6205、L6211、L6671–6685、L7693–7694 |
| MiMo-Pro | **拒絕** | 不列必要依賴；早期已否定，PGF/AVD 最新版亦取消。 | L989、L1397、L4383 |
| Godot | **降級／限定用途** | 不作首版主 Runtime；保留 P1 Native Profile 與 Windforge 的 Godot Runtime，不重寫既有玩法。 | L3241、L5270、L6201、L7232 |
| WebGPU／TSL、Babylon.js | **延後** | WebGPU/TSL 為 P1 後續升級；Babylon.js 為 P1/P2 替代技術來源，非首次品質前置。 | L3255、L5271、L6092–6101、L3240 |
| Kiln | **降級為技術供體** | P1 ADAPT；已宣布 Greenware 為後繼，保有其 JS 資產/Harness 價值但不作長期唯一依賴。 | L6079、L6221、L4322–4339 |
| GeoMeshy | **延後** | 最終矩陣列 P2 DEFER；早期為 P1 候選，不進首版關鍵路徑。 | L6084（對照 L3194、L3284） |
| 60 PG 能力 | **採用為地圖，JIT 導入** | 保留六大類 PG01–PG60；不當 60 個自研模組或首版全建 KPI；只承認被遊戲實際消費的能力。 | L4297–4314、L6204、L6394–6488、L7696 |
| Strict／Hybrid | **分流採用** | Strict Code-Native 為正式對標模式；Accelerated Hybrid 僅在使用者另外授權後可用，且不能證明 Strict 能力。 | L3057–3073、L6511–6534、L7697 |
| 雙 LOOP | **採用並映射 AES** | LOOP A 改善作品、LOOP B 改善共用能力；共用 AES 既有 Goal/Plan/EDL/Oracle/FSAR，不另造狀態機。 | L2321–2359、L5449–5492、L6992–7054、L7699 |
| 品質驗收 | **採用多維硬門檻** | 六品質領域權重僅供診斷；六種互補 Oracle + 15 Hard Gates；不可用平均分抵銷硬失敗。 | L5500–5517、L7058–7103、L7698 |
| 三層 E2E | **採用** | A：Saltline 級原創；B：Windforge 美術重製；C：封存未見原創遊戲；三層合起來才構成產品級證明。 | L7128–7293、L7700 |
| 24 WP | **採用為施工清單** | M0–M5 展開 24 WP；M1 是早期止損里程碑；QA 從 M1 介入，Holdout 能力凍結後才跑。 | L7397–7461 |
| 先框架後遊戲 | **拒絕** | 反對先完成全部框架、60 能力、所有 Skills 才首次看畫面；M1 就要有專業品質真實場景。 | L6209、L7419–7421 |
| 一鍵全 Runtime 即時生成 | **拒絕／改為分流** | 改 Build-time / Load-time / Runtime / GPU / Cached 混合時機；保留可重建原始碼即可算 Code-Native。 | L6208、L6511–6525 |
| PDQS 高分即品質 | **拒絕** | 舊 PDQS 85.20 與舊 15/15 HG 不代表 Saltline 級美術；改用真實多維品質驗收。 | L1400、L1688–1739、L6206 |
| 固定工期／成本保證 | **拒絕** | 無實測工期與成本資料，不承諾固定 7/15 天或定額成本。 | L5667、L7701 |
| 首版全平台／全引擎／全類型 | **拒絕** | 首版集中 3D／2.5D 高品質原創 DEMO；不先做商業平台上架、SaaS、多人後端、自研編輯器、通用模型訓練。 | L3257、L5260、L5278、L7639 |
| Saltline 內容複製 | **拒絕** | 只學程序化幾何、GPU 紋理、PBR、光照、貼花、音效與效能策略；不複製受保護內容或未確認授權程式碼。 | L6045–6057、L7183 |

## 3. 主技術選型與備援

| 領域 | 主選型／角色 | 備援／替代 | 狀態與限制 |
|---|---|---|---|
| Runtime／建置 | **Three.js + TypeScript + Vite + WebGL2**（L3239、L3253、L6074–6076） | Babylon.js P1/P2；Godot P1（Windforge/Native）；WebGPU/TSL P1；ThreeNative 為框架供體（L3240–3242、L5270–5271） | 主基準裁決；P0 不等於已安裝或已驗證。 |
| 遊戲框架／模板 | ThreeNative Starter Kits、Scene/Game Loop、Input Mapping、Playtest（L6022–6035） | Stock Three.js + 自建最小領域接合（L6041、L6240） | P0 候選，先隔離比較，不在正式專案維護兩套重複 Runtime（L7483–7491）。 |
| 程序化資產 | **Greenware 0.1.5** CLI/SDK/MCP，Build-time 生成 GLB（L5934–5996、L6548–6586） | Blender + Geometry Nodes / Python；Kiln P1 技術供體；ThreeNative 素材模組（L6002、L4322–4353、L6221） | P0 候選；未安裝、未執行、未過 TRC/GW01–GW12。 |
| 幾何運算 | Three.js Geometry、BufferGeometryUtils；Manifold、three-bvh-csg、three-mesh-bvh（L3276–3288、L6081–6083） | GeoMeshy P2 DEFER；Blender；Mirage 僅世界生成配方（L6084、L3221–3227） | 外部成熟能力優先；不自研幾何核心。 |
| 材質／Shader | **Material Maker**（建置期 PBR）；Three.js PBR/PMREM/Sky/EffectComposer；LYGIA、FastNoiseLite、webgl-noise（L6089–6101、L3289–3306） | Blender Shader Nodes；Procedural Texture Lab P1；MaterialX/glslify P1；MaterialCreator P2；WebGPU/TSL P1（L6098、L3304–3310） | PBR 材質主線；EffectComposer 與 postprocessing 擇一，不並存兩套（L3329）。 |
| 世界／場景 | Three.js Instancing/LOD/Water/Sky；ThreeNative Terrain；Three.js/Instanced 場景組合（L3335–3337、L6434–6443） | Blender Geometry Nodes、Noise、Spline、Scatter（L6436–6441） | 以 Saltline 工業場景配方優先。 |
| 玩法／物理／NPC | Rapier、Three.js AnimationMixer、Three.js 狀態模型（L6107–6114、L5306–5316） | Yuka、recast-navigation-js、FSM/Behavior Tree/Utility AI 成熟方法（L5308–5310、L6883–6891） | 不每 Frame 呼叫 LLM；NPC 用明確狀態與動畫控制。 |
| 音訊／UI／Game Feel | Web Audio API、ZzFX、HTML/CSS；GSAP/React 按需求（L6108–6114、L5306–5316） | Tone.js P1；WAV/Opus（L6111、L5332） | 音訊、UI、Game Feel 是首版正式需求，不是附屬品（L5320）。 |
| 自動測試／觀測 | Playwright、Vitest、fast-check、FLIP、OpenCV、Spector.js、FFmpeg、glTF Validator（L6116–6128） | Pixelmatch；Three Renderer Info；PerceptualSimilarity P1；DINOv2/OpenCLIP P2；RenderDoc P2（L3491–3507、L6129–6132） | P0 工具多為候選/尚未在本案實際 TRC；影像相似度不得直接判跨作品美術高下（L7077–7079、L3526）。 |
| 視覺模型 | **DeepSeek V4.1 Flash**（官方名 `deepseek-flash`）美術方向與獨立視覺 QA（L6671–6685） | 校準失敗時僅供改善建議；改由確定性 Oracle + Owner Art Contract + AES 接受（L6819–6821） | 評審資格待取得；校準 240 例與門檻為候選，未實測（L6792–6819、L7694）。 |
| 研究／工程施工／接受 | CKRS 研究；Codex 工程施工；AES 正式接受（L6671–6681、L7507–7509） | 無第二控制面；AES 上游缺陷另行授權處理（L7031） | CKRS 原生 CLI 未完整執行（L7711–7724）。 |

## 4. 三 Benchmark 定義與不可複製 Saltline 邊界

| 驗收 | 定義／範圍 | 工程證明 | 行號 |
|---|---|---|---|
| **A：Breakwater Protocol**（Saltline 級原創） | 候選原創第一人稱探索行動；Three.js；高細節工業港區／設備區／室內設施；10–20 分鐘；探索、設備互動、任務、挑戰；初始 ≥30 資產家族、≥16 PBR 材質、≥40 貼花/標示；**Strict Code-Native**。 | 高品質程序化圖形直接生產。 | L7134–7183、L7289 |
| **B：Windforge Expedition／Windforge Remake**（既有遊戲美術重製） | 保留既有規則、探索/資源循環、升級/修復、戰鬥/結局、Save/Load、功能回歸；重製角色、敵人/Boss、機械工坊、地形、PBR/NPR、UI/動畫/VFX 與兩種真正獨立 Art Profile；**保留 Godot Runtime**。 | 既有遊戲美術修補與跨 Runtime 資產生產。 | L7185–7234、L7290 |
| **C：未見原創遊戲**（Sealed Holdout） | 配方／工具／Skills 基線凍結後，由使用者提供全新創意；題目不得提前給施工 Agent；建議小型 2.5D／3D 策略、自動戰鬥或探索類，且美術/玩法明顯不同；正式題目尚未指定。 | 泛化能力與非專業使用者端到端生產。 | L7236–7283、L7281–7291 |

### 不可越過的 Saltline 邊界

- Saltline 是**技術標竿**：可學程序化幾何組合、GPU 材質生成、PBR、環境構圖、動態光照、貼花、合成音效與效能策略（L6045–6055）。
- 不直接複製受保護內容、遊戲名稱、場景配置、原始碼；不得將未確認授權的程式碼列為產品依賴（L6057、L7183）。
- 官方展示與社群投票只是開發者自報或優先排序訊號，不代表 APGGE 已達同等品質或正式資格（L5969、L6220、L6230）。
- Saltline 的檔案大小、三角面數、Draw Calls、生成時間僅作對標資料，不直接複製為 APGGE 硬門檻（L7612）。
- Strict 驗收不得用合法預製素材替代應具備的生成能力；Hybrid 作品不得拿來證明 Strict（L3367、L6534）。
- Benchmark A 的候選圖片只是方向參考，不是已生成畫面（L7168）；三款作品的品質證據尚未產生。

## 5. 24 WP 與 60 PG 在討論中的補充／差異

### 5.1 24 Work Packages（M0–M5）

| 里程碑 | WP 與交付 | 關鍵補充 | 行號 |
|---|---|---|---|
| M0 Clean Foundation | WP00 AES/工具身分核對；WP01 獨立 Repo/README/AGENTS；WP02 產品契約及 AMBP 真編譯 Bundle；WP03 External-First SBB-LI/TRC 工具准入。 | 明確加入 AES 版本/Hash/授權對齊；先完成契約與工具准入，不繼承 CNPGP 強制依賴。 | L7401–7408 |
| M1 First Professional Scene | WP04 Three.js/ThreeNative 基線；WP05 Greenware GLB；WP06 Material Maker/Shader PBR；WP07 工業 Professional Scene。 | **最重要早期止損里程碑**：先產出真的專業品質場景，不等全部框架與 60 能力完成。 | L7410–7421 |
| M2 Complete Vertical Slice | WP08 GDD/Art Contract；WP09 核心玩法與關卡；WP10 角色/動畫/互動；WP11 音訊/UI/Game Feel。 | 從場景升級到完整核心循環與視聽體驗。 | L7423–7431 |
| M3 Autonomous QA & Refinement | WP12 Playwright 真實遊玩；WP13 多視角/診斷 Capture；WP14 DeepSeek 評審校準；WP15 Oracle/負向案例；WP16 AES EDL Red→Green。 | 明確新增實際模型校準與 Oracle 負測；同 Oracle 無回歸才可留下。 | L7432–7440 |
| M4 Full Game & Cross-game | WP17 Breakwater 完整原創；WP18 Windforge Remake；WP19 LOOP B 配方沉澱；WP20 Sealed Holdout。 | 補上跨作品能力沉澱與封存未見題目；Holdout 必須能力凍結後才執行。 | L7442–7449、L7461 |
| M5 Formal Delivery | WP21 全範圍回歸；WP22 AES FSAR/Mission Gate；WP23 v0.1.0 封裝 Plugin/Source/Build。 | 正式接受綁定與可重建、可安裝、可回滾封裝。 | L7451–7457 |

**相對前版差異**：

- 前版為 18 WP／M1–M6（L5601–5661）；最新版明言「由 18 WP 展開為 24 WP，加入 Greenware、AES 版本對齊、Oracle 負測及實際模型校準」（L7399）。
- 最新版重排為 WP00–WP23，新增/具體化 WP00 身分核對、WP02 真編譯、WP03 首批工具准入、WP05 Greenware、WP06 材質、WP13 Build 一致 Capture、WP14 校準、WP15 負向案例、WP19 LOOP B、WP20 Holdout、WP21–23 正式封裝（L7397–7457）。
- 依賴安排補充：QA 從 M1 同步介入；M4 僅代表完整閉環整合，不代表品質測試延後；正式依賴仍由 AES Compiler 產生（L7461、L5665）。

### 5.2 60 項程序化圖形能力（PG01–PG60）

| 類別 | 編號與代表範圍 | 討論補充 | 行號 |
|---|---|---|---|
| A Procedural Geometry & Modeling | PG01–PG10：Primitive、Bevel、Extrude、Lathe、Sweep/Loft、Boolean/CSG、SDF、Surface Deformation、UV、Topology | 主源改為 Three.js/Greenware/Blender/Manifold/Meshopt 等外部具名工具。 | L6400–6413 |
| B Procedural Materials & Textures | PG11–PG20：PBR、Noise、Albedo、Normal/Height、ORM、Wear、Rust/Dirt/Wet、Decal、Atlas/Tiling、NPR | 主要落在 Material Maker、LYGIA、FastNoiseLite、glTF Transform、GLSL/Blender。 | L6415–6428 |
| C Procedural World & Environment | PG21–PG30：Terrain、Biome、Modular Architecture、Industrial Families、Vegetation、Scatter、Road、Layout、Storytelling、Collision/Nav | 以 ThreeNative/Noise/Greenware/Geometry Nodes/Graph/WFC/Rapier/Recast 消費。 | L6430–6443 |
| D Lighting, Rendering & Composition | PG31–PG40：Direct/Indirect、Environment、Shadow、AO、Sky、Fog/Volumetric、Water、Tone Mapping、Bloom、Composition | 優先 Three.js 原生、PMREM、EffectComposer、Sky/Water/後製，不自造 Render Graph。 | L6445–6458 |
| E Characters, Animation & Dynamic Effects | PG41–PG50：Parametric Character、Rig、Skinning、Clips、Blending、IK、Procedural Motion、Particles、Weather、Interaction VFX | Greenware/Blender/glTF/AnimationMixer/Code Recipes/GPU Shader。 | L6460–6473 |
| F Optimization, Production & Verification | PG51–PG60：Instancing、LOD、Culling/BVH、KTX2/Basis、Cache、Determinism、Multi-view Review、Runtime Capture、Visual Regression、GPU Profiling | PG57–60 明確映射 Greenware、Playwright、FLIP/OpenCV、Spector/CDP；驗收側完整化。 | L6475–6488 |

**相對前版差異**：

- 前版已定 PG01–PG60 六大類並裁決「保留全部能力分類、按遊戲需求啟用、只承認被消費能力」（L4297–4314）；最新版不新增編號，而是給每項能力指定優先外部技術來源（L6394–6488）。
- 最新版再次強調 60 項是能力覆蓋目錄，**不代表首版要建 60 個自研模組**；依 Saltline 對標需求 JIT 導入，不把數量當 KPI（L6398、L6490、L6204）。
- **缺口提示**：全文檢索無字面 `60 Q`／`Q01`–`Q60` 路由表（0 命中）；討論文件只有 60 項 PG 能力地圖。`60 Q` 的正式映射若存在，須由 Main 從其他來源補齊，不得以 PG 冒充 Q。
- **15 HG 提示**：早期有 15 項 Vision Hard Gates `VHG-01`–`VHG-15`（L2569–2589），最新版另有最終 `HG01`–`HG15`（L7081–7099）；兩組不是同一張表，Main 應以藍圖／最終 AMBP 的 HG 編號為準並保留映射。

## 6. 歷史衝突與裁決

| 衝突 | 歷史版本／歧異 | 最新裁決 | 行號 |
|---|---|---|---|
| AES／Compiler／FDE 版本 | CNPGP 綁 AES 0.9.0、Compiler 0.4.0、FDE 0.2.0；AES 現行 0.11.0／r12、Compiler 0.5.0、FDE 0.4.0；CKRS 掛載 0.7.0／產品 pin 0.6.0。 | 新專案以 AES 0.11.0／r12 為候選基線；WP00 先證版本/樹/digest/授權，不得只改版本字串；CKRS 差異不得假設相容。 | L786–878、L1768–1777、L5186–5194、L6177–6194、L6901–6917 |
| 模型角色 | 早期角色表把 DeepSeek 同時列 Main/Maker、AVD-Design、AVD-Review，Codex 僅 Host；PGF/AVD 舊文也讓 DeepSeek 承擔施工與美術。 | 版本優先序：Codex 工程施工/整合/修補；DeepSeek 美術方向與隔離上下文視覺 QA；AES 接受。DeepSeek 多角色不等於獨立真理。 | L976–991、L4381–4414、L6205、L6211、L6671–6685 |
| MiMo-Pro | 是否成為必要模型依賴。 | 不採納；不新增必要依賴。 | L989、L1397、L4383 |
| 3D／2D 範圍 | Saltline 為 3D；後期提 3D／2.5D；Holdout 允許 2.5D／3D 策略/自走/探索。 | 首版集中 3D／2.5D 高品質 Web 遊戲；不承諾首版全遊戲類型；純 2D 不是核心主線。 | L3257、L5260、L5278、L7279–7283 |
| Godot vs Three.js | 舊 CNPGP/Windforge 綁 Godot；外部重構一度可不綁 Godot。 | Three.js 為首版主基準；Godot 保留 P1 Native/既有 Windforge；不維護兩套重複 Runtime。 | L3233–3242、L5260–5278、L6201、L7232、L7491 |
| Greenware vs Kiln／ThreeNative／自建工作台 | 曾規劃自建 AAF-CN；Kiln 先被視為 P1 技術供體；ThreeNative 曾被視為素材/框架候選；其後 Kiln 宣布 Greenware 為後繼。 | Greenware P0 候選、Blender 成熟保障；Kiln 保留技術供體；ThreeNative 優先複用框架/MCP；不自建通用工作台。全部須過資格，非即時鎖定。 | L5998–6004、L6221、L6241–6245、L4322–4353、L6548–6611 |
| Strict vs Hybrid | 初版提出 Strict 與 Accelerated Hybrid；Hybrid 曾明言是提案、非 Owner 核准需求變更。 | Strict 為正式對標；Hybrid 只在使用者另外授權時使用，且不能證明 Strict；Build-time 生成仍可屬 Code-Native。 | L3042–3073、L3354–3367、L6511–6534 |
| CNPGP 原地重構 vs 新引擎 | 前段要求 CNPGP 深度重構；後段問是否獨立新建。 | APGGE 獨立 Greenfield；CNPGP 僅抽取知識/程式/證據，不 Fork 或原地改名。 | L2960、L4797–4799、L5870、L6200、L7685–7688 |
| 是否自造控制面／雙 LOOP 狀態機 | 早期 VQEL／LOOP 曾設計自有狀態機與 27 個候選 WP。 | 一律映射 AES 現有 Goal/Plan/EDL/RCC/FSAR/Oracle Lock；不自建 Scheduler、狀態機或第二套治理。 | L2635–2695、L2701–2756、L6196–6208、L6996、L7507–7509 |
| 分數／舊 PASS vs 真實品質 | CNPGP README 曾報 PDQS 85.20、15/15 HG、75 QA。 | 舊分數與舊 PASS 不能證明 Saltline 級；改六領域診斷 + 六 Oracle + 最終 15 HG + 負向案例 + 校準。 | L1688–1739、L2569–2606、L7058–7124 |
| 全 Runtime 生成 vs 混合時機 | 早期外部素材與 Code-Native 的邊界不清。 | 採 Code-Native × Hybrid Generation Timing（Build/Load/Runtime/GPU/Cached）；保留可重建原始碼；Hybrid 素材分流。 | L3042–3073、L3350–3367、L6208、L6511–6525 |
| 定案 vs 候選 | 最終文件自稱完整展開方案，但結尾明言尚非正式 AMBP。 | 討論文件只提供提案；後續須由本次 Canonical Main 編譯、來源反查、補證、Owner 授權後升格。 | L5862–5888、L7703–7724、L7728–7766 |

## 7. 具體工具／標準／流程清單與狀態

### 7.1 工具與技術（討論案狀態，非資格結果）

| 類別 | 具體項目 | 討論狀態 |
|---|---|---|
| 核心 Runtime／語言 | Three.js、TypeScript、Vite、WebGL2 | P0 主線／REUSE 裁決（L3253、L6074–6076） |
| 程序化資產 | Greenware 0.1.5、Blender、Geometry Nodes、Blender Python | Greenware P0 候選；Blender P0 成熟；皆待實際 TRC（L5998–6004、L6242–6243） |
| 遊戲框架／模板 | ThreeNative（Starter Kits、Scene/Loop、Input、Physics、Terrain、Asset/Animation MCP、Playtest、AGENTS） | P0 候選／優先複用，不鎖 Renderer（L6022–6043、L6241） |
| 資產供體／運算 | Kiln、ThreeNative Asset Library、Manifold、three-bvh-csg、three-mesh-bvh、glTF-Transform、meshoptimizer | Kiln P1 ADAPT；ThreeNative 逐項分流；其餘 P0/P1 REUSE（L6079–6083、L6099–6100、L6221） |
| 延後／特殊工具 | GeoMeshy、Mirage Engine、Procedural Texture Lab、MaterialX、glslify、MaterialCreator | GeoMeshy 最終 P2 DEFER；Mirage P1 選擇性配方；PTL P1；MaterialX/glslify P1；MaterialCreator P2（L3168、L3221–3227、L6084、L6098、L3304–3310） |
| 材質／Shader | Material Maker、Blender Shader Nodes、LYGIA、FastNoiseLite、webgl-noise、Three.js PBR/PMREM/Sky/EffectComposer/GTAO/SSAO/Bloom | P0 成熟／主線；Material Maker 建置期首選（L6089–6101、L3289–3323） |
| 玩法／物理／AI | Rapier、AnimationMixer、Yuka、recast-navigation-js、FSM/BT/Utility AI、IndexedDB/JSON | Rapier/AnimationMixer P0；Yuka/Recast P1；NPC 不逐 Frame 用 LLM（L6107–6114、L5306–5316、L6883–6891） |
| 音訊／UI | Web Audio API、ZzFX、Tone.js、GSAP、HTML/CSS、React 按需求 | Web Audio/ZzFX P0；Tone/GSAP P1（L6109–6114、L5306–5314） |
| 自動測試／擷取 | Playwright、Vitest、fast-check、NVIDIA FLIP、OpenCV、Spector.js、FFmpeg、Khronos glTF Validator | P0 主線候選（L6118–6128、L3489–3500） |
| 影像／效能輔助 | Pixelmatch、Three Renderer Info、CDP、PerceptualSimilarity、IQA、DISTS、SSIM/MS-SSIM、PSNR、DINOv2/OpenCLIP、ImageReward、RenderDoc | P0/P1/P2 分層；ImageReward 非最終 Oracle；RenderDoc P2；不一次導入全部模型（L1985–2001、L3489–3509） |
| 有界最佳化 | Optuna（參數）、pymoo（多目標） | P1；只做參數型改善，不把結構型美術問題全交給隨機搜尋（L7035–7041、L6130–6131） |
| 模型／研究 | Codex、DeepSeek V4.1 Flash（`deepseek-flash`）、CKRS 0.6.0（相容性待核） | Codex 工程施工；DeepSeek 待資格；CKRS 原生未完整跑（L6671–6685、L7709–7724） |
| 控制面 | AES Goal/Plan/Subagent/Worktree/OIRP/AIKD/Compiler/SBB-LI/TRC/FDE/JIT/RCC/FSOC/Oracle Lock/EDL/FSAR/LKG/Mission Gate | 全棧消費裁決；每任務按 JIT 標 `INVOKED/NOT_TRIGGERED/BLOCKED/SKIPPED_BY_POLICY`（L6920–6946） |
| 拒絕項 | 自研渲染/遊戲引擎、通用資產 SDK、第二套 Scheduler、MiMo-Pro、直接複製 Saltline、PDQS 高分代驗收 | 否決／不採納（L5872、L5996、L6996、L6206、L7688） |

### 7.2 標準／格式

- Runtime 3D：glTF 2.0／GLB、Metallic-Roughness PBR；色彩 sRGB/Linear；世界尺度公尺與座標軸；KTX2/Basis、Meshopt；WAV/Opus；GLSL ES（後續 WGSL/TSL）（L5322–5342）。
- 工具與資料介面：CLI／SDK／MCP；JSON Schema；SPDX；Git＋Lockfile＋SHA-256；顏色與尺度約定（L5324–5338）。
- 工程規格：OpenSpec、mise、AES 正式契約與 Blueprint Compiler；`draft` 領域契約不是對外宣稱已存在的原生 Schema（L6617、L6913–6914、L6948–6974）。

### 7.3 流程／工程規則

1. **8 個專業 Skill + 啟動入口**：`apgge` 與 game-design、procedural-graphics、technical-art、gameplay-programming、audio-ui-game-feel、asset-pipeline、game-qa、autonomous-refinement；不是 9 個永久 Agent（L6331–6347）。
2. **12 階段遊戲生產**：S01 Intent → S02 Design → S03 Research → S04 Planning → S05 White-box → S06 Asset Production → S07 Visual Integration → S08 Experience → S09 Playtesting → S10 Refinement → S11 Acceptance → S12 Delivery（L6844–6859）。
3. **8 步資產管線**：Asset Spec → Existing Recipe Search → Procedural Authoring → Multi-view Review → Structural Validation → Runtime Export → In-game Verification → Validated Asset Library（L6540–6546）。
4. **4 個 AES 接面**：A Intent/Blueprint；B Research/Acquisition；C Execution；D Assurance/Delivery（L6948–6974）。
5. **雙 LOOP**：LOOP A 作品改善（Baseline/Oracle/Finding/Patch/After/Evidence/Regression/Disposition）；LOOP B 僅升格共用配方、工具接合、Skills、QA；狀態 `IMPROVED/REGRESSED/PLATEAU/BLOCKED/ACCEPTED` 只屬領域結果（L6998–7031）。
6. **JIT 視覺監督**：新美術方向、首資產/材質家族、首整合場景、Vertical Slice、超出已驗收參數、視覺回歸、最終 Build 必須；合格範圍普通變體抽樣（L6776–6790）。
7. **停止／回滾**：固定 Oracle；不接受重大退化；LKG；連續三輪無實質改善轉 RCA；預算到頂保留可恢復狀態且不降門檻（L7043–7054）。
8. **快取鍵**：`K=H(S,V,P,R,E)`＝程序化源碼 digest、Provider 版本、生成參數、Seed、環境；優先原生 Cache，不自建通用 Cache Server（L7558–7578）。
9. **負向案例**：Placeholder、精美截圖但不可玩、資產未進 Runtime、動畫穿模、HUD 遮擋、掉幀、無法失敗恢復、偷換攝影機、改 Oracle、未授權素材、舊截圖驗收、評審未見畫面，全部應被拒絕（L7105–7124）。
10. **AGENTS.md 核心規則**：AES 唯一控制面；External-First；保留程序化來源/參數/Seed；不把匯入成品冒充 Code-Native；真實畫面＋獨立視覺＋確定性測試；禁未執行宣稱 PASS（L7493–7544）。

## 8. 風險、未驗證／缺口、不得升級為正式 PASS 的事項

### 8.1 討論案自列風險

| 風險 | 處置（討論案） | 行號 |
|---|---|---|
| Greenware 版本過新（0.1.5） | Pin、隔離驗證、Blender 替代 | L7620、L6219–6230 |
| ThreeNative Renderer 變動 | Stock Three.js 基準、候選隔離 | L7621、L6041 |
| AES／CKRS 版本差異 | WP00 身分、樹、契約核對 | L7622、L6916 |
| 視覺模型錯誤 PASS | 校準、負向、獨立證據 | L7623、L6792–6821 |
| 資產／範例／衍生作品授權不明 | TRC、SPDX、拒絕未授權；Greenware Core Apache 2.0、Blender Add-on GPL3+，範例/第三方角色另核 | L7624、L6004、L6609 |
| 高品質資產不能進 Runtime | 要求 Runtime Consumption | L7625、L5906–5912 |
| 只對單一作品最佳化 | Sealed Holdout | L7626、L7236–7283 |
| 自主改善不收斂 | 有界預算、RCA、LKG | L7627、L7043–7054 |
| 過度自建／治理過重 | External-First Gate；首版不做非必要平台/編輯器/SaaS | L7628、L7637–7641 |
| 美術與玩法互相退化 | 多維 Oracle、Hard Gates、回歸 | L7629、L7058–7103 |
| 第三方工具執行程式不可信 | Sandbox、權限隔離、來源審查 | L7630 |
| 工具升級品質漂移 | 隔離升級、同 Oracle 回歸 | L7631、L7047–7048 |

### 8.2 明確未驗證／缺口

- **CKRS 原生未完整跑**：找不到可執行 `ckrs.py`；只用了 CKRS 0.6.0 三個 Skills、外部搜尋、GitHub Connector 與附件交叉比對（L7709–7714）。
- **研究覆蓋不足**：七份附件未逐行完整語義審計（約 28,000 行）；未完整觀看與驗證獨立影片；未建立近兩月 Star/下載/熱度排行（L7717–7719）。
- **工具未落地**：未安裝 Greenware、ThreeNative；未跑 DeepSeek API、GPU 渲染、AES 完整 E2E；未建立或修改任何 APGGE/CNPGP/AES Repo（L7720–7722）。
- **多項仍是候選**：24 WP、品質權重、校準門檻、首款作品代號、Repo 結構、首版範圍均是提案（L7721）。
- **DeepSeek 未校準**：240 例、缺陷辨識 ≥90%、嚴重召回 ≥95%、A/A 與 A/B 一致性 ≥90% 等皆未實測；Alias 可能由新後端承接，正式記錄回傳模型身分（L4400、L6683–6685、L6792–6819）。
- **效能門檻未綁硬體**：1920×1080、60 FPS、三畫質、p50/p95/p99、冷熱啟動等僅為初始建議；最低可接受效能須綁實際硬體/作品（L7596–7612）。
- **硬體／Shader 相容未證**：Greenware 預覽需 WebGPU，與 Three.js WebGL2 Runtime 分開驗證，不能假設天然相容（L6247）。
- **`60 Q` 缺失**：討論文件無 Q01–Q60 路由；有待 Main 以藍圖補齊。最終 15 HG 與早期 VHG-01–15 亦非同一表，須明確映射。
- **驗收表內容不完整**：L7647–7657 的 DoD 區塊在匯出文字中只見 `# / [重設]` 控制元件殘片，無可執行的完整勾選條目；不可把該段當正式檢查表。
- **尚未有遊戲證據**：三款 Benchmark 皆未生成、未執行、未做負向測試、未做 FSAR/Mission Gate；A 的參考圖也非遊戲截圖（L7168、L7285–7293）。

### 8.3 不得升級為正式 PASS 的清單

1. AES `loop status`／`loop audit` 成功只屬 `STRUCTURAL_PASS_ONLY`，不是遊戲 Mission 已合格（L6988）。
2. Greenware/ThreeNative 展示、官方效能宣稱、社群票數只供候選排序，不是 TRC qualification（L5969、L6220、L6230）。
3. DeepSeek 未完成獨立校準前，不具正式美術品質接受權（L6819–6821）。
4. 舊 CNPGP PDQS 85.20、15/15 HG、75 QA 不構成 APGGE 的 Saltline 級證據（L1688–1739）。
5. 靜態截圖、圖片 SHA、色彩數量、存在 GLB、Shader 編譯成功、模型自評，都不構成完整遊戲品質 PASS（L7101、L6748–6774）。
6. 本次 A2 僅整理文件，無實作、無執行、無獨立重跑；所有結構檢查與工具狀態最高只能標為討論證據／`NOT_RUN`。
7. 最終產品 release、AES 正式 Mission Gate、host authenticity、`J5`、正式遊戲驗收均未完成，不得在未經 Main/Owner 真正驗證前宣稱。

## 9. 精確章節／行號來源索引

- **總文件**：`source/APGGE × AES_討論.md`，7,771 行；標題 `# Saltline技術研究評估`（L1），結尾 `# 第二十一篇｜APGGE × AES 最終整合藍圖`（L7728–7771）。
- **Owner prompts／意圖**：L9–30、L1478–1496、L2948–2968、L4118–4133、L4789–4806、L5788–5799；原始意圖明示 L4799。
- **最新全域方案 L5848–7771**：第一篇定位 L5858–5890；第二篇外部研究/選型 L5892–6157；第三篇歷史整合/衝突 L6159–6249；第四篇產品架構/權威 L6251–6327；第五篇 Skills L6329–6377；第六篇五層/60 PG/Code-Native L6380–6535；第七篇 Greenware/Recipe L6538–6667；第八篇 DeepSeek/Art/校準 L6669–6823；第九篇遊戲生產/最低範圍/NPC L6825–6895；第十篇 AES 全棧 L6897–6990；第十一篇雙 LOOP L6992–7056；第十二篇品質/Oracle/15 HG/負向 L7058–7126；第十三篇三層 E2E L7128–7295；第十四篇 Repo/封裝 L7297–7395；第十五篇 24 WP L7397–7463；第十六篇初始化/AGENTS L7465–7547；第十七篇成本/效能 L7550–7614；第十八篇風險/治理 L7616–7643；第十九篇交付 L7645–7677；第二十篇裁決/證據邊界 L7679–7726；第二十一篇結論 L7728–7771。
- **歷史脈絡**：AES/角色/複製邊界 L786–878、L972–1021、L1378–1402；客觀驗收/工具/LOOP L1684–1777、L1911–2022、L2321–2359、L2569–2697；External-First/Godot vs Three L2998–3074、L3231–3370；PGF 60 PG/Kiln/ThreeNative/DeepSeek L4293–4420；獨立新引擎/AES/18 WP L4789–5669。
- **決策關鍵行**：5969、5998–6004、6041–6057、6118–6132、6196–6211、6232–6247、6384–6534、6588、6792–6821、6899–6988、7058–7124、7134–7291、7399–7461、7681–7724。
- **核心裁決摘要**：最終結論 L7756–7766；研究狀態 `(LIMITED)` L7705–7724。
- **關鍵詞檢索備註**：`licensing` 0 命中（文件統一用「授權」）；`owner` 小寫 0 命中（皆作 `Owner`）；`60 Q`／`Q01` 0 命中；`A/B/C` 字面 0 命中（實際見第 13.1–13.3 節「驗收 A／B／C」）；`unseen` 1 命中（L5578，最新版主要用「未見原創」／Sealed Holdout）。

