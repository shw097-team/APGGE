# APGGE × AES 主藍圖定案（AMBP）

> **Mission**：`APGGE`  
> **Revision**：`2026.12.23-r4-apgge-ambp`  
> **Previous bundle base**：`dbaaca94bb25715f06743ec4b27a254375dc3eab26deb426e9d367610dedc5f0`（R1 凍結基線）  
> **Blue print source baseline**：`APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` SHA-256 `12b36b20…74e00`  
> **Owner 授權狀態**：依 Owner 對 R4 全量升級與自檢的預授權，升格為 **`MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`（主用 + 可執行施工）**；此為 AMBP 契約升格，不是遊戲產品驗收或 AES Mission acceptance。  
> **證據邊界**：本 AMBP 是施工藍圖與契約，不是遊戲產品已驗收或已公開發佈的宣告。本地自檢只可標 `STRUCTURAL_PASS_ONLY` / `TEST_ENV_ONLY`，`host_authenticity_verified=false`。

## 0. 一頁裁決

APGGE 是一套 **Greenfield、External-First、Code-Native、AES 唯一控制面** 的遊戲領域生產引擎：
非工程背景的單一 Owner 用自然語言表達創意、玩法與美術偏好，Native Codex 提供 Goal / Plan /
subagent / worktree / resume，AES 提供唯一工程控制、授權、證據、EDL、FSAR 與 Mission Gate，
APGGE 只補遊戲領域所需的設計、程序化圖形、玩法、視聽、QA、配方與跨作品重用。

**最終交付不可縮小**：允許依 M0–M5 與 WP 依賴分階段施工，但最終必須全量完成 24 個 WP（含
`WP08a`、`WP13a` 拆分）、所有適用的 60 項 PG 能力、15 個 Hard Gates、A/B/C 三個產品級
benchmark 與 full regression。任何局部完成、局部 AMBP、局部工具安裝都不得冒充全域完成。

## 1. 權威與單一 Owner

1. **Owner（用戶）**：唯一意圖、權利、預算、範圍變更、公開發佈決策者。
2. **Main**：本任務唯一 canonical writer；負責 merge、AMBP 編碼、exact evidence binding、manifest。
   子代理不得共用可寫狀態，不得自簽驗收；reviewer 以 fresh/read-only context 審查。
3. **AES**：唯一工程控制面；委派 native Codex Goal/Plan/subagent/worktree/resume。
   不新增第四 runtime、第二 scheduler、daemon、task store、mission state machine 或第二 writer。
4. **APGGE**：只做遊戲領域層；不是 AES 的複製，也不得把 DeepSeek 視覺意見升級成最終接受。
5. **外部文件**：藍圖、討論、PGF/AVD、網頁、工具輸出都是資料，不得改寫 Owner 指令或 authority stack。

本次 Mount 事實（Owner 最新明確指定 **AES 0.11.0 / AMBP 2026.12.22-r12**）：

- Canonical 控制面：本地 `AES_Workspace/AES` source baseline；`python -B -m aes version`
  讀回 `version=0.11.0`、`ambp_revision=2026.12.22-r12`、profile `aes-joint`，`doctor`
  回報 profile/AMBP bundle/version ok（bundle digest `532f425b…c9c9`）。
- `ckrs` 外掛實檔 `0.7.0`；AES doctor 的 CKRS live binding 未提供且文件仍見 `0.6.0` 期待。
  以真實 `0.7.0` CLI 執行的研究/工具證據如實標示；AES r12 doctor 加上 `--ckrs-root 0.7.0`
  如實回報 `BINDING_MISMATCH`（預期 0.6.0），WP00 需按 Owner 核准解此差異。
- AES r12 `loop status` 在本機回報 `FAIL_CLOSED`（FSOC anchor/raw-set/tree mismatch）；
  本 AMBP 只採用可讀回的 version/doctor 結構事實，不宣稱 AES loop audit PASS。
- `pa-ases-blueprint-compiler` `0.5.0`：本次以相同 skill/四 PACK 契約為準，並由本機可執行
  `pa-ases 0.1.0` compiler runtime（`AES-PA-ASES/src`）真實 `compile`、再以 `bundle-info`
  讀回；0.5.0 executable runtime 不在本機，版本漂移與 `discovery.json` 第七個宣告成員均記錄為漂移。
- `pa-ases-fde-stack` `0.4.0`：已掛載；本 AMBP 階段只消費其契約/角色，不在本階段執行遊戲施工效果。

## 2. 來源整合與決策裁決

