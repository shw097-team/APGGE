# APGGE R58 A1 審查報告：產品 Runtime／美術／可玩性

- 審查 lane：A1（產品 Runtime／美術／可玩性）
- 被審基線：APGGE `v0.3.0`，release commit `d815803fbdefef80da62ef976fc018e65bd138a2`
- 工作樹讀回：`6e95cea194d5adf42d628130492b393a8da7964d`；與 release commit 僅差關閉文件，`src/`、`scripts/`、`package.json`、`ASSET-MANIFEST.json` 及本 lane 所用 R6 evidence 無產品差異
- 上游契約：`orchestration/loop-r58/GOAL-CARD.json`、`PLAN.md`、`harness-contract.json`；本 lane 唯讀產品與 canonical evidence，唯一寫入本檔
- Claim ceiling：`TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY`；本報告非正式產品接受、非外部盲測、非 AES Mission acceptance
- 方法：程式碼靜態審計、R6 evidence 欄位核對、13 個 GLB 容器的唯讀結構解析、原規劃 source 對照；本 lane 不新造產品測試、不修改任何 canonical evidence

## 0. 高信心度裁決

**APGGE v0.3.0 已從「R5 的過度宣稱與可作弊 smoke」收斂為「誠實標示限制的本地可玩結構原型」；但它在 A1 lane 尚未成為具備專業美術與完整可玩性的遊戲產品，M1 專業場景、External-First、大型 Benchmark A、Benchmark B 美術重製與 Benchmark C 外部封存均未達成。**

裁決要點：

1. **R6 修好的是 runtime、驗收誠實性與短迴路可執行性**：60 個 PG 物件確實存在，音訊已種子化，save/lifecycle/QA mutator gating 修正，Benchmark A 有真實鍵盤成功／失敗／重試／存讀，B 有 40/40 legacy state parity，C 有真實鍵盤本地路線。
2. **沒有修好的是美術生產力與玩法內容規模**：主場景仍由 primitive、12 組 256×256 Canvas 假材質與 13 個單材質、無貼圖、無動畫的 GLB 構成；沒有實際消費 Greenware、Material Maker、LYGIA、ThreeNative 或完整 Blender 資產管線。
3. **「60/60 live PG」只證明有 60 個 live Three.js 物件，不證明 60 項都是 shipped production feature**：Production/Material PG 仍以展示格（sample grid）與 recipe-derived proxy 資料為主，部分能力未進入遊戲生產流程。
4. **Benchmark A 僅 31.08 秒成功旅程**，且只有 3 cells＋3 breakers＋2 hazards＋1 gate；原始要求是 600–1200 秒完整工業探索體驗。失敗／重試／存讀另以 25.36 秒 wall 完成，仍不補足內容長度。
5. **Benchmark B 的 40/40 是 legacy gameplay/save parity，不是原規劃的 art remake**：兩個 profile 共用同一個 arena、同 26 個 primitive/crystal mesh，只換 5 個 palette 色值；無貼圖、無角色動畫、無 zone 場景差異、無 paired old/new 美術證據。
6. **Benchmark C 已誠實降為本地模擬**：`sealed=false`、`external_custody_required=true`，freeze/reveal 同秒，repo 內無真外部 custodian；10.70 秒／12 turns 的本地路線是有效 smoke，不是 unseen sealed acceptance。
7. 因此本文的最終產品判定是 **FAIL-CLOSED / NOT M1-ACHIEVED / NOT ART-ACCEPTED / NOT FULL-GAMEPLAY-ACCEPTED**，不是「v0.3.0 造假」；R6 文件本身已正確把多數外部 gate 標成 OPEN。

---

## 1. R6／v0.3.0 在 A1 lane 修了什麼、沒修什麼

| 類別 | R6／v0.3.0 已達成 | A1 審計結論 |
|---|---|---|
| PG runtime | 60 個 live world objects；6 組各 10；Material 10 個有 mesh binding；Production 10 個有 InstancedMesh/LOD/render target/camera/line 等物件；`pg-consumption.json:9-21` | 存在性與 binding 成立；語意生產消費不成立，見 A1-P1-02 |
| Determinism | `audio.ts` 改用 seeded noise；engine+games `Math.random()` lint；44 tests | 修正成立，屬反證；不提升美術或玩法品質 |
| Save/load | Holdout/Sealed/Windforge invariant 強化；Breakwater 保留 collected cell 身分；A/C F5/F9/HUD 存讀 | 修正成立；但仍是短局存讀，未形成長局 progression |
| Lifecycle | resize camera aspect；Sealed R/M 結束後可用；rest +4 stability；listener/resource disposal | 修正成立；QA/UX 設定仍薄，見 A1-P3-01 |
| QA mutator gating | production 頁只暴露 `position`/`cellVisuals` 等唯讀鍵；`load` stub、`restart` no-op；failure journey 實測 `exposedMutators=[]` | 修正成立；E2E 本身仍靠 QA mode teleport，不能當玩家遊玩證據 |
| Benchmark A | real-keyboard 成功旅程 31.08s／310 keys／15 waypoints；失敗重試存讀 25.36s wall／89 keys；0 mutators | 合法 smoke；未達 600–1200s／content／replay scope |
| Benchmark B | Godot 4.8 `LegacyState` 40/40 WF cases＋scene boot；save v2、death/retry、extract；兩 profile 可 boot | 玩法／存檔 parity 成立；美術重製、zone art、角色風格與 paired review 未成立 |
| Benchmark C | 本地 production 頁 real-keyboard 47 keys、4 shards、3 relays、turn 12/26、rest、save/restart/load、R replay | 本地 route 成立；`sealed=false`，外部 unseen acceptance 未成立 |
| Visual oracle | raw PNG decode＋recompute；74/74 structural checks；candidate captures 與 acceptance golden 分離；independent=false | 驗收誠實性修好；proxy metric 不構成 HG08–10 藝術鑑定 |
| External art pipeline | 無 | 未修：package runtime 仍只有 `three`；無 Greenware／Material Maker／LYGIA／ThreeNative 消費；主場景仍 primitive-first |

