# PACK03 · 架構、契約與治理

## 1. 架構邊界

```text
Owner（單一自然人）
  └─ Native Codex（Goal / Plan / subagent / worktree / resume）
       └─ AES 0.11.0 / AMBP 2026.12.22-r12（Owner 指定；本地 source baseline）唯一工程控制面
            ├─ PA-ASES Blueprint Compiler 0.5.0（AMBP）
            ├─ AES-CKRS 0.6.0 explicit research binding（profile default 0.7.0 drift 如實 HOLD）
            ├─ PA-ASES FDE Stack 0.4.0（SBB/RCA/Execute/Assure/Deliver）
            └─ APGGE（遊戲領域薄層）
                 ├─ 8 領域能力（Skills + contracts + recipes）
                 ├─ 成熟外部工具鏈（Three/Blender/Material Maker/...）
                 ├─ 六 Oracle + 15 Hard Gates（遊戲領域 evidence）
                 └─ 完整遊戲交付（A/B/C）
```

**硬邊界**：APGGE 不建立 scheduler、mission state machine、task store、daemon 或第二 canonical writer。AES 不包進 APGGE 複製；以實際版本/契約/runtime 消費。DeepSeek 只提供領域視覺 evidence，沒有最終工程接受權。

## 2. 控制面映射（AES 全棧實際消費）

| AES 能力 | APGGE 消費方式 | 不可降級 |
|---|---|---|
| Native Goal／Plan | 長程遊戲生產目標與施工計畫 | 不另寫第二 Plan/Oracle 狀態機 |
| Native Subagent／Worktree | 平行領域施工與隔離修補 | 只讀/互斥 scope；Main 唯一 merge |
| Blueprint Compiler | DISCOVERY/COMPILE/REVISE 四 PACK/bundle/DAG | digest 不手改；scope_state HOLD 被拒 |
| CKRS | 搜尋、工具研究、證據、RCA | 查詢 ledger/locator；fallback 如實標示 |
| SBB-LI | Search-Before-Build / Reuse-First / Build-Minimum / Reuse-with-Exit | 不得未研究即自造 |
| TRC | 工具 named→pinned→probed→consumed→rollback | Selected ≠ Installed/Qualified |
| JIT | 每 task 按 trigger 決定能力 | 未觸發需理由；不能抹除全量義務 |
| RCC | Requirement→Capability→Task→Case 閉合 | cycle/dangling/uncovered fail-closed |
| FSCL／FSOC | Full committed universe/需求/案例 scope lock | 不可用局部切片冒稱全量完成 |
| Oracle Lock | freeze target/req/case/seed/judge/runner | 候選不得改 oracle/golden |
| EDL | 真缺陷 red→patch→same Oracle green→regression | 無 red 不可宣稱修補；UNKNOWN 先 reconcile |
| FSAR | fresh/read-only 全範圍獨立審查 | reviewer 不自簽、不寫 candidate |
| LKG／rollback | 保存最後已知良好版本並實測回滚 | 無回滚不得交付 |
| Mission Gate | trusted runner + same-digest acceptance binding | structural audit 不可替代 |
| CEE | 描述性比較 | 不製造相對優勢 claim |

## 3. 單一 Owner／Main／RACI

| 角色 | Owner | 可做 | 不可做 |
|---|---|---|---|
| Owner | 用戶 | 意圖、權利、預算、公開釋出、scope change | 繞過 fail-closed、偽造 accept |
| Main | 本 session 唯一 canonical writer | merge、AMBP 編寫、exact evidence binding、manifest | 自我核准未證品質、structural 當 release |
| Worker/Maker | 子代理 | 隔離 scope 實作/recipe/asset | 寫 canonical、改 oracle/golden、publish |
| Researcher | CKRS lane | 來源研究、qualify、challenge、RCA | 把 operator-fed 當 direct verified |
| Reviewer/FSAR | fresh read-only context | 獨立 review、負測、blocker finding | 寫 candidate、簽自己產物 |
| AES Control | runtime | grant/lease/round/closure/Mission | 被複製、繞過或第二套化 |
| FDE Deliver | delivery role | approved package/install/rollback/manifest | 秘密進 artifact、未授權 push |
| Publisher | Owner-authorized | accepted artifact/rights 後 release | private/source 與 public 混同 |

完整表見 `acceptance/owners-raci.tsv`。任何 repo/settings 修改、第三方付費、公開發佈、權利變更仍需 artifact-specific Owner grant。

## 4. 工具與技術選型（精選；完整表見 `acceptance/toolchain-coverage.tsv`）