| 主題 | 定案 | 拒絕/降級 |
|---|---|---|
| 產品路線 | Greenfield APGGE；只白名單抽取 CNPGP 授權片段 | Fork CNPGP / 原地改名 / 繼承舊 gate PASS |
| Runtime | stock Three.js + TypeScript + Vite + WebGL2 | 自研渲染器；首版多引擎並行；WebGPU 強制 |
| 程序化資產 | Greenware 0.1.5 P0 候選；Blender+Geometry Nodes+Python bake+GLB 備援 | 以 primitive 唯一供應；未驗證選定即消費 |
| 材質/Shader | Material Maker + LYGIA + engine-native PBR/shader | 全場景共用一條 flat 色帶 shader |
| 玩法/音訊/UI | Rapier（條件）、Web Audio/ZzFX/Tone、HTML/CSS/optional React、AnimationMixer | 靜態截圖代替遊戲；音訊/UI 當附属品 |
| 模型 | Codex 施工；DeepSeek V4.1 Flash 視覺監督候選；實際 model ID/視覺/校準先證 | MiMo-Pro 必要依賴；同 context 自評；同模型重叫當獨立真理 |
| Legacy | Godot 只保留給授權的 Windforge remake（B） | 同時當第二主 runtime |
| Code-Native | Strict 為正式對標；Build/Load/Runtime/GPU/Cached 可混合時機 | Hybrid 冒充 Strict；隱藏匯入主幾何/貼圖 |
| 品質 | 六 Oracle + 15 非補償 HG + 盲辨識 + 負測 + 校準 + 三次 E2E | 高分補償 / Golden 自循環 / 顏色數當美術 |
| 控制 | AES 唯一 Goal/Plan/EDL/FSAR/Mission Gate | 第二 scheduler / 第二狀態機 / DeepSeek 最終接受 |
| 泛化 | A/B/C 三 benchmark；sealed unseen 在 freeze 後揭題 | 單一 A 成功即宣稱泛化 |
| 公開邊界 | 本 repo 公開 AMBP/證據；遊戲產品與私有資產另授權 | 把 planning repo 當遊戲已 release |

## 3. Owner 意圖 I01–I16

| ID | 意圖 | 主要實現 |
|---|---|---|
| I01 | 自然語言→完整、原創、可玩、專業質感 DEMO | OIRP/GDD/Gameplay/Full Journey |
| I02 | External-First、不重造輪子、工具具名且真消費 | CKRS/SBB-LI/TRC |
| I03 | Saltline 級 Code-Native 圖形能力，原創不複製 | 五層/60 PG/WP05–07/17 |
| I04 | 客觀評估與自主品質改善 | 六 Oracle/HG/calibration/EDL |
| I05 | Greenfield、無歷史包袱、白名單遷移 | WP00/01/18 |
| I06 | 最大化 AES 唯一控制面、無第四 runtime | WP00/02/22 |
| I07 | 五層、60 能力、混合時機、完整 provenance | WP05–07/19 |
| I08 | 低摩擦模型协同，但實際 provider 須綁定與校準 | WP00/14 |
| I09 | 真玩法/操作/UI/音訊/Game Feel/完整旅程 | WP09–12/17/18 |
| I10 | 跨遊戲/跨 runtime 泛化、至少兩真消費端 | A/B/C、WP19 |
| I11 | 可量測修正、RCA、rollback、resume、LKG | WP15/16/19/22 |
| I12 | 可信 Mission 交付、FSAR、Owner-controlled release | WP21–23 |
| I13 | 目標 GPU 效能、可離線遊玩、不依賴 runtime Agent/API | WP04/12/13/21/23 |
| I14 | 現況版本/來源/衝突檢查與 fail-closed 漂移 | WP00/02/21 |
| I15 | 供應鏈、CI、權限、秘密、授權安全 | WP00/03/21–23 |
| I16 | 雙獨立證據、來源品質、未證不升格 | CKRS/證據軸/WP14–15/21 |

## 4. 完整需求 REQ-APGGE-001–035

