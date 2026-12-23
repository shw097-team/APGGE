# A1 — APGGE × AES 全量施工審查 RCA：產品／Runtime／PG／測試語義

> **Lane**：A1（產品／Runtime／PG／測試語義）  
> **工作區**：`C:\Projects\Agent_Workspace\APGGE_Workspace`  
> **審查基線**：`main` @ `4256dabc2a58c6f54822b5685194576017d6b330`（`Stabilize E2E timing for SwiftShader CI`）  
> **方法與邊界**：唯讀檢查 `src/`、`tests/`、`public/`、指定 `docs/`、`package.json`、藍圖與兩份報告；未修改產品程式、未執行 commit/push、未讀取或輸出憑證。本 Lane 僅輸出本研究報告，不代替正式驗收或 AES Mission Acceptance。  
> **證據標記**：**FACT**＝直接由現行檔案與行號可證；**HYPOTHESIS**＝有技術依據但未隔離驗證；**UNVERIFIED**＝本 Lane 未重跑／未取得實機證據。

---

## 0. 執行摘要

1. **APGGE 0.1.1 是可建置、可玩的真實 Three.js 參考切片**，不是只有文件或空殼：具備共用 Runtime、3 個遊戲入口、10 個程序化幾何建構器、12 個 CanvasTexture 材質家族、Web Audio 合成、可序列化狀態機、HUD、存檔與 Chrome E2E 測試碼。（`package.json:10-28`、`vite.config.ts:7-19`、`src/engine/runtime.ts:18-69`、`src/engine/geometry.ts:46-302`、`src/engine/materials.ts:4-164`）
2. **完整藍圖與正式驗收仍未完成**：正式裁決與兩份來源報告一致為 FAIL-CLOSED。關鍵是 **60 PG 為數值計算器且 Runtime 消費 0/60**、Benchmark B（Godot Windforge 重製）與 C（外部封存 Holdout）均不存在、沒有實體目標 GPU 與盲視覺驗收證據，而非否定已存在的 Web 原型。（`src/main-menu.ts:46-50,65-66`；`docs/IMPLEMENTATION-REPORT.md:69-81,138-142`；藍圖 `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:438-468,904-967`）
3. **本次新增／強化的具體產品瑕疵（FACT）**：
   - Runtime HUD 仍把 Windforge／Signal Vault 標成 `Benchmark B`／`Benchmark C`，與選單、README、GDD 的「不是 B／C」聲明直接矛盾。（`src/games/windforge/world.ts:69-74`、`src/games/holdout/world.ts:69-74` 對比 `src/main-menu.ts:18-31`、`docs/GDD.md:35-36,48-49`）
   - Windforge 與 Holdout 的存檔反序列化缺少完整狀態不變量；Holdout 甚至沒有任何「非法存檔」單元測試；Breakwater 也缺 `cells + repaired ≤ 3` 與 `timeRemaining ≤ 300` 等語意檢查。（`src/games/windforge/state.ts:395-511`、`src/games/holdout/state.ts:394-532`、`src/games/breakwater/state.ts:204-297`、`tests/unit/holdout-state.test.ts:1-82`）
   - 軟體渲染燈光預算以遍歷順序「保留前 3 盞 PointLight」，在 Breakwater 會刪除控制台／電池／閘門功能燈，在 Holdout 會刪除第 3 個 relay 與玩家燈；Windforge 完全未呼叫限光，軟體環境最多約 15 盞 PointLight。（`src/games/breakwater/world.ts:214-270`、`src/games/holdout/world.ts:85-87,165-178,226`、`src/games/windforge/world.ts:53,153,174-180,388`、`src/engine/geometry.ts:308-316`）
   - 所有鏡頭只在建立時設定 aspect；`GameRuntime.resize()` 只改 renderer，不會更新任何 camera，視窗比例改變後畫面會拉伸。（`src/engine/runtime.ts:40-43`；`src/games/breakwater/world.ts:92`、`src/games/windforge/world.ts:66`、`src/games/holdout/world.ts:65`）
4. **測試證據是混合路徑而非完整無輔助旅程**：E2E 確實有真實 keyboard/HUD 操作，但 Breakwater/Windforge 的勝利流程依賴 `debug.teleport`；Windforge 的 HUD save/load、R 修復、Space、Shift 與 Holdout 的滑鼠點擊、F 攻擊、Space 捕獲、M 靜音未被 E2E 覆蓋。既有「68 assertions」中 36 項是 9 張截圖各 4 項像素代理門檻，其餘 32 項才是直接斷言。（`tests/qa/e2e.mjs:53-113,166-499`）
5. **測試可證與不可證必須分層**：現行 E2E 可證局部 Chrome/SwiftShader 啟動、特定輸入路徑、狀態轉移、存檔 round-trip 與非空白畫面；不能證實體 GPU 60 FPS、無 teleport 完整玩家旅程、語義美術品質、音訊品質／同步、controller/pause、Benchmark B/C 或正式 AES 驗收。

---

## 1. 以檔案與行號列證的實際能力清單

### 1.1 建置、入口與依賴

| 能力 | 證據 | 實際結論 |
|---|---|---|
| Multi-page Vite 建置 | `package.json:10-17`；`vite.config.ts:7-19`；`index.html:10-11`；`breakwater.html:10-12`；`windforge.html:10-12`；`holdout.html:10-12` | 有 menu + 3 遊戲入口；`npm run build` 做 `tsc --noEmit && vite build`；E2E 需先有 `dist`，單獨 `npm run test:e2e` 不負責 build。 |
| Runtime 依賴 | `package.json:19-28` | 僅 Three.js 0.188.0 為執行期相依；Vite/TS/Vitest/Playwright-core 為開發測試相依。無遠端 API 或 Runtime Agent 呼叫。 |
| 原生資產 | `public/` 僅 `favicon.svg` 與 `PLAYABLE-README.txt`；`src/` 無非 `.ts/.css` 資產；各 world 以 `THREE.*Geometry`、`CanvasTexture`、Web Audio 建構 | 現行遊戲主體可列為 **Strict Code-Native 的程式面證據**；授權、權利與正式來源驗收不在本 Lane 範圍（UNVERIFIED）。 |
| TS 檢查範圍 | `tsconfig.json:4-18` | `strict: true`、覆蓋 `src` 與 `tests`；未開 `noUnusedLocals/Parameters`。 |

