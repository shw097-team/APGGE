# PACK02 · 領域需求與能力

## 1. 需求索引（35 條，canonical 機器表見 `acceptance/requirements.tsv`）

| ID | 核心要求 | Intents | Hard Gates | WPs |
|---|---|---|---|---|
| REQ-APGGE-001 | 意圖原子→OIRP/GDD/active requirements/exact case 無遺漏、無矛盾 | I01,I14 | HG01,HG03 | WP02,08a,08 |
| REQ-APGGE-002 | 完整可玩原創 DEMO：開始/進程/成功/失敗重試/完成/重玩 | I01,I09 | HG02–05,11,13 | WP09–12,17 |
| REQ-APGGE-003 | AES 唯一控制面；保留原生 Goal/Plan/subagent/worktree/resume；無第四 runtime | I06,I12 | HG14,HG15 | WP00,02,21,22 |
| REQ-APGGE-004 | Greenfield repo；無 CNPGP 強制 runtime 依賴；只白名單遷移 | I05,I14 | HG01,06,07 | WP01,18 |
| REQ-APGGE-005 | 單一 Owner/Main canonical writer；RACI 分離 maker/reviewer/publisher/controller | I06,I12,I15 | HG14,HG15 | WP00,02,22,23 |
| REQ-APGGE-006 | External-First：CKRS/SBB-LI、雙獨立支持或 UNVERIFIED、Build-Minimum | I02,I14,I16 | HG07,HG14 | WP03,05,06 |
| REQ-APGGE-007 | TRC 唯一工具狀態權威：named/pinned/probed/consumed/evidenced/rollback；Selected≠Qualified | I02,I15 | HG06,HG07 | WP03,05,06,21 |
| REQ-APGGE-008 | 主 Web profile：stock Three.js+TS+Vite+WebGL2；WebGPU 條件式 | I03,I13 | HG02,HG12 | WP04 |
| REQ-APGGE-009 | Godot 僅 B 的 legacy profile；不可成第二 concurrent main runtime | I05,I10 | HG03,HG13 | WP18 |
| REQ-APGGE-010 | Greenware P0 候選；Blender/Geometry Nodes/Python bake+GLB 同 Oracle 備援 | I02,I03 | HG05,HG06 | WP05 |
| REQ-APGGE-011 | Material Maker/LYGIA/engine-native PBR+shader；材質身份可辨識，禁一色帶通用 | I03,I07 | HG08–10 | WP06 |
| REQ-APGGE-012 | 60 PG 全映射；JIT required/N/A/deferred 需凍結前批准；不得無聲丟失 | I03,I10 | HG05,08,10 | WP05–07 |
| REQ-APGGE-013 | Strict Code-Native 由 code/recipe/seed/tool lock 重建；禁隱藏主幾何/貼圖；hybrid 標示 | I03,I07 | HG06,HG07 | WP05,06,16,19 |
| REQ-APGGE-014 | Reference/Target/Golden 分離；候選前 freeze；候選不得自造/改 Golden | I04,I12 | HG10,13,14 | WP08a,13–15 |
| REQ-APGGE-015 | 六 Oracle + 15 非補償 Hard Gates；加權分只診斷 | I04,I09,I12 | HG01–15 | WP13–15,21 |
| REQ-APGGE-016 | 盲辨識、負向案例、彩色 primitive block/空集合必拒 | I04,I09 | HG08–10 | WP14,15 |
| REQ-APGGE-017 | maker/reviewer context 隔離；同模型非獨立真理；校準含盲測/swap/A-A/嚴重缺陷 recall | I04,I08,I12 | HG09,10,14 | WP14–16 |
| REQ-APGGE-018 | 真輸入、控制、HUD/UI、音訊、動畫、回饋與完整旅程同步 | I09 | HG02–05,11 | WP09–12 |
| REQ-APGGE-019 | 目標硬體 GPU profile；cold/hot load、memory、p50/p95/p99；software 不得冒充 | I13 | HG12 | WP13a,13,15,21 |
| REQ-APGGE-020 | Save/load/schema 與必要舊行為回歸；新增/移除需求按新 exact suite | I09,I11 | HG03,13 | WP09,12,15,21 |
| REQ-APGGE-021 | LOOP A/B 透過 AES EDL：保 red、隔離 patch、同 Oracle green、無回歸、reconcile、LKG | I04,I11,I12 | HG13–15 | WP15,16,19,22 |
| REQ-APGGE-022 | A/B/C 三 benchmark；sealed unseen 在 freeze 後揭題；跨作品至少兩真消費端 | I01,I10 | HG01,03,05,08–10,12,13 | WP17–21 |
| REQ-APGGE-023 | 每項 used dependency/asset/model 權利、署名、散布；SBOM/asset 表 exact-set；未知隔離 | I12,I15 | HG07,HG14 | WP00,03,21,23 |
| REQ-APGGE-024 | 正式交付需真 AES full-scope FSAR/trusted runner、same-digest binding、Mission receipt、LKG/rollback | I12,I13 | HG14,HG15 | WP21–23 |
| REQ-APGGE-025 | CI 最小權限、pin action、PR 無秘密、no-skip/no-neutral aggregate、merge_group 同 SHA | I15 | HG14 | WP21–23 |
| REQ-APGGE-026 | JIT+HARNESS+LOOP+動態 DAG：exact trigger、互斥 scope、checkpoint/lease/effect reconcile、盲 UNKNOWN 重試禁 | I11,I12 | HG14,HG15 | WP00,02,16,22 |
| REQ-APGGE-027 | 五個 JSON Schema 2020-12 領域契約，引用 AES 欄位，不另立第二權威 | I07,I12 | HG06,07,14 | WP02,03,05,06,15 |
| REQ-APGGE-028 | Repo 可重現；正常遊戲離線，不依賴 Codex/AES/CKRS/DeepSeek API | I13 | HG02,06,12,13 | WP01,04,21,23 |
| REQ-APGGE-029 | CR01–CR20 有 owner/trigger/closure evidence/fail-closed degrade；不得以文字關閉 | I12,I14 | HG14,HG15 | WP00,03,21,22 |
| REQ-APGGE-030 | APGGE 不新增重複 scheduler/daemon/task store/mission state machine/writer/runtime | I06,I15 | HG14,HG15 | WP00,02,22 |
| REQ-APGGE-031 | 所有工具/技術/選型/工作流/開源項目具名、owner、disposition、trigger、證據、fallback、防降級 | I02,I15 | HG07,HG14 | WP03,21 |
| REQ-APGGE-032 | structural verifier 只回 STRUCTURAL_PASS_ONLY，不能製造 Mission/host/release/semantic PASS | I12,I16 | HG14,HG15 | WP15,21,22 |
| REQ-APGGE-033 | 反向來源稽核逐 intent/decision 對 req/case，列 hash/locator/conflict/rejected/unresolved | I14,I16 | HG01,HG14 | WP02,21 |
| REQ-APGGE-034 | Full-scope non-shrinking：分階段只係施工次序；24 WP、splits、applicable 60 PG、A/B/C、15 HG 最終皆不可縮 | I01,I05,I12 | HG01,14,15 | WP00–23 |
| REQ-APGGE-035 | 完整交付包：playable/source/recipes/provenance/GDD/art/guide/evidence/repro/LKG | I01,I12 | HG02,06,07,14,15 | WP17–23 |