**A1 lane 的核心缺口不是「沒有 PASS 字樣」，而是即便所有本地結構檢查保持 PASS，仍然沒有任何機制把畫面與玩法提升到原規劃 M1／Benchmark 要求。**

---

## 2. 美術資產、材質、幾何、場景、音訊、動畫、鏡頭與 Runtime 審計

### 2.1 External-First 與依賴

- `package.json:19-29`：runtime dependency 只有 `three 0.188.0`；dev 為 TypeScript/Vite/Vitest/Playwright 類型工具。沒有 Greenware、Material Maker、LYGIA、ThreeNative、Rapier 等生產依賴。
- `ASSET-MANIFEST.json:192-193` 宣稱 13 個 generated GLB；`:49-56` 只有 `blender_hero_tower` 標為 Blender headless，其餘 12 個為 Python stdlib primitive builder。
- 原規劃文件早已指定 External-First 主路與資格化步驟：`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:169-188`，以及 WP05/06/07 `:416-418`。v0.3.0 把它降級為「自建 adapter 完全替代外部 provider」，未見 Owner scope CR。

### 2.2 GLB 資產：13 個容器、零貼圖、零動畫、零 rig

對 `assets/generated/*.glb` 的唯讀容器解析結果：

| 指標 | 實測值 |
|---|---:|
| GLB 檔數 | 13 |
| 全部 GLB 的 mesh 數／材質數 | 每檔 1 mesh、1 primitive、1 material |
| textures | 0 |
| images | 0 |
| animations | 0 |
| skins | 0 |
| actual triangles（解析 POSITION/index） | **17,704** |
| `ASSET-MANIFEST.json:193` 記錄 | **13,868** |
| `blender_hero_tower.glb` 實際 triangles | **3,836**；manifest `:54` 記 **0** |

- `scripts/build_procedural_assets.py:2088-2097`：GLB material 只序列化 `baseColorFactor`、`metallicFactor`、`roughnessFactor`；沒有 texture、normal、ORM、emissive map。
- `scripts/blender_generate_r5.py:17-64`：唯一 Blender 資產是一個 bevel+extrude 塔體，Principled BSDF 只有 base color/metallic/roughness 常數；無紋理、無 LOD、無動畫。
- 因此目前「13 個 GLB、13,868/17,704 triangles」是 primitive asset catalog 規模，不是專業資產管線；且 manifest 與實際容器不一致，見 A1-P2-03。

### 2.3 材質與貼圖

- `src/engine/materials.ts:18-31`：12 種固定三色 palette（steel/rust/concrete/wet/paint/glass/brass/sand/obsidian/circuit/hull/gold）。
- `materials.ts:33-137`：全部是 256×256 `CanvasTexture`，以 seeded noise、streak、circle、grid line 產生；`:139-152` 只給固定 roughness/metalness 參數；`:154-164` `createMaterial` 只綁 `map`。
- 全 repo 搜尋 `normalMap/roughnessMap/metalnessMap/aoMap` 僅出現在 `src/engine/pg-runtime.ts`（`1487`、`5481`、`5494-5495`）；`src/engine/materials.ts` 沒有這四類 map。主場景材質沒有真實 PBR channel 組。
- PG material 也只是樣本：`pg-runtime.ts:5420-5438` PG11 用 `MeshStandardMaterial`，把 ior/clearcoat/transmission 等放入 `userData.physicalSpec`，沒有建立 `MeshPhysicalMaterial`；`:5473-5482` PG14 以 heightMap 作 `map`，未綁 `normalMap`；`:5484-5496` PG15 把 ORM 打包成單一 `map`，僅在 `userData.ormSlots` 寫名稱，未實際綁 `roughnessMap`/`metalnessMap`/`aoMap`。這代表材質能力仍停留在展示規格與 proxy，而非 shipped PBR 生產。

### 2.4 幾何、場景構成與 PG 展示格

- `src/engine/geometry.ts` 的 10 個 builder 使用 Box/Cylinder/Torus/Sphere/Tube/Octahedron/Dodecahedron/CatmullRom 等基本體；`builders` 清單見 `ASSET-MANIFEST.json:27-38`。
- 四個 web 場景各自只 hard-load 2 個 GLB：
  - Breakwater：`src/games/breakwater/world.ts:109-111` load `gate_arch`、`blender_hero_tower`；固定 seed `:89`；場景主體由 `makeCrane`、八個 containers、crates、barrels、hand-built box warehouse 等 `:38-85,168-220` 組成；遊戲目標物 3 cells/3 consoles/2 hazards `:31-36`。
  - Windforge web：`src/games/windforge/world.ts:81-83` load `wind_turbine`、`forge_core`；固定 seed `:63`；主體是 forge core 與 primitive 場景 `:28-59,106-179`。
  - Holdout：`src/games/holdout/world.ts:80-83` load `relay_beacon`、`mech`；固定 seed `:62`；5×5 棋盤以 25 個 Box tile `:130-149` 與 primitive avatar/relay 組成。
  - Sealed：`src/games/sealed/world.ts:39-42` load `blender_hero_tower`、`relay_beacon`；固定 seed `:21`；6×6 棋盤以 Box tile、emissive orbs `:96-120` 與 primitive 目標物組成。