### 控制面與平台
- Native Codex（Goal/Plan/subagent/worktree/resume）：ADOPT/ACTIVE。
- AES 0.11.0 / r12：ADOPT，Owner 最新指定為唯一 canonical 控制面；以 `AES_Workspace/AES` 的 `python -B -m aes version` 讀回 0.11.0/r12。
- PA-ASES Blueprint Compiler 0.5.0：ADOPT（skill 契約）；本機可執行 `pa-ases 0.1.0` runtime 產生 bundle，版本漂移已記錄。
- PA-ASES FDE Stack 0.4.0：ADOPT；AMBP 編製只用其契約與證據角色，實際 Execute/Deliver 由 WP00 授權啟動。
- AES-CKRS 0.7.0：ADOPT/ACTIVE；所有查詢與 evidence 標 provenance。
- OpenSpec 2.4.1：ADOPT（AES r12 pin；APGGE WP00 必須重探）。
- Python 3.11.9、Git 2.53.0：ACTIVE；Node 24.19.0 實測與 AES r12 pin 24.24.0 不同，列 OBSERVED_DRIFT。
- GitHub Actions、SLSA、Scorecard、actionlint、zizmor：WP21/WP22 條件式安全與 CI；ruleset/expected app 未讀回前為 HOLD。
- GitHub CLI 不在本機：NOT_AVAILABLE；以 GitHub REST＋記憶體 token 發佈，秘密不入 repo/log/argv。

### 圖形／遊戲
- **主線 Runtime**：stock Three.js + TypeScript + Vite + WebGL2；WebGPU/TSL 條件式；ThreeNative 僅模板/Playtest 供體，隔離評估，不可自動換 renderer。
- **程序化資產**：Greenware 0.1.5 為 P0 候選（未 smoke）；Blender + Geometry Nodes + Python 為同 Oracle bake+GLB 備援。
- **材質/Shader**：Material Maker、LYGIA、engine-native PBR/shader；FastNoiseLite/Manifold/three-bvh-csg/three-mesh-bvh/glTF Transform/meshoptimizer/glTF Validator/Trimesh 條件式 TRC。
- **玩法/音訊/UI**：Rapier（條件）、recast-navigation-js（條件）、Yuka/FSM/BT（條件）、Web Audio API+ZzFX+Tone.js、HTML/CSS+optional React、AnimationMixer/GSAP/three.quarks。
- **B legacy**：Godot 僅授權 Windforge remake 使用；保留原玩法，不做第二個 concurrent 主 runtime。
- **QA/觀測**：Vitest、Playwright+Trace Viewer、fast-check/Hypothesis、CDP/Spector.js、FFmpeg、OpenCV/Pillow/scikit-image、NVlabs FLIP（同場景）。
- **模型**：DeepSeek V4.1 Flash 為視覺監督候選；實際 model ID/端點/vision/tool/structured output/成本/隱私須 qualification；MiMo-Pro 非必要 DEFER。
- **標準**：glTF 2.0/GLB、Metallic-Roughness PBR、sRGB/Linear、KTX2/Basis、Meshopt、WAV/Opus、JSON Schema 2020-12、SPDX/CycloneDX。

完整 historical index（305 列）保存在 `acceptance/historical-tool-index.tsv`；其 disposition 多為 DEFER/REFERENCE，不是已安裝清單。任何工具必須經 TRC 狀態化，不能以「檔案有列」冒充實際消費。

## 5. 工作流與契約

| 工作流 | 目的 | Fail-closed |
|---|---|---|
| OIRP | Owner 原子→需求→反向閉合 | 缺原子/矛盾 HOLD |
| AMBP | 四 PACK + bundle + DAG | digest/missing/role/scope_state 不合格拒收 |
| SBB-LI | 外部搜尋/重用/自建最小化 | 無 gap 不自建 |
| TRC | 工具落地義務 | 未 probe/consume/rollback 不 Active |
| JIT | 能力按需觸發 | trigger 無理由/孤兒能力 defect |
| RCC / FSCL / FSOC | 需求-能力-工作-案例全閉合 | orphan/cycle/uncovered 拒 |
| Oracle Lock | 凍結 oracle/golden/holdout | 自更新/泄漏/降低標準拒 |
| EDL / E0–E12 | 真缺陷修補交易 | stale/unknown/rollback fail HOLD |
| FSAR / Mission | 獨立全範圍審查 + AES 接受 | 自簽/structural 不通過 |
| HARNESS / Dynamic DAG | 單一 writer、互斥 scope、可恢復 | 第二 writer/cycle/孤立 task 拒 |

