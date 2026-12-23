# PACK04 · 施工、驗證與交付

## 1. 施工原則

- 分階段施工只為依賴管理，最終全量不縮減。任何局部 slice 完成不得取代全範圍 Mission acceptance。
- 每個 WP 有負責 lane、write scope、depends_on、exit gate 與 raw evidence。Main 只合併已驗證的 scope。
- M1 是第一個止損里程碑：先有專業可操作場景，不等到全部框架/60 能力才首次看畫面。

## 2. 完整 Work Packages 與依賴

| WP | 依賴 | 成果 | Exit / 失敗出口 |
|---|---|---|---|
| WP00 | — | AES/CKRS/PA/FDE/host/model 版本、tree、grant、權利/預算 | identity + capability probe；缺即 HOLD |
| WP01 | WP00 | Greenfield APGGE repo/AGENTS/permission boundary | 無 CNPGP runtime dep、無借用 release auth |
| WP02 | WP01 | OIRP、AMBP 真 compiler、exact-case contract | 無缺 critical req；compiled digest 可重算 |
| WP03 | WP00,WP02 | CKRS/SBB-LI/TRC candidate/lock/provider probe | main/fallback 真 qualification/rights |
| WP08a | WP02 | 初始 GDD/art target/scene/camera、minimal oracle freeze（前移） | M1 目標不空、approved scope |
| WP04 | WP03,WP08a | stock Three/TS/Vite starter + actual controls | clean build/serve/GPU render/keyboard+pointer |
| WP13a | WP04 | minimal fixed capture and gameplay trace（前移） | build/seed/env/camera digest |
| WP05 | WP03,WP08a | Greenware smoke + author/GLB + runtime accepted assets | validation/variants/measure/rights/consumed |
| WP06 | WP03,WP08a | Material Maker/shader/material family in scene | PBR maps distinguish/UV/texture rights |
| WP07 | WP04–06,WP13a | artistic professional scene playable pilot | M1 actual screen+style/defect gate；非 full mission |
| WP08 | WP07,WP08a | final GDD/Art Contract + exact cases | Owner intent preserve；變更 CR/recompile |
| WP09 | WP08 | whitebox full loop/level graph/state/save | actual end/failure/retry |
| WP10 | WP05,WP09 | character/rig/animation/interaction/physics | temporal/collision/layout |
| WP11 | WP09,WP10 | UI/audio/game feel complete slice | real playable slice + feedback/controls |
| WP12 | WP11 | Playwright seeded journey + negative input | real logs/trace/full journey |
| WP13 | WP12,WP13a | multi-view/clay/depth/ID/diagnostic capture | source provenance + stable camera raw |
| WP14 | WP13 | independent reviewer calibration + negative examples | approved threshold；缺 judge 則 visual BLOCKED |
| WP15 | WP12–14 | all 15 HG domain Oracle + adversarial test | exact-case frozen set；拒 false-pass |
| WP16 | WP15 | EDL repro/scoped candidate/rollback/resume | red-green same Oracle + non-regression |
| WP17 | WP11,WP16 | Breakwater original full demo | strict graphical reference + playability |
| WP18 | WP05,WP16 | Windforge authorized art remake | preserve gameplay Godot；拒 legacy visual baseline |
| WP19 | WP17,WP18 | transferable package LOOP B + recipes | 至少兩個真消費端 + delta receipts |
| WP20 | WP19 | external sealed holdout after freeze; unseen game | full same HG；無 leak/retune |
| WP21 | WP17–20 | all regression/license/security/clean build/target GPU | exact-set real cases 全 PASS |
| WP22 | WP21 | AES immutable FSAR + trust binding/Mission Gate | structural ≠ formal；CR blocker 全關 |
| WP23 | WP22 | private plugin/source/build/docs/manifest/LKG | clean install+play+rollback；public 另授權 |

WP08a/WP13a 是依賴拆分，不新增權威。完整 table 見 `acceptance/work-packages.tsv`；bundle DAG 見 `AMBP/bundle/dag.tsv`。

## 3. 里程碑與並行

- M0：WP00–03、WP08a。
- M1：WP04–07、WP13a（early visual stop-loss）。
- M2：WP08–11。
- M3：WP12–16。
- M4：WP17–20。
- M5：WP21–23。

只有獨立授權 lanes 可並行（assets/gameplay/QA）；Main 單一合併。M1 失敗先 RCA，禁止無腦鋪 M2–M5。工期/預算由 approved scope 與實測吞吐決定，不承諾 7/15 日。

## 4. 三款 Benchmark

- **A／Breakwater Protocol**：原創工業港區探索/任務/挑戰，strict code-native；10–20 分鐘候選；不複製 Saltline。
- **B／Windforge Expedition Remake**：在授權範圍內保留原玩法，Godot legacy profile；重製角色/敵人/場景/PBR/NPR/FX/UI；兩個可辨識 style profiles；權利未授權則 HOLD，不用 A 替代。
- **C／Sealed Unseen Original**：package/recipes/provider/threshold/harness 凍結後才揭題；不同視角/探索/題材；新 owner brief→完整 demo；失敗保留 raw，若改 framework 需重新 sealed test。

## 5. 最小回歸 / 破壞性測試清單（T01–T24，全部 NOT_RUN）