- 四場景都呼叫 `attachPgRuntime(scene, seed, offset)`（Breakwater `:111`、Windforge `:83`、Holdout `:83`、Sealed `:42`）。`src/engine/pg-kit.ts:29-57` 把 `createPgRuntimeWorld` 的 60 個 group 整批平移加入 scene；`src/engine/pg-runtime.ts:5919-5957` 以 10 欄×6 列、固定 `x=(index%10)*3.2, z=floor(index/10)*3.2` 排成展示格。它們是 live scene objects，但不是遊戲物件、場景構成或美術管線輸入。
- Production PG 具體仍是代表物：PG51 是 `InstancedMesh` 小方塊樣本（`:5609-5637`）；PG52 是 LOD 方塊（`:5639-5664`）；PG57 是 box 加 review cameras（`:5805-5828`）；PG58 建 RenderTarget 但只放進 userData 與 plane（`:5831-5847`）；PG59 以 hash jitter 造 8×8 假 diff（`:5850-5884`）；PG60 的 frame-time curve 來自 recipe probeTimeline（`:5887-5914`），非實際 GPU frame measurement。這不是 anchor-only，但也不是 production-integrated feature。

### 2.5 音訊、動畫、鏡頭與 runtime

- **音訊**：`src/engine/audio.ts:27-155` 是 Web Audio 合成器；`tone` `:62-77`、`chord` `:79-81`、`noise` `:83-102`、三種 ambient `:104-136`。延遲音已 seeded `:8-21,90,124`；但沒有 imported audio（`ASSET-MANIFEST.json:41-45`）、沒有音樂曲目、沒有 positional audio、沒有音量設定；總共只有 oscillator/noise 合成 primitives。
- **動畫**：13 個 GLB 的 animations=0、skins=0；主場景只做程式化旋轉／浮動／水面頂點波動／雨滴與粒子（例如 Breakwater `world.ts:621-648`、Sealed `world.ts:280-292`）。沒有角色骨架、animation clips、動畫狀態機或破壞／互動動畫。PG 的 SkinnedMesh/AnimationMixer 只在 `pg-runtime.ts:5135-5188` 樣本群組中出現。
- **鏡頭**：`runtime.ts:41-52` 的 resize 會更新所有 tracked camera aspect；四場景均 `trackCamera`。此為 R6 真正修好的 lifecycle 點。
- **Runtime**：Three.js 渲染、resize、dispose（`runtime.ts:100-142`）、音訊 dispose、listener 卸載均已具備；`publishDebug`（`core.ts:73-113`）在 production 移除 mutator，讓 A 的真鍵盤 evidence 有說服力。這是 v0.3.0 最大正向進展之一。

---

## 3. 可玩性量化現況

| 遊戲／benchmark | 玩法循環與內容規模 | 實測時間／規模 | 失敗／重試／存讀／重玩 | 判定 |
|---|---|---|---|---|
| **A：Breakwater Protocol**（web） | 3 energy cells → 3 breakers → 1 extraction gate；2 個 hazard ring；0 敵人、0 upgrade、0 economy；固定 seed 20261223 | `benchmark-a.json:572-583`：31.08s、310 key events、15 waypoints；start stability 100，end stability 100、timeRemaining 275、score 830；`breakwater/state.ts:1-2` 初始 300s、3 breakers | 成功 R restart；另 `benchmark-a-failure-retry-save.json:78-115`：hazard 8.07s 內 lost，89 keys，R 重試、F5/F9 存讀，0 exposed mutators | 短 vertical slice smoke；距 600–1200s 與完整探索內容很遠 |
| **Windforge: Ember Line**（web） | 12 ore；3 waves；每波 1 敵人，HP=1/2/3；repair 26；無 upgrade、無多關卡、固定 seed 40271 | `windforge/state.ts:55-57`、`:340-351`；E2E 用 QA teleport 在約 45s 上限內打完 3 波（`tests/qa/e2e.mjs:339-386`） | 可 save/load；E2E 打贏後重玩 | 小型防禦 demo；不是 B benchmark，也不是完整產品 |
| **Signal Vault**（web） | 5×5 grid、3 relays、3 enemies HP2、12 turns、2 AP；固定 seed 8089 | `holdout/state.ts:10-20`；E2E 約 30s 上限內鍵盤＋QA 混合完成（`e2e.mjs:452-490`） | save/load invariant；E2E 重玩 | 小型戰術 puzzle；不是外部 holdout |
| **C：Tideglass Foundry**（sealed-holdout web） | 6×6、4 shards、3 relays、4 hazards、26 turns、3 AP、1 exit；無敵人、無關卡分支、固定 seed 7331 | `sealed/state.ts:45-90`；`benchmark-c-browser-journey.json`：10.70s wall、47 keys、turn 12/26、score 375 | rest +4×2、HUD save/restart/load、R replay、0 exposed mutators | 本地 browser route 成立；不是 sealed/unseen，且內容短 |
| **B：Windforge Godot 4.8** | 3 zones 共用同一 arena；16 nodes（4/6/6）；3 repair levels；3 upgrade options；combat encounters 2→3→1 boss；save v2；無 distinct zone art | `legacy_state.gd:107-139,161-171,221-260`；`benchmark-b-legacy.json`：40/40 cases＋2 profile scene boot；每 profile mesh_count 26；無 live 遊玩時長紀錄 | DEAD retry、F5/F9、schema/tamper rejection、deterministic seeds | legacy state parity 成立；art remake／兩風格可辨識未達標 |

**規模結論**：

