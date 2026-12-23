# PACK01 · 意圖、成果與非目標

> Mission `APGGE`｜Revision `2026.12.23-r4-apgge-ambp`｜Scope state `OPEN`
> 權威：Owner 最新明確指令 > 本 AMBP > `sources.json` / compiled bundle > 外部資料。
> 本 PACK 不是產品已完成宣告；它是可直接進入施工的完整藍圖。

## 1. Owner 意圖帳本

| ID | Owner 意圖（不可丟失） | 來源 | 對應施工 | 主要門檻 |
|---|---|---|---|---|
| I01 | 非工程 Owner 只需自然語言，即得到完整、可玩、原創、專業質感的遊戲 DEMO | U; N0 §1/§9; N1; N7 | WP02, WP08a, WP08–12, WP17, WP23 | HG01–03, HG10 |
| I02 | 外部優先、先搜尋再建造；成熟工具要具名、資格化、真消費 | U; N0 §2; N3; N4 | WP03, WP05, WP06, WP21 | HG06, HG07 |
| I03 | 達到 Saltline 級 Code-Native 程序化圖形能力，但不複製 Saltline 內容、關卡、程式或素材 | U; N7; N0 §6 | WP05–07, WP17 | HG08–10 |
| I04 | 用客觀多 Oracle 與自主改善，而非自評分數或代理指標 | U; N7; N0 §8/§11/§12 | WP12–16, WP19 | HG08–10, HG13 |
| I05 | 建立新 APGGE Greenfield，不繼承 CNPGP 歷史包袱；只做授權白名單抽取 | U; N0 §4/§9/§14/§15 | WP00, WP01, WP18 | HG01, HG06, HG07 |
| I06 | 最大化複用 AES 全棧為唯一控制面；不創第四 runtime/第二 scheduler/第二 writer | N0 §6/§10/§16; N4 §5; R2 | WP00, WP02, WP22 | HG14, HG15 |
| I07 | 完整圖形五層、60 能力、混合生成時機、strict/hybrid 分離與完整 provenance | N7 L9500+; N0 §6/§7 | WP05–07, WP19 | HG05–07 |
| I08 | 低摩擦模型協同；Codex 為宿主施工、DeepSeek V4.1 Flash 視覺監督候選，但必須綁實際模型並校準 | N7 L9812+; N0 §8 | WP00, WP14 | HG09, HG10, HG15 |
| I09 | 真可玩、可控、有 UI/音訊/Game Feel/完整旅程與回饋，不是靜態美圖 | N0 §9/§12; N4 App C | WP09–12, WP17–18 | HG02–05, HG11 |
| I10 | 跨遊戲可重用、跨 Runtime 泛化：A/B/C 三層實戰與至少兩個真消費端 | N0 §13; N7 L9979+ | WP17–20 | HG01, HG05, HG13 |
| I11 | 受控演化：RCA、隔離修補、同 Oracle 回歸、rollback、resume、LKG | N5 L1220+; N6 L361+; N0 §11 | WP15, WP16, WP19, WP22 | HG13–15 |
| I12 | 可信 Mission 交付：exact-set、FSAR、same-digest binding、Owner 控制發佈 | N6 §11/§12; R2 | WP21–23 | HG14, HG15 |
| I13 | 效能有目標硬體/profile；成品正常遊玩可離線，不依賴 Agent/API | N6 §4; N0 §17 | WP04, WP12–13, WP21, WP23 | HG02, HG12 |
| I14 | 先核對工具、版本、來源現況；漂移/fail-closed，不猜 | U; N0 §3; R1/R2 | WP00, WP02, WP21 | HG01, HG14 |
| I15 | 供應鏈、CI、權限、秘密、授權與工作流安全 | U; N4 §5.7; N6 §4; W12–14 | WP00, WP03, WP21–23 | HG07, HG14 |
| I16 | 雙獨立證據、來源品質、fail-closed；未證事項不得升格 | U; CKRS; N0 App E | WP00, WP02, WP14–15, WP21 | HG09, HG10, HG14, HG15 |

## 2. 最終成果（Definition of Done）

APGGE v0.1.0 不是「有幾個 Skills 或工具」；最終必須交出：

