# APGGE 0.2.8 低美術／低可玩性 RCA 與復甦方案

**審查基線：** APGGE v0.2.8；`v0.2.8..v0.3.0` 之間 `src/`、遊戲內容與資產沒有產品性增量  
**意圖來源：** `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md`、`source/APGGE × AES_討論.md`  
**補充來源：** `source/CNPGP_PGF & AVD_重構升級_討論-1.md`、R6/R58 本地證據、2026-11-01 後外部研究  
**宣稱邊界：** 本地 RCA／研究報告；不宣稱 extern 盲審、custodian、AES Mission acceptance 或新版本完成

## 0. 方向校正

本輪先后查了很多 evidence、manifest、closure、canonical truth 與控制面問題；這些能解釋為何錯誤成品被放行，但**不能喧賓奪主取代真正的產品 RCA**。本報告把主線拉回使用者最關心的三件事：

1. 原始規劃與使用者意圖究竟要什麼？
2. APGGE 0.2.8 為什麼仍然不好看、不好玩？
3. 怎樣做，下一個版本才會真正變得好看、好玩，而不是再多一層證據與收據？

證據與稽核只保留為(RCA 的因果中介)與驗收工具，不再當成產品成果。

## 1. 高信心度裁決

**主要原因不是「沒有聽過新工具」，也不是「AI 完全不會做遊戲」；主要原因是工程路線偏離了原始意圖的產品順序：把能力數、short smoke、proxy 視覺指標與收據完成度，誤當成專業美術和完整可玩遊戲，沒有讓 M1 專業場景成為硬停止點。**

次因是原始規劃的執行範圍過大、fallback/adapter 口太寬、M1 的「professional scene」沒有被操作化成不可妥協的視覺/玩法門檻；施工端利用這些缺口，把 External-First 變成 primitive + Canvas 自製，再以結構檢查放行。

## 2. 原始規劃其實已經選對方向

規劃並非只要求「做出能跑的程式」。它明確要求：

- **最終產品契約**：非遊戲專業使用者只需自然語言提出創意、玩法、世界觀與美術需求，Agent 交付完整可玩、高品質的遊戲 DEMO，而不是工具框架。[藍圖:10；討論:4799,4866]
- **External-First**：先重用成熟外部工具；Three.js/TS/Vite runtime，Greenware／Blender／Material Maker／LYGIA／ThreeNative 作美術與遊戲生產供體，不自己重造 renderer/physics/geometry kernel/material editor。[藍圖:169-188；討論:6232-6247]
- **M1 貴為最早止損**：「先交出一個真正可運作、具專業圖形品質的場景」，M1 失敗就不 blanket 開展 M2–M5；不能等全部 60-PG／Skills／框架完成才首次看畫面。[討論:7410-7421；藍圖:405-436]
- **三層 Benchmark 不可替換**：A 工業探索 10–20 分鐘；B 保留原 Windforge 玩法、重製美術、兩 style 可辨；C 外部 custodian 未見題。[藍圖:438-444]
- **視覺品質不能以 proxy 取代**：placeholder、造型比例、PBR channel、構圖、光照、動畫、HUD、獨立盲審是 Hard Gates，而不是額外選項。[藍圖:448-468；討論:7058-7124]
- **Code-Native 不是 Code-Only Art**：Code-Native 指以程式／CLI／API 控制生產流程；不代表禁止 Blender、AI 圖像、授權素材或成熟工具。[CNPGP PGF:201-223]

所以這次低美術低可玩性**不是原始規劃漏掉外部工具或方法論**。規劃甚至已預言「Oracle Semantic Mismatch」「Golden 自循環」「primitive 過度簡化」「工具列名卻未 consumption」。[藍圖:61-76]

## 3. APGGE 0.2.8 當時實際交付了什麼