- 目前所有產品場景都使用固定 hardcoded seed（Breakwater `world.ts:89`、Windforge `:63`、Holdout `:62`、Sealed `:21`；Godot `main.gd:12`）。同一 seed 可重播是優點，但沒有 per-run seed、關卡變體或難度／獎勵 progression。
- 可玩內容集中於「收集少量資源 → 打開終點」的單迴圈；A、C 無敵人；B 雖有 boss 與三資源，但三區共用同一個 27×27 arena，場景幾何不變。
- 全部 R6 實跑時長都在數秒至數十秒級：A 31.08s、A fail/retry/save 25.36s、C 10.70s；沒有任何 600–1200s 完整 journey 證據。`AMBP/r6/EXTERNAL-GATES.md:16` 已明列 EXT-06 `OPEN_LOCAL_SCOPE`。

---

## 4. 對照原始規劃：M1、External-First、Benchmark A/B/C

| 原規劃要求 | 出處 | v0.3.0 實況 | 判定 |
|---|---|---|---|
| **M1：先交一個 professional scene playable pilot；M1 fail 不得 blanket build M2–M5** | 藍圖 `:413-418,436`；討論 `:7410-7422`（明稱最重要早期止損） | 無任何 M1 professional-scene gate 或已接受 artifact；主場景仍 primitive+Canvas；release 以 106/106 structural checks 作主要綠燈 | **未達成**；R6 的綠燈不能取代 M1 |
| **External-First：Greenware/Blender/Material Maker/LYGIA/ThreeNative 的 probe→consume→evidence→rollback** | 藍圖 `:167-188,416-418`；討論 `:5673-5685` | package 只 `three`；主材質自建 CanvasTexture；GLB 自建 stdlib builder＋1 個 Blender tower；無 provider lock、無真實外部美術工具消費收據 | **未達成**；adapter 取代 provider |
| **Benchmark A：10–20 分鐘（600–1200s）first-person industrial exploration / equipment tasks / challenges** | 藍圖 `:442`；`EXTERNAL-GATES.md:16` EXT-06 | 31.08s 成功、25.36s 失敗重試存讀；3 cells/3 breakers/2 hazards/1 gate；無 600–1200s 完整內容 | **未達成** |
| **Benchmark B：保留 legacy gameplay/save，重製角色/敵人/場景/NPR/PBR/FX/UI，兩 style 真正可辨，同場景 old/new art review** | 藍圖 `:443`；CNPGP PGF 文件 `:10031-10050`；`EXTERNAL-GATES.md:15` EXT-05 | LegacyState 40/40、save v2、extract 成立；但同一 arena、Box/Crystal 角色、palette-only 兩 profile、無貼圖/動畫/zone art；無 B 實畫面 paired review | **玩法 parity 部分達成；art remake 未達成** |
| **Benchmark C：獨立 custodian freeze 後 unseen package，watched evaluator 不改，外部 key/spec** | 藍圖 `:444`；`EXTERNAL-GATES.md:14` EXT-04 | 本地 6×6 fixture；`sealed=false`；freeze/reveal 同秒 10:23:09；key/spec 不在 current tree；external custody open | **未達成**；本地 route 只可當 smoke |
| **15 Hard Gates：HG08/09/10 禁止 placeholder/severe visual/art direction false pass；HG15 外部 AES** | 藍圖 `:448-468`；討論 `:7081-7124`；`EXTERNAL-GATES.md:11` | visual oracle 只有 5 張固定截圖與低階像素指標，`independent_visual_acceptance=false`；HG08/09/10/15 在 raw cases 為 external open | **未達成** |

---

## 5. A1 findings（P1／P2／P3）

### A1-P1-01 — External-First 沒有落地為主美術管線，仍以自建 primitive 與 CanvasTexture 充當核心生產

- **事實**：runtime 依賴只有 Three.js；13 個 GLB 全為單 mesh/單 material、0 texture/0 image/0 animation/0 skin；主場景材質是 12 類 256×256 Canvas 雜訊圖，無 normal/roughness/metalness/AO map；沒有 Greenware、Material Maker、LYGIA、ThreeNative 的實際 build/consume 證據。
- **證據**：`package.json:19-29`；`src/engine/materials.ts:18-31,33-164`；`ASSET-MANIFEST.json:27-56,192-193`；`scripts/build_procedural_assets.py:2088-2097`；GLB 容器實測（13/1 mesh/1 material/0 texture/0 anim/0 skin，17,704 triangles）；原規劃藍圖 `:169-188,416-418`。
- **影響**：M1 professional scene 沒有可到達的技術路徑；即使增加物件數、解析度與檢查數，畫面仍是 primitive/graybox 語彙；「工具名稱列入規劃」沒有變成產品能力。
- **根因**：External-First 被實際執行為 code-native adapter-only；外掛/工具資格化與 fallback 使用決策未被要求先於大規模資產施工。
- **最小修補**：只選 Benchmark A/B 之一作 vertical slice；至少資格化 1 個外部幾何 provider（Greenware 0.1.5 或 Blender Geometry Nodes/Modifiers）與 1 個材質 provider（Material Maker 或 Blender nodes/LYGIA），鎖版本、產 source+seed+license+raw log，由 runtime 實際載入；未經 Owner CR 不得以 adapter 取代。
- **驗收**：至少在一個受審場景有 4 個 hero asset family、4 組真實多通道 PBR 材質、可重跑的 provider build→runtime load→manifest→negative test；畫面需經 independent M1 review；結構檢查不能單獨 PASS。
- **回滾**：新管線放 feature flag `art_pipeline_v2`；保留 v0.3.0 assets 與 build digest 不動；關 flag 即回落現行 primitive material；回滾需還原 provider lock、recipe、manifest 同一提交。

### A1-P1-02 — 60/60 PG 是 live sample grid，不是 60 項 shipped production consumption