### 1.2 Runtime、輸入、音訊、HUD

| 能力 | 證據 | 實際範圍與限制 |
|---|---|---|
| WebGL Runtime | `src/engine/runtime.ts:18-38` | `WebGLRenderer` antialias、high-performance、`preserveDrawingBuffer`；透過 `WEBGL_debug_renderer_info` 偵測 SwiftShader/llvmpipe/software；軟體時 pixelRatio=0.5、關閉 shadowMap；硬體上限 DPR=2、PCFShadowMap、ACESFilmic。無 WebGL context-loss 復原。 |
| 遊戲循環 | `src/engine/runtime.ts:45-69` | RAF；`dt = clamp(..., 0, 0.12)`（可變步長）；累加 elapsed；500 ms 視窗估 FPS；先排下一帧再 update/render。無固定 timestep、無 pause、無時間倍率／重播。 |
| 視窗縮放 | `src/engine/runtime.ts:40-43,91-95` | 只重設 renderer pixelRatio/size；不通知世界更新 camera aspect；三個 camera 都在世界建立時固定 aspect（Breakwater `world.ts:92`、Windforge `world.ts:66`、Holdout `world.ts:65`）。 |
| Runtime metrics | `src/engine/runtime.ts:76-88`；`src/engine/core.ts:8-18` | 提供 fps、frames、elapsed、triangles、calls、points、lines、viewport；不含 frame-time percentile、GPU memory、load time、shader switch 或 memory。 |
| 鍵鼠輸入 | `src/engine/input.ts:10-90` | window keydown/up、blur 清 keys、canvas pointerdown 嘗試 requestPointerLock、drag/pointer-lock 差異累積 look；Arrow/Space preventDefault；`blur` 未清 `pressed` 或 look 累積。無 touch/gamepad。 |
| 程序化音訊 | `src/engine/audio.ts:1-130` | Web Audio oscillator/gain/filter/buffer synthesis：`tone/chord/noise/startAmbient(harbor|desert|vault)`；無外部音檔。noise buffer 用 `Math.random()`（`:66,:100`）；無音量、pause、位置音訊或事件／波形證據。 |
| HUD | `src/ui/hud.ts:17-116`；`src/ui/styles.css:65-303` | 共用儲存/載入/聲音/重新開始、目標、stats、toast、勝敗 overlay、Play Again；事件經 `window` CustomEvent `apgge:restart`。無 pause、設定、音量、focus trap；`toast` 未取消前一個 timeout（`:81-85`）。 |
| 無障礙 | `src/ui/styles.css:32-35,478-487` | 有 `:focus-visible` 與 `prefers-reduced-motion` CSS；canvas 有 aria-label（HTML），無鍵盤焦點管理／對比／完整 accessibility 驗收。 |
| QA debug surface | `src/engine/core.ts:20-29,71-73`；`src/main-menu.ts:87-100`；各 world `publishDebug` | 無條件寫入 `window.__APGGE__`；正式 build 仍暴露 `load()` 與可變 `debug.teleport/...`（Holdout teleport 甚至可繞過 AP／終局，見 `holdout/world.ts:449-457`）。 |

### 1.3 三個遊戲的實際循環、控制與存檔

| 遊戲 | 實際玩法循環／勝敗 | 輸入控制 | 存檔與失敗關閉 | 主要證據 |
|---|---|---|---|---|
| **Breakwater Protocol** | 固定種子 `20261223`；48×46 平台；3 個能源電池、3 個 breaker console、2 個 hazard 圓；300 秒遊戲時鐘與 stability 100；收集→修復→開 gate→在 gate 半徑內按 E 或到達 gate 後方自動撤離；time=0 或 stability=0 敗。 | WASD、滑鼠拖曳／pointer-lock look、方向鍵 look、Shift sprint、E/F interact、R（結束後）或 Shift+R 隨時重啟、M 靜音；HUD buttons。 | localStorage key v2；包裝 `{version:2,state,cellActive}`；載入先驗 v2，再回溯 v1 state；`debug.load` 共用 parser；拒絕 malformed JSON 與部分不變量。 | `breakwater/state.ts:1-297`；`breakwater/world.ts:27-34,85-628` |
| **Windforge: Ember Line** | 固定種子 `40271`；18 半徑 arena；12 個 ore；初始核心 100、能源 0、3 waves；每 wave 依序生成 1 個 drone（HP=wave，最多需 1/2/3 次 pulse）；每 pulse 花 1 energy、打最近 9 單位內敵人；R 花 1 energy 修 +26；collect 為 1.8 內最近 ore +1；core=0 敗、清 3 waves 勝。 | WASD、Shift sprint、E collect、R repair、F/Space pulse、M mute；無滑鼠 look（固定 third-person follow）。 | localStorage key v1；直接序列化完整 state；Windforge JSON 結構驗證較完整，但終局／wave 不變量不完整。 | `windforge/state.ts:1-511`；`windforge/world.ts:59-471` |
| **Signal Vault** | 固定種子 `8089`；5×5 棋盤；3 relays、3 enemies（HP 2）、health 100、12 turns、每回合 2 AP、相鄰移動/攻擊各 1 AP、capture 1 AP；3 relays 全佔領勝；health=0 或超過 12 turn 敗；敵方 phase 相鄰攻擊 12 damage，否則向玩家移動一格。 | 滑鼠 pointermove hover／pointerdown 選格；WASD/方向鍵移動；E/Space capture；F strike nearest；Enter end turn；HUD buttons。**GDD 寫有 M mute，但 Holdout keydown 無 KeyM**（`docs/GDD.md:43-44` 對比 `holdout/world.ts:404-430`）。 | localStorage key v1；直接 JSON state；結構欄位與陣列長度有驗，但幾乎沒有終局／AP／唯一性等語意不變量，也沒有非法 payload 單元測試。 | `holdout/state.ts:1-532`；`holdout/world.ts:58-551` |

### 1.4 共用 debug 與存在範圍

- Breakwater `debug`：`position`、`cellVisuals`、`teleport(x,z)`、`interact()`（`src/games/breakwater/world.ts:476-498`）。
- Windforge `debug`：`teleport(x,z)`、`collect`、`pulse`、`repair`（`src/games/windforge/world.ts:310-343`）。
- Holdout `debug`：`teleport(x,y)`、`move(x,y)`、`capture`、`strikeNearest`、`endTurn`（`src/games/holdout/world.ts:432-475`）。
- 這些 API 在產品頁面可直接從 DevTools 呼叫，並非只存在於測試 context；`load()` 也接受任意合法 payload。對單機 QA 可接受，但屬產品完整性／防作弊及正式 release 風險（FACT）。