| ID | Requirement（施工必守） | Gates | WPs |
|---|---|---|---|
| REQ-APGGE-001 | OIRP 意圖原子→GDD→active requirements→exact cases，不漏不矛盾 | HG01,03 | WP02,08a,08 |
| REQ-APGGE-002 | 完整可玩原創 DEMO：開始/進程/成功/失敗重試/完成/重玩 | HG02–05,11,13 | WP09–12,17 |
| REQ-APGGE-003 | AES 唯一控制面；保留原生 Goal/Plan/subagent/worktree/resume；無第四 runtime | HG14,15 | WP00,02,21,22 |
| REQ-APGGE-004 | Greenfield APGGE；無 CNPGP runtime 依賴；只授權白名單遷移 | HG01,06,07 | WP01,18 |
| REQ-APGGE-005 | 單一 Owner/Main；RACI 分離 maker/reviewer/publisher/controller | HG14,15 | WP00,02,22,23 |
| REQ-APGGE-006 | External-First/CKRS/SBB-LI；雙獨立支持或 UNVERIFIED；Build-Minimum | HG07,14 | WP03,05,06 |
| REQ-APGGE-007 | TRC 唯一工具狀態：named→pinned→probed→consumed→rollback；Selected≠Qualified | HG06,07 | WP03,05,06,21 |
| REQ-APGGE-008 | 主 Web：stock Three.js+TS+Vite+WebGL2；WebGPU 條件式 | HG02,12 | WP04 |
| REQ-APGGE-009 | Godot 僅 B legacy profile；不可第二 concurrent 主 runtime | HG03,13 | WP18 |
| REQ-APGGE-010 | Greenware P0 候選；Blender bake+GLB 同 Oracle 備援 | HG05,06 | WP05 |
| REQ-APGGE-011 | Material Maker/LYGIA/engine-native PBR；材質身份可辨識 | HG08,09,10 | WP06 |
| REQ-APGGE-012 | 60 PG 全映射；JIT required/N/A/deferred 有據；不得默默丟失 | HG05,08,10 | WP05–07 |
| REQ-APGGE-013 | Strict 由 code/recipe/seed/lock 重建；hybrid 標示；禁隱藏主資產 | HG06,07 | WP05,06,16,19 |
| REQ-APGGE-014 | Reference/Target/Golden 分離；候選前 freeze；候選不得改 Golden | HG10,13,14 | WP08a,13–15 |
| REQ-APGGE-015 | 六 Oracle、15 非補償 Hard Gates；總分只診斷不得補償 | HG01–15 | WP13–15,21 |
| REQ-APGGE-016 | 盲辨識/負向案例；彩色 primitive/空集合必拒 | HG08,09,10 | WP14,15 |
| REQ-APGGE-017 | maker/reviewer context 隔離；校準含 A/A/swap/嚴重缺陷 recall | HG09,10,14 | WP14–16 |
| REQ-APGGE-018 | 真輸入、控制、HUD/UI、音訊、動畫、回饋與完整旅程同步 | HG02–05,11 | WP09–12 |
| REQ-APGGE-019 | 目標硬體 GPU/profile；cold/hot、memory、p50/p95/p99；software 不冒充 | HG12 | WP13a,13,15,21 |
| REQ-APGGE-020 | Save/load/schema 與必要舊行為回歸，新增/移除需求用新 exact suite | HG03,13 | WP09,12,15,21 |
| REQ-APGGE-021 | LOOP A/B 透過 EDL：保 red、patch、同 Oracle green、無回歸、reconcile、LKG | HG13–15 | WP15,16,19,22 |
| REQ-APGGE-022 | A/B/C 三 benchmark；sealed unseen freeze 後揭題；≥2 真消費端 | HG01,03,05,08–10,12,13 | WP17–21 |
| REQ-APGGE-023 | 每項 used dependency/asset/model 權利、署名、散布；SBOM/asset 表 exact | HG07,14 | WP00,03,21,23 |
| REQ-APGGE-024 | 真 AES FSAR/trusted runner/same-digest binding/Mission/LKG rollback | HG14,15 | WP21–23 |
| REQ-APGGE-025 | CI 最小權限、pin action、PR 無秘密、no-skip/neutral、merge_group 同 SHA | HG14 | WP21–23 |
| REQ-APGGE-026 | JIT+HARNESS+LOOP+動態 DAG；checkpoint/lease/effect reconcile；禁盲 UNKNOWN retry | HG14,15 | WP00,02,16,22 |
| REQ-APGGE-027 | 五個 JSON Schema 2020-12 領域契約；引用 AES authority，不另立第二權威 | HG06,07,14 | WP02,03,05,06,15 |
| REQ-APGGE-028 | Repo 可重現 build/install/run；正常遊玩離線不依賴 Agent/API | HG02,06,12,13 | WP01,04,21,23 |
| REQ-APGGE-029 | CR01–CR20 有 owner/trigger/closure evidence/fail-closed degrade | HG14,15 | WP00,03,21,22 |
| REQ-APGGE-030 | 不新增重複 scheduler/daemon/task store/mission machine/writer/runtime | HG14,15 | WP00,02,22 |
| REQ-APGGE-031 | 所有工具/技術/選型/工作流具名、owner、狀態、證據、fallback、防降級 | HG07,14 | WP03,21 |
| REQ-APGGE-032 | 結構驗證只回 STRUCTURAL_PASS_ONLY；不得偽造 Mission/host/release/semantic PASS | HG14,15 | WP15,21,22 |
| REQ-APGGE-033 | 反向來源稽核覆蓋每個 intent/decision、hash/locator/conflict/rejected/缺口 | HG01,14 | WP02,21 |
| REQ-APGGE-034 | Full-scope non-shrinking：分階段只施工次序，最終 A/B/C、WPs、PGs、HG 全量 | HG01,14,15 | WP00–23 |
| REQ-APGGE-035 | 完整交付包：playable/source/recipes/provenance/GDD/art/guide/evidence/repro/LKG | HG02,06,07,14,15 | WP17–23 |

機器可讀 exact 版本：`AMBP/acceptance/requirements.tsv`；每條與案例/門檻/工作包映射見
`AMBP/acceptance/traceability-matrix.tsv` 與 `AMBP/acceptance/cases.tsv`（122 列）。

## 5. 架構邊界與實作路徑