| T | 破壞/期望 |
|---|---|
| T01 | 缺 intent + 已撤回 mechanic 仍存在 → FAIL |
| T02 | clean launch + real input；無 build → fail |
| T03 | journey success/fail/retry/save-load；input mutation → fail |
| T04 | preview 好但 runtime scene 缺 asset → fail |
| T05 | GLB 有效但尺寸/normal/rig 錯 → fail |
| T06 | same seed clean rebuild；改 seed 應變化；hidden import → fail |
| T07 | rights unknown、manifest tamper → fail |
| T08 | colorful primitive placeholder/空 artifact → fail |
| T09 | 換 camera 藏 defect、HDR/color mismatch、image hash stale → fail |
| T10 | 漂亮靜幀但動畫 clipping/HUD occlusion/audio event 缺 → fail |
| T11 | scene 慢 GPU、錯 profile、software fallback → fail |
| T12 | A/A tie、swap A/B、duplicate、缺圖、schema invalid → fail |
| T13 | 自更新 Golden、patch 後降 oracle、leak holdout → fail |
| T14 | stale grant/task/rev/lease、double/UNKNOWN effect/cancel → fail |
| T15 | baseline 錯 oracle、無關 patch、空 exact set、duplicate ref → fail |
| T16 | 真 red→green；候選回歸他功能；rollback/crash before/after commit → fail |
| T17 | external tool selected-not-qualified / 缺 consumption / schema mismatch → fail |
| T18 | PR skipped、缺 result、merge_group stale SHA、duplicate check → fail |
| T19 | forged signature、錯 signer/issuer/subject、structural only → fail |
| T20 | model/API 缺圖、錯 model、quota exhaustion → fail |
| T21 | holdout 已在 ref 或 tuning 污染 → fail |
| T22 | offline install、license notice、rollback、舊 tag immutable → fail on any break |
| T23 | 錯 tree pin、自稱已安裝版本、API absent → fail |
| T24 | 同一 req 跨 A/B/C、兩真 consumer、無特例 → fail on any break |

另加 `acceptance/cases.tsv` 全部 exact cases（122 列：35 req、15 HG、26 WP、6 PG group、3 benchmark、24 T、5 tool、4 governance、4 EDL）。

## 6. E0–E12 改善交易

E00 permission/rev/scope → E01 isolated minimal patch（保護 oracle/holdout）→ E02 red before → E03 independent patch → E04 same Oracle green → E05 impacted+full regression → E06 compatibility/save/schema → E07 frozen heldout/cross-game（若適用）→ E08 candidate digest + LKG + independent evidence + scoped approval TTL → E09 invalid/stale/forged denied → E10 atomic switch / fresh grant → E11 canary / same Goal resume → E12 rerun blocker. 任何 mismatch/unknown/canary fail → rollback/HOLD。

## 7. 驗證與自動化命令邊界

本 repo 的結構閘：

```powershell
$env:PYTHONUTF8="1"
python -B scripts\verify_ambp.py --root . --out evidence\loop\verify-raw.json
python -B scripts\test_mutations.py --root . --out evidence\loop\mutations.json
```

未來遊戲施工（WP04+）須依實際 lock/工具安裝後生成 package scripts；不得假設 `npm run test:unit` 等命令已存在。候選命令形如：`npm ci --ignore-scripts`（如需 lifecycle，逐項批准）、`npm run build`、`npm run test:unit`、`npx --no-install playwright test`、`python scripts/verify_evidence.py --lock <trusted-contract> ...`。實際命令、exit、stdout、artifact digest 要 raw 保存；Cannot run → `NOT_RUN/BLOCKED`。

## 8. 交付與接受

1. Owner brief→OIRP/GDD→Art Direction→active req→exact case。
2. WP17–20 真作品完成；A/B/C 共用 quality contract 但各自 frozen scope。
3. WP21 full regression/rights/security/clean build/GPU。
4. WP22 fresh independent FSAR→AES trusted runner→same digest Mission binding→Main canonical acceptance。
5. WP23 private package/source/recipes/evidence/docs/repro/LKG；public release 另由 Owner 批准。

**證據 verdict**：本 PACK/AC 全是 `NOT_RUN` 施工前狀態；結構自檢只能回 `STRUCTURAL_PASS_ONLY`，不能製造 formal acceptance。


## 9. R4 施工收斂與驗證增補

- 施工階段只允許依 M0–M5 前進；任一時段完成只可解鎖下一階段或產出標示 preview，不得宣稱 final acceptance。
- `acceptance/stage-convergence.tsv` 的 `AC-STAGE-FINAL` 必須在完整 mandatory union 通過後才可通過；任何 partial scope claim 或省略 WPs/PG triage/A-B-C/HG 均 FAIL-CLOSED。
- 每個 WP 的完成證據必須包含 commit/run/command/input/output digest 與 exact raw case；缺一即 HOLD，不重用舊 run、不盲重試 UNKNOWN。
- R4 驗證入口延伸至 43 requirements、165 cases、28 R3 obligations、7 stages、15 gate reinforcements、6 receipt contracts、12 per-tool TRC；同時執行隔離重建 parity、pa-ases compile/bundle-info、verify_ambp 與破壞性 mutation。
- R4 升格為 MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION 只代表 AMBP 可作主用施工契約；產品正式驗收仍需全量 A/B/C、rights、target GPU、FSAR 與 Mission Gate。