---

## 2. 60 PG 消費差距、10 幾何／12 材質實際範圍與限制

### 2.1 60 PG：身分目錄完成，能力消費 0/60

- **FACT**：`src/engine/recipes.ts:185-1427` 確實定義 `PG01`–`PG60`，六組各 10：Geometry、Material、Environment、Lighting、Animation、Production；每項是 `compute(seed): number[]`，全部 DOM-free、Three.js-free。`evaluateRecipe` 只是把輸出樣本格式化後取 64-bit FNV-1a（`:1433-1440`）；`CATALOG_HASH` 是 metadata + 四個 probe seed 的輸出 digest（`:1456-1470`）。
- **FACT**：整個 `src/games/` **沒有任何** `recipes.ts`／`RECIPE_CATALOG` import；唯一 runtime 消費者是 menu 的展示常數，另有單元測試。（`rg` 結果：`src/main-menu.ts:2,46-47,87-95`；`tests/unit/recipes.test.ts:1-43`）
- **FACT**：大量 PG 是「以 seeded RNG 生成看似合理特徵數字」，不是實際生成或量測該圖形能力。例如：
  - PG02 Bevel/Chamfer 回傳隨機 bevel width/segment 與公式欄位，不建立 bevel mesh（`recipes.ts:206-223`）。
  - PG06 CSG 只以隨機 volume/overlapRatio 算聯集/交集/差集數字（`:294-313`）。
  - PG07 SDF 只隨機抽 `minDistance`/step/curvature，無 SDF 場或 ray-march（`:314-332`）。
  - PG41–PG50 角色、rig、蒙皮、clip、IK、particle、weather、VFX 等亦主要是隨機數值特徵，無實際模型/動畫/粒子系統接線（`:1015-1209`）。
  - PG60 GPU profiling 只是隨機生成 drawCalls/fps/gpuMem，不是 profiler 量測（`:1406-1425`）。
- **FACT**：`CATALOG_HASH` 不是源碼或建置檔案的完整性 digest；它只保證四個 probe seed 的樣本與 descriptor 文字未變，不能證明 recipe 被哪個資產消費或未被改寫。  
- **結論**：`60 PG 目錄/數值函式存在` 可承認；`60 個正式程序化能力已交付或已導入遊戲` **不可承認（0/60 消費）**。來源報告的 0/60 與 `/AMBP/r2/pg-status.tsv` 的 `NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY` 描述一致（`source/AUDIO/APGGE × AES 全域工程落地鑑定報告.md:222-237`、`source/AUDIO/APGGE × AES 全量施工審查與正式驗收報告.md:166-180`）。

### 2.2 10 個幾何建構器：實際範圍

全部在 `src/engine/geometry.ts`，皆由原生 primitive geometry 組合，沒有外部 GLB／glTF；所有 mesh 走 `shadows()` 設 cast/receive（`:25-32`）：

| Builder（行） | 實際構造與 seeded 變化 | 限制 |
|---|---|---|
| `createContainer` (`46-83`) | Box body/ribs/panels/posts/feet + stripe；seed 影響寬長與小幅 rotation；variant 改 4 種 paint/rust/hull/steel 材質 | 無門/管線/可開合部件、無 LOD/UV 展開、無碰撞 hull 回傳 |
| `createCrate` (`85-100`) | 固定 1.15 Box + 框條；seed 只改 rust texture | 註解稱 wood、實際 rust 材質；形狀完全恆定 |
| `createBarrel` (`102-115`) | 固定 cylinder + 兩個 torus rings；color 可調 | 尺寸固定、無液體/破損變化 |
| `createBreakerConsole` (`117-155`) | cylinder base、box body/hood、screen、indicator、lever、CatmullRomCurve3 + TubeGeometry 電纜、PointLight；userData 指針供狀態視覺 | seed 只影響材質；幾何固定；無動畫骨架 |
| `createEnergyCell` (`157-178`) | Octahedron core、2 torus、cylinder base、PointLight；userData 供旋轉/顯示 | 以材質發光代替 shader VFX；無 pickup morph |
| `createMech` (`180-213`) | cylinder/box/sphere/8 角形等拼裝駕駛艙/腳/引擎/天線、PointLight | 無骨骼、蒙皮、IK、animation clip；移動僅整組平移/旋轉/bob |
| `createDrone` (`215-237`) | Octahedron hull、torus ring、3 個 box 臂、emissive sphere、PointLight；accent 可換色 | 無葉片/關節動畫；只用整組旋轉表示飛行 |
| `createOre` (`239-256`) | 5 個 Dodecahedron，seeded 位置/尺寸/旋轉；gold/emissive 交錯 + PointLight | 無礦脈/場域分佈生成器；世界僅擺 12 個 |
| `createRelay` (`258-277`) | cylinder base/post、2 torus rings、Octahedron、PointLight；index 交替色 | 無 cable/能源連接、無可破壞幾何 |
| `createWindTurbine` (`279-302`) | cylinder塔、box housing、3 葉片 group、cylinder hub；`userData.rotor` 供 world 轉動 | 葉片固定 3 片、非空氣動力/可變 pitch；無 LOD |

**整體限制（FACT）**：沒有任何 Extrude/Lathe/Sweep/CSG/SDF、UV unwrap、normal map bake、mesh optimization、instancing、LOD、skinning/rigging、collision/navmesh 生成器；碰撞只在 Breakwater 手寫 2D AABB 陣列（`breakwater/world.ts:159-269,532-540`）。因此 10 個 builder 是「可重用 basic primitive prop builders」，不是藍圖 PG01–PG10/L2–L5 完整能力。

### 2.3 12 個材質家族：實際範圍

`src/engine/materials.ts:4-16` 定義 12 kind 且所有 kind 都被世界或 builder 實際引用：`steel, rust, concrete, wet, paint, glass, brass, sand, obsidian, circuit, hull, gold`。