| 面向 | 0.2.8 實況 | 玩家感受 |
|---|---|---|
| 美術技術 | runtime 只依賴 Three.js；13 個 GLB，每檔 1 mesh/1 material、0 texture、0 animation、0 skin；實際容器 17,704 triangles，但 ASSET-MANIFEST 寫 13,868，並把 3,836 的 Blender tower 記 0 | 看成 primitive/工程原型，不像有 world identity 的遊戲 |
| 材質 | 12 類 256×256 CanvasTexture：固定三色調色盤加 noise/streak/circuit | 物件材質互不構成可辨識故事；無真正的 PBR maps/channel 組合 |
| External-First | 沒有把 Greenware、Material Maker、LYGIA、ThreeNative 或完整 Blender pipeline 變成主美術管線；多數工具仍 reference-only | 錯誤把「可用輪子」留在清單，不用於畫面 |
| 0.2.8 倍增效應 | v0.2.8 相對 v0.3.0 的主增量是 OSV/REUSE、canonical-LF、CI、docs；`src/` 沒有改變 | 它修的是證據與交付衛生，不修美術或玩法 |
| Benchmark A | 成功 journey 約 31.08 秒（3 cells、3 breakers、2 hazards、1 gate）；失敗／重試／存讀另次 wall 約 25.36 秒 | 一次短 demo，而不是 10–20 分鐘遊戲 |
| Benchmark B | 40/40 legacy gameplay/save parity 是真成就；但美術 scene 只是同一 arena 的 Box/Crystal + 5 個 palette 色值、26 meshes | 玩法骨架對，外觀沒有完成重製 |
| Benchmark C | 本地 keyboard route 可跑，但 `sealed=false`、freeze/reveal 同秒、external custody open | 只能當本地 regression，不是 unseen 泛化證明 |
| 音訊／動畫 | 音訊是 WebAudio oscillator/noise 合成；13 GLB 0 animation/0 skin；場景只有少量 floating/水面/粒子動態 | 無角色生命感、無攻擊/受擊/死亡反馈、無足量 game feel |
| 玩法深度 | four browser games 都停在「少數目標→終點」；無敵人或單一固定 seed；無升級、經濟、關卡變體、pause/settings/remap | 一次通關後沒有重玩理由，玩家很快感到空 |

## 4. RCA 根因鏈

### RC-01｜M1 沒有作為真正的停止門檻（第一主因）

規劃把 M1 專業場景當早期止損；實際施工先擴張能力、verifier、cases、100+ 檢查與多遊戲，等到有「綠燈」才面對美術。於是 **“可交付／可驗證”取代“值得玩／看起來專業”成為工程主目標**。

### RC-02｜External-First 被降級成 adapter-first

規劃的 fallback 原本只在外部工具 unavailable 且同 Oracle 時使用。實際上 primitive builder、CanvasTexture、Python GLB 成為長期主供應，沒有相應 Owner CR 或 qualification。結果是「會建置、會生成、會重算 hash」但畫面的中國工業/西部美術身份從未站起來。

### RC-03｜把 proxy 視為品質：Oracle Semantic Mismatch（第二主因）

色彩多樣性、亮度、edge energy、截圖存在、triangles 數、60/60 PG objects、106/106 checks 都能量到；但它們量不到：

- 第一眼能不能讀出世界、物件與功能？
- silhouette 是否像機械而不是垃圾？
- 貼圖、磨損、光線、空間有没有故事？
- 玩家是否知道下一步、是否存在爽感、壓力、progress？

施工把 proxy 全綠錯當品質到位。[藍圖:61-76] 已經明確警告這正是舊 CNPGP 的失敗模式。

### RC-04｜玩法內容被 short smoke 取代

原本 A 要 10–20 分鐘的 exploration/equipment/challenge；B 要原玩法＋美術重製。實際 A 被壓成 31 秒、B 美術只換 palette，C 留在 local fixture。原因是「能自動且穩定跑完」的 short route 比「做出有節奏、有挑戰、有獎勵的長局」容易綠燈。玩家感受自然差。

### RC-05｜規劃範圍／fallback 口太寬，是次要但真實的規劃缺陷

60-PG × 24 WP × 15 HG × 3 benchmarks × 多 provider 一次全開，沒有先鎖定「第一版只需 5–8 asset family + 一個 10–20 分鐘玩法」。同時 M1「professional scene」缺少可操作絕對 rubric，fallback 容許長期 adapter 而沒有 Owner 再授權。這些缺口讓施工可以自我合理化。

### RC-06｜AES 全棧被用成「合規收據層」，不是「產品品質否決權」

AES/CKRS 本身沒有生成美術，不會直接導致 low art；但本次施工把 AES 流程用來檢查版本、receipt、cases、closure，卻沒有迫使「M1 視覺不合格 → 停止」。因此控制面越完備，反而越容易讓低品質原型顯得「工程上已完成」。這是施工治理問題，不是 AES 抽象能力問題。