## 2. 領域能力（八項，不是八套 Runtime）

1. Game Design：自然語言→玩法循環、規則、關卡、進度、勝敗、GDD。
2. Procedural Graphics：幾何、建模、材質、貼圖、世界、光照、動畫、VFX、最佳化。
3. Technical Art & Art Direction：風格、視覺語義、material identity、構圖、鏡頭、資產契約。
4. Gameplay Programming：狀態、物理、碰撞、角色/NPC、互動、導航、存檔、事件。
5. Audio, UI/UX & Game Feel：程序化音訊、音樂、環境音、操作回饋、HUD/選單、輸入映射、鏡頭感。
6. Asset & Build Pipeline：生成、烘焙、轉換、版本、授權、壓縮、runtime 整合、可重現打包。
7. Game Quality Assurance：自動化 playtest、視覺/語義/時間/效能 QA、完整旅程、負向案例。
8. Autonomous Refinement & Reuse：缺陷定位、修補、配方沉澱、跨作品/跨 runtime 泛化。

## 3. 程序化圖形五層與 60 能力

- **L1** 成熟原生/外部 provider：Three.js、Godot legacy、Blender、Material Maker、LYGIA 等。
- **L2** Graphics functions：Bevel、Extrude、Sweep、Noise、SDF、IK、PBR、Scatter。
- **L3** Procedural visual recipes：風化金屬、潮濕地面、手繪岩石、工業建築、自然環境。
- **L4** Parametric asset families：建築、機械、角色、植被、地形、道具。
- **L5** Game visual composition：完整場景、鏡頭、構圖、風格、UI、動態。