- **共通生成**：每個 `createMaterial()` 都新建一張 256×256 canvas、以 seeded noise 擾動 base palette，再依 kind 加條紋/色塊/圓點/直線/電路格等 albedo 圖案；設定 RepeatWrapping、repeat(2,2)、anisotropy=4、sRGB，最後套 `MeshStandardMaterial` 的 roughness/metalness（必要時 transparent/emissive）。（`materials.ts:18-164`）
- **圖樣差異（`:65-127`）**：`steel/rust/hull` 橫向 streak；`brass/gold` 大量 streak；`glass/obsidian` 斜四邊形塊；`concrete/sand` 圓點；`paint` 垂直線；`circuit` 網格 + 小方塊；`wet` 除底色 noise 外無額外 motif。
- **材質參數（`:139-152`）**：roughness/metalness 為每 kind 固定 scalar；glass transparent opacity 0.62；circuit emissive 固定色；`createEmissiveMaterial()` 無 texture map；`createSkyDome()` 是 ShaderMaterial 的球面漸層（`:176-217`）。
- **限制（FACT）**：無 albedo/normal/height/roughness/metalness/AO 的分離貼圖或 UV 專屬映射；無 shader graph、PBR map bake、texture atlas、KTX2 壓縮或 mip/LOD 策略；大部分功能力場是 scalar + emissive。每次 `createMaterial` 都重新產生 256×256 texture、無 cache（例外：Holdout 的 25 個 tile 以一個材質 clone 共用 map，`holdout/world.ts:123-141`）。世界 reset/移除敌人視覺也未 dispose mesh/material/geometry/texture（Windforge `world.ts:190-203,275-289`；Holdout `world.ts:195-230`），長期重啟有 GPU/CPU 資源累積風險。

---

## 3. Benchmark A／B／C 逐項對照與可聲稱完成度

藍圖定義（`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:438-446`）：A 是原創 first-person industrial exploration（候選 10–20 分、30 asset families/16 materials/40 labels 為規模目標）；B 是保留 CNPGP 既有 Godot Windforge 玩法與存檔基線的正式美術重製；C 是 package/recipes/provider/threshold/harness 凍結後由外部揭題的 unseen 原創遊戲。

| Benchmark | 規定的核心義務 | APGGE 現況 | 可聲稱／不可聲稱 |
|---|---|---|---|
| **A — Breakwater Protocol** | 原創工業探索、設備任務、挑戰、原創空間/故事/視覺/互動；Strict Code-Native；固定場景近遠景/雨霧/操作證據；10–20 分鐘完整 demo。 | 有 first-person 3D dock、WASD+滑鼠、3 cells/3 breakers/gate、2 hazards、rain/water/fog/sky、Web Audio、存檔/重啟。實際規模是 48×46 小型單場景、無故事/關卡/裝備多樣性、固定 3+3 目標、無 30/16/40 規模、無 10–20 分 verified journey。 | **可**：原創 Web 原型、真實 FPS 操作基礎、可玩勝敗 loop、Code-Native 幾何/材質。**不可**：完整 Benchmark A 驗收、專業視覺達標、10–20 分鐘完整旅程、實體 GPU 效能。 |
| **B — Windforge Expedition Remake** | 在 CNPGP 原授權範圍保留原 Godot 玩法／探索採集／工坊升級／Boss／撤返／save-retry；Godot 保留；重製角色/敵人/場景/NPR/PBR/FX/UI，兩個 style profile 可辨，並做 old/new art review。 | 做了 Three.js 原創小遊戲 `Windforge: Ember Line`：12 ore、3 次單敵人 wave、forge repair、pulse；不是 CNPGP Godot profile，未保留原玩法基線，無工坊升級/Boss/撤返、無角色 rig/animation、無 old/new 同場景對照。**另 HUD 副標仍寫 `Benchmark B`**（`windforge/world.ts:71`），與文件自認不是 B 矛盾。 | **可**：額外原創 Web 防禦原型、共用幾何/材質/音訊的實作。**不可**：宣稱 Benchmark B、原版重製、原玩法回歸或美術問題已被修復。 |
| **C — Sealed Unseen Original** | 外部獨立管理員先凍結能力/recipes/providers/threshold/harness，再揭題；新 owner brief→完整 demo；不能調整 heldout evaluator；要有真正跨作品重用。 | 倉庫內直接可見、固定 seed 的 `Signal Vault`（5×5 tactics、3 relays/3 enemies/12 turns/2 AP）；未經外部封存/揭題，無獨立 evaluator 凍結與新 owner brief。**HUD 副標仍寫 `Benchmark C`**（`holdout/world.ts:71`），與文件自認非 sealed 矛盾。 | **可**：repo 內 2.5D perspective tactics 原型、共用 drone/relay/material/audio 的第二個本地消費者。**不可**：宣稱 sealed unseen holdout、外部泛化能力或 Benchmark C。 |
| **跨作品重用（WP19 核心之一）** | 同一圖形 recipe/adapter 至少 2 個實際消費者，具 delta receipts。 | 共用 `GameRuntime`/materials/audio/Hud 與 `createDrone` 被 Windforge 與 Holdout 使用（`windforge/world.ts:388`、`holdout/world.ts:202`）；但 60 PG recipes 未被任何遊戲使用，亦無正式 recipe→artifact→consumer 证据。 | **可**：共用引擎程式碼在 3 個本地原型有消費者（部分）。**不可**：宣稱 PG 能力跨作品重用已驗收。 |

**與來源報告交叉結果**：上述與 `source/AUDIO/APGGE × AES 全域工程落地鑑定報告.md:263-275`、`source/AUDIO/APGGE × AES 全量施工審查與正式驗收報告.md:115-127,203-220` 的 A/B/C 及六 Oracle 裁決一致；來源報告的 68 assertions/9 screenshots 也可由 `tests/qa/e2e.mjs:53-113,164-486` 重算確認。來源報告未指出 HUD 的 B/C 副標，本 Lane 新增此 claim-boundary 缺陷。

---

## 4. 測試如何操作；可證與不可證範圍

### 4.1 測試操作方式