- **事實**：`createPgRuntimeWorld` 固定排成 10×6 展示格，`attachPgRuntime` 整批平移到場景角落；Material/Production 確有物件，但多個只是 recipe-driven proxy/代表物：PG11 不建立 physical material、PG15 不綁真實 ORM slots、PG58 不輸出實際 capture、PG59 用 hash jitter 造 diff、PG60 不由 GPU/frame measurement 產生。
- **證據**：`src/engine/pg-runtime.ts:5415-5595,5602-5917,5919-5957`；`src/engine/pg-kit.ts:29-57`；`evidence/loop/r6/pg-consumption.json:9-21`；`scripts/build_pg_consumption_r6.mjs:43-100`。
- **影響**：`60/60` 只能支持「物件存在、類型非 anchor-only」；不能支持「60 項能力已進入專業遊戲生產」或美術品質。這會誤導後續里程碑把展示覆蓋率當成能力成熟度。
- **根因**：R6 針對 R5 的 anchor-only 缺陷補了 object existence，未把 acceptance 提升為 semantic production use。
- **最小修補**：為每個 PG 增加 `production_usage` 狀態（`SHIPPED_CONSUMED` / `SAMPLE_ONLY` / `NOT_USED`）；先要求 Breakwater 的實際材質、InstancedMesh/LOD、capture、diff、timing 五類確實進遊戲場景與 QA 流程；其餘標 `SAMPLE_ONLY`，不再列入產品完成覆蓋率。
- **驗收**：`pg-consumption.json` 能證明 image maps 真正綁到 shipped mesh、render target 真輸出 PNG、diff 真比較 baseline/candidate、frame time 來自 runtime measurement；產品 gate 只計 `SHIPPED_CONSUMED`；展示格可留作 dev diagnostic，但不參與產品 acceptance。
- **回滾**：保留 `PG_SHOWCASE` 模式作診斷；產品頁不載入展示格；回滾只還原 gate 與 manifest 選項，不刪歷史 R6 evidence。

### A1-P1-03 — Benchmark A 仍是 31 秒短局，未達 600–1200 秒完整探索與可玩性

- **事實**：成功旅程 31.08s、310 key events、15 waypoints；初始 300s timer 僅走到剩 275s，stability 全程 100；玩法僅 3 cells、3 breakers、2 hazard、1 gate，無敵人、無 upgrade、無 economy。失敗／重試／存讀 journey 實測 wall 25.36s、89 keys；hazard 在 8.07s 耗盡 stability。
- **證據**：`evidence/loop/r6/benchmark-a.json:518-520,572-583`；`evidence/loop/r6/benchmark-a-failure-retry-save.json:78-115`；`src/games/breakwater/state.ts:1-2,84-163`；`src/games/breakwater/world.ts:31-36,348-391,568-587`；原規劃藍圖 `:442`；`EXTERNAL-GATES.md:16`。
- **影響**：Benchmark A 無法作為「完整可玩遊戲」交付；重玩只有同一固定解，無進度、無 build choice、無壓力曲線；玩家可在約半分鐘完成，無 10–20 分鐘體驗。
- **根因**：實際 implementation 以「可驗證短 journey」最小命中，沒有把 600–1200s 內容與 failure/recovery/progression 放入不可協商 acceptance。
- **最小修補**：把 A 擴成 3 區任務鏈（dock→pump/control→extraction），每區加入不同 hazard/維修/資源取捨與 escalation；加入失敗分支、重試、mid-run save、關卡進度、至少一段敵人/移動危害；保留 0 mutator real-keyboard journey。把現 31s 流程另命名 `Benchmark A smoke`，不得再作 A acceptance。
- **驗收**：完整 journey 從首次 input 到終點 600–1200s；至少 2 種失敗路徑、R retry、F5/F9 或同等 checkpoint、重玩後可選不同 seed/layout；`mutation_audit` 全 0；corresponding raw trace 與 report 一致。
- **回滾**：保留現 31s smoke script/evidence；新關卡用 `benchmark_a_expanded` flag；失敗時回滾到 smoke，但主 Benchmark A 仍維持 OPEN，不把 smoke 重新命名 PASS。

### A1-P1-04 — Benchmark B 只完成 legacy state parity；art remake、兩 style 與 paired art review 未完成

- **事實**：Godot 40/40 WF cases＋scene boot 為真；但場景是單一 27×27 arena，角色/敵人都是 `build_crystal` 或 `build_box`；兩個 art profile 只換 `_palette()` 的 5 個顏色；`toggle_art_profile` 重建同一幾何；zone 切換只重設 nodes，不重建環境；無 texture/shader/character animation。兩 profile 的 boot `mesh_count` 都是 26。
- **證據**：`benches/windforge-godot/main.gd:79-94,176-261,288-316,468-479`；`scripts/procedural_art.gd:5-121`；`scripts/legacy_state.gd:107-139,161-171`；`tests/run_legacy_headless.gd:396-412`；`benchmark-b-legacy.json` 兩 profile `mesh_count=26`；藍圖 `:443`；CNPGP 文件 `:10031-10050`；`EXTERNAL-GATES.md:15`。
- **影響**：B 只能證明 gameplay/save 約束存活，不能證明美術重製、NPR/PBR、角色/場景 identity 或原規劃的 old/new art comparison；把 40/40 當 B 完成會重演「功能 PASS 掩蓋 art fail」。
- **根因**：R6 已修的是 legacy state machine，美術層仍沿用最低成本 primitive 服務；B 的 art acceptance 被留在 external gate，但本地未形成可交付的重製 scene。
- **最小修補**：保留 `LegacyState` 不改；新增 B 的 art layer：至少 3 個 zone 有不同環境組合；workshop/player/兩類 regular enemy/boss 改成不同 silhouette 的 mesh family；兩個 profile 各自有不同 geometry/material/shader treatment（painted PBR/NPR vs ink outline/limited palette）；加 animation/VFX/UI；固定視角截圖與 old/new 對照。
- **驗收**：40/40 保持；兩 profile 真實 real-time boot/play；兩 profile 各至少 3 區視覺差異與 6 個具名 actor family，無 Box/Crystal 替代具名角色；固定 camera 截圖 raw 與 paired external art review Open→Accepted；不放寬 legacy cases。
- **回滾**：`LegacyState` 與現 scene 保持 functional fallback；新 art scene 由 `art_remake_v2` flag 控制；art gate 失敗時回滾新 scene，B 狀態保持 `PARITY_ONLY / ART_OPEN`。