`acceptance/pg-capabilities.tsv` 保存原藍圖的 60 個 exact ID、名稱、候選與行號；`acceptance/cases.tsv` 的六組 `AC-PG-*` 以 exact PG ids 覆蓋 PG01–PG60。JIT 可標 required／approved-N/A／deferred，但不得默默漏掉；變更需 versioned CR 與 Oracle freeze 前批准。

## 4. 六 Oracle、15 Hard Gates 與歷史 Q

- O1 Structural：glTF/recipe/measure/source/provenance。
- O2 Functional：Vitest/Playwright/真遊戲狀態。
- O3 Semantic：無名稱提示的盲辨識。
- O4 Visual：Art Direction/blind paired review/嚴重缺陷。
- O5 Temporal：trace/video/audio/event sync。
- O6 Performance：目標 GPU/browser/profile、cold/hot/memory/p50/p95/p99。

HG01–HG15 的 exact acceptance 與必拒條件保存在 `acceptance/hard-gates.tsv`；任何 `NOT_RUN/MISSING/FAIL/SKIPPED/STALE` 都不能通過。加權品質分（候選 visual 30 / gameplay 25 / controls 15 / AV 10 / stability 10 / completeness 10）只作診斷，無補償。

舊 60 Q 只作為 requirement candidate / regression library，完整 60 列及新 HG 路由見 `acceptance/legacy-q-routing.tsv`；不得沿用舊 85/75/80 門檻當新 build PASS。

## 5. 視覺品質特別條款（來自 RCA）

- 舊 CNPGP 問題：用資產報告 OK、圖片數量、顏色數 ≥24、Contact Sheet 存在、HUD 字串存在代替真美術判斷，構成 Oracle Semantic Mismatch。
- Reference Art、Target Art、Golden Art 不得混同；Golden 只能在通過獨立品質審查後鎖定。
- AVD-Review 先盲辨識物件身份/用途/材質/構造/可見缺陷，再對契約；不知物件名稱。
- 同模型設計與審查可用同一模型不同隔離 context，但不得稱獨立真理；需 Owner 基線、確定性檢查、負向案例與校準。
- 不可把 Saltline 藝術方向套成一個固定風格；B（手繪/Painterly/NPR）與 C（不同視角/題材/玩法）證明泛化。


## 6. R4 需求擴充與 exact-case 增補

- 原 35 條需求不刪改；新增 `REQ-APGGE-036` 至 `REQ-APGGE-043`，以 canonical `acceptance/requirements.tsv` 為機器真相。
- `acceptance/cases.tsv` 從 122 增至 165：新增 8 個 `AC-REQ-036..043`、28 個 `AC-R3-F01..F28`、7 個 `AC-STAGE-M0..M5/FINAL`；全部 `NOT_RUN`。
- `acceptance/r4-obligations.tsv` 將 R3-F01..F28 逐項對映 requirement/gate/WP/exact case。
- `acceptance/stage-convergence.tsv` 要求全 7 階段 `full_scope_required=true`、`allowed_partial_scope_claim=false`；FINAL 覆蓋全部 WP 並綁 `AC-STAGE-FINAL`。
- `acceptance/pg-capabilities.tsv` 保留 60 列並加入 `REQUIRED_TRIAGE_REQUIRED` 與 required/approved-N/A 規則；`acceptance/r4-gate-reinforcement.tsv` 強化全部 15 HG。