- **單元測試**：Vitest + Node（`vitest.config.ts:3-9`）；5 檔 26 個 `it()`：core 4、recipes 4、Breakwater 6、Windforge 6、Holdout 6。多數 state 測試以 action 驅動，但也有直接 object spread 注入玩家位置/敵人/核心值（例如 `windforge-state.test.ts:27-34,40-44`、`holdout-state.test.ts:22-30,48-52`），驗證的是 transition/validation API，不是 UI 可達性。
- **E2E**：`playwright-core` 啟動 headless Chrome，強制 `--use-angle=swiftshader`、`--enable-unsafe-swiftshader`（`tests/qa/e2e.mjs:133-145`），Vite preview 端口 4173（`:127-130`）。操作混合：
  - **真實 UI 點擊**：launcher card、HUD mute/save/load/restart、Play Again（`:169,175-181,227-232,294,384,490`）。
  - **真實鍵盤事件**：Breakwater W、E；Windforge D、E、F；Holdout Arrow、E、Enter（`:192-203,225,249,309-320,344-361,423-483`）。
  - **QA teleport／debug**：Breakwater 多處 `debug.teleport` 到 cell/console/hazard/gate；Windforge 每次收集/攻擊前 teleport 到 ore/enemy；Holdout 只用 `debug.move` 測試非法非相鄰移動，勝利迴圈用真實鍵。詳見 `:214-289,340-363,414-483`。
  - **直接 debug API**：`api.save()/api.load()` round-trip 與 invalid JSON 測試（`:205-212,322-328,398-404`）；`window.__APGGE__.restart()`（`:256,329`）。
  - **截圖代理度量**：每張 PNG 要求 >25 KB、12-bit 色彩數 ≥40、luma std ≥8、edge energy ≥1.5（`:53-113`）；9 張圖共 36 個 assertions。
  - **斷言計數**：E2E 靜態 32 個直接 `assert(...)` + 9×4 截圖 proxy = 68；與 `docs/IMPLEMENTATION-REPORT.md:88-91` 及既有報告數字一致。E2E 也檢查 page_errors/console_errors 為 0（`:498-499`）。

### 4.2 按遊戲的實際覆蓋

| 遊戲 | 已由測試碼覆蓋 | 依賴 teleport/debug／未覆蓋 |
|---|---|---|
| Breakwater | launcher 進入、真實 W 位移、真實 HUD mute/aria、HUD save→restart→load 與 cell 視覺數、真實 E 收集/修復/撤離（在 teleport 位置）、hazard 扣 stability、won、metrics、Play Again、invalid JSON load。 | 核心勝利流程多次 `debug.teleport`；未測滑鼠 look/pointer lock、方向鍵、Shift sprint、F 互動、R/Shift+R 重啟、M 鍵、gate 前正常走入/碰撞路徑、無 teleport 的完整導航。 |
| Windforge | launcher 進入、真實 D 位移、debug save/load round-trip（含 invalid）、真實 E/F 循環通關、won、metrics、Play Again；R 邏輯有 unit test。 | 勝利迴圈每一步 teleport 到 ore/enemy；未測 HUD save/load/mute/restart、M 鍵、R 修復、Space pulse、Shift sprint、滑鼠（本就無）、無 teleport 走位與碰撞。 |
| Signal Vault | `debug.move` 拒絕非相鄰；真實 Arrow 相鄰移動扣 AP；真實 E capture、Enter endTurn、Arrow 移動的勝利迴圈；save/load API round-trip/invalid JSON；Play Again；unit 有 strike/敵方傷害。 | **未測**滑鼠 pointer hover/click（遊戲主要操作之一）、F strike、Space、HUD save/load/mute/restart、M 鍵（且實作缺失）；勝利迴圈依賴狀態讀取來決定按鍵但按鍵是真實的；未測 pointer lock、無 teleport/debug 是勝利迴圈唯一輔助邊界較佳。 |

### 4.3 可證／不可證

| 證據命題 | 判定 | 邊界 |
|---|---|---|
| 三個遊戲入口與 3 個原型存在、可設定；共用 Runtime、10 builders/12 materials、狀態機與存檔 API 存在 | **可由現行程式直接證明（FACT）** | 不代表完整藍圖能力；`public` 無外部藝術資產只證明程式面，不證明權利/授權。 |
| 既有報告所稱 build/unit/E2E 68 assertions PASS、9 screenshots、0 console/page errors | **REPORTED；本 Lane 未重跑（UNVERIFIED）** | 必須保留 SwiftShader、混合 teleport、proxy metric 的語義；不可升格成 GPU 或專業美術 PASS。 |
| E2E 能測 specific Chrome/SwiftShader 啟動、狀態轉移、save/load、基本鍵盤/HUD 觸發、非空白畫面 | **可由測試碼與既有報告支持（FACT）** | 不能證明完整無輔助旅程、不能證明正常玩家可走完全部目標、不能證明音訊真的發聲或同步。 |
| 實體目標 GPU 60 FPS、p50/p95/p99、memory/load、真實玩家 10–20 分鐘體驗 | **不可證／UNVERIFIED** | SwiftShader 只量代理 FPS；無 p99、無實體 hardware profile。 |
| O3 語義辨識、O4 凍結 Target/Golden、專業美術、重大視覺缺陷、盲審校準 | **不可證（FAIL/NOT_VERIFIED）** | 4 項截圖 proxy 只能排除空白/單色/低邊緣，不能判定模型/材質語義或風格品質（`docs/ART-DIRECTION.md:25-31`）。 |
| Benchmark B/C、正式 60 PG 消費、AES FSAR/Mission Gate | **不可證且現狀為未完成** | B 的原 Godot 基線未被執行；C 無外部 freeze-before-reveal；0/60 recipes consumers；本 Lane 無正式 acceptance receipt。 |

---

## 5. 工程瑕疵、風險、RCA（FACT／HYPOTHESIS 分開）

### 5.1 FACT 清單與最小修補／回歸 Oracle