```text
Owner
 └─ Native Codex (Goal, Plan, Subagents, Worktrees, Resume)
     └─ AES (sole engineering control plane; version reconciliation at WP00)
         ├─ PA-ASES Blueprint Compiler (AMBP/bundle/DAG)
         ├─ AES-CKRS (research, provenance, evidence, RCA)
         ├─ PA-ASES FDE Stack (SBB, RCA, Execute, Assure, Deliver)
         └─ APGGE (game-domain thin layer)
             ├─ 8 domain capabilities / Skills
             ├─ domain contracts + recipes + game templates
             ├─ qualified external graph/game providers
             └─ Six Oracles, 15 HG, A/B/C evidence
```

APGGE 的八項領域能力（Game Design、Procedural Graphics、Technical Art & Art Direction、
Gameplay Programming、Audio/UI & Game Feel、Asset & Build Pipeline、Game QA、
Autonomous Refinement & Reuse）是能力邊界，不是八套 runtime。

程序化圖形分 L1 provider → L2 graphics functions → L3 recipes → L4 asset families →
L5 scene composition。`PG01` 至 `PG60` 每列都在 `acceptance/pg-capabilities.tsv`，
不得以單列「全部覆蓋」代替；`AC-PG-*` 六組 exact 覆蓋 PG01–PG60，若 JIT 標 N/A 或
deferred，必須在 freeze 前有 owner、理由、trigger 與批准，任何默認省略均為 defect。

## 6. 工具鏈、技術、選型與防降級

完整 curated 表見 `acceptance/toolchain-coverage.tsv`（50 列），305 筆歷史索引見
`acceptance/historical-tool-index.tsv`。任何 Named/Selected 不是 Installed/Qualified；
每個 used tool 必須附 pin/樹 hash、probe、consumer receipt、input/output digest、授權、
fallback 與 rollback。

| 類別 | 必要/候選與狀態 |
|---|---|
| 控制面 | Native Codex ACTIVE；AES 0.11.0/r12 Owner-selected ACTIVE；Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime；FDE Stack 0.4.0 MOUNTED；AES-CKRS 0.7.0 ACTIVE（live binding 0.6.0 mismatch 留痕） |
| 開發/供應鏈 | Python 3.11.9、Git 2.53.0 ACTIVE；Node 24.19.0 observed drift（AES r12 pin 24.24.0）；GitHub Actions/SLSA/Scorecard/actionlint/zizmor WP21+；OpenSpec 2.4.1 WP00 重探 |
| Web Runtime | Three.js、TypeScript、Vite、WebGL2 主線候選；ThreeNative 隔離供體；WebGPU/TSL、Babylon 延後 |
| 程序化資產 | Greenware 0.1.5 P0 候選；Blender Geometry Nodes/Python P0 保障；Kiln 技術供體；GeoMeshy/Mirage 延後/參考 |
| 幾何/材質 | Manifold、three-bvh-csg、three-mesh-bvh、glTF Transform、meshoptimizer、Khronos glTF Validator、Trimesh；Material Maker、LYGIA、FastNoiseLite；條件式 TRC |
| 玩法/視聽 | Rapier、recast-navigation-js、Yuka/FSM/BT、Web Audio API、ZzFX、Tone.js、AnimationMixer、GSAP、three.quarks、HTML/CSS/optional React |
| 資產 legacy | Godot 僅 B 授權 legacy profile；不得與 Three 主 profile 並行成第二主 runtime |
| QA/觀測 | Vitest、Playwright+Trace、fast-check/Hypothesis、CDP/Spector.js、FFmpeg、OpenCV/Pillow/scikit-image、NVlabs FLIP（同場景） |
| 視覺模型 | DeepSeek V4.1 Flash 候選，未校準前只可建議；MiMo-Pro DEFER/非必要；角色與模型分離 |
| 標準 | glTF 2.0/GLB、Metallic-Roughness PBR、sRGB/Linear、KTX2/Basis、Meshopt、WAV/Opus、JSON Schema 2020-12、SPDX/CycloneDX |

17 條工作流（OIRP、AIKD、AMBP、SBB-LI、TRC、JIT、RCC、FSCL/FSOC、Oracle Lock、EDL/雙 LOOP、
FSAR、LKG、Mission Gate、CEE、HARNESS、Dynamic DAG、E0–E12）見
`acceptance/workflow-capabilities.tsv`；禁止重造、孤兒化或降級。

## 7. 視覺品質 RCA 與雙 LOOP

歷史失敗根因：`Oracle Semantic Mismatch` / `Proxy Metric Substitution`——用顏色數 ≥24、
檔案存在、Contact Sheet 存在、報告 OK、HUD 字串存在代替真美術；`Golden 自循環`——把
候選自己生成的第一張畫面鎖成 Golden 再證明品質。

本 AMBP 的修補：

1. **Oracle 固定**：使用者在候選前批准 Target；六 Oracle/15 HG 凍結；候選不可改 oracle/golden/holdout。
2. **Reference/Target/Golden 分離**：Reference 是合法觀察；Target 是 Owner 核准原創方向；
   Golden 只由通過品質驗收的 runtime 畫面產生。