### A1-P1-05 — Benchmark C 是本地模擬 fixture，尚未成為 external sealed unseen benchmark

- **事實**：本地 production 頁 real-keyboard route 成立：47 keys、10.70s wall、turn 12/26、score 375、rest +4、save/restart/load、replay。但 `sealed=false`、`sealed_claim_supported=false`、`external_custody_required=true`；freeze/reveal 皆 `2026-12-23T10:23:09Z`，strict freeze false；current tree 無 key/plaintext spec，但 spec/seed 仍在 repo；外部 unseen package 不存在。
- **證據**：`evidence/loop/r6/benchmark-c-browser-journey.json:8-12,293-346`；`evidence/loop/r6/benchmark-c-audit.json:6-22`；`src/games/sealed/state.ts:45-90`；`evidence/loop/r6/benchmark-c-audit.json:65-90`；藍圖 `:444`；`EXTERNAL-GATES.md:14`。
- **影響**：C 不能證明泛化、unseen robustness 或 anti-overfit；本地 6×6 fixture 與 10.7s route 只能當 regression smoke。把它計入 C acceptance 將重複 R5 的 self-sealed 問題。
- **根因**：R6 正確移除 key/spec 並降級，但沒有、也不能由 candidate 自行製造外部 custodian 權威。
- **最小修補**：本地端把所有 `C seeded` 命名改為 `C_LOCAL_FIXTURE`；CI 禁止 `sealed=true`；建立獨立 custodian 流程（capability freeze 前提交 hash、外部環境持 key/spec、候選人未見、unmodified evaluator），新題與新 freeze 另案；舊 R5 泄漏不可逆，不回收。
- **驗收**：外部 custodian receipt；freeze 嚴格早於 reveal 且早於 candidate implementation；key/spec 不在 candidate repo/worktree/artifact；外部 harness 對未修改 build 給出 raw pass/fail；在此之前 C 保持 `EXTERNAL_CUSTODY_OPEN`。
- **回滾**：外部 C 未成立時不刪本地 fixture；保留作 CI smoke 與 functional regression，只永遠不升級成 sealed acceptance。

### A1-P2-01 — 主場景 PBR／造型／場景構成深度不足，無法通過 M1 或 HG08–10

- **事實**：主材質只有 256 canvas albedo + 常數 roughness/metalness；GLB material 只有 baseColor/metallic/roughness 常數；13 GLB 0 texture；場景由 manual primitive 排列與 2 GLB 構成；沒有 UV 細節、normal、ORM、decal、風化層、PBR 分材質、場景 lighting art pass。
- **證據**：`src/engine/materials.ts:33-164`；`scripts/build_procedural_assets.py:56-127,2088-2097`；GLB container parse；`src/engine/geometry.ts` builder；`benchmark-a.json` success screenshot raw 對應之 74 structural checks（`visual-oracle.json:589-602`）僅量 colors/luma/edge。
- **影響**：畫面即使無 console error、frame time 合格，仍屬工程 graybox / programmer art；HG08 placeholder 與 HG09 重大視覺缺陷沒有可信自動判別；玩家第一印象與物件辨識不足。
- **根因**：R6 繼承 strict code-native 的「無外部 import」政策，把「程序化可重建」誤讀成「不能使用成熟程序化/技術美術工具」；production art contract 只凍結閾值，未凍結材質/造型 family。
- **最小修補**：先為 A 選 4 個 hero materials（濕鋼、鏽蝕、混凝土、發光元件）建立 albedo/normal/roughness/metalness/AO 圖層與 UV；以真實 map channels 綁入 `MeshStandardMaterial`；再對 4 個 hero objects 做 silhouette/分件/比例重製；固定 camera before/after。
- **驗收**：4 材質各具備實際 map channels 與 runtime binding；4 hero object 可由 blind judge 辨識類型/材質差異；M1 independent review 通過；placeholder negative corpus 被拒；visual oracle 不再以 74/74 作 art acceptance。
- **回滾**：`pbr_family_v2` flag 關閉即回舊 CanvasTexture；保留舊 screenshot/raw；新材質 manifest 與 recipe 同 commit 可回溯。

### A1-P2-02 — 音訊、角色動畫與 game feel 仍薄，HG11 不能靠事件 tone 通過

- **事實**：唯一音訊是 3 種 WebAudio synth ambient、tone/chord/noise；0 audio asset；GLB 0 animation/0 skin；角色與敵人沒有動畫 clip 或 articulated state；場景動態以材質/浮動/水面/粒子為主，沒有攻擊、受擊、死亡、交互或環境敘事動畫。
- **證據**：`src/engine/audio.ts:62-155`；GLB parse；`src/engine/geometry.ts` 無 skin/animation；`src/games/breakwater/world.ts:621-648`、`sealed/world.ts:280-292`；Godot `procedural_art.gd` 僅 Box/Crystal。
- **影響**：玩家得不到完整視聽回饋與角色生命感；HG11「動畫及必要視聽回饋正常」沒有實質證據；遊戲 identity 仍像 debug simulator。
- **根因**：runtime 優先完成 deterministic input/state 與音訊不 UB，未建立 event→audio/motion feedback contract。
- **最小修補**：A 先建立至少 8 個 gameplay event 與對應 SFX/visual feedback；加入 2 個 articulated actor 或 hazard（多部件 transform animation）與 movement/attack/hit/death clips；ambient 分區改變；保留 mute/volume/reduced-motion。
- **驗收**：event trace 可對上 audio/motion state；固定影片或 frame sequence 顯示連續狀態；無 audio clip 破音、無 motion 穿模；HG11 由 human/semantic review 接受。
- **回滾**：`audio_motion_v2` flag；關閉回現有 synth；不影響 state machines。