Domain JSON Schemas：`game-brief.schema.json`、`art-direction.schema.json`、`recipe.schema.json`、`visual-defect.schema.json`、`evidence.schema.json`，全在 `AMBP/contracts/`。它們只定義 APGGE 領域欄位，引用 AES 正式 keys，不重造 AES authority schema。

## 6. JIT + HARNESS + LOOP + 動態 DAG 執行契約

1. **JIT**：每 task 以 `capability needs + trigger + risk + authorization` 決定 INVOKE/DEFER/NA；未觸發必須有理由。State 包含 cap id、trigger_basis、invoked、consumer_receipt、input/output digest。
2. **HARNESS**：Main 為唯一 canonical writer；lane 範圍互斥；每次 effect 帶 stable `effect_id`、grant/lease、input digest、output digest、attempt；`UNKNOWN` 先 reconcile，不重送；同根因最多兩策略。
3. **LOOP**：`author → structural/destructive check → research/RCA → repair → same-Oracle regression → acceptance`；紅證先保存，不得為過測試改 oracle。
4. **Dynamic DAG**：任務可有 `blocked_by`/`dynamic_trigger`；任何 cycle、dangling edge、orphan、無 owner、無 expected 即 fail-closed；scope/row 的變更走 versioned CR，不覆蓋舊 revision。

## 7. 防降級與 fail-closed 原則

- **缺失即 BLOCKED/HOLD**，不得 `SKIPPED` 冒充通過；`NOT_RUN` 不通過。
- **不得降 oracle**：失敗時先查 misexecution/environment，再查 oracle；修改善品質，不修改善數字。
- **不得自行換 provider/renderer**：Greenware→Blender、ThreeNative→Three、WebGPU→WebGL2 等 fallback 只可在預先資格化且同 Oracle 情況下。
- **不得越權**：授權過期、scope 不符、revision stale、grant/lease 無效，立即停。
- **不得重試 UNKNOWN**：先對帳 pointer/ledger/external effect，再決定 resume/rollback。
- **不得把測試當產品成功**：單元/合成/靜態檢查只證明對應層；A/B/C 與真實 journey/GPU 未跑不宣告完成。

## 8. 已知治理風險

- 治理過重：把每個小步驟都做成新制度會妨礙遊戲實作。本 AMBP 以 AES 既有能力為準，不新增第四 runtime；自檢腳本只服務 exact-set，不產生第二 task store。
- 編譯器漂移：掛載 Blueprint Compiler 0.5.0 為 skill/契約，本機可執行 `pa-ases 0.1.0`；且輸出含 `discovery.json`（7 檔含 bundle.json），skill 文件說 6 檔。已記錄，不手改 compiler 輸出，也不冒充 0.5.0 executable runtime 已存在。
- 外部證據不足：W1–W15 多為候選/部分獨立，正式 U1/CKRS 資格仍由 WP00/WP03 補；不得用本文件直接關閉 CR13/CR18。
- AES 0.11.0/r12 的 `doctor` 預設回報 AMBP bundle digest `532f425b…c9c9`、versions ok；以 CKRS 0.7.0 做 live binding 時回報 `BINDING_MISMATCH`（r12 仍期待 0.6.0）。`loop status` 在本機回報 FSOC anchor mismatch，故本任務不宣稱 AES loop audit PASS，只採用其讀回的版本/結構事實。


## 9. R4 工具鏈真相、Receipt 與 Convergence 契約

- Blueprint Compiler：0.5.0 為 skill contract；實際 executable 為本地 pa-ases 0.1.0，真編譯並記錄；不得冒充 0.5.0 executable runtime。
- CKRS：僅以顯式 0.6.0 路徑作 research/RCA；AES profile 預設 0.7.0 漂移必須在 `CTL-05`、`AMBP/r4` 與 evidence 中揭露，正式 Mission 前須由 Owner/AES authority 解 drift。
- `acceptance/receipt-contract.tsv` 定義 COMPILE_BUNDLE、GATE_RUN、REMOTE_READBACK、DELIVERY_MANIFEST、GENERATOR_PARITY、R4_PROMOTION 的 required fields、hash policy、freshness 與 mutation rejection。
- `acceptance/trc-ledger.tsv` 提供 12 個關鍵工具的 per-tool TRC；`acceptance/toolchain-coverage.tsv` 保持 60 列，Selected 不得寫成 Installed/Qualified/Consumed。
- `acceptance/stage-convergence.tsv` 是唯一 stage sequencing table；不得另建 scheduler 或 state machine。
- AES doctor 只證 profile/toolchain readback，不證 repo bundle binding；正式 Mission 仍需 trusted runner/FSAR/same-digest binding。