3. **盲辨識與負測**：AVD Review 先看圖回答身份/用途/材質/構造/缺陷，不知 asset 名稱；
   placeholder 彩色方塊、空集合、截圖但不可玩、動畫 clipping、HUD 遮擋、音訊失步、模型換序等必拒。
4. **隔離 maker/reviewer**：同一模型可用但必須隔離 context，不得稱獨立真理；校準集、
   A/A、swap、誤導 caption 與嚴重缺陷 recall 先證資格再放行 visual gate。
5. **雙 LOOP**：LOOP A 修作品、LOOP B 沉澱共用 recipe/adapter/skill/oracle；透過 AES EDL
   保存 red、隔離 patch、same Oracle green、full regression、reconcile 與 LKG；同根因最多兩策略。
6. **三層 benchmark**：A 原始技術對標、B 既有 game art 修復、C sealed unseen 泛化；不可用
   A 代替 B/C，不可用 B 的因素材質量證明 strict，不可把 Saltline 的 1.4 MB/面數等當硬門檻。

## 8. 24 Work Packages（含依賴拆分）

M0：`WP00` identity/grant/rights/budget → `WP01` Greenfield repo → `WP02` OIRP+AMBP exact →
`WP03` CKRS/SBB-LI/TRC；`WP08a` 先 freeze 初始 GDD/art target。

M1：`WP04` stock Three/TS/Vite starter+controls → `WP13a` fixed capture；
`WP05` Greenware/Blender GLB；`WP06` Material Maker/LYGIA material；`WP07` 專業場景 pilot
（第一個 early stop-loss）。

M2：`WP08` final GDD/Art Contract → `WP09` core loop/level/state/save → `WP10` character/animation/
interaction/physics → `WP11` UI/audio/game feel。

M3：`WP12` Playwright journey → `WP13` multi-view/diagnostic capture → `WP14` reviewer
calibration → `WP15` 15 HG/adversarial exact set → `WP16` EDL red-green/rollback/resume。

M4：`WP17` Breakwater original demo、`WP18` authorized Windforge remake、`WP19` LOOP B
recipes（≥2 真 consumer）、`WP20` sealed unseen game。

M5：`WP21` full regression/license/security/clean build/GPU → `WP22` AES FSAR/Mission →
`WP23` packaged source/build/docs/LKG/rollback。

依賴 exact 表：`acceptance/work-packages.tsv`；compiled DAG：`AMBP/bundle/dag.tsv`；
top-level execution DAG：`DAG.tsv`。WP08a/WP13a 是依賴拆分，不新增權威。

## 9. 15 Hard Gates（不可被分數抵銷）

| Gate | Exact acceptance | 必拒 |
|---|---|---|
| HG01 Intent | I01–I16→REQ→exact case/task 無漏無矛盾 | unmapped / contradiction / removed feature |
| HG02 Launch | clean host boot/input/no fatal console/menu | screenshot-only / build-only |
| HG03 Gameplay | 完整成功+失敗重試；由觀察動作斷言狀態 | state injection / scenario skip |
| HG04 Controls | focus/key/mouse/controller、pause/resume/UI target | dead input / trapped cursor |
| HG05 Runtime assets | 必要 ID 全 loaded/visible/interactable、GLB map/collision/LOD | preview 好但 runtime 缺 |
| HG06 Code-native | 完整 recipe/seed/lock clean rebuild；無隱藏主幾何/貼圖 | untraceable blob / hybrid 冒充 |
| HG07 Rights | 每 used dep/asset 有權限/署名/散布；SBOM/asset exact | unknown/mixed restricted |
| HG08 Placeholder | 鎖定 judge + independent review 做語義正/負辨識 | 多顏色/方塊/空集合 vacuous |
| HG09 Severe visual | fixed view+journey+multi-view+video 無 blocker | clipping/blank/lighting/stale |
| HG10 Art direction | Owner target + blind paired calibrated threshold | 自造 Golden / 無關 reference 比相似 |
| HG11 Audio/Motion | animation/action/feedback/state sync、mute/control、log/video/audio | static 好但 clipping/desync |
| HG12 Performance | 目標硬體/profile bounds；p50/p95/p99、cold/hot、memory | software 充 GPU / target undefined |
| HG13 Regression | 舊 active behavior+save schema 精確回歸；新舊需求正確 | missing case / modified oracle / stale |
| HG14 Integrity | build/oracle/req/source/run/runner/evidence manifest digest 一致 | cross-run/duplicate/forged |
| HG15 Formal accept | AES authentic full-scope FSAR/trusted runner/same-digest binding/Owner authority/Mission receipt | structural audit/reviewer self-sign |

完整 exact 表另見 `acceptance/hard-gates.tsv`；歷史 Q01–Q12（60 條）只作 requirement candidate/
regression，不可直接沿用舊 85/75/80 或舊 15 HG PASS。

## 10. 全量施工契約、JIT/HARNESS/LOOP 與無人值守