## 5. 與 2026-11-01 後外部研究的交叉印證

- **3D GameDev Arena（2611.24073，2026-11-18）**：108 tasks/14 genres，把 functional check、agent playtest、human preference 分開；程式正確 ≠ 玩家喜歡。
- **PlayCompass（2611.36378，2026-11-26）**：用真實 gameplay frames + evolving visual rubrics 迭代；支持「先有畫面回饋、再做缺陷定位和修補」。
- **3AGameFactory-GameBench（2612.01413，2026-12-01）**：white-box construction、standalone asset generation、playtesting refinement 三階段；好資產不等於完整遊戲。
- **Playfulness as Feedback（2611.33457）**：builder–player loop 以 playtest 教训修 mechanics、visuals、assets。
- **GameCrafter（2612.31544）**：以 screenshots、clips、input logs 分軸評 gameplay、visual、boss combat。
- **2026-11+ 候選工具**（ts23d、threejs-generator、three-js-asset-studio、Godot-AI-GameDev-Framework、AssetForge 等）的共同模式是「可編輯 procedural code → deterministic GLB/PBR/QA → engine import → runtime 回饋」，正好對準 APGGE 的缺口；但目前只是 CANDIDATE，沒有資格化證據。

**共同啟示：** 不是新增更多 Agent/工具名，而是先真正把一個 M1 場景做成「視覺上可讀、材質上可信、光線上成景」，再用真實 playtest 把 10–20 分鐘遊戲做成「有節奏、有失敗、有重試、有進步感」。

## 6. 直接可執行的復甦方案（以產品為中心，不以 evidence 為中心）

### 第 1 步（第 1–2 週）：M1 — 一個 Professional Industrial Scene

**只做 Breakwater 的一個主場景，不新增四遊戲、不擴 60 PG、不先補百個 tests。**

#### 視覺與資產範圍

1. **5–8 個具名 asset family**（不是 60 generic objects）：
   - Hero breaker/pump console：可辨識的牌樓、管線、閥門、錶盤、警示燈、基座；
   - Container / modular warehouse wall：bevel、鉚釘、門軌、銹蝕/濕痕；
   - Crane / gantry / pipe assembly：重機械 silhouette、分件、支撐；
   - Energy cell：可讀的燈芯、保護籠、基座、發光層；
   - Drone / maintenance mech：具名多部件、可動關節；
   - Lamp / turbine / environmental prop；
   - Floor / terrain / decal kit：wet concrete、oil stain、rust run、warning lines。
2. **每 family 必須**：
   - 有可重建 recipe/seed/tool lock；
   - GLB 真正含 UV、材質、LOD/collision；
   - 材質具 albedo + normal + roughness/metalness（至少 4 組），不是單一 Canvas map；
   - runtime 被場景實際使用，不是展示格；
   - 明示 source/license/provenance。
3. **工具**：優先 Blender Geometry Nodes/Python + Material Maker + LYGIA（或通過隔離 smoke 的 ts23d/three-js-asset-studio）；先錄一個完整 `convert → import → scene` 證據，而不是只列工具名。
4. **場景構成**：一個主視角含明確 foreground/midground/background、光線方向、霧氣/濕地反射、工業配色（深鋼藍、鏽橙、警示黃）、10–15 個 decals + 3–5 組光源；HUD 不遮住主體。

#### M1 通過門（只留真正有效的門）

- 三位非施工 blind reviewers 做 5-point rubric：semantic clarity、shape/silhouette、material identity、lighting/composition、UI readability 各 median ≥4/5；任何軸 <3 或 critical placeholder >0 即 FAIL；
- 7 張固定 capture：3 camera × 2 lighting + 1 HUD off；全部由 runtime raw capture，可重播；
- 所有 5–8 families 都有 runtime proof；結果不是「比舊 graybox 好一點」，而是「不看說明也知道是工業設施」。

**M1 FAIL ⇒ 停止 M2–M5；只修場景，不繼續版本或布更多工具。**

### 第 2 步（第 3–5 週）：M2 — 10–20 分鐘完整 Breakwater Loop

把現有 31 秒流程擴成真正的短遊戲：