1. **Benchmark A — Breakwater Protocol**：原創港口工業探索／設備任務／挑戰的完整可玩 DEMO（候選 10–20 分鐘），由 strict code-native 配方重建場景、材質、光照、動畫、UI、音訊與玩法，不複製 Saltline。
2. **Benchmark B — Windforge Remake**：在授權與原版快照下，保留既有 Godot 玩法、存檔、探索／採集／工坊／Boss／撤返，重製角色、敵人、場景、PBR/NPR、VFX、UI 與兩個可辨識 style profiles。
3. **Benchmark C — Sealed Unseen Original**：在能力與配方凍結後才由獨立管理人揭題的未見原創遊戲；不可用已知 Frost Lantern 題目冒充 unseen。
4. **真實遊戲可玩性**：開始、進行、成功、失敗、重試、完成、重玩；鍵鼠／控制器依 scope；HUD/音訊/動畫/事件同步。
5. **可重現生產**：每項主要資產有 recipe/code/seed/tool lock/provenance；strict/hybrid 分開；同 seed 重建一致。
6. **交付包**：Playable Build、Complete Source、Procedural Recipes、Asset Provenance、GDD、Art Direction、Controls/User Guide、Quality Evidence、Reproduction Instructions、LKG。

## 3. 非目標與拒絕方案

- 不自研 C++ renderer、通用 geometry kernel、第四 runtime、第二 scheduler、daemon、task store、mission state machine、第二 canonical writer。
- 不自訓視覺評審模型；不把同一模型重叫多次當獨立真理；不默認任何 VLM 可放行。
- 不把 305 筆歷史外部工具全裝進主線；一律 External-First、TRC、JIT、Build-Minimum、Reuse-with-Exit。
- 不複製 Saltline 名稱、關卡、受保護內容或素材；不把 1.4 MB、三角面數、Draw Calls、8 小時等當硬性驗收。
- 不以 85.20 PDQS、顏色數、截圖存在、Gloden 存在、Sharder 編譯成功、AI 自評高分取代真品質。
- 不強制 MiMo-Pro 或雙 Runtime 並行；MiMo-Pro 為非必要延後候選，Godot 僅授權給 Benchmark B 的 legacy profile。
- 不將公開 planning repo 當產品 release；不發佈秘密、未授權素材或遊戲成品，除非 Owner 另給 artifact-specific grant。

## 4. 來源衝突與裁決

| 衝突 | 裁決 | 理由 |
|---|---|---|
| Greenfield vs Fork/原地重構 | Greenfield APGGE，CNPGP 僅白名單抽取 | 避免歷史架構與舊 gate 束縛；保留可驗證片段 |
| Three.js vs Godot / 多 runtime | Stock Three.js + TypeScript + Vite + WebGL2 為主；Godot 只做 B 的 legacy profile | Saltline 技術對標與降低主線複雜度 |
| Greenware vs Blender / 自建 generator | Greenware P0 候選；Blender bake+GLB 同 Oracle 備援 | 重用成熟工具，但不未驗證即宣告選定 |
| MiMo-Pro vs DeepSeek V4.1 Flash | DeepSeek 視覺監督候選；MiMo-Pro 非必要 DEFER | 控制成本與架構負擔；角色與模型分離 |
| strict runtime vs hybrid | Strict Code-Native 為正式對標；hybrid 可另授權且必須標示、權利審查 | 保持可重現，不把外部素材冒充 strict |
| 單一 A 遊戲 vs 全量泛化 | A/B/C 三層皆納入最終最終驗收 | 單一遊戲成功不能證明泛化 |
| 分階段施工 vs 縮小交付 | 可 stage/WP 施工，最終全量不可縮減 | Owner 明確要求 |

## 5. 證據邊界

- 本 AMBP 編譯與本地自檢屬 `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`，`host_authenticity_verified=false`。
- 任何外部主張未達雙獨立來源／直接驗證時保持 `UNVERIFIED`；材料清單、能力地圖與工具選型不是已安裝或已 PASS。
- 只有 AES trusted runner、FSAR 與 same-digest Mission binding 才能宣告正式 Mission accepted；只有 Owner 可決定公開發佈。


## 6. R4 升級增補（Owner 預授權與全量最終義務）

- 本 PACK 保留原 I01–I16；R4 新增 REQ-APGGE-036–043，覆蓋 canonical truth、evidence binding、claim consistency、save/control determinism、runtime lifecycle、parallel/security fail-closed、stage convergence 與 promotion boundary。
- R4 明確保留 R3 全部 28 findings 為施工義務；任何 finding 不得因文件修補、局部工具安裝、局部原型或單一階段 DONE 而關閉。
- M0–M5 僅為施工階段與止損次序；`AC-STAGE-FINAL` 需要完整 mandatory union，任何階段均不得宣稱 final full-scope acceptance 或 public release。
- Owner 預授權只升級 AMBP 契約為 `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`；不授權產品 release、不移動既有 tag、不替代 AES Mission Gate。