| # | FACT（檔案＋行號） | 風險／影響 | 最小修補建議（本 Lane 未施作） | 回歸 Oracle |
|---|---|---|---|---|
| F1 | HUD 副標把 Windforge 寫 `Benchmark B`、Signal Vault 寫 `Benchmark C`（`windforge/world.ts:69-74`、`holdout/world.ts:69-74`），但 `main-menu.ts:18-31`、`docs/GDD.md:35-36,48-49` 明示不是 B/C。 | 產品 UI 與正式 claim boundary 直接衝突；外部 reviewer/字串掃描可判為虛假 Benchmark 宣稱。 | 改為 `EXTRA WEB PROTOTYPE — NOT BENCHMARK B`、`IN-REPO TACTICS PROTOTYPE — NOT SEALED C`（或移除 Benchmark 字樣）；保留 A 為 `REFERENCE SLICE / BENCHMARK A CANDIDATE`。 | `rg -i "Benchmark [BC]" src` 在遊戲 runtime 零命中；Playwright 讀 HUD brand/subtitle 不得含 B/C 宣稱；claims/rights gate fail-closed。 |
| F2 | 存檔語意驗證缺口：Windforge 接受 `won + coreIntegrity=0`、`playing + wavesCleared=maxWaves`、`wave/wavesCleared` 無因果序列（`windforge/state.ts:410-493`）；Holdout 只驗型別/座標/陣列長度，不驗 `won⇒3 captured`、`lost⇒health0/turn>max`、AP≤2、turn≤maxTurns、唯一 ID/位置，且沒有非法存檔單元測試（`holdout/state.ts:394-532`、`tests/unit/holdout-state.test.ts:1-82`）；Breakwater 缺 `cells + repaired ≤ 3`、`timeRemaining ≤ 300`、seed 整數限制，v2 wrapper 只比 false 數量（`breakwater/state.ts:204-297`、`breakwater/world.ts:395-424`）。 | 壞存檔／手改 localStorage 可載入不可能狀態，造成重複資源、立即勝利、負向/不可達 UI、測試「deep fail-closed」聲明過大。 | 抽出純 `validateWindforgeState`／`validateHoldoutState`／`validateBreakwaterState`：status↔terminal 條件、waveCleared/wave、AP/health/turn 上界、唯一 IDs/active entities、cells+breakers 守恆、timeRemaining 上界；非法時 `load()` 回 false 並保持原 state/visual 不變。 | 每個狀態機加表驅動 invalid payload corpus（涵蓋上述每條 invariant）；合法 action 產生之 state round-trip 相等；`debug.load/HUD load` 失敗時 state hash 與 revealed HUD/visual 不變；mutation 移除任一 invariant→unit 必紅。 |
| F3 | E2E 混合真實輸入與 teleport，且覆蓋不均衡：Breakwater/Windforge 勝利用 teleport；Holdout 的 pointer click、F、Space 未測；Windforge HUD save/load/mute/restart、Breakwater 部分鍵、所有遊戲 M 鍵與視窗縮放未測（`tests/qa/e2e.mjs:214-289,340-363,414-483`）。 | 可以把「按鍵有觸發」誤讀為「完整真實玩家旅程」；teleport 掩蓋碰撞/導航/UI 點擊與時間預算問題；fragile loop 仍依固定 wait/timeout（`:332-373`）。 | 將 teleport 僅保留在 boundary/negative tests；新增無 teleport 的玩家 journey（用真實 keydown 導航/等待/互動），為 3 遊戲建立控制矩陣測試；加 pointer click Holdout、F/Space/R/Shift/M、每遊戲 HUD save/load/mute/restart 與 viewport resize 測試；報告分開統計「real input」「debug-assisted」「screenshot proxy」。 | CI 對 win journey 掃描禁止 `debug.teleport` 呼叫；控制矩陣：每個 GDD 宣稱鍵位至少 1 個 Playwright 真實 event 覆蓋；HUD 4 按鈕×3 遊戲皆覆蓋；失敗時保留 trace/screenshot。 |
| F4 | 軟體渲染限光錯刪功能燈：Breakwater 先建立 4 盞路燈 PointLight，再建 console/cell/gate lights，`limitPointLights(scene,3)`（`:214-270`）保留前 3 盞路燈，刪掉 console/cell/gate 燈；Holdout 先 accentLight、再 relay/avatar，`limitPointLights(scene,3)`（`:85-87,165-178,226`）刪掉 relay3 與玩家燈；Windforge 不呼叫限光，最多約 15 盞 PointLight（12 ore + forge + player + 1 drone；`windforge/world.ts:53,153,174-180,388`、`geometry.ts:232,251`）。 | SwiftShader 下的功能視覺回饋不一致（狀態材質仍變但燈光消失）；Windforge 軟體渲染多點光增加 fragment shading 成本。與低 FPS 可能相關，但 FPS 因果未隔離。 | 將限光改為「保留必要功能燈（console/cell/gate/relay/player）+ 限制可選裝飾燈」，以 marker/priority 而非遍歷順序；Windforge 對 ore 採 emissive 無 PointLight 或同一池；用三張固定視圖比較。 | 在 softwareRenderer=true 測試中，狀態切換後 essential light 仍掛在 scene graph；renderer.info/resources pointLights 數 ≤budget；同 seed 截圖 pixel/edge 指標差異與燈光語義相符；實體 GPU FPS 另量測，不以此作為效能 PASS。 |
| F5 | Runtime resize 不更新 camera aspect（`runtime.ts:40-43`；三個 world camera 只在建立時設定一次：`breakwater/world.ts:92,594-596`、`windforge/world.ts:66,441-442`、`holdout/world.ts:65-67,519-521`）。 | 旋轉裝置/縮放視窗後 3D 畫面豎向或橫向拉伸，Raycaster 在 Holdout 仍以 camera 矩陣算，可能點選偏差。 | `GameRuntime` 暴露 resize callback 或事件；各 app 更新 `camera.aspect = width/height; camera.updateProjectionMatrix()`；Holdout 重新計算 pointer 所需 rect（每次 event 已用 rect，主要修 camera）。 | Playwright 以兩種 viewport（如 1440×900、800×1000）跑同一 seed，檢查 camera projection matrix aspect 與 canvas 比例一致；Holdout 點選 tile 命中與實際 DOM/position 一致；resize 前後 screenshot 無拉伸。 |
| F6 | 可變步長／非單一 deterministic pipeline：`GameRuntime` dt 為 RAF delta 且 clamp 0.12（`runtime.ts:54-65`）；Windforge 以 `tick(seconds: dt)` 移動敵人/扣核心（`windforge/world.ts:365`），Breakwater 以 dt 累加 timer/hazard（`breakwater/world.ts:550-564`）；另外三個 seeded RNG 實作並存（`core.ts:45-54`、`recipes.ts:60-79`、`windforge/state.ts:77-85`、`holdout/state.ts:67-75`），audio noise 用 `Math.random()`（`audio.ts:66,100`）。 | 固定 seed 可重現初始佈局，但不保證跨 FPS/主機的重播、敵傷、計時與結果一致；低 FPS 時 dt cap 會讓遊戲時鐘變慢；audio 無穩定 hash。 | 將模擬改固定 tick accumulator（render 插值），seed 與 stream id 統一為 Core PRNG；audio 也由顯式 seed/stream 或事件記錄；存檔/測試加入 tick/replay trace。 | 同 seed + 同輸入序列以 30/60/144 FPS 的 dt 序列重播，最終 state hash 與事件序列一致；fuzzing nan/極端 dt 不產生非有限值；golden seed layout hash 穩定；audio 事件序列 determinism 檢查。 |
| F7 | UI/控制一致性缺口：Holdout `M` mute 缺失（GDD `docs/GDD.md:43-44` 對比 `holdout/world.ts:404-430`）；Breakwater/Windforge `KeyM` 直接改 audio 但不更新 HUD `aria-pressed`（`world.ts:467-471`、`windforge/world.ts:296-307` 對比 `hud.ts:57-63`）；HUD toast 未取消舊 timeout，可能提前隱藏新提示（`hud.ts:81-85`）；input `blur` 未清 `pressed/lookX/lookY`（`input.ts:30-33,78-83`）。 | 控制文件與實作不一致、盲用鍵盤時 aria 狀態倒錯、快速反饋丟失、失焦後可能 queued action。 | 抽出 `toggleMute()` 同步 audio 與按鈕 aria-pressed；Holdout 綁 KeyM；toast 保存/清除 timeout；InputController blur 清 pressed/look/dragging 並加 `visibilitychange` 清 keys。 | 各遊戲 `M` 與 HUD click 雙向測：audio mute 狀態、aria-pressed、toast 一致；連續兩次 toast 第一次 timeout 後第二次仍 show；blur 後 queue 不觸發；鍵位清單由測試/GDD 對帳。 |
| F8 | Breakwater 閘門中央被加入 collider（`breakwater/world.ts:267-269`），移動阻擋以中心 z=-16.5±1.15 判斷（`:532-540`）；自動撤離區在 z≈-18（`:544-547`），互動卻可在 z=-16.5 半徑 3.4 內按 E（`:377-382`）；E2E 直接 teleport 到 (0,-18) 按 E（`e2e.mjs:283-285`）。 | 正常玩家無法直穿中央閘門進入 z≈-18 自動撤離區（仍可在門前 E 取勝），E2E 的 teleport 掩蓋此路徑語義。不是已知必勝軟鎖，但門/碰撞/撤離區設計不一致。 | 將 gate collider 拆成兩側柱子（x±3.2，保留通道中心），或把自動撤離移至門前可達區；依遊戲設計明示「press E」或「cross」。 | 無 teleport 真實 W/A/S/D 路徑到 gate 並以 E 或穿越勝出；碰撞測試確認玩家可通過開門中央且不可穿柱；E2E 新 journey 不呼叫 teleport。 |
| F9 | QA debug 無條件暴露於產品頁：`publishDebug` 全遊戲呼叫、`window.__APGGE__` 無 DEV/測試 gate；Holdout `debug.teleport` 直接覆寫 `state.player` 並在 `status=won/lost` 仍可作用（`holdout/world.ts:449-458`）；`debug.load` 可直接套用任意合法 state。 | 玩家/外部腳本可跳關、改狀態、繞 collapse；若正式產品含此表面，驗收/防竄改邊界不清。 | 以 `import.meta.env.DEV` 或 build-time QA flag gating mutating debug；production 只留 read-only metrics 或完全關閉；teleport 檢查 `status==="playing"`、AP/相鄰條件或標明 test-only build。 | production build 執行時 `window.__APGGE__.debug` 不存在（或無 mutators）；E2E 在 QA build 執行；production 負向腳本呼叫 teleport/load 不得改變狀態。 |
| F10 | 材質/幾何無 cache、無回收：每次 `createMaterial` 建 256×256 canvas texture；World reset/remove enemy visual 只 `scene.remove`/`visible=false`，未 dispose geometry/material/texture（`windforge/world.ts:190-203,275-289`；`holdout/world.ts:195-230`；`geometry.ts:25-32` 建 mesh）。 | 重啟多輪/長時間遊玩 CPU canvas 生成與 GPU resource 累積；視覺與記憶體效能風險，尤其多個 PointLight + CanvasTexture 的 SwiftShader。 | 加入 material/texture cache keyed by `(kind,seed,size,options)`；transition 用共享材質；建立 `disposeGroup()` 在移除 enemy/pulse effects/重設時 dispose；限制每次 reset 重建。 | 在 QA 計數 `createProceduralTexture` 呼叫次數；同 seed/station N 次 reset 後 `renderer.info.memory.geometries/textures` 不線性成長；Playwright 長跑 10 次 restart 記憶體與 screenshot 穩定。 |