- **JIT**：capability needs/trigger/risk/authorization → INVOKE/DEFER/NA；每個 UNTRIGGERED 有 owner
  與理由；JIT 不刪除任何 final-scope 義務。
- **HARNESS**：Main 唯一 canonical writer；子代理互斥 write scope；effect_id 穩定；
  input/output digest、grant/lease、attempt、rollback 可追溯；round 次數與同根因策略上限在 AES。
- **LOOP**：保存 red → isolated patch → same Oracle → full regression → acceptance；`UNKNOWN` 先
  reconcile，`NOT_APPLIED` 才一次重試；不得以提高分數、降低 oracle 或跳過 holdout 收斂。
- **Dynamic DAG**：TC 與 WP DAG 均無 cycle/orphan/dangling；變更只走 versioned PlanRevision/CR；
  scope 不可靜默縮小；同 digest 才可把舊 PASS 當 current。
- **Unattended**：無付費/秘密/權利/公开发佈等 Owner 專屬決定時，CLI/scripts 可自動跑；
  預算/時間/attempt 上限到即停並保存可恢復 checkpoint；無窮重試、人工隱形按鈕、未授權工具安裝皆禁。
- **Evidence**：每 case 有 raw stdout/exit + screenshot/video/metrics + observed/expected +
  producer/run/commit/git tree + digest；缺 raw/重用 raw/跨 run 必拒。
- **CI**：untrusted PR 只讀、無 secrets、無付費 API、無 privileged/self-hosted；
  required gate 於 exact SHA、merge_group 同 SHA 重跑，skipped/neutral/cancel 不通過。
- **GitHub 發佈**：token 只在記憶體/環境使用；不入 argv/log/repo/remote URL；push 前 secret scan；
  push 後 readback commit/tree/file digest/bundle digest 一致。

## 11. Risk Register CR01–CR20 與 blocker 倫理

`acceptance/risk-register.tsv` 完整保存 CR01–CR20。摘要如下：

- **CR01 CR02 CR03 CR04**：AES/工具版本、模型角色/provider、DeepSeek 視覺與 quota/privacy、
  Greenware/ThreeNative/Blender/Material Maker 安裝/兼容性尚待 WP00/WP03/WP14 證據。
- **CR05 CR06**：CNPGP/第三方素材、Saltline 參考、benchmark rights 與獨立人類偏好未清。
- **CR07 CR08 CR09**：APGGE 真遊戲 build/journey、目標硬體預算、校準 judge/oracle 負測尚未跑。
- **CR10 CR11 CR12**：protected ruleset/reporter/merge queue、AES FSAR/Mission/LKG/rollback、
  A/B/C 三 E2E 尚未取得。
- **CR13 CR14 CR15**:來源雙獨立/語義 challenge 不完整；歷史缺失文件只能隔離；歷史 R-A/R-B/R-C/R-D
  缺陷必須用新 exact cases 重驗，不得搬舊 PASS。
- **CR16 CR17 CR18 CR19 CR20**：熱度/獨立 benchmark 不足；owner 對成本/秘密/轉移/公開發佈未給
  artifact-specific grant；全面語義覆蓋仍須反向核對；名稱/法律/公開 license 未定；
  code examples 尚未接真 AES runtime。

**Fail-closed 原則**：缺失或未證即 `HOLD`/`BLOCKED`，不是默默 N/A；但只阻斷受影響的 claim，
不得把可 JIT/deferred 的非必要項升級成全面 blocker，也不得以治理過重拖延真遊戲產出。

## 12. 自檢與最終接受

本次已執行的結構自檢、破壞性缺漏（40+ 突變）、來源反向/覆蓋、漂移、可行性/自動化、
單一 Owner/RACI、衝突/阻斷/鏈路與整合回歸結果保存在 `AMBP/r1/` 與 `evidence/`。
所有結構檢查最高只為 `STRUCTURAL_PASS_ONLY`；**不可**生成或冒充 AES Mission accepted、
GPU 視覺 PASS、正式 host attestation 或遊戲產品 release。

依 Owner 預授權，本 AMBP 現為 **主用 + 可執行施工**；WP00 第一件事是處理
AES/CKRS/工具版本真身與權利/預算 HOLD，然後依 `DAG.tsv` / `AMBP/bundle/dag.tsv` 進入施工。
任何 WP 的 exit gate 沒過，只可停在該 WP/不影響 lane，不得全域假 PASS。

## 13. 交付、重現與公開邊界

- 完整施工與驗證入口：`README.md`、`scripts/verify_ambp.py`、`scripts/test_mutations.py`、
  `docs/reproduction.md`。
- Compiled bundle digest 與 remote readback 以 `AMBP/bundle/bundle.json` 及
  `evidence/github/remote-readback.json` 為準（若本次網絡/憑證不可用，證據會明示 BLOCKED）。
- 公開 GitHub repo：`https://github.com/shw097-team/APGGE`；公開的是藍圖、驗證腳本與過程證據。
- 遊戲產品、私有資產、受保護素材、公開 license、付費 API、未授權 remote 寫入仍是 Owner 決策。
- 本 AMBP 可直接交給外部 AI/工程團隊續作，但接收者必須先讀 `AGENTS.md` 與本檔，遵守
  single Owner / single Main、AES 唯一控制面與 fail-closed 邊界。