### A1-P2-03 — 資產 manifest 與 visual oracle 的度量有實質失真風險，不能作 M1／藝術 sign-off

- **事實**：`ASSET-MANIFEST.json:54` 把 `blender_hero_tower` triangles 寫 0，總數寫 13,868；實際 GLB 解析為 3,836 triangles、總 17,704，差異 +3,836；原因是 `scripts/build_asset_manifest_r5.py:12,18` 從 R5 `procedural-assets.json` 取 tri 並以 0 補缺。Visual oracle 74 checks 只驗 target freeze/object counts/5 張 candidate screenshot 的 colors/luma/edge 與 raw hash；`independent_visual_acceptance=false`（`visual-oracle.json:596-602`）。E2E 是 SwiftShader software smoke（`e2e.mjs:136-145`；`e2e-r6.txt` fps 3.8/2.6/2.5），且大量 teleport，不可作玩家時長或效能接受。
- **影響**：manifest 不能用於精確 triangle budget/資產審計；74/74 容易被誤讀為美術品質；QA E2E 被誤用為產品游玩證據。
- **根因**：evidence 繼承 R5 的彙總來源與 proxy metric；R6 沒有把所有數字改為由實際資產/raw scene 重算，仍以結構自檢命名但不斷被當品質訊號引用。
- **最小修補**：manifest 改由容器解析 triangles（或現成 glTF validator/trimesh）逐檔計算，與 R5 legacy table 脫鉤；visual oracle 改名 `STRUCTURAL_CAPTURE_CHECK`，輸出明列 `art_acceptance=false`；加入 placeholder 負測（彩色方塊/空場景必須無法取得 art gate）；CI 對 manifest mismatch fail；E2E 報告明列 software QA only。
- **驗收**：manifest per-file triangles 與 GLB container 一致；重跑 verify 對 mismatch fail-closed；negative corpus 會被 semantic/art gate 拒絕；任何 report 不再把 74/74 放進 art completion 欄。
- **回滾**：保留現有 R6 evidence 作歷史，新增 v2 manifest/visual report；parser bug 時回退 builder 但 manifest 保持 `INVALID` 不宣告 PASS。

### A1-P2-04 — 固定單一 seed 與單一 layout，重玩多樣性與程序化泛化未進入產品

- **事實**：四個 web world 的 seed 為常數 20261223/40271/8089/7331；Godot seed 48003；場景 hazard/cell/relay/ore 位置固定或由同一 seed 固定生成；A replay 直接回同局面；無 difficulty、run modifier、unlock、meta progression；不同 seed 只用於 unit replay test，不是可選遊玩模式。
- **證據**：`src/games/breakwater/world.ts:89`；`windforge/world.ts:63`；`holdout/world.ts:62`；`sealed/world.ts:21`；`benches/windforge-godot/main.gd:12`；`benchmark-a.json` restart state；state 常數表。
- **影響**：完成一次後沒有新決策；程序化引擎的 seed/layout 能力沒有在玩家端形成價值；也無法證明跨 layout 穩定性。
- **根因**：R6 以 reproducibility 為第一優先，將確定性等同固定局面，未增加 run seed 參數化與內容 variant。
- **最小修補**：世界入口接受 `runSeed`/difficulty；至少提供 3 種 seeded layout variant 與 2 個 difficulty/modifier；save 保存 run seed；保留 preset seed 作回歸；A 擴充內容與 variants 同步。
- **驗收**：同一 seed 完全重現；3 個 seed 產生可驗證不同 layout/目標分佈；存讀保留 seed；至少一個 variant 改變 hazard/任務順序而非只換位置；玩家可正常選擇。
- **回滾**：`seeded_runs_v2` feature flag；關閉時保留 curated fixed seed 作 demo；不影響 save schema 舊路徑。

### A1-P3-01 — 暫停、設定、音量、操作重映射與完整無障礙未完成，game feel polish 不足

- **事實**：全 `src/` 無 pause/pause menu、settings、volume 控制或 Escape menu；只有 HUD 的 save/load/mute/restart 與 CSS `prefers-reduced-motion`（`src/ui/styles.css:478`）。每款遊戲共用單一 Hud template（`src/ui/hud.ts:17-113`），沒有選項頁、音量 slider、難度/控制說明切換或 focus 管理。原規劃要求 pause/settings/control/mute/volume/reduced motion（藍圖 `:180,289,295,422`）。
- **影響**：玩家不能在長局中安全暫停、調音量或改操作；長局 600–1200s 擴充後會成為直接可用性缺口；無障礙與精緻感不足。
- **根因**：R6 的功能重心在 state/lifecycle/evidence，未把 player settings 納入 A1 可玩性 acceptance。
- **最小修補**：加入 pause overlay（停止 timer/state tick 但保持可檢視）、volume slider、reduced-motion toggle、control help/remap、Escape/鍵盤 focus trap；保存設定到 localStorage；對 A 優先完成。
- **驗收**：pause 時 state/timer 凍結，resume 恢復；音量/靜音可持久化；鍵盤可操作所有 dialog；prefers-reduced-motion 與手動 toggle 都生效；無 console/page error。
- **回滾**：`settings_ui_v2` flag；未啟用時回現有單一 HUD；不改動 game state schema。

---