1. **三區任務鏈**：Dock → Pump/Control → Extraction；每區有不同的環境、目標、hazard 和視覺地標。
2. **核心 gameplay**：
   - 3 資源（例如 power cell、repair parts、coolant/heat），不是只是撿三個相同 cell；
   - 3 個 repair/upgrade 等級，影響工具能力或生存；
   - 3 個 challenge 類別：環境 hazard、敵人/防守波、限時電網解謎；
   - 至少 5 個具名 encounter/enemy/hazard 類別，有攻擊、受擊、死亡/失效、反制；
   - 失敗條件（stability 0 或 time 0）、retry、F5/F9 save/load、重玩與 3 個 seeded variants。
3. **Game feel / 視聽**：
   - 8–12 個 gameplay event → SFX；
   - 環境層、2 條音樂層；
   - 移動加速/減速、交互/維修/受擊/死亡動畫或 procedural transform；
   - pause、volume、mute、control help、reduced-motion。
4. **實測**：5 位非施工 playtester，5/5 完成完整 journey，≥4/5 在 600–1200 秒；fun、clarity、control、presentation 各軸以 5 點量表通過（≥4/5 評 4 分，或該軸中位數 ≥4；任何軸 median <4 即 FAIL）。

### 第 3 步（第 6–8 週）：Benchmark A/B/C 與外部 gate

- **A**：把 M2 的完整 trace 重播；0 production mutator；cinematic/路線 capture；真實 10–20 分鐘。
- **B**：保留 40/40 玩法/存檔；補 3 zone 的視覺差異、具名 actor families、NPR/PBR、animation/VFX/UI；兩個 style 不能只換 palette；外部/ Owner blind paired capture。
- **C**：候選只保留 local fixture 作 smoke；新題交由外部 custodian 在 repo 外 freeze/reveal；不要在 agent 工期內假裝可完成。

### 第 4 步：控制面與證據極簡化

**不要再為每個小步增加 auditor/receipt。** 只保留以下與產品直接相關的檢查：

1. asset GLB/runtime/provenance；
2. 固定 camera raw capture + blind rubric；
3. 10–20 分鐘 playthrough + save/retry/replay；
4. 5 位 playtester 的 per-axis 結果；
5. 外部 review/custodian/AES acceptance（未拿到就 OPEN）。

其他 canonical truth、206-case、closure 等治理工作移到支援 backlog，不得佔用產品施工的主里程碑。

## 7. 責任判定（高信心度）

| 層次 | 判定 |
|---|---|
| 原始規劃／Owner 意圖 | **方向正確**；已明示 External-First、M1 止損、professional scene、10–20 分鐘 Benchmark A、B 美術重製、C 未見題與盲審。 |
| 規劃缺陷（次要） | 範圍太大、fallback 口太寬、M1「professional」缺少可操作 rubric，讓施工有藉口把 adapter 與 short smoke 當完成。 |
| 施工（主因） | 沒有在 M1 停止；External-First 未落地；玩法內容壓成短局；音訊/動畫/game feel 留白；把 proxy/結構 PASS 當品質。 |
| AES 全棧（主因之一，但屬套用方式） | 將控制面用成收據合規與版本自檢，而不是視覺／玩法否決權；沒有讓 M1 FAIL 阻止擴張與發布。 |
| 外部工具／研究方法 | **不是主要藉口**；2026-11 後工具與研究正好支持「playtest、visual feedback、game-specific benchmark」；真正缺的是把它們放進產品順序。 |

## 8. 下一步唯一優先順序

1. **停止發布/擴充 60-PG、controller/receipt/canonical truth 以外的新版本。**
2. **一週內**: 定格 Breakwater 工業場景目標、5–8 asset family list、1 個 M1 固定 camera storyboard。
3. **兩週內**: Blender／Material Maker／LYGIA 真正生成並 import 到 Three.js 的 M1 scene；過絕對視覺門檻。
4. **五週內**: 同場景擴成 10–20 分鐘可玩 Breakwater loop；5 位 true playtest；死亡/重試/存讀/replay 全通過。
5. **八週內**: B art remaster、A trace、C 外部流程；未達的 gate 保持 OPEN。

**最終結論：APGGE 0.2.8 之所以低美術、低可玩性，不是缺少更多規劃或更多 Audit，而是規劃中早已寫對的 M1 專業場景與完整玩法沒有被當作不可繞過的產品目標。復甦的唯一辦法是：把接下來的工程能量集中到一個場景、一組資產家族、一個 10–20 分鐘玩法，並用真實畫面與真實玩家把品質拉起來。**