### 5.2 HYPOTHESIS（待隔離實驗，不可當 FACT）

| # | HYPOTHESIS | 為何尚未證實／必要鑑別 | 最小實驗／Oracle |
|---|---|---|---|
| H1 | SwiftShader E2E 的極低 FPS（報告約 2.8–4.5）主要受 12 個程序化材質未 cache + 多 PointLight + 高 mesh/tube/segment 數 + 軟體 raster 影響。 | 代碼顯示重複 texture/light 成本，但本 Lane 未在相同 host 執行 profiler；沒有逐項 profiler baseline。 | 在相同 Chrome/SwiftShader、同 seed/viewport，以 feature flag 關閉 PointLight、材質 cache、降低 pixelRatio 逐一 A/B；量 fps、frame-time、renderer.info、memory；每次只改一個變因。 |
| H2 | E2E Windforge 45 秒輪詢加固定 70/90/120 ms wait 在慢速 SwiftShader/負載主機上仍有 timing flake 風險。 | 現有 CI 報告 PASS（歷史 tag rerun 曾 flake，見報告），但本 Lane 未重跑；無法證明目前主機/新 run 的失敗率。 | 重跑並收集多次 CI/本機結果；加入 fake/real elapsed 分離、固定 simulation tick、在 1x/0.5x CPU throttle 下跑 20 次；斷言失敗原因與 timeout 分開。 |
| H3 | Holdout pointer click 與 viewport resize 下 Raycaster 的 pointer 座標可能因 camera aspect 未更新而命中偏移。 | 座標換算本身每次用 canvas rect，但 camera projection aspect 在 resize 後不更新；未跑實際 click/resize 矩陣測試。 | 兩個 viewport 執行 pointer click tile (0,0)/(4,4)/(2,2)，比對 `debug.move` 對照與 tile mesh raycast 命中；同步檢查 camera.projectionMatrix。 |
| H4 | `Math.random()` 音訊 buffer 及可變 dt 使同一 seed 的完整 replay/截圖 hash 不可重現，可能影響正式 temporal/replay oracle。 | 音訊不影響狀態數值；截圖受 RAF elapsed 動畫相位影響，尚未量測 hash 差異。 | 同 seed、同輸入腳本、同固定 tick 重播 10 次，保存 state hash + frame capture hash + audio event log；先驗 state 是否一致，再隔離 render/audio。 |