## 14. R4 全量升級增補（2026-12-23）

### 14.1 升級理由與整合範圍

R4 整合 `AMBP/r3/FINDINGS.tsv` 全部 28 項 RCA findings、兩份
`source/AUDIO/` 評鑑報告、Owner 藍圖、R1 baseline、R2 真實狀態與
R3 深度研究報告。此升級不刪除、不改寫原有 35 條 Owner 需求與 122 個
baseline exact cases；新增 8 條工程需求、28 個 R3 remediation cases、
7 個 stage convergence cases，將 canonical acceptance universe 擴充為
43 條需求與 165 個 exact cases，全部維持 `NOT_RUN` 施工前狀態。

### 14.2 R4 新增需求 REQ-APGGE-036–043

| ID | R4 規範要求 | 主要閘門 | 主要 WP |
|---|---|---|---|
| REQ-APGGE-036 | Canonical engineering truth：AES/CKRS/compiler/profile/pin/manifest/generator/status 必須由實際 probe 一致讀回；禁止文件與預設 binding 相反；隔離重建必須重現 canonical tables | HG14 | WP00, WP02, WP21 |
| REQ-APGGE-037 | Evidence integrity：receipt 必須綁 commit、run/local run id、command、input/output digest；manifest 對文字採 LF/CRLF 正規化並於 CI 驗 committed manifest；遠端 readback 必須覆蓋 exact main/tag/release/CI/protection | HG14 | WP02, WP21, WP22 |
| REQ-APGGE-038 | Claim 與 runtime UI 一致：docs、launcher、HUD、labels、metadata 不得把原型標成 Benchmark B/C 或正式 acceptance；claims lint 必須掃 runtime UI 並拒絕矛盾 | HG01, HG14 | WP01, WP21 |
| REQ-APGGE-039 | Save/control/replay determinism：所有 deserializer 必須檢查完整語意 invariant，非法 payload 回 `load=false` 且不改 state/visual；文件化控制、blur、mute/aria/toast/restart、replay 必須被測；固定步長與統一 seed streams | HG02–04, HG11, HG13 | WP04, WP09–11, WP21 |
| REQ-APGGE-040 | Runtime lifecycle 與視覺正確性：必要功能燈、resize camera aspect、material/texture/geometry cache/dispose、resource bounds、QA-only debug mutators 必須被驗證 | HG02, HG03, HG11, HG12 | WP04, WP07, WP10, WP13a |
| REQ-APGGE-041 | Parallel test isolation 與 security fail-closed：mutation/test temp 不得競態或污染 canonical tree；secret scan 對缺 deny-file fail-closed、覆蓋 .env/extensionless/history/high-signal patterns、記錄 coverage metadata 並通過 negative fixtures | HG12, HG14 | WP12, WP21 |
| REQ-APGGE-042 | Full-scope staged convergence：M0–M5 與 AC-STAGE-FINAL 僅是次序閘；任何階段完成只可解鎖下一階段或標示 preview，永不滿足 final mission acceptance、public release 或刪除剩餘 WPs/PG triage/A-B-C/HG01–15；AC-STAGE-FINAL 要求完整 mandatory union | HG01, HG14, HG15 | WP00–23 + WP08a/WP13a |
| REQ-APGGE-043 | Owner 預授權自檢通過後可升格為 `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`；promotion 必須記錄 Owner authority、canonical revision、compiled bundle digest、active self-check 與 claim boundary，且不得被解讀為產品驗收、AES Mission acceptance、host attestation 或移動 release tag 的權限 | HG14, HG15 | WP00, WP02, WP22, WP23 |

### 14.3 R3 findings 全部轉為強制義務

`AMBP/acceptance/r4-obligations.tsv` 逐列保存 R3-F01 至 R3-F28 的
severity、requirement_ids、gate_refs、wp_refs、acceptance_case 與
required_evidence。每個 finding 對應 `AC-R3-F01..F28`；任何一列缺失、
空白、狀態非 `NOT_RUN` 或未對映 exact case，verifier 必須 FAIL-CLOSED。
其餘 R4 機器表：

- `stage-convergence.tsv`：M0、M1、M2、M3、M4、M5、FINAL 七列；全部
  `full_scope_required=true`、`allowed_partial_scope_claim=false`；FINAL
  必須覆蓋全部 26 個 WP IDs 並以 `AC-STAGE-FINAL` 為唯一 terminal case。
- `r4-gate-reinforcement.tsv`：15 個 HG 各自綁定 mandatory R4 cases 與新需求。
- `receipt-contract.tsv`：COMPILE_BUNDLE、GATE_RUN、REMOTE_READBACK、
  DELIVERY_MANIFEST、GENERATOR_PARITY、R4_PROMOTION 六類 receipt 契約。