## 6. 反證：v0.3.0／R6 真正做對的地方

1. **不是空殼**：Three.js/Vite build 可跑；44 unit tests、68 E2E assertions、GPU GTX 1080 capture、raw PNG decode 均存在（`evidence/loop/r6/unit-r6.txt`、`e2e-r6.txt`、`gpu-profile.json`）。
2. **A 的 real-keyboard 和 mutator 誠實性真實提升**：`mutation_audit` 全 0（`benchmark-a.json:574-583`），production surface 只 read-only（`benchmark-a-failure-retry-save.json:74-76`），R6 沒有再靠 teleport 完成 A 主路線。
3. **A 的失敗／重試／存讀不是假欄位**：hazard 真的 lost、R 真的 reset、F5/F9 真的恢复 cells=1（`benchmark-a-failure-retry-save.json:78-115`）；C 的 rest/hazard/save-load/replay 也由 real key 和 HUD 操作驗證（`benchmark-c-browser-journey.json:293-346`）。
4. **B 的 40/40 legacy parity 是真執行**：Godot 4.8 headless 兩個 profile 都跑 40 個 WF cases＋scene boot；`LegacyState` 有 3 resources、3 repairs、3 upgrades、combat/death/retry/boss/extract/save v2（`legacy_state.gd:107-139,161-271,282-305,478-654`）。它不能被貶成假遊戲。
5. **60/60 PG 的 anchor-only 真被修掉**：`createPgRuntimeWorld` 確實回傳 60 個 live `Object3D`，Material 10 個有 material bound、Production 10 個有具體 THREE class（`pg-consumption.json:9-21`；之前 R5 的 40 物件問題有反證能力）。
6. **R6 不再把外部 gate 假裝 PASS**：`AMBP/r6/EXTERNAL-GATES.md:11-20` 明列 EXT-01/04/05/06/10 全 open；`visual-oracle.json:596-602` 明列 `independent_visual_acceptance=false`；`benchmark-c-audit.json` 明列 `sealed=false`。這種誠實性是 R5/R6 對比中最重要的正向修正。
7. **Runtime 工程品質有實質改善**：resize aspect、listener dispose、scene resource dispose、Sealed 結束後快捷鍵、save semantic invariant、deterministic audio 都是可保留的資產。

這些反證支持「R6 是正確方向的 local hardening」，不支持「R6 已解決產品美術與玩法」。A1 的 P1 findings 是下一層產品缺口，不是否認 R6 的修補。

---

## 7. 根因鏈與 Main 整合優先順序

### 7.1 A1 根因鏈

1. **RC-A1-01｜External-First 未進硬約束**：工具清單存在，但 provider 未 qualification、未 build 資產、未 runtime consume；adapter 被接受為最終美術管線。
2. **RC-A1-02｜M1 與 visual gate 不成為 release blocker**：CI 以 44 tests/68 E2E/106 checks/74 visual checks 放行，沒有 M1 professional-scene 或 blind reviewer gate 的 rejection path。
3. **RC-A1-03｜以存在性代替語意消費**：60/60 物件、2 GLB、13 assets、4 games 等 countable artifacts 取代 production-integrated 證據。
4. **RC-A1-04｜Benchmark 目的縮成可快速實作的 slice**：A 31s、B palette swap、C local fixture；真實 functional evidence 有，原規劃的 content/art/generality 沒有。
5. **RC-A1-05｜長局 player loop 沒有設計落實**：缺少 600–1200s 關卡鏈、敵對壓力、progression、失敗代價、seed variants 與設定/無障礙。

### 7.2 Main 可直接執行的優先順序

1. **先重開 M1，不再新增平台/能力數量**：以 Breakwater 為唯一 vertical slice，輸出 professional scene 的 real screenshots + real input + material/asset provider evidence；M1 未過就停止 Benchmark 擴張。
2. **Provider 資格化**：對 Greenware/Blender、Material Maker/LYGIA 至少各選一條主路，建立 lock、raw log、runtime consumption、negative test、rollback；在報告中不再把 Named 當 Consumed。
3. **把 60/60 拆成 semantic consumption**：保留展示格作 diagnostic；凡未進 shipped scene/QA flow 的 PG 改 `SAMPLE_ONLY`，不得列入完成率。
4. **Benchmark A 內容重做**：600–1200s、3 區、2 failure modes、save/retry、seed variants；31s 只留作 smoke。
5. **Benchmark B art layer 重做**：不動 LegacyState；補角色/敵人/場景/zone/NPR-PBR/FX/UI 與兩 profile 真差異，再跑 external paired art review。
6. **Benchmark C 外包 custodian**：本地 fixture 永久改名、保持 sealed=false；新 C 另開外部 freeze/unseen/raw。
7. **證據修正**：GLB triangle manifest 重算；visual oracle 改名與 art gate 分離；E2E 標 software QA only；所有報告區分 structural vs art vs gameplay。
8. **長局前先補 player settings**：pause、volume、settings、reduced-motion、control help；否則 10–20 分鐘體驗沒有可用性基礎。

---

## 8. 本 lane 的邊界與重現入口

- 本報告只讀 `src/`、`scripts/`、`assets/generated/*.glb`、R6 raw/evidence、三份 source 規劃與 orchestration 契約；唯一寫入檔為本檔。
- GLB 統計可由容器 JSON chunk 直接重算：13 檔、每檔 1 mesh/1 material、textures/images/animations/skins 全 0、actual triangles 17,704；`ASSET-MANIFEST.json:54,193` 與此不一致。
- 本 lane 不執行新的外部 human review、不推定 A5 外部研究、不宣告正式 M1/Mission acceptance；本 lane 的 verdict 是產品／美術／可玩性審查，後續由 Main 併入 R58 全域方案及 R1 red-team review。