### 5.3 根因綜合（RCA 摘要）

- **結構性根因（FACT）**：目前產品是「單一 Vite/Three.js reference slice + 三個手寫 world」；PG 目錄與材質/幾何/場景 runtime 沒有 adapter/consumer 邊界，故 60 PG 必然停在目錄展示。三套世界各自維護相機、控制、HUD callback、state/save，造成音訊按鈕同步、M 鍵、HUD 覆蓋、燈光限額、resize aspect 等規則漂移。（`main-menu.ts` 與 `recipes.ts` 的 import 拓撲；三個 world 的各自初始化）
- **測試根因（FACT + HYPOTHESIS 部分）**：在軟體 SwiftShader 為主的 CI 中，為了讓長流程可跑，測試採用 teleport 與 debug 驅動；這把「狀態轉移／輸入 handler 可工作」與「正常玩家完整旅程」混在一起。HYPOTHESIS 是低 FPS 壓力直接促使 teleport shortcut；未有 CI 時間/失敗率實驗證明其因果強度。
- **交付根因（FACT）**：原本 AMBP R2 文件已誠實保留 60 PG、B/C、美術、GPU、AES Gate 的 holds，但 runtime 的一兩處 HUD 文字、未驗證的存檔 invariant 與 debug surface 仍保留了「看起來像正式完成」的訊號；最小修補應優先消除 claim/狀態語意不一致，再擴充測試與能力，而不是把 local CI PASS 升格為完整產品 PASS。

---

## 6. 優先改善順序（供 Main／工程團隊交接；本 Lane 不修改產品）

1. **P0-claim 校正**：修正 Windforge/Holdout HUD 的 Benchmark B/C 字樣（F1），同步把 `main-menu.ts`/`docs`/`GDD`/`PLAYABLE-README` 的定位統一為 reference slice / extra web prototype / in-repo prototype。完成後再談任何 A/B/C 宣稱。
2. **P0 save fail-closed**：先修 Windforge、Holdout、Breakwater 的 semantic invariant 與負向 corpus（F2）；任何非法存檔必須 `load=false` 且原 state/visual 不變。這是低風險、高回報。
3. **P0 PG 定位與 roadmap**：維持 0/60 `NOT_CONSUMED`，不要用 `CATALOG_HASH` 代替消費證據；依 Blueprint 五層與 WP05–07/19 定義 required/N/A 與 2 個實際 consumer 的 artifact/digest receipt（`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:190-200,405-434`）。
4. **P1 測試可信邊界**：把 E2E 真實旅程與 teleport boundary 分開報告；補無 teleport journey、pointer click、F/Space/R/Shift/M、三遊戲 HUD 全按鈕、resize、offline/network 控制；截圖 proxy 只作空白/嚴重渲染 smoke，不當美術 PASS（F3、F5、F7）。
5. **P1 Runtime 品質**：修正燈光優先序（F4）、固定 timestep／單一 PRNG／replay trace（F6）、material/texture cache 與 dispose（F10）、debug production gating（F9）、gate 碰撞設計（F8）。所有效能改動只可在實體目標 GPU profile 取得 p50/p95/p99、memory、load 與回歸證據後才聲稱達標。
6. **P2 正式圖形／Benchmark 擴張**：若要邁向完整藍圖，才進入 Greenware/Blender/Material Maker 等外部工具資格化、真正 GLB/recipe consumer、Target/Golden art freeze、盲審校準、Godot Benchmark B 與外部 sealed C；這些仍為 HOLD/FAIL，不能由現有三個 Web prototype 代替。

---

## 7. UNVERIFIED／待補證據清單

- **UNVERIFIED（本 Lane 未執行）**：本工作區 `npm ci/build/test:unit/test:e2e` 的 fresh run、68 assertions 的本機重現、CI 最新 run 與實體 GPU 實測。既有報告的 PASS 只作為 `REPORTED` 引用，不冒充本 Lane 實跑。
- **UNVERIFIED**：實體目標 GPU／不同瀏覽器的 FPS、frame-time p50/p95/p99、memory、cold/hot load、輸入 latency；SwiftShader FPS 與材質/燈光負載的精確因果比例（H1）。
- **UNVERIFIED**：音訊是否真的在真實瀏覽器播放、音量/同步/可聽性、跨平台 autoplay policy、無障礙聽覺體驗；現行 E2E 只檢查 HUD toast/aria 與狀態，沒有波形/audio trace。
- **UNVERIFIED**：正常玩家在不使用 debug/teleport 的長時段旅程中是否能穩定到達所有目標與閘門（本 Lane 只發現碰撞/撤離區設計不一致；未重跑真實路徑實驗）。
- **UNVERIFIED**：授權、第三方資產與權利（`public/favicon.svg`、外部工具/依賴法務資格）及正式 AMBP/FSAR/Mission Gate；屬於其他 Lane/授權所有者範圍。

---

**Lane A1 完成結論（研究／RCA 交接）**：APGGE 的 Three.js 原型在「程式存在、共用 Runtime、3 個可玩狀態機、10 個 primitive builders、12 個 CanvasTexture 材質、基本輸入/HUD/存檔、SwiftShader 混合 E2E」層面可確認；但完整藍圖之 PG 消費、專業圖形生產、B/C benchmark、實體 GPU、盲視覺與正式 Mission Acceptance 仍未成立。建議 Main 先套用 F1/F2/F3 的低風險 claim、save invariant、測試邊界修補，並維持所有剩餘 holds 為未關閉；不要修改或重寫既有 release tags 或把 reference slice 升格為完整驗收。