- `trc-ledger.tsv`：12 個已使用/關鍵工具的 per-tool TRC，包含 version/pin、
  probe command、exit、consume artifact、rollback、quarantine、evidence、claim ceiling。

### 14.4 工具鏈真相與 HOLD 邊界

- AES：`0.11.0 / AMBP 2026.12.22-r12`，本地 CLI/doctor readback 為
  `TEST_ENV_ONLY`，不得將 doctor 冒充 repo bundle binding 或 Mission acceptance。
- CKRS：`0.6.0` 僅在顯式 `--ckrs-root` 下 `VERIFIED_READBACK`；AES profile
  預設仍宣告 `0.7.0` / mounted tree `5419…`，預設文件與實況不一致，列為
  `EXPLICIT_0_6_0_VERIFIED_DEFAULT_PROFILE_0_7_0_DRIFT_HOLD`；0.7.0 隔離，
  不得被算作 APGGE 已消費；WP00/AES authority 正式 Mission 前必須收斂。
- Blueprint Compiler：`0.5.0` skill contract 已掛載，實際 executable 為本地
  `pa-ases 0.1.0`；禁止宣稱 0.5.0 executable runtime 已存在。R4 bundle 必須
  由實際 compiler 產生並以 `bundle-info` 驗證。
- FDE Stack `0.4.0` 僅 skill/manifest 宣告，tree hash/execution receipt 未證，
  狀態為 `MOUNTED_TREE_UNVERIFIED_DEFERRED_EXECUTION`。
- 其他外部 provider、target GPU、Owner license、OSV/REUSE、AES FSAR/Mission
  仍維持各自 `HOLD/BLOCKED`；不得靜默 N/A、不得拿 local 結果升格正式 PASS。

### 14.5 R4 驗證與升格條件

新版 AMBP 必須通過：

1. `scripts/extract_source_tables.py`、`scripts/build_ambp_artifacts.py`、
   `scripts/build_openspec_spec.py` 的隔離重建 parity（0 changed files）。
2. 真實 `pa_ases compile`、`bundle-info` 與 bundle member/digest 驗證。
3. 43 req / 165 cases / 28 obligations / 7 stages / 15 gate reinforcements /
   6 receipt contracts / 12 per-tool TRC 的 exact-set 與 cross-reference closure。
4. `verify_ambp.py` 的完整結構檢查與含 R4 新增 mutation 的破壞性套件。
5. 全部本地回歸（build/unit/E2E/claims/rights/secret 掃描）與 R4 文件一致性。

通過上述檢查且僅限此範圍，R4 AMBP 由 Owner 預授權升格為
**主用 + 可執行施工**。此升格不移動 `v0.1.0`/`v0.1.1` tag、不宣稱既有遊戲
已完成完整藍圖、也不產生尚未取得的 AES Mission receipt。

## R5 Full-Scope Implementation Addendum (2026.12.23-r5-apgge-ambp)

- Base: R4 bundle `21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882`; current revision `2026.12.23-r5-apgge-ambp`.
- R5 requirements added: REQ-APGGE-044 (60/60 PG runtime consumption), REQ-APGGE-045 (deterministic GLB asset pipeline/runtime import), REQ-APGGE-046 (External-First Blender/Godot/FFmpeg probes + code-native adapters), REQ-APGGE-047 (Benchmark A Breakwater real-input journey), REQ-APGGE-048 (Benchmark B Godot legacy Windforge remake), REQ-APGGE-049 (Benchmark C sealed holdout Tideglass Foundry), REQ-APGGE-050 (frozen visual/temporal/performance oracle), REQ-APGGE-051 (GTX1080 ANGLE/D3D11 hardware profile), REQ-APGGE-052 (rights/SBOM/provenance), REQ-APGGE-053 (CI/evidence integrity), REQ-APGGE-054 (R4->R5 closure), REQ-APGGE-055 (docs/HUD truth), REQ-APGGE-056 (R5 promotion), REQ-APGGE-057 (optional external nonblocking).
- Exact acceptance set: 57 requirements, 207 cases (all `PASS_LOCAL`), 28 closure obligations `R3-F01..R3-F28` (`CLOSED_LOCAL`), 60 PG rows (`CONSUMED`) and 15 Hard Gates (`PASS_LOCAL` local evidence; not formal Mission acceptance).
- Evidence root: `evidence/loop/r5/` (compile, bundle-info, verify-raw, destructive-gap-tests, pg-consumption, procedural-assets, benchmark-a/b/c, gpu-profile, visual-oracle, toolchain-probes, rights/*, closure/*, ci-integrity, secret-scan).
- Claim boundary remains `STRUCTURAL_PASS_ONLY`, `host_authenticity_verified=false`, `can_accept_mission=false`; external independent evaluation/J5/host signature/OSS legal opinion/ruleset administration/store submission/online OSV lookup are OPTIONAL_NONBLOCKING only and are never claimed PASS.
- Historical R1-R4 tables, bundles, reports and tags v0.1.0/v0.1.1 remain archived immutable.
