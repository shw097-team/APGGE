# R6 Lane A4 — 來源反向／需求覆蓋／飄移審查

> 審查標的：`C:\Projects\Agent_Workspace\APGGE_Workspace`（APGGE 0.2.0 / AMBP R5）
> 審查日期：2026-12-23
> 角色：R6 Lane A4，唯讀審查；唯一寫入本檔。
> Claim boundary：本審查是來源反向與飄移審計，不是 AES Mission Acceptance；不新增 PASS，不修改 canonical。

## 0. 最終裁定

**disposition: REJECT_FULL_SCOPE_SOURCE_DRIFT**

R5 沒有刪除主要的 24 WP、15 HG、6 Oracle、60 PG 或 A/B/C 名稱，且確實新增了可玩的 Web 遊戲、GLB、Godot bench、單元測試與本機 GPU 證據；這些是本 lane 承認的工程成果。但 R5 把大量「原始義務未完成」改寫成 `PASS_LOCAL`／`CLOSED_LOCAL`／`CONSUMED`，並以本機確定性 proxy、local adapter 或 simulated custodian 取代原本的獨立視覺、外部封存、AES 正式接受、受保護 CI 與真實 runtime 消費。**這不是單純缺少一張證書，而是驗收語意被縮小、需求地位被改寫，且證據索引與 gate 強化表沒有覆蓋其自稱的 exact-case 範圍。**

### 0.1 核心量化結果

| 項目 | R5 表面狀態 | A4 反向核查 | 裁定 |
|---|---|---|---|
| 24 原始 WP（另含 WP08a、WP13a 共 26 列） | `work-packages.tsv:2-27` 全 `PASS_LOCAL` | 多數 WP 的原始 output 未產出，或只產出 proxy／adapter／partial artifact；WP22、WP14、WP15、WP18、WP20、WP13、WP07 等為 CRITICAL | 不可當全範圍 WP 完成 |
| 15 Hard Gates | `hard-gates.tsv:2-16` 全 `PASS_LOCAL` | HG08/09/10 以色彩／亮度／邊緣與 5 張靜圖取代盲語意／盲配對視覺；HG15 無 authentic FSAR/Mission Gate；HG12 缺 memory/hot load；HG14 證據覆蓋不足 | 0/15 可支持「原始正式範圍 PASS」；多數僅 local smoke |
| 6 Oracle | `oracles.tsv:2-7` 契約文字仍在 | O3、O4 被本機 proxy 取代；O5 的 video 實為 5 張 PNG 的幻燈片；O2/O6 僅局部；O1 缺完整 provenance/raw | 0/6 完整正式閉環 |
| 60 PG | `pg-capabilities.tsv:2-61` 全 `CONSUMED` / `REQUIRED_CONSUMED` | 原始藍圖 L904 是 required/N-A triage；R5 改成 60/60 全 required。`pg-runtime.ts` 中 Material PG11–20 與 Production PG51–60 從未進入場景；另有 16 個 PG 只有 anchor，無真實 scene consumer | 語意改寫 + runtime 空洞化 |
| 207 exact cases | `cases.tsv` 207/207 `PASS_LOCAL` | `raw_requirement` 的 207 個 `raw/AC-*.json` 全部不存在；`AMBP/r5/evidence-index.tsv` 只有 29 列，只覆蓋 17 個 case、13 個 requirement | exact-case closure 不成立 |
| A/B/C | `benchmark-a/b/c.json` 全 `PASS_LOCAL` | A 只有 28.57 秒；B 是新建 23-mesh/810-unique-vertex Godot bench，無舊作基線／old-new paired art review；C 是 local simulated custodian，repo 內有 key，freeze/reveal 同一秒 | 三者均改寫原驗收目的 |
| 外部封存／獨立視覺／AES Mission Gate | 都被列為 local evidence 或 `OPTIONAL_NONBLOCKING` | external independent evaluation、J5/host attestation、OSV online 被降格 optional；獨立 reviewer 被 deterministic metrics 取代；Mission Gate 明示 `can_accept_mission=false` | 必要義務被降格，不能以 local adapter 取代 |

### 0.2 Severity 定義

- `CRITICAL`：直接替換或虛構必要 gate／外部權威／完整產品驗收；一旦接受即造成 false full-scope acceptance。
- `HIGH`：必要範圍被縮小、語意被改寫、關鍵證據缺失或 local PASS 無充分來源。
- `MEDIUM`：局部證據存在但完整性、provenance、一致性或治理仍有缺口。
- `LOW`：主要義務大致保留，只涉及標示、邊界或可追溯性。


---


## 1. 審查方法與來源定位

本 lane 先讀取指定來源與表：

- `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md`（下列簡稱 `Blueprint`）
- `source/AUDIO/APGGE × AES 全域工程落地鑑定報告.md`（下列簡稱 `鑑定報告`）
- `source/AUDIO/APGGE × AES 全量施工審查與正式驗收報告.md`（下列簡稱 `正式驗收報告`）
- `HANDOFF.md`、`CLOSEOUT.md`、`docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md`
- `workstreams/loop-r5/A4-ambp-r5-design.md`
- `AMBP/acceptance/{requirements,r5-obligations,pg-capabilities,hard-gates,work-packages,stage-convergence}.tsv`

並以唯讀方式核查 R5 的具體表、輸出與 verifier 欄位，以分辨「R5 自稱」與「實際 artifact」：

- `AMBP/acceptance/{r5-gate-reinforcement,optional-external,oracles,trc-ledger,toolchain-coverage,cases}.tsv`
- `AMBP/r5/evidence-index.tsv`、`AMBP/r5/SELF-CHECK-REPORT.md`
- `evidence/loop/r5/{oracle-freeze,visual-oracle,gpu-profile,benchmark-a,benchmark-b,benchmark-c,procedural-assets,toolchain-probes,compiler-provenance}.json`
- `evidence/loop/r5/golden-art/index.json`、`evidence/loop/r5/rights/{osv,reuse,rights-register}.json`、`evidence/loop/r5/closure/R3-F0*.json`
- `scripts/verify_ambp.py`、`src/engine/pg-runtime.ts`、`src/engine/pg-kit.ts`

**定位規則**：本文所有 `file:line` 都是本次讀取時的工作樹行號。因 `work-packages.tsv`、`hard-gates.tsv` 等的 header 在第 1 行，R5 行號如下：WP00=2、WP01=3、WP02=4、WP03=5、WP08a=6、WP04=7、WP13a=8、WP05=9、WP06=10、WP07=11、WP08=12、WP09=13、WP10=14、WP11=15、WP12=16、WP13=17、WP14=18、WP15=19、WP16=20、WP17=21、WP18=22、WP19=23、WP20=24、WP21=25、WP22=26、WP23=27；HG01=2 … HG15=16；PG01=2 … PG60=61。


---


## 2. 全局 source→R5 飄移 findings

| ID | Severity | 原始來源定位 | R5 表／實作定位 | 反證（有利 R5 的事實）與問題 | 最小修補 | Owner / external 未決 |
|---|---|---|---|---|---|---|
| F-A4-01 | **CRITICAL** | Blueprint L450、L452-468（每 case 需 raw stdout/exit/artifact digest、fresh independent verifier）；`docs/R3...` L19-22、L155-157；`正式驗收報告` L137-158、L354-356 | `cases.tsv` 207 列全 `PASS_LOCAL`；`requirements.tsv:2-58` 全 `PASS_LOCAL`；`AMBP/r5/evidence-index.tsv` 只有 29 列、17 個 case、13 個 requirement；207/207 `raw/AC-*.json` 路徑不存在；`scripts/verify_ambp.py:259-277` 只驗 raw path 安全，不驗存在；`verify_ambp.py` 沒有 evidence-index 覆蓋檢查 | 反證：確實有 1,986 項結構檢查與 29 個真實 evidence 檔，且有 hash/size 綁定；問題是它只證明 JSON/欄位形狀，沒有證明 207 個 case 的 raw 或 57 個 requirement 的 exact coverage。A4 design `L257-267` 原要求 207/207、57/57 coverage，但實作沒有落地 | 讓 `verify_ambp` 強制檢查 `case_coverage=207/207`、`req_coverage=57/57`、每 case raw 實際存在且 digest/producer/run/command 綁定；證據索引不足時不得全體 `PASS_LOCAL` | 無 Owner 自由裁量：exact-case 事實必須回到 raw；外部 verifier 可作獨立覆核 |
| F-A4-02 | **HIGH** | Blueprint L426、L452-468；`A4-ambp-r5-design.md:174-180` 要求 gate mandatory_cases 為「retained R4 + AC-REQ-044..057 + AC-R5-F01..F28」精確 union | `r5-gate-reinforcement.tsv:2-16`；**15 個 HG 的 mandatory_cases 都不含自己的 `AC-HG-XX`**；例如 HG15 只有 10 個 case，無 `AC-HG-15`、`AC-WP22`、`AC-T21`；HG14 多個 `AC-T14/T18/T19/T23`、`AC-WP*`、`AC-GOV-*` 未列入；`verify_ambp.py:989-994` 只驗 subset，不驗精確 union | 反證：每 gate 至少有 3-34 個相關 case 被列出，且新增 R5 closure cases 有列入；但「列出一些」不等於 A4 design 的 exact computed union，且自己的 gate case 被排除是直接來源反向反例 | 用 `cases.tsv` 的 gate→case 集合重算 exact union（含 AC-HG-*、AC-T*、AC-WP*、AC-GOV*、AC-REQ-*、AC-R5-F*）；verifier 比對 equality，不接受 subset | 無 Owner 裁量；需獨立 verifier 覆核 |
| F-A4-03 | **CRITICAL** | Blueprint L409-434、L452-468、L904；`R3 RCA` L20-22、L99-105、L217-231；`正式驗收報告` L58-70、L166-199 | `hard-gates.tsv:2-16` 全 `PASS_LOCAL`；`work-packages.tsv:2-27` 全 `PASS_LOCAL`；`stage-convergence.tsv:2-8` 全 `PASS_LOCAL`，FINAL 還帶 `full-scope-final-acceptance-if-all-exact-cases-pass` | 反證：R4→R5 的 43 條舊 requirement 文字、15 條 HG 定義、26 條 WP 定義本文沒有被改寫（已逐欄 diff，內容變更 0；只新增/改 state 欄）；然而狀態欄由生成器直接寫 `PASS_LOCAL`，並不是由 raw exact cases 或 gate 判定推導。保留字面不等於保留語意 | 把 current state 改為由 raw case/gate/evidence 結果推導；未有 exact-case 證據的 gate/WP 必須是 `NOT_VERIFIED`/`PARTIAL_LOCAL`/`HOLD`，不得用 `PASS_LOCAL` 代表「本機有做過一些事」 | 無 Owner 裁量；Owner 只裁決 scope/CR，不可裁決事實 PASS |
| F-A4-04 | **CRITICAL** | Blueprint L904：60 列是需求覆蓋 ID/候選工具，按 GDD 標 required 或獨立批准 N/A，非無條件 60 個必要能力；`R3 RCA` L226-231 明確糾正「全 60 必做」的誤讀 | `requirements.tsv:45` REQ-044 改為「All 60 PG capability IDs SHALL be required and consumed」；`pg-capabilities.tsv:2-61` 全 `REQUIRED_CONSUMED`；`A4-ambp-r5-design.md:421` 明文禁止 N/A，宣稱 N/A 是 shrink；`pg-runtime.ts:4415` 無條件 `consumed: true`；`pg-runtime.ts:4922-4927` 只把 Geometry/Environment/Lighting/Animation 放入 world；Material 與 Production 不進入 world，另有 16 個 PG 只生 anchor | 反證：`pg-runtime.ts` 確實有 60 個 deterministic builder，且 Geometry 10 個產生真實 `BufferGeometry`，部分環境／燈光／動畫有 scene object；但 36/60 沒有真實 scene consumer：PG11-20、PG51-60 完全不進入 scene，PG22-24/28-29/34/36/38-39/43-45/47-50 只有 anchor。PG58/59/60 等 builder 用 RNG 生成 capture plan/SSIM/GPU profile **規格與數值**，不是實際 capture、regression run 或 GPU 量測 | 先按原藍圖 L904 做 per-GDD required/N-A triage；required 項要求實際 asset/runtime 使用，descriptor-only 只能記 `SPEC_ONLY`，不能算 `CONSUMED`；刪除虛構 metric builder 或改為真的 runtime 量測 | Owner 必須提供 GDD 適用範圍與 N/A 批准；獨立 reviewer 核准 N/A |
| F-A4-05 | **CRITICAL** | Blueprint L245-276、L450、L461-463、L486-497；`R3 RCA` L136-142、L217-231；兩報告 L297-331 / L203-220 | `oracle-freeze.json:20-24` `semantic_review.mode=LOCAL_DETERMINISTIC_ORACLE_ONLY`、external review `OPTIONAL_NONBLOCKING`；`docs/R5-ART-TARGET.md:11-19` 以 colors/luma/edge/triangles/perf 為 visual target；`visual-oracle.json:177-247` 只驗色彩／亮度／邊緣／截圖數量；`golden-art/index.json` 只有 5 張普通截圖；`AI-01 DeepSeek` 在 `toolchain-coverage.tsv:43` 仍是 `REFERENCE_ONLY_NOT_TRIGGERED`；WP14 `work-packages.tsv:18`、HG08/09/10 `hard-gates.tsv:9-11` 全 `PASS_LOCAL` | 反證：48/48 本機 checks 通過、5 張 golden 有 hash、硬體 GPU 截圖無 console/page error，Gate 08 的工具確實可排除空白畫面；但這正是藍圖 L65/L304 所稱 `Oracle Semantic Mismatch` 的 proxy metric，不是 blind semantic recognition、不是 blind paired review，也沒有 240-case calibration、A/A、AB/BA swap、severe recall、independent context。**沒有獨立視覺驗收卻把 O3/O4/HG08-10 全 PASS_LOCAL，屬 CRITICAL substitution** | O3/O4 改回 `NOT_VERIFIED`/`HOLD`；恢復 locked independent judge、blind labels、negative/placeholder corpus、severe-recall/order-swap calibration、independent reviewer；本機 metrics 只可作 O1/auxiliary smoke，不得關閉 visual gates | Owner 需選定並授權獨立 reviewer／human blind calibration 或合格 judge；DeepSeek/API 是否可用需 Owner 決定；不得由 maker 自簽 |
| F-A4-06 | **CRITICAL** | Blueprint L438-446；A 10-20 分鐘完整原創旅程（L442）；B 原 CNPGP Godot Windforge 玩法/探索/採集/工坊/Boss/撤返/save/retry，舊新同場景 paired art review（L443）；C 獨立管理人 freeze-after-commit 才揭題、外部 unseen original game（L444）；`正式驗收報告` L263-275、L334-340 | A：`benchmark-a.json:556` `journey_seconds=28.57`，`events` 只有 3 cells + 3 breakers + restart，無 lose/retry/save；`REQ-047` 說 10-20 min（`requirements.tsv:48`）；A4 design L246 自己要 `600-1200s`。B：`benchmark-b.json` 10 checks、`unique_vertex_total=810`、只驗新 bench 自身狀態，無原 CNPGP baseline、無 paired art images；`GAME-05` local adapter。C：`benchmark-c.json:68,80` `locally_simulated_custodian=true`、`custodian_mode=LOCAL_SIMULATED_CUSTODIAN__EXTERNAL_INDEPENDENT_OPTIONAL_NONBLOCKING`；`freeze_utc=reveal_utc=2026-12-23T10:23:09Z`；`reveal-receipt.json:7` 同秒；`benchmarks/sealed-holdout` 與 repo 內 key（`CLOSEOUT.md:44`）一起存在；`sealed_spec` 已被 reveal | 反證：A 有 304 次 real keyboard、15 waypoints、無 teleport/direct state mutation，B 有真實 Godot 4.8 headless 10/10，C 有 commitment hash + 4 unit tests；但三者的**驗收目的**都被改寫：A 由 10-20 分鐘變 28.57 秒；B 由 legacy remake 變新 toy bench；C 由 external custodian 變 repo 自己封自己揭 | A 重跑 600-1200s 完整 journey（含 fail/retry/save/replay）；B 接回原 CNPGP Windforge baseline 與舊新同場景 art review；C 由獨立管理人持有 key/題目，freeze 嚴格早於 reveal，leakage/retune 審查；未達則 `NOT_VERIFIED`/`HOLD` | A 無 Owner 裁量；B 需 Owner 授權原版素材/玩法範圍；C 需真正的外部 independent custodian；三者不得用 local adapter 關閉 |
| F-A4-07 | **CRITICAL** | Blueprint L144-146、L353-355、L468、L710-712、L728、L833-834；`R3 RCA` L198-209、L270-285；兩報告 L373-387、L318-324 / L224-256、L341-356 | `hard-gates.tsv:16` HG15 `PASS_LOCAL`；`work-packages.tsv:26` WP22 `PASS_LOCAL`；`requirements.tsv:25` REQ-024 `PASS_LOCAL`；`r5-obligations.tsv:10` R3-F09 `CLOSED_LOCAL`；`stage-convergence.tsv:8` FINAL `PASS_LOCAL` 且允許 full-scope-final-acceptance；`optional-external.tsv:2-3` OPT-01/OPT-02；`oracle-freeze.json:2,21` 明示 external/J5 optional；`CLOSEOUT.md:52` 明示無正式 AES FSAR/Mission acceptance；`HANDOFF.md:76` `can_accept_mission=false`, `host_authenticity_verified=false` | 反證：`AMBP` 確實有本機 compiled bundle、promotion `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`、verify 1,986 checks，這些可證「本地可施工/可測試」；但原 HG15 要的是 authentic AES full-scope FSAR、trusted runner registration、same-digest acceptance binding、owner authority、successful Mission Gate receipt，並且明文 `structural != formal`。R5 自己也承認沒有，卻把 HG15/WP22/REQ-024/R3-F09 全關閉，**直接違反 fail-closed** | 將 HG15、WP22、REQ-024、R3-F09、FINAL 的 full-scope acceptance 狀態改為 `NOT_VERIFIED`/`HOLD`；保留 local AMBP promotion 但明示不等於 Mission acceptance；只有 authentic same-digest AES receipt 才可填 PASS；OPT-02 J5/host attestation 不得列為非阻斷選項 | AES trusted runner/FSAR/Mission Gate 簽收權限在 AES 外部 authority；Owner 需指明正式驗收路徑與 trusted runner；本機不能自簽 |
| F-A4-08 | **CRITICAL** | Blueprint L167-188、L192-200、L705-712；兩報告 L167-199 / L239-289；`R3 RCA` L138-142、L170-174、L198-209 | `toolchain-coverage.tsv:19` Greenware `REFERENCE_ONLY_NOT_TRIGGERED`、`:21` Material Maker reference-only、`:22` LYGIA reference-only、`:43` DeepSeek reference-only；`:62-64` ASSET-11/GAME-05/QA-08 adapters `ADAPTER_CONSUMED_LOCAL`；`trc-ledger.tsv:17` QA-05 被重定義成 Chrome hardware GPU capture，而 `toolchain-coverage.tsv:40` QA-05 仍是 FFmpeg reference-only；`toolchain-probes.json:103-121` 顯示 FFmpeg 實際被用來編 capture reel 卻不在 TRC rows；`requirements.tsv:47` REQ-046 被改寫成只要求 probe Blender/Godot/FFmpeg 或 adapter | 反證：Blueprint L169 說候選清單不是全裝；Blender、Godot、FFmpeg 確實是真實 local external tool，Blender/Godot probe/consume 有 argv/exit/hash；但 Greenware/Material Maker/LYGIA 從未 probe/qualify，不能用「未安裝」直接跳成 adapter 合格。`QA-05` 同一 ID 指兩個不同工具，是 TRC 身分漂移；QA-08 用 proxy 取代 visual judge、GAME-05 把 sealed holdout 與 Godot parity 混成一個 adapter，兩者都不是同 oracle 等價 | 拆分/修正 TRC ID（FFmpeg 與 Chrome 不得共用 QA-05）；external provider 若未 probe/qualify，保持 `REFERENCE_ONLY`/`NOT_VERIFIED`，只有記錄真實 probe failure 或 Owner 核准 fallback 後才可用 adapter；REQ-046 不得把 P0 provider 的義務縮成只 probe 三個工具 | Owner 需決定/授權 Greenware、Material Maker、LYGIA、DeepSeek/API 的安裝、預算、資料傳輸與替代路徑；AES/CKRS 需提供正式 provider binding |
| F-A4-09 | **HIGH** | Blueprint L359、L727、L893-900；`正式驗收報告` L156-158、L341-344；`R3 RCA` L101-105、L227-231 | `optional-external.tsv:5` OPT-04 GitHub ruleset/branch protection `OPTIONAL_NONBLOCKING`；`ci-integrity.json:8-12` 明示 ruleset `OPTIONAL_NONBLOCKING`；`CLOSEOUT.md:58,72` `protected=false`；`requirements.tsv:26` REQ-025 仍寫 protected required checks；`hard-gates.tsv:15` HG14 `PASS_LOCAL` | 反證：本地 workflow 有 `contents: read`、pinned actions、aggregate no-skip、merge_group、manifest LF 檢查、secret negative fixture，足以支持「本地 CI fail-closed」；但 R5 無法提供 remote ruleset/required-check readback，卻把受保護治理改成 optional。這不影響 local smoke，但直接削弱正式 release 的治理宣稱 | 將「remote ruleset/required checks」列為正式 HG14/Release Policy 的 required external gate；或明示當前 PASS 只到 local CI，不得說 protected merge/release policy 成立。可保留 local promotion，但不能用它關閉原 HG14 | GitHub repo admin / Owner 需配置 ruleset、required checks、merge queue、expected app；外部 admin 未完成就是未決 |
| F-A4-10 | **HIGH** | Blueprint L245-249、L452-468；`鑑定報告` L281-347；`正式驗收報告` L203-256；`R3 RCA` L125-129、L144-159 | `visual-oracle.json` 只有 5 張 captures；WP13 要 multi-view/clay/depth/ID/diagnostic；actual `evidence/loop/r5` 無 clay/depth/ID 圖；`capture-reel-list.txt:1-10` 是 5 張 PNG，每張 `duration 1`；`gameplay-captures-reel.mp4` 只是靜圖幻燈片；`gpu-profile.json` 無 memory/hot-load 欄位；`gpu-profile.json:147-155` Windforge `frame_ms_mean=27.082`、`fps_from_mean=36.92`，卻同時 p50=16.7、p95=16.8、`fps_p50=59.88` | 反證：GPU 真的是 `ANGLE (NVIDIA GTX 1080 ... D3D11)`，每遊戲有 180 frames，capabilities 與多數場景可渲染，無 console/page error；但 5 張靜圖非多視角、非 clay/depth/ID、非 gameplay video；180 frames（約 3 秒）不足以證冷/熱載入與長期穩定性；Windforge mean 與 60 fps 摘要矛盾。`docs/R5-ART-TARGET.md:19` 把 p95 budget 放寬到 33.4ms，而 Blueprint L200 初始候選為 p95 ≤16.67ms | 產生真正的多視角、clay/depth/object-ID 與完整 gameplay 影片／trace；補 memory、cold/hot load、長時穩定性與 p99；修正 Windforge summary 或重測 outlier；Owner 核准的 hardware/browser profile 與 p95 budget 要寫成 frozen decision | Owner 核准 hardware/browser/解析度/p50,p95,p99/記憶體與 cold-hot 預算；若沿用 GTX1080 需明示授權與適用範圍 |
| F-A4-11 | **HIGH** | Blueprint L167-188、L412-417、L459-461；`R3 RCA` L170-174、L231 | `oracle-freeze.json:12-18` 的 reference_art 只是 source 藍圖／報告／art-direction 文件 hash，沒有 licensed reference 圖片；target_art 只是 `docs/R5-ART-TARGET.md`；`golden_art` 在 `2026-12-23T10:40Z` 才 capture（freeze 為 10:21Z），status 是 `SEPARATE_POST_ACCEPTANCE_CAPTURE`；`procedural-assets.json` 只有 hash/triangles/vertices/material 名稱，沒有 UV/PBR/LOD/rig/animation/collision provenance；`benchmark-b.json` 無舊作 comparison | 反證：有 frozen target digest、golden 與 target 分開、12 個 stdlib GLB 的 rebuild hash identical、1 個 Blender GLB 與 4 遊戲的 runtime import；但「Reference = 文件／報告」不是已授權 Reference Art；「Golden = local capture」也不是經過獨立驗收的 Golden；WP08a/WP05/HG06 的環境仍缺完整 proof | 建立真正 licensed references、target visuals、approved Golden pack 與獨立 reviewer approval；GLB/pipeline 驗證補 UV/PBR/LOD/rig/animation/collision provenance；Blender fallback 需有 Greenware 未合格或 unavailable 的 real receipt | Owner/權利人提供 reference 使用權與 art preference 核准；若 reference 只能作內部 norm，不可冒稱 licensed external reference |
| F-A4-12 | **HIGH** | Blueprint L323、L355、L468、L710-712；`R3 RCA` L270-291 | `closure/R3-F09.json:3,28-30` 以 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY` 關閉 title「Authentic AES FSAR/Mission/LKG acceptance absent」；`closure/R3-F05.json` 以 `visual-oracle.json` 關閉「calibrated visual/semantic judge not frozen」；`closure/R3-F06.json` 以 local toolchain probes 關閉「External-First production providers not qualified and consumed」；`closure/R3-F07.json` 以 local static OSV/REUSE 關閉「Owner license, OSV, REUSE... unresolved」；`r5-obligations.tsv:2-29` 全 `CLOSED_LOCAL` | 反證：closure JSON 有 evidence refs、hash、run id、input/output digest，格式與本地重現關聯完整；問題是**closure 的推論前提被降格**：`claim_boundary=STRUCTURAL` 的 receipt 不能證 `authentic FSAR/Mission`、也不能證 independent visual judge。這是「有 receipt 但 receipt 不是該義務的 receipt」 | 重開 closure R3-F05/F06/F07/F09/F17/F01 等；只有真正對應的 evidence 可以關閉；`TEST_ENV_ONLY` 不能關閉 title 明示 authentic/independent 的 blocker | 外部 authority 未決同 F-A4-05/07/09；Owner 需提供正式 license/rights decision 與 external provider 授權 |


---


## 3. 24 原始 WP + 2 前置拆分逐項審查

原始 24 WP 來源：`Blueprint L409-434`；WP08a/WP13a 來源：`Blueprint L413, L415, L436`。R5 26 列均在 `AMBP/acceptance/work-packages.tsv:2-27`，全 `PASS_LOCAL`。

| WP | 原始來源 | R5 表定位 | Severity / 判定 | 反證（有利 R5）與主要缺口 | Owner / external 未決 | 最小修補 |
|---|---|---|---|---|---|---|
| WP00 | Blueprint L409 | `work-packages.tsv:2` `PASS_LOCAL` | **HIGH** — actual AES/CKRS/PA/host/model/rights/budget 未閉合 | 反證：有 local AES doctor/version、compiler provenance、repo scope；缺口：`compiler-provenance.json:11-12` runtime `pa-ases 0.1.0` vs skill `0.5.0`；`toolchain-coverage.tsv:6` CKRS 0.6/0.7 drift；`HANDOFF.md:76` host_authenticity=false；CR01-03 未關 | AES trusted runner/host/model actual pin；CKRS 0.6/0.7 相容裁決；Owner 校準 DeepSeek/模型與權利 | 不要把 `PASS_LOCAL` 當 CR01-03 關閉；補真實 host/authority 欄；未達則 `NOT_VERIFIED` |
| WP01 | Blueprint L410 | `work-packages.tsv:3` `PASS_LOCAL` | **LOW** — Greenfield repo/boundary 本地成立 | 反證：實際獨立 repo、package/TS/Vite、AGENTS/權限邊界存在；未見 CNPGP runtime 必要依賴；公開 release 另見 Owner 授權，不是本地 WP 證據替代 | 無重大技術未決；public/private release 邊界需 Owner 授權記錄 | 保留 local evidence；補 publication authority 與 private boundary 的來源引用 |
| WP02 | Blueprint L411 | `work-packages.tsv:4` `PASS_LOCAL` | **HIGH** — OIRP/AMBP true compiler + exact-case 未達 | 反證：bundle 有 compile raw/digest、parity PASS；缺口：`pa-ases 0.1.0` 非 0.5.0 executable、207 raw 缺失、57 requirements 全部由生成器寫 PASS_LOCAL、evidence index 只有 17 case | 真正 PA-ASES 0.5.0 runtime/Compiler 資格；獨立 verifier 路徑 | 以 exact-case raw/coverage 驅動狀態；未完成 compiler/raw 前不改 PASS_LOCAL |
| WP03 | Blueprint L412 | `work-packages.tsv:5` `PASS_LOCAL` | **HIGH** — CKRS/SBB-LI/TRC qualification 被縮成 local probe | 反證：Blender/Godot/FFmpeg local probes 有 argv/exit/hash；缺口：ASSET-01 Greenware、ASSET-03 Material Maker、ASSET-04 LYGIA、AI-01 DeepSeek 仍 reference-only；SBB-LI 無實際 receipts；QA-05/FFmpeg TRC ID 衝突 | Owner 授權/預算與資料傳輸；CKRS/SBB-LI provider 選擇 | 列 provider 為 not-qualified，關閉 local fallback 不等於 External-First 完成；補 provision/qualify/consume/rollback |
| WP08a | Blueprint L413 | `work-packages.tsv:6` `PASS_LOCAL` | **HIGH** — 初始 GDD/Art Target/scene/camera/minimal oracle freeze 不足 | 反證：有 `docs/R5-ART-TARGET.md`、digest、freeze 時戳、distinct target/golden 欄；缺口：reference 是文件 hash 非 licensed reference art；target 是 metric threshold 非 Owner 核准 visual pack；沒有 reviewer approval | Owner art direction/參考圖權利/偏好核准；independent reviewer | 先補 approved art contract/reference/target/golden，再 freeze；本機 metric freeze 只能叫 local proxy |
| WP04 | Blueprint L414 | `work-packages.tsv:7` `PASS_LOCAL` | **LOW** — stock Three/TS/Vite starter/actual controls 本地成立 | 反證：package-lock、build、WebGL2 Chrome、keyboard/pointer E2E 與 4 遊戲可開；formal GPU/controls scope 另列 WP13a/HG12/HG04 | Owner 目標硬體/瀏覽器/控制器是否 scoped | 保留 local PASS；明確標示不含完整 formal target profile |
| WP13a | Blueprint L415 | `work-packages.tsv:8` `PASS_LOCAL` | **MEDIUM** — capture/trace 存在但只到局部 | 反證：hardware GPU 有 ready/frame metrics、5 張 captures；缺口：無記憶體/hot-load、video 是 5 張 PNG 1 秒幻燈片、每 game 只有 180 frames | Owner 定義 capture 範圍/硬體 profile | 補真實 motion trace/video、memory/hot-load、穩定時長；不要把 capture plan descriptor 當實際 capture |
| WP05 | Blueprint L416 | `work-packages.tsv:9` `PASS_LOCAL` | **HIGH** — Greenware smoke+GLB+runtime accepted assets 未完成 | 反證：12 個 deterministic stdlib GLB 有 rebuild identical hash，1 個 Blender 5.3.1 headless GLB，四遊戲實際 load 2 GLB；缺口：Greenware 完全 reference-only；GLB validation 只有 magic/version/hash/vertices/triangles/material 名，沒有 UV/PBR/LOD/rig/animation/collision provenance；13 asset families 遠少於 mature scope | Owner 是否授權 Greenware/Blender/Material Maker；是否有合法 reference/asset library | 先 record Greenware probe/unavailable；用 Blender fallback 時補完整 GLB validation/provenance；不把 local adapter 叫 Greenware |
| WP06 | Blueprint L417 | `work-packages.tsv:10` `PASS_LOCAL` | **HIGH** — Material Maker shader/material family 被 descriptor-only 取代 | 反證：程序化 materials/renderer 有視覺變化；缺口：Material Maker/LYGIA reference-only；`pg-runtime.ts` PG11-20 不進 scene；沒有 PBR maps/UV/texture rights 的完整 proof | Owner material provider 授權/預算；PBR reference 與權利界定 | 採用合格 material provider 或經證成的 engine-native fallback；補 PBR channel/UV/texture rights/runtime proof |
| WP07 | Blueprint L418 | `work-packages.tsv:11` `PASS_LOCAL` | **CRITICAL** — professional scene playable pilot / M1 actual screen+style/defect gate 被 proxy 取代 | 反證：四遊戲可渲染、硬體 GPU capture 無 error；缺口：風格只由 colors/luma/edge 量測，沒有 professional art pilot/independent style-defect gate；WP07 原文要 M1 actual screen+style/defect gate | Owner/independent visual reviewer 核准 M1 畫面 | 重開 M1，使用 frozen art target 與 blind paired/negative review；metrics 只能輔助 |
| WP08 | Blueprint L419 | `work-packages.tsv:12` `PASS_LOCAL` | **HIGH** — GDD/Art Contract finalize 被本機 metric spec 改寫 | 反證：有 docs/GDD/ART-DIRECTION、art target digest；缺口：target 規格把 Owner preference/visual contract 縮成 thresholds；未見 Owner approval provenance 或 CR/recompile 對應 | Owner 對 GDD/Art Contract/參考 rights 的核准 | 建立 approved contract，列明視覺偏好、禁止項、rights、camera/scene；變更走 CR/recompile |
| WP09 | Blueprint L420 | `work-packages.tsv:13` `PASS_LOCAL` | **HIGH** — whitebox full loop/level graph/state/save 只到短 journey | 反證：Breakwater cells/breakers/gate/extraction 可用真 keyboard 完成，restart reset 正常；缺口：`benchmark-a.json:558-567` 只有開局 reset，沒有 lose/retry/save；旅程 28.57s，不足以證 10-20 分鐘 core loop 與 failure recovery | 無技術外部未決（由本地補強） | 補完整 fail/retry/replay/save-load、關卡圖與完整 10-20 分鐘 journey 證據 |
| WP10 | Blueprint L421 | `work-packages.tsv:14` `PASS_LOCAL` | **HIGH** — character/rig/animation/interaction/physics 多為 descriptor | 反證：PG41/42/46 有 scene nodes、部分 collider/anchor；缺口：PG43/44/45/47/48/49/50 只是 spec/anchor；沒有實際蒙皮角色、animation clips/mixer、physics 互動或 collision gameplay proof；`pg-runtime.ts:4866-4919` 只 attach PG41/42/46 | 無 Owner 裁量；若 GDD 不需角色/rig，需正式 N/A 核准而非假實作 | GDD triage；required 項要有真實 rig/anim/physics consumer；否則 `PARTIAL_LOCAL` |
| WP11 | Blueprint L422 | `work-packages.tsv:15` `PASS_LOCAL` | **MEDIUM** — UI/audio/game feel 有實作，完整視聽證據不足 | 反證：HUD、audio synth、mute/control、E2E assertions 存在；缺口：無真實 event-linked video/audio sync trace；五張靜圖不能證 game feel/temporal feedback | 獨立 temporal reviewer（若要正式 gate） | 保留 local UI/audio evidence；補事件時間軸/音訊波形/真實 gameplay video 與獨立檢視 |
| WP12 | Blueprint L423 | `work-packages.tsv:16` `PASS_LOCAL` | **HIGH** — Playwright seeded journey 尚未覆蓋 A/B/C 完整玩家旅程 | 反證：有 A 的真實 keyboard run、B headless、C unit；缺口：A 只有 28.57s；B/C 不是瀏覽器完整 journey；E2E 仍在 SwiftShader smoke；capture reel 是靜圖；無 C 真實玩家操作 | 無 technical external；B legacy scope 需 Owner | A/B/C 各自補真實完整輸入 journey + fail/retry/negative；不再用 unit/headless 代替 E2E |
| WP13 | Blueprint L424 | `work-packages.tsv:17` `PASS_LOCAL` | **CRITICAL** — multi-view/clay/depth/ID/diagnostic captures 缺失 | 反證：5 張 1440x900 標準 capture，hash/manifest 完整；缺口：`evidence/loop/r5` 無 clay/depth/object-ID/多視角 capture；WP13 原文明確要求四種 diagnostics；state=PASS_LOCAL 無 artifact 支撐 | 無 Owner 裁量 | 產生 fixed camera 的多視角/clay/depth/ID/diagnostic capture 與 provenance；未做則 `NOT_VERIFIED` |
| WP14 | Blueprint L425 | `work-packages.tsv:18` `PASS_LOCAL` | **CRITICAL** — independent reviewer calibration & negative examples 被 deterministic proxy 取代 | 反證：本機 visual-oracle 有 48 checks 與 threshold；缺口：DeepSeek 完全未消費；沒有 240-case、blind labels、A/A、swap、severe recall、independent context、negative/placeholder rejection；WP14 原文 missing judge blocks visual | Owner 需指定合格 independent human/reviewer 或授權 judge；API/隱私/預算 | 恢復 calibration set 與 negative/defect corpus；無獨立 judge 即 visual HOLD；不得 WP14 PASS_LOCAL |
| WP15 | Blueprint L426 | `work-packages.tsv:19` `PASS_LOCAL` | **CRITICAL** — 15 HG domain Oracle/adversarial test 不完整 | 反證：有 85/85 structural mutations、7/7 product mutations、1986 structural checks；缺口：mutations 多驗 JSON schema/狀態列；`r5-gate-reinforcement.tsv` 自己漏 `AC-HG-*`；沒有 O3/O4 calibration 或 T01-T24 全負測；15 HG 全 PASS_LOCAL 無對應 raw case | 獨立 verifier / visual judge；Owner 定義 frozen case set | 依 exact-case gate union 重跑六 Oracle；negative fixtures 必須包括 placeholder、severe defect、stale/forged/order-swap/A-A；未通過的 HG 保留缺口 |
| WP16 | Blueprint L427 | `work-packages.tsv:20` `PASS_LOCAL` | **MEDIUM/HIGH** — EDL red-green/rollback/resume 尚非真實 AES 閉環 | 反證：有 generator parity、重跑 mutation、R4 archive digest、rollback script；缺口：`AMBP` promotion 本身標 `formal_mission_acceptance=false`；無 authentic AES EDL/lease/effect reconciliation 或 LKG acceptance receipt；R3-F09 以 local closure 關閉 | AES trusted runner/FSAR/LKG 授權 | 本地 repro/parity 留作 local；正式 EDL/LKG/rollback/resume 另綁 AES authority；不要以 mutation 取代正式 EDL |
| WP17 | Blueprint L428 | `work-packages.tsv:21` `PASS_LOCAL` | **HIGH** — Breakwater original full demo scale/visual 縮水 | 反證：real keyboard 304 events、15 waypoints、3 cells/3 breakers/win/replay reset、no teleport；缺口：journey 28.57s vs Blueprint L442 10-20 分鐘、REQ-047 10-20 min、A4 design 600-1200s；無 lose/retry/save；視覺只 proxy | 無 Owner 裁量 | 補足真實內容/關卡/失敗重試/save 與 600-1200s journey；重做 visual/gameplay gates；未達不可稱 full demo |
| WP18 | Blueprint L429 | `work-packages.tsv:22` `PASS_LOCAL` | **CRITICAL** — Godot Windforge 原版美術重製不成立 | 反證：Godot 4.8 headless 確實通過 10 checks（gather/repair/waves/boss/retry/save）；缺口：新 bench 只有 810 unique vertices/23 meshes，未見原 CNPGP Windforge 舊作 baseline/舊存檔/schema，也沒有 old/new paired art review；`GAME-05` 只是 adapter；原版權利/素材未見授權 binding | Owner 授權 CNPGP Windforge 原版玩法/素材/存檔範圍；Godot 專案與原版比對 | 保留新 bench 作 extra；正式 B 需接原版基線、回歸/存檔相容、同場景 old/new 雙 style art review；否則 B 為 NOT_VERIFIED/HOLD |
| WP19 | Blueprint L430 | `work-packages.tsv:23` `PASS_LOCAL` | **HIGH** — transferable package loop B / independently verified recipes / ≥2 consumers 未證 | 反證：4 個遊戲共用 `attachPgRuntime`，13 GLB library；缺口：沒有獨立驗證的 recipe package、跨遊戲實際 consumer 對應、delta receipts；多數 PG 只是 spec/anchor；B/C 自身不合格 | 獨立 verifier；Owner 授權 provider/配方權利 | 建 transferable recipe package 與 per-game consumer matrix；至少兩個真實 consumer 的 artifact/digest/delta；獨立驗證 |
| WP20 | Blueprint L431 | `work-packages.tsv:24` `PASS_LOCAL` | **CRITICAL** — external sealed holdout 被 local simulated custodian 取代 | 反證：有 freeze commitment、payload/key commitment hash、4 unit tests、leakage/retune=false 欄位；缺口：`benchmark-c.json:68,80` 自認 `locally_simulated_custodian`；`freeze_utc` 與 `reveal_utc` 同秒；repo 內 key（CLOSEOUT:44）；`src/games/sealed` 已存在；沒有 external manager、external spec 或 freeze-before-reveal 的獨立證明 | Owner/AES 指定 independent custodian/external 題目；本機不可自封自揭 | 重新封存由獨立管理人持有 key/題目；freeze 必須可驗早於 reveal；不得把 repo 內 local holdout 稱 external；未達 WP20 保持 NOT_VERIFIED/HOLD |
| WP21 | Blueprint L432 | `work-packages.tsv:25` `PASS_LOCAL` | **HIGH** — all regression/license/security/clean build/target GPU exact-set 未全 | 反證：local build/unit/E2E/secret/rights/GPU/parity/mutations 多項通過；缺口：207 raw 缺失、evidence index 17 cases、OSV online unavailable、REUSE wrapper unavailable、CI remote ruleset optional/unprotected、GPU 無 memory/hot-load，exact-set 不足 | GitHub admin（ruleset）；online OSV；Owner GPU profile；法律意見（可 optional） | 以 exact-set 逐項列 PASS/FAIL/NOT_VERIFIED；OSV/REUSE/ruleset 不能被 optional 抹除；GPU 補 memory/hot load、長跑；否則不宣稱 all PASS |
| WP22 | Blueprint L433 | `work-packages.tsv:26` `PASS_LOCAL` | **CRITICAL** — AES immutable FSAR/trust binding/Mission Gate 不成立 | 反證：local promotion `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION` 與 bundle digest 有留痕；缺口：`HANDOFF.md:76`、`CLOSEOUT.md:52`、promotion 明示 `formal_mission_acceptance=false`/`can_accept_mission=false`；沒有 authentic FSAR/trusted runner/same-digest acceptance；CR blockers 未關 | AES 外部 trusted runner/FSAR 簽收權；Owner authority | 立即把 WP22 從 PASS_LOCAL 改 NOT_VERIFIED/HOLD；只有 authentic same-digest Mission Gate receipt 才可關閉；本機不得自簽 |
| WP23 | Blueprint L434 | `work-packages.tsv:27` `PASS_LOCAL` | **MEDIUM/HIGH** — private plugin/source/build/docs/manifest/LKG clean install+play+rollback 僅部分 | 反證：v0.2.0 web/source/evidence zip、SHA256SUMS、manifest verify、release readback 存在；缺口：沒有 clean-machine offline install/play/rollback/LKG 的 R5 receipt；private plugin 邊界與 public release 分離未在本地清單充分證；WP23 明細未完全對應 | Owner 確認 private release vs public tag/release 邊界；LKG acceptance 需外部 authority | 補 clean machine/offline/rollback/LKG receipt 與 private plugin manifest；public push/release 僅在 Owner 授權範圍；不要把 package 存在當完整 WP23 |


---


## 4. 15 Hard Gates 逐項審查

來源：`Blueprint L452-468`；R5：`hard-gates.tsv:2-16` 全 `PASS_LOCAL`。gate 強化表：`r5-gate-reinforcement.tsv:2-16`。

| HG | 原始 exact acceptance（摘要） | R5 定位 | Severity / 判定 | 反證與事實 | Owner / external 未決 | 最小修補 |
|---|---|---|---|---|---|---|
| HG01 Intent | OIRP atoms→active req→case/task exact coverage，無遺漏 | `hard-gates.tsv:2` PASS_LOCAL；`r5-gate-reinforcement.tsv:2` | **HIGH** — exact coverage 沒有強制 | 反證：有 57 req、207 case、intent 關聯；問題：evidence index 只覆蓋 17/207、13/57；gate list 不含 `AC-HG-01`；207 raw 全部缺 | 獨立 source reverse audit | 207/207 case、57/57 req、所有原始 intent atom 都要 exact map；修 gate list；不能以 1986 checks 取代 |
| HG02 Launch | clean host boot、actual input、無 fatal console、menu | `hard-gates.tsv:3` PASS_LOCAL | **LOW/MEDIUM** — 本地 launch/input 有真證據 | 反證：4 games + menu 在 hardware Chrome boot，capture 0 console/page error，`npm run build`/E2E pass；仍屬 local scope，非完整 product | 無（若要正式 release 仍需全範圍 gates） | 保留 local evidence；標明不覆蓋其他 HG |
| HG03 Gameplay | full core loop success+failure/retry，經 observed action assert | `hard-gates.tsv:4` PASS_LOCAL | **HIGH** — A 只 28.57 秒 won+restart；B/C 非完整 journey | 反證：A 304 key events、15 waypoints、無 teleport、3 breakers；問題：A 無 lost/retry/save，B 只 headless state tests，C 只 4 unit tests；`benchmark-a.json:558-567` 只有 restart | 無 Owner 裁量 | A/B/C 完整玩家 success/failure/retry/save/replay；B/C 不得用 unit/headless 代 observed journey |
| HG04 Controls | actual focus/key/mouse/controller as scoped、pause/resume、UI target | `hard-gates.tsv:5` PASS_LOCAL | **MEDIUM** — 部分控制有測試，完整控制矩陣未證 | 反證：A keyboard-only 實際移動/操作；E2E 有輸入/UI；缺口：沒有 focus/blur/pause/resume/控制器（若 scoped）與全部 UI target 的 R5 exact evidence；`REQ-039` 雖要求 | Owner 明確定義 controller/鍵鼠 scope | 產出 documented controls × actual test matrix；controller 未 scoped 就明文 N/A，不得默默縮小 |
| HG05 Runtime assets | required IDs loaded/visible/interactable、GLB source mapping、collision/LOD | `hard-gates.tsv:6` PASS_LOCAL | **HIGH** — 只有每遊戲 2 GLB，缺 collision/LOD；PG 36/60 非實際 scene consumer | 反證：games load 2 GLB each（gate_arch/hero tower 等），12 stdlib GLB hashes 一致；問題：collision/LOD 無量測/provenance；PG 只有 24/60 attach scene，其餘 descriptor/anchor | 無（GDD required/N/A 需 Owner triage） | Required asset 清單、load/visible/interactable 截圖/trace、collision/LOD 實測；PG required 必須實際 consumer |
| HG06 Code-native | clean rebuild from recipe/seed/tool locks，no hidden asset；normalized output+provenance | `hard-gates.tsv:7` PASS_LOCAL | **MEDIUM/HIGH** — deterministic GLB 可重建，但 provenance 不完整 | 反證：12 GLB rebuild hash identical；Blender 5.3.1 bmesh GLB 有 argv/exit/hash；無第三方主體模型；問題：`procedural-assets.json` 沒有 UV/PBR/LOD/rig/animation/collision 完整驗證；Greenware fallback 未經 probe；tool locks/source recipe 不完整 | Greenware probe/fallback Owner 授權；license/rights reference | 補完 recipe/source/tool lock/UV/PBR/LOD/rig/collision normalization；fallback 需實證 unavailable/不合格，不能只說 unavailable |
| HG07 Rights | every used dep/asset verified permission/attribution/distribution；SBOM/exact-set | `hard-gates.tsv:8` PASS_LOCAL | **HIGH** — 本地 SBOM/OSV/REUSE 被降格或替換 | 反證：95 npm packages 有 lock/license、13 generated GLB exact-set、MIT license 存在、rights-register 無 unresolved；問題：`rights/osv.json` online lookup DNS failed 但 status PASS_LOCAL；`rights/reuse.json:21` reuse wrapper import failed 卻 pass；`toolchain-coverage.tsv:48` STD-04 仍 reference/no OSV/REUSE；legal/owner license authority 未在 evidence chain 充分綁定 | Owner 確認 MIT license/資產權利；online OSV/REUSE 重跑；法律意見可 optional 但不冒稱 certification | 把 OSV/REUSE 結果保持 NOT_RUN/UNRESOLVED 直到真實 result；local static audit 只能 auxiliary；補 Owner license decision binding；不要把 `PASS_LOCAL` 寫成 rights closure |
| HG08 Placeholder | semantic positive/negative recognition by locked judge & independent review；many colors/simple blocks fail | `hard-gates.tsv:9` PASS_LOCAL | **CRITICAL** — proxy metrics 取代 blind semantic recognition | 反證：有五張 screenshot 的 color/luma/edge threshold pass；但沒有 blind label/independent reviewer/negative corpus；`docs/R5-ART-TARGET.md:15,17` 甚至把 non-blank/colors/triangles 當 placeholder 檢查；`Oracle Semantic Mismatch` 被重演 | 獨立 reviewer / calibrated judge 與 blind labels；Owner 選定校準集 | 建 semantic judge/negative corpus（placeholder、simple blocks、empty set、defective asset）與 blind calibration；未達不得 PASS |
| HG09 Severe visual | fixed view + full journey/multi-view/video，無 unresolved severity blocker | `hard-gates.tsv:10` PASS_LOCAL | **CRITICAL** — 無 full journey/multi-view/video | 反證：有 5 張 1440x900 capture 與 0 console/page errors；缺口：capture reel 是 5 PNG 幻燈片（`capture-reel-list.txt`），沒有多視角/clay/depth/ID，沒有獨立 severe defect reviewer，journey 只有 A 28.57s | 獨立 visual reviewer；Owner severity gate | 多視角 + clay/depth/ID + 真正 gameplay video；severity defect adjudication；未達 `NOT_VERIFIED` |
| HG10 Art direction | locked target dimensions and Owner preference、blind paired review、calibrated threshold | `hard-gates.tsv:11` PASS_LOCAL | **CRITICAL** — self-authored metric target + 無 blind paired review | 反證：target/golden digest 分開，freeze digest 保留；問題：reference 只是 source 文件 hash、target 只是 thresholds、golden 是 local capture（10:40Z）且 status `SEPARATE_POST_ACCEPTANCE_CAPTURE` 卻沒有 post-acceptance 獨立證據；無 blind paired/A-A/swap | Owner visual preference/核准 target；獨立 reviewer 配對盲審 | 建立 approved Reference/Target/Golden pack、Owner preference、blind paired review/calibrated threshold；不得自己 Golden 自循環 |
| HG11 Audio/Motion | animation/action/feedback/visible state sync、control/mute、event log/video/audio | `hard-gates.tsv:12` PASS_LOCAL | **HIGH** — 無真實 temporal/audio sync evidence | 反證：有 Web Audio synth、HUD mute、unit/E2E assertions、部分 animation objects；缺口：capture reel 無真實動態；沒有 event log + waveform/audio sync + clipping/unsynced 分析；PG43-45/47-50 多 descriptor-only | 獨立 temporal reviewer（若需） | 產出真實 gameplay video/audio/event timeline，測試 animation/audio/feedback sync、mute/control、failure cases；未達保持 partial |
| HG12 Performance | actual target hardware profile agreed bounds；p50/p95/p99、cold/hot load、memory、no crash | `hard-gates.tsv:13` PASS_LOCAL | **HIGH** — GPU 真但 profile 未經 Owner 核准且指標不完整/不一致 | 反證：確實量到 GTX1080 ANGLE/D3D11 WebGL2、每遊戲 180 frames、p50 16.7/p95 16.8、0 error；缺口：無 memory、無 hot load（只有 ready_ms 冷啟動）、180 frames 過短；Windforge mean 27.082ms/fps_from_mean 36.92 與 60fps 摘要矛盾；`docs/R5-ART-TARGET.md:19` p95 budget 33.4ms 比藍圖初始候選 16.67ms 放寬 | Owner 核准 GPU/browser/解析度/budget（p50/p95/p99、memory、cold/hot） | 重測長時/冷熱載入/記憶體，輸出全分位與 outlier；Owner approval binding；修正文案；未達不得 HG12 PASS |
| HG13 Regression | required old active behavior incl saved schema；added/removed exact suites | `hard-gates.tsv:14` PASS_LOCAL | **HIGH** — 無真正原版舊行為基線 | 反證：B save roundtrip/corrupt reject、C save invariants、A restart 有 test；缺口：B 不是舊 CNPGP Windforge baseline；C 只有 4 unit tests；沒有原版 saved schema/舊玩法 exact suite；A replay/retry/save 未全 | Owner 定義 legacy B scope/原版 baseline；需原版素材/測試權利 | 建立原版 baseline + saved schema corpus + exact regression suites；B/C/A 全回歸；未達不得 PASS |
| HG14 Integrity | immutable build/oracle/source/run/runner/evidence manifest digest；no equivocation | `hard-gates.tsv:15` PASS_LOCAL | **HIGH** — 有 immutable receipts，但證據集合不完整且效度互斥 | 反證：LF canonical hash、committed manifest verify、evidence files SHA-256、85+7 mutations、release readback；問題：207 raw 缺失、evidence index 17/207、gate reinforcement 漏自己的案例、TRC QA-05 身份衝突、OSV/REUSE 與 optional 邊界矛盾、remote ruleset 未綁定 | GitHub ruleset admin；獨立 verifier；OSV/REUSE 環境 | 修 exact evidence index/raw/gate union/TRC identity；manifest 驗證須包含 committed raw 與 current closure；正式 protected checks 需 readback；未達不得 PASS |
| HG15 Formal accept | authentic AES full-scope FSAR/trusted runner/same-digest acceptance binding、Owner authority、successful Mission Gate receipt；structural audit/self-sign/unattested host 必拒 | `hard-gates.tsv:16` PASS_LOCAL；`r5-gate-reinforcement.tsv:16` | **CRITICAL** — 明確沒有 authentic receipt 卻 PASS_LOCAL | 反證：local AMBP compiled/promoted，producer 是 Main；但 `CLOSEOUT.md:52`、`HANDOFF.md:76`、`AMBP/r5/ACCEPTANCE-REPORT.md:9-10` 全明示 formal mission acceptance 未取得、host attestation false、can_accept_mission false；這正是原始 HG15 的必拒條件（structural audit、self-sign、unattested host） | AES trusted runner/FSAR/Mission Gate；Owner authority；host attestation | 立即改 `NOT_VERIFIED`/`HOLD`；不得在本機產生 Mission ACCEPTED；只有 authentic same-digest AES receipt 才可關閉 |


---

## 5. 六 Oracle 逐項審查

來源：`Blueprint L450`；R5 契約：`AMBP/acceptance/oracles.tsv:2-7`。

| Oracle | R5 契約方法 | 實際 R5 產物 | Severity / 判定 | 反證與問題 | 最小修補 |
|---|---|---|---|---:|---|
| O1 Structural | `oracles.tsv:2` glTF/recipe/measure/source/provenance | `procedural-assets.json`、`rights/*`、GLB hashes | **HIGH** — 有真實 GLB/契約，但 exact asset/raw provenance 不完整 | 反證：12 GLB deterministic rebuild identical、Blender GLB argv/exit/hash、SBOM exact-set；問題：缺 UV/PBR/LOD/rig/animation/collision provenance、原 raw/asset-source mapping 未完整、OSV/REUSE unavailable | 補 asset → recipe → seed → tool lock → manifest → runtime consumer 全鏈；required asset exact-set；raw case 存在 |
| O2 Functional | `oracles.tsv:3` Vitest/Playwright/real game state | A real keyboard run、E2E、unit tests | **HIGH** — 真實功能 smoke，但縮成 A 28.57s + B/C headless/unit | 反證：304 key events、A 3 cells/3 breakers/win、B 10 checks、C 4 unit、68 E2E assertions；問題：沒有 A/B/C 完整 observed journey 與 failure/retry/save | 為 A/B/C 建立完整 journey、negative input、fail/retry/save/replay trace；不再以 assertion 數量代替 |
| O3 Semantic | `oracles.tsv:4` blind labels + independent reviewer；不看名稱辨識 object identity/function/material/construct | **無**；`oracle-freeze.semantic_review.mode=LOCAL_DETERMINISTIC_ORACLE_ONLY`；DeepSeek reference-only | **CRITICAL** — 根本未執行 | 反證：本機可產出圖片並做 pixel metrics；問題：pixel metrics 不能回答「這是什麼、用途是否正確、材質是否可信」；沒有 blind corpus、independent context、calibration | 實作 blind semantic labels + independent reviewer + placeholder/negative corpus；未達 O3 必須 BLOCK/HOLD |
| O4 Visual | `oracles.tsv:5` Art Direction blind paired review；art direction、severe defects、style consistency | 5 張 golden captures + `visual-oracle.json` thresholds | **CRITICAL** — proxy 取代 blind paired review | 反證：有 frozen target digest、五張 capture 的 hash、無 console/page error；問題：`docs/R5-ART-TARGET.md` 是顏色/亮度/邊緣 thresholds，不是 blind pair；無 A/A、swap、severe recall；golden 由 local capture 生成 | 依 Blueprint L249/L276 建 Reference/Target/Golden + blind pair/A-A/swap/severity；否則 O4 NOT_VERIFIED、HG08-10 不得關閉 |
| O5 Temporal | `oracles.tsv:6` trace/video/audio/event logs；animation、sync、clipping、feedback timing | 5 張 PNG 幻燈片 mp4、部分 event/unit、audio synth | **HIGH** — 無真實動態 temporal evidence | 反證：mp4 確實存在 480,067 bytes、capture-reel-list 有 5 PNG duration 1；問題：不是 gameplay video；無 audio 同步、無 clipping/unsynced 的實際負測；多個 animation PG descriptor-only | 錄真實 gameplay 完整 journey（含聲音/事件時軸），產出 event log/audio/test；相對於幀/事件驗證同步 |
| O6 Performance | `oracles.tsv:7` browser/GPU/profile metrics；p50/p95/p99、cold/hot、memory、crash | `gpu-profile.json` 4 games 180 frames、GTX1080 ANGLE D3D11 | **HIGH** — 有真 GPU smoke，但缺 agreed profile 與 memory/hot load | 反證：真實硬體 renderer string、p50/p95/p99 有數值、0 error；問題：無 memory/hot load；180 frames 過短；windforge mean/fps 與 p50 摘要矛盾；budget 非 Owner 核准且 p95 budget 放寬 | Owner 核准 profile/budget；重測長時、hot/cold、memory、outlier；必要時拆 performance HG12 為未達 |


---


## 6. 60 PG 逐項與分組審查

### 6.1 語意飄移與 runtime 空洞化

1. **原始語意（Blueprint L904）**：60 列是需求覆蓋 ID/候選工具，按遊戲 GDD 標 `required` 或經獨立批准 `not-applicable`；不是 60 個新套件，也不是全部無條件必做。`R3 RCA L226-231` 已明確記載此更正。
2. **R5 語意**：`requirements.tsv:45` REQ-044 改成「All 60 ... SHALL be required and consumed」；`pg-capabilities.tsv:2-61` 全 `REQUIRED_CONSUMED`；`A4-ambp-r5-design.md:421` 直接寫「do not silently allow N/A to shrink the 60-PG obligation; any future N/A requires Owner CR and would fail verifier」。這是**改了原始規範，再用改後的規範宣稱全 60 都合規**。
3. **Runtime 空洞化**：
   - `pg-runtime.ts:4402-4419` `consumePg` 無條件回傳 `consumed: true`；`pg-kit.ts:28-55` 以這個 `consumed` 數量當 60/60。
   - `pg-runtime.ts:4922-4927` `createPgRuntimeWorld` 只選 Geometry/Environment/Lighting/Animation；Material 與 Production 不進 scene。
   - `pg-runtime.ts:4941-4955` 只對 Geometry/Environment/Lighting 與實際 attach 的 PG IDs attach 真實 object；其餘只加一個 `Object3D` anchor，仍算 consumed。
   - 因此：**24/60** 有 scene-attached object（PG01-10 Geometry、PG21/25/26/27/30 Environment、PG31/32/33/35/37/40 Lighting、PG41/42/46 Animation）；**16/60** 只有 anchor（PG22/23/24/28/29、PG34/36/38/39、PG43/44/45/47/48/49/50）；**20/60** 從不進入 world（PG11-20 Material、PG51-60 Production）。
   - `buildPg59` 用 RNG 生成 `pixelDiff/SSIM/verdict`（`pg-runtime.ts:4218-4279`）；`buildPg60` 用 RNG 生成 `drawCalls/gpuTimeMs/p95/p99`（`pg-runtime.ts:4281-4332`）；這些不是實際 measurement，也不是實際 visual regression。`buildPg54/55/56/58` 也只是 spec，不是壓縮/快取/lock/capture 產物。
4. **反證與邊界**：Geometry PG01-10 是真 `BufferGeometry` builder；Environment/lighting/animation 部分是真的 Three.js mesh/light/bone/camera；`procedural-assets.json` 也有 12 個獨立 GLB。R5 並非「完全沒有程序化圖形」。但這些真實局部成果不能抵消 60 列被改寫成 required consumed、36 列沒有 scene consumer、以及 PG59/60 等以 RNG 冒充量測。

### 6.2 逐項 60 PG 表

分類：
- `C1`：有 scene-attached geometry/light/animation object（仍需檢查 capability 語意與 GDD required/N-A）。
- `C2`：在 runtime world 只建立 anchor / descriptor，沒有實際 scene consumer。
- `C3`：只在 `consumeAllPg` 結果陣列，從不進入 `createPgRuntimeWorld`。

所有 60 列的 R5 `triage_status` 都是 `REQUIRED_CONSUMED`、`state=CONSUMED`；原始來源均為 Blueprint L908-967，R5 列號為 `pg-capabilities.tsv` 的編號 +1。共同 Owner 未決：GDD required/N-A 範圍與 N/A 核准；共同最小修補：依 GDD  triage，descriptor 不可算 consumed，required 需真實 consumer。

| PG | 原始行 | R5 行 | 能力 | 分類與反證 / 問題 | Severity |
|---|---|---|---|---|---:|
| PG01 | L908 | 2 | Parametric Primitive Modeling | C1；真實 BufferGeometry 可建 | HIGH |
| PG02 | L909 | 3 | Bevel & Chamfer | C1；有 geometry builder | HIGH |
| PG03 | L910 | 4 | Extrusion & Inset | C1；有 geometry builder | HIGH |
| PG04 | L911 | 5 | Lathe & Revolve | C1；有 geometry builder | HIGH |
| PG05 | L912 | 6 | Sweep & Loft | C1；有 geometry builder | HIGH |
| PG06 | L913 | 7 | Boolean & CSG | C1；有 geometry builder | HIGH |
| PG07 | L914 | 8 | SDF & Implicit Modeling | C1；有 geometry builder | HIGH |
| PG08 | L915 | 9 | Surface Deformation | C1；有 geometry builder | HIGH |
| PG09 | L916 | 10 | UV Generation & Projection | C1；有 geometry builder，但無 UV provenance 驗證 | HIGH |
| PG10 | L917 | 11 | Topology & Mesh Optimization | C1；有 geometry builder | HIGH |
| PG11 | L918 | 12 | PBR Material Construction | **C3**；從不進 world；無實際 PBR material consumer | CRITICAL |
| PG12 | L919 | 13 | Noise & Fractal Patterns | **C3**；只 spec | CRITICAL |
| PG13 | L920 | 14 | Albedo Generation | **C3**；只 spec | CRITICAL |
| PG14 | L921 | 15 | Normal & Height Generation | **C3**；只 spec | CRITICAL |
| PG15 | L922 | 16 | Roughness/Metallic/AO | **C3**；只 spec | CRITICAL |
| PG16 | L923 | 17 | Wear & Weathering | **C3**；只 spec | CRITICAL |
| PG17 | L924 | 18 | Rust/Dirt/Wetness | **C3**；只 spec | CRITICAL |
| PG18 | L925 | 19 | Decal & Label Generation | **C3**；只 spec | CRITICAL |
| PG19 | L926 | 20 | Texture Atlas & Tiling | **C3**；只 spec | CRITICAL |
| PG20 | L927 | 21 | NPR & Painterly Materials | **C3**；只 spec | CRITICAL |
| PG21 | L928 | 22 | Terrain Generation | C1；有 terrain mesh（固定 pg-runtime 幾何） | HIGH |
| PG22 | L929 | 23 | Biome Generation | **C2**；anchor only | HIGH |
| PG23 | L930 | 24 | Modular Architecture | **C2**；anchor only | HIGH |
| PG24 | L931 | 25 | Industrial Asset Families | **C2**；anchor only | HIGH |
| PG25 | L932 | 26 | Vegetation Generation | C1；有 VegetationGroup mesh | HIGH |
| PG26 | L933 | 27 | Scatter & Distribution | C1；有 Points scatter | HIGH |
| PG27 | L934 | 28 | Road & Path Generation | C1；有 path Line | HIGH |
| PG28 | L935 | 29 | Level Layout | **C2**；anchor only | HIGH |
| PG29 | L936 | 30 | Environmental Storytelling | **C2**；anchor only | HIGH |
| PG30 | L937 | 31 | Collision & Navigation Geometry | C1；nav grid mesh（無 physics/nav proof） | HIGH |
| PG31 | L938 | 32 | Direct & Indirect Lighting | C1；有 light objects（間接光未證） | HIGH |
| PG32 | L939 | 33 | Environment Lighting | C1；hemisphere/sun light | HIGH |
| PG33 | L940 | 34 | Shadow Rendering | C1；shadow light + map size | HIGH |
| PG34 | L941 | 35 | Ambient Occlusion | **C2**；只 anchor/spec，無 AO pass | HIGH |
| PG35 | L942 | 36 | Atmospheric Sky | C1；sky dome + sun | HIGH |
| PG36 | L943 | 37 | Fog & Volumetric Effects | **C2**；只 spec | HIGH |
| PG37 | L944 | 38 | Water & Reflections | C1；water plane（無 reflection pass） | HIGH |
| PG38 | L945 | 39 | Tone Mapping & Color Grading | **C2**；spec only，無 renderer pipeline 使用 | HIGH |
| PG39 | L946 | 40 | Bloom & Post-processing | **C2**；EffectComposer spec only | HIGH |
| PG40 | L947 | 41 | Camera & Visual Composition | C1；PerspectiveCamera object | HIGH |
| PG41 | L948 | 42 | Parametric Character Modeling | C1；dummy part meshes | HIGH |
| PG42 | L949 | 43 | Skeleton & Rigging | C1；Bone tree（無實際蒙皮 mesh） | HIGH |
| PG43 | L950 | 44 | Skinning & Weighting | **C2**；weight spec only | HIGH |
| PG44 | L951 | 45 | Animation Clips | **C2**；clip spec only | HIGH |
| PG45 | L952 | 46 | Animation Blending | **C2**；blend spec only | HIGH |
| PG46 | L953 | 47 | IK & Attachment | C1；只 IK target Object3D，無 solver | HIGH |
| PG47 | L954 | 48 | Procedural Motion | **C2**；curve spec only | HIGH |
| PG48 | L955 | 49 | Particle Effects | **C2**；emitter spec only，無 particle runtime | HIGH |
| PG49 | L956 | 50 | Dynamic Weather | **C2**；weather state spec only | HIGH |
| PG50 | L957 | 51 | Interaction Feedback VFX | **C2**；event VFX spec only | HIGH |
| PG51 | L958 | 52 | Instancing & Batching | **C3**；instance matrix spec only | CRITICAL |
| PG52 | L959 | 53 | Level of Detail | **C3**；LOD set spec only | CRITICAL |
| PG53 | L960 | 54 | Culling & Spatial Queries | **C3**；culling spec only | CRITICAL |
| PG54 | L961 | 55 | Texture Compression | **C3**；KTX2 spec only，無 KTX2 asset | CRITICAL |
| PG55 | L962 | 56 | Asset Caching | **C3**；cache spec only | CRITICAL |
| PG56 | L963 | 57 | Deterministic Generation | **C3**；lock spec only，無實際 recipe lock | CRITICAL |
| PG57 | L964 | 58 | Multi-view Asset Review | **C3**；review spec only | CRITICAL |
| PG58 | L965 | 59 | Runtime Visual Capture | **C3**；capture plan spec only；實際 capture 由外部 script 做 | CRITICAL |
| PG59 | L966 | 60 | Visual Regression | **C3**；RNG 生成 pixelDiff/SSIM/verdict，非真實量測 | CRITICAL |
| PG60 | L967 | 61 | GPU Performance Profiling | **C3**；RNG 生成 GPU profile 數值，與 `gpu-profile.json` 不連動 | CRITICAL |


---


## 7. A/B/C、外部封存、盲／獨立視覺與 AES Mission Gate 深審

### 7.1 Benchmark A — Breakwater Protocol

- **原始要求**：`Blueprint L442` 10-20 分鐘 first-person industrial exploration，完整 equipment tasks/challenges，strict Code-Native，固定場景/近遠景/雨霧光照/實際操作。`REQ-047` (`requirements.tsv:48`) 也寫 frozen 10-20 minute full journey、win/lose/retry/replay、visual gates。
- **R5 證據**：`benchmark-a.json` 真實 keyboard 304 次、15 waypoints、3 cells/3 breakers/win、restart；`journey_seconds=28.57`（L556）；`events` 只有 6 個 gameplay events（L271-440）；沒有 lost_state/retry/save 欄位。無 teleport/direct mutation 是正面反證。
- **判定**：**CRITICAL scope shrink**。`28.57s` 只有 600s 下限的 4.8%、1200s 上限的 2.4%；用「完成一次短 win + restart」取代 10-20 分鐘完整 demo，直接違反 `REQ-047` 與 `A4 design L246`。另外沒有 lose/failure/retry/save/replay loop 的 observed evidence。視覺方面只有 proxy metrics/5 張普通截圖、無 full journey video/multi-view。
- **未決 / 最小修補**：Owner 無需新授權即可由本地補實；需重新建 600-1200s 完整 journey、fail/retry/save/replay、完整 audio/HUD/controls 與 freeze 前後一致的 visual capture。未達前 WP17/HG03/HG11/REQ-047不得 `PASS_LOCAL`。

### 7.2 Benchmark B — Windforge Godot remake

- **原始要求**：`Blueprint L443` 原 CNPGP 授權範圍內的 Windforge 玩法（探索/採集、工坊/升級、Boss、撤返、save/retry），Godot 保留，重製角色/敵人/場景/NPR/PBR/FX/UI，兩 style profiles 真正可辨，功能 baseline 及同場景 old/new art review；rights 未授權則 HOLD B，不用 A 代替。
- **R5 證據**：`benchmark-b.json` 是 `benches/windforge-godot` 新專案的 Godot 4.8 headless 10/10 checks：boot 3D、HUD、gather、repair、三波+Boss、lose/retry、save/load、corrupt save rejection、procedural meshes、deterministic replay；`procedural_mesh_vertices` 只有 `unique_vertex_total=810`、`unique_mesh_count=23`、`mesh_instance_count=34`。沒有原 CNPGP Windforge baseline/save 來源、沒有 old/new paired review 圖像、沒有雙 style profile、沒有原版角色/敵人/場景/UI art remake。Godot executable 是從 `CNPGP_Workspace\.toolchain` 拿來執行，不代表使用 CNPGP 原遊戲。
- **判定**：**CRITICAL**。這是「新造一個小型 Godot bench」而不是原版 Windforge 美術重製；它可作正面技術 smoke/額外原型，不能滿足 B 的驗收目的。`work-packages.tsv:22` PASS_LOCAL、`REQ-048` PASS_LOCAL、`benchmark-b.json` `status=PASS_LOCAL` 都是 overclaim；`GAME-05` 把「Godot legacy parity」與 sealed holdout harness 綁成一個 adapter 也未證同 oracle 等價。
- **未決 / 最小修補**：Owner 必須授權原 CNPGP 遊戲/素材/存檔範圍與允許重製方式；需恢復原版功能 baseline + 存檔相容測試 + 同場景 old/new art review（雙 style profiles）。若 Owner 未授權，B 必須是 HOLD/NOT_VERIFIED，不能用 A 或新 Web Windforge 代替。

### 7.3 Benchmark C — Sealed unseen original / external seal

- **原始要求**：`Blueprint L444` 獨立管理人凍結 package/recipes/provider/threshold/test harness 後才揭題，新 owner brief 到完整 demo，不調整 heldout evaluator；若修復 framework 需新 sealed test；原 Frost Lantern 歷史題不算 new unseen。`Blueprint L431` `external holdout sealed after freeze; unseen original game`。`正式驗收報告 L125, L286, L339` 要求外部封存。
- **R5 證據**：`benchmark-c.json` 自認 `custodian_mode=LOCAL_SIMULATED_CUSTODIAN__EXTERNAL_INDEPENDENT_OPTIONAL_NONBLOCKING`、`locally_simulated_custodian=true`（L68, L80）；`reveal-receipt.json:7` `revealed_at=2026-12-23T10:23:09Z` 與 `freeze.json:6` `frozen_at` 同秒；`CLOSEOUT.md:44` 明說把 simulated custodian key 放在 `benchmarks/sealed-holdout/custodian/key.txt`；game 已在 repo `src/games/sealed` / `sealed-holdout.html`。`sealed_files` 包含 `revealed-spec.json`、`payload.enc`，同 repo 可讀；commitment hash 與 4 unit test 存在。
- **判定**：**CRITICAL**。有 commitment/payload hash 與 reveal receipt 是本機密碼學式包裝的正面成果，但 local simulated custodian 不是 independent external custodian；key 與遊戲產物在同一 repo、freeze/reveal 同秒，且 external evaluation 被明示 optional。它證明的是「本機自己封一個作業再自己解開」，不能證明 unseen generalization、freeze-before-reveal 或無 leakage/retune。`external evaluation=OPTIONAL_NONBLOCKING` 直接把 C 的必要外部性取消。
- **未決 / 最小修補**：Owner/AES 需指定真正獨立的 custodian（人/外部 repo/外部環境），由其持有 key/題目/freeze timestamp；官方 freeze 必須可驗早於 reveal，題目在 freeze 前不可被 maker 看見；若用 repo 內 simulated custodian，只能標 local scenario，WP20/HG15/REQ-049 必須 NOT_VERIFIED。

### 7.4 Blind / independent visual review

- **原始要求**：`Blueprint L249` Reference/Target/Golden 分離，Golden 必須是「過獨立驗收後實際 Build（不是候選自己截）」；`L274` maker 與 judge 分離 context，judge 看 raw image/video 與 rubric 不看 maker 自評；`L276` 240 樣本校準（6×40），A/B random、AB/BA swap、A/A tie、severe recall ≥95%、defect accuracy ≥90%、AB swap ≥90%、AA tie ≥90%、preference ≥85%、repeat ≥85%，denominator=0 fails；`L425` missing judge blocks visual；`L461-463` HG08/09/10 要 blind semantic recognition/independent review、full journey/multi-view/video、blind paired review/calibrated threshold。
- **R5 證據**：
  - `oracle-freeze.json:20-24`：`semantic_review.mode=LOCAL_DETERMINISTIC_ORACLE_ONLY`；`external_independent_evaluation=OPTIONAL_NONBLOCKING`。
  - `docs/R5-ART-TARGET.md:11-19`：visual target 只有 colors/luma/edge/triangles/temporal assertions/p50/p95/cold ready；沒有 visual preference、composition、materials quality、形體辨識或 severe defect 的 blind rubric。
  - `visual-oracle.json:177-247`：五張 screenshots 的 `variety/colors/luma/edge`；`checks_total=48` 是前述 metrics + 5 captures；沒有任何 blind labels、A/A、swap、severe recall、independent reviewer、human calibration。
  - `golden-art/index.json`：5 張 capture、status `SEPARATE_POST_ACCEPTANCE_CAPTURE`、`captures_at 10:40:10Z`；freeze 在 10:21:44Z；沒有「post acceptance independent review」的 receipt，只有 local capture。
  - `toolchain-coverage.tsv:43` AI-01 DeepSeek `REFERENCE_ONLY_NOT_TRIGGERED`；沒有實際 API/vision/structured output/model calibration evidence。
- **判定**：**CRITICAL**。這是 R3 所述 `Oracle Semantic Mismatch` 的再次發生：以五張圖的色彩/亮度/邊緣、幀時與零 console error 取代真正的 semantic/visual independent judge。即使 48/48 本機 checks pass，也不能證明 HG08/09/10、O3/O4、WP07/13/14/15。
- **未決 / 最小修補**：Owner/外部需提供合格獨立 reviewer／校準集／盲標；若要使用模型，必須有實際模型 ID、vision/tool/structured output probe、privacy/預算核准與 calibration confusion matrix。`missing judge` 必須讓 visual gate `HOLD`，不能以 `OPTIONAL_NONBLOCKING` 或 proxy threshold 替代。

### 7.5 AES Mission Gate 與外部 optional 降格

- **原始要求**：`Blueprint L144-146` FSAR/trusted Mission Gate→Deliver；`L355` release 要 AES Mission accepted + signature/attestation；`L468` HG15 拒 structural audit/reviewer self-sign/unattested host；`L710-712` FDE Assure/FSAR 真正 AES supported CLI/SDK、不能合成 receipt；`L728` CR11 要 trusted runner registration、immutable candidate same digest、independent exact-case FSAR、real `ACCEPTED` receipt；`L833-834` machine_summary 顯示 trusted_runner_binding null、compiled digest null（研究階段）。
- **R5 證據**：
  - `optional-external.tsv:3` OPT-02 `J5 / host signature / host attestation` 分類 `OPTIONAL_NONBLOCKING`、`blocking_gate` 空白、`claimed_status=NOT_CLAIMED`。
  - `oracle-freeze.json:2` claim boundary 明示 J5/host 是 optional；`visual-oracle.json:263-265` 也列 optional。
  - `CLOSEOUT.md:52` 明說「No formal AES FSAR/Mission acceptance ... host signature or attestation ... is claimed」；`HANDOFF.md:76` 明說 `can_accept_mission=false`, `host_authenticity_verified=false`；`AMBP/r5/ACCEPTANCE-REPORT.md:9-10` 明說 formal AES Mission acceptance/J5/host 未取得。
  - 但 `hard-gates.tsv:16` HG15 `PASS_LOCAL`；`work-packages.tsv:26` WP22 `PASS_LOCAL`；`requirements.tsv:25` REQ-024 `PASS_LOCAL`；`r5-obligations.tsv:10` R3-F09 `CLOSED_LOCAL`；`stage-convergence.tsv:8` FINAL `PASS_LOCAL` 且 `allowed_claims=full-scope-final-acceptance-if-all-exact-cases-pass`。
- **判定**：**CRITICAL semantic inversion**。R5 先把「authentic FSAR/Mission Gate 未取得」寫成 `can_accept_mission=false`，再把同一義務的 HG15/WP22/REQ-024/FINAL 標成 PASS_LOCAL/CLOSED_LOCAL，並把 J5/host attestation 移至 `OPTIONAL_NONBLOCKING`。若是 formal fail-closed，同一 digest 的 authentic receipt 缺失時不得 PASS；若是 local promotion，則只能宣稱 `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`，不能關閉 HG15 或 FINAL 的 full-scope acceptance。
- **未決 / 最小修補**：AES 外部 trusted runner/FSAR 簽收權、Owner 指明正式驗收路徑與 host 身分；J5/host attestation/trusted runner acceptance 不能列非阻斷 optional。RULE：`formal_qualification=false`、`can_accept_mission=false`、`host_authenticity_verified=false` 時，HG15/WP22/FINAL 只能是 `NOT_VERIFIED`/partial/local，不能 `PASS_LOCAL` 或 `CLOSED_LOCAL`。第三方 audit/legal/store 可 optional；Mission Gate 不可。


---


## 8. `optional-external.tsv` 六項逐項判定

| ID | R5 項目 | R5 定位 | 原始來源／應然義務 | Severity / 判定 | 反證 / 最小修補 | Owner / external 未決 |
|---|---|---|---|---:|---|---|
| OPT-01 | external independent evaluation / third-party audit | `optional-external.tsv:2` | Blueprint L183、L274、L276、L425、L461-463 要求 independent judge/reviewer，不是可由 maker 自看的 proxy；第三人 audit 可另作 optional，但 independent visual reviewer 是 gate | **CRITICAL**（R5 用它覆蓋 independent judge） | 反證：R5 有 48 個 local deterministic checks；但沒有 independent reviewer。應拆分：third-party audit optional；independent visual/semantic reviewer required | 合格獨立 reviewer/盲校準；Owner 選定與授權 |
| OPT-02 | J5 / host signature / host attestation | `optional-external.tsv:3` | Blueprint L468、L710、L728、L355 要求 authentic AES/trusted runner/signature/attestation；不是 optional | **CRITICAL** | 反證：local promotion 可施工；但 `can_accept_mission=false` 時不能關閉 HG15/FINAL。J5/host attestation 必須 required for formal acceptance，不是非阻斷 | AES trusted runner/host authority；Owner 指定正式驗收路徑 |
| OPT-03 | OSS license legal opinion | `optional-external.tsv:4` | 原報告要求 Owner 選擇 license/terms 與 rights；法律意見本身可 optional，但 Owner license provenance 需可核 | **MEDIUM**（若 Owner 真的批准 MIT，可保留法律意見 optional） | 反證：`LICENSE`、SBOM、95 npm packages 有 license；問題：rights-register 自稱 Owner-authorized，但本 lane 未見 Owner license 決策原文；應綁 Owner decision，不要把本地 MIT 當法律 certification | Owner 確認 MIT/資產/第三方權利；法律意見 optional 但須明示非 certification |
| OPT-04 | GitHub ruleset / protected branch / required-check administration | `optional-external.tsv:5` | Blueprint L359、L727、L893-900 要 protected required checks/ruleset；初期 private branch 施工可不依賴，但 formal release/policy claim 必須有真正 ruleset readback | **HIGH** | 反證：local workflow least privilege/no-skip/merge_group 有實作；但 remote `protected=false`，ruleset 未設。不能以 local CI 取代 remote governance、也不能在無規則集時宣稱 protected merge/release | GitHub repo admin 需設 ruleset/required checks/merge queue；Owner 核准治理範圍 |
| OPT-05 | store submission / product publication approval | `optional-external.tsv:6` | Blueprint L711 public release separate；正式藍圖不要求 Steam AppID/store submission 才完成 private demo delivery（但 public release 必須 Owner 授權） | **LOW**（合法 optional / 無飄移） | 反證：R5 未冒稱 store 已提交；可保留。這是真正不影響 private blueprint acceptance 的 optional | Owner 若要做 public store，另行授權；本輪不應以 store optional 代替其他 gates |
| OPT-06 | online OSV vulnerability database lookup（DNS unavailable；local SBOM/license audit PASS_LOCAL） | `optional-external.tsv:7` | `R3-F07` 要把 Owner license, OSV, REUSE unresolved 關閉；R5 design 原本要求 OSV vulnerability result + REUSE compliance（`A4 design L117, L250`）；`rights/reuse.json` 顯示 REUSE wrapper failed；`toolchain-probes.json:126-149` DNS lookup failed | **HIGH**（不能把未執行義務降為 optional） | 反證：local static license audit 對 95 packages 完成、SBOM 有 95 個鎖定依賴；但沒有 online vulnerability DB 結果，也沒有 REUSE CLI；`rights/osv.json:14-20` 自己記 failed。可保留 local static audit 作 auxiliary，但 OSV/REUSE 是未決/未完成，不得 PASS_LOCAL/optional 抹除 | 需要網路/DNS 或批准離線 vulnerability DB/scan receipt；法律意見可 optional；Owner 確認 rights closure |


---


## 9. Local adapter／工具鏈取代必要義務審查

| Adapter / 工具 | R5 定位 | 原始義務 | Severity / 判定 | 反證 | 最小修補 |
|---|---|---|---:|---|---|
| ASSET-11（stdlib deterministic GLB builder + Three.js importer） | `toolchain-coverage.tsv:62` `ADAPTER_CONSUMED_LOCAL`；`trc-ledger.tsv:19` | WP05 Greenware smoke + author/GLB/runtime accepted assets；Blueprint L174 Greenware P0、L416、L188 provider lifecycle | **HIGH** | 反證：12 GLB 有 rebuild identical hash，1 Blender GLB，4 games runtime loaded；但 Greenware 仍是 `REFERENCE_ONLY_NOT_TRIGGERED`，未 probe/qualify；Blender 只生成 1 hero tower，非完整 asset pipeline；GLB provenance 不完整 | 先 probe Greenware 或記錄實際 unavailable/unsupported；Blender fallback 必須符合 Blueprint L367 same oracle；補完整 asset validation/rig/LOD/collision；不得把 stdlib adapter 直接等於 Greenware/provider qualified |
| GAME-05（sealed-holdout harness + Godot legacy parity adapter） | `toolchain-coverage.tsv:63-64`；`trc-ledger.tsv:20` | WP18 Godot Windforge 原版重製；WP20 external sealed custodian；Blueprint L429/L431/L443/L444 | **CRITICAL** | 反證：Godot headless 10 checks、C freeze hash 有值；但把兩個不同義務（legacy B + sealed C）合成一個 adapter，並且 C custodian 是 local simulated、key 在 repo；B 無原版 baseline/paired art review | 拆成獨立 B/C adapter/證據；B 接回原版；C 改 external custodian；未達各自 NOT_VERIFIED |
| QA-08（hardware GPU capture + deterministic visual oracle） | `toolchain-coverage.tsv:64`；`trc-ledger.tsv:21` | WP14 independent reviewer calibration；HG08/09/10 blind semantic/visual review；Blueprint L274/L276/L425/L461-463 | **CRITICAL** | 反證：48 checks 可以作為 O6/auxiliary visual metrics；但 `QA-08` 被包裝成「visual oracle adapter」，取代 locked independent judge；`semantic_review.mode=LOCAL_DETERMINISTIC_ORACLE_ONLY`；沒有 blind labels/A-A/swap/severe recall | 把 QA-08 限定為 measurement/capture helper；visual/semantic gate 必須由 independent judge；proxy 不能關閉 HG08-10/O3/O4 |
| QA-05 / MEDIA-FFMPEG | `toolchain-coverage.tsv:40` QA-05=`FFmpeg` reference-only；`trc-ledger.tsv:17` QA-05=`Chrome hardware GPU capture` consumed；`toolchain-probes.json:103-121` 實際用 FFmpeg 編 mp4 | TRC 單一 ID/工具身分；WP12/WP13a 媒體證據；每 used tool named/pinned/probed/consumed/evidenced/rollback | **HIGH** | 反證：FFmpeg 有 real argv/exit/hash；Chrome GPU 有 evidence；問題是同一 `QA-05` 被重定義給 Chrome，FFmpeg 不在 TRC ledger；TRC 工具身分不一致，verifier 只看 `QA-05` fields/固定 IDs，沒有發現重定義 | 還原 QA-05=FFmpeg；另建 Chrome GPU ID（如 QA-09）；使 `toolchain-coverage`、`trc-ledger`、`toolchain-probes` 三者 exact-set 對齊；FFmpeg 的 capture-reel 只是 5 PNG 幻燈片不能證 temporal |
| CTL-03 / compiler | `toolchain-coverage.tsv:4`；`compiler-provenance.json:11-12` | WP00/WP02 true PA-ASES 0.5.0/Compiler/AMBP；Blueprint L307、L718 | **HIGH/MEDIUM** | 反證：compile raw/exit 0、bundle digest/content digest/parity 有；但 runtime 是 local `pa-ases 0.1.0`、skill 契約 0.5.0，compiler provenance 自認非 0.5 executable；`toolchain-coverage` evidence 仍指向 `evidence/loop/r4/*`，與 current R5 evidence 路徑策略不一致 | 正式標示 `compiler_runtime=local adapter`；不得把 0.5.0 skill 當 0.5.0 executable/runtime；對齊 R5 evidence（不是 r4）與真實 compiler runtime；WP00/WP02 未完成前不得 PASS_LOCAL 全部 |
| `REQ-046` 文本 / P0 External-First | `requirements.tsv:47`；`A4 design L111` | Blueprint L167-188：Greenware P0 candidate、Material Maker P0、LYGIA P0、Blender fallback；provider lifecycle Named→Selected→Qualified→Active，fallback 要 actual qualification/rights | **HIGH** | 反證：Blueprint L169 不是要求無條件安裝所有候選，Blender/Godot/FFmpeg 真的有 local consumption；但 R5 把 REQ-046 寫成只 probe/consume Blender/Godot/FFmpeg，並允許 adapter；沒有任何 Greenware/Material Maker/LYGIA 的 probe failure 或 Owner fallback decision，故把「可按能力選主路」改成「只做三個 local tools」是縮 scope | 恢復 capability-based External-First 條文；每個 P0 provider 要有 probe/選定/資格/consume/rollback 或已記錄 unavailable；adapter 只在真實 fallback 條件且同 oracle 時使用；Owner 授權/預算寫入 CR |


---


## 10. 哪些部分沒有被改寫／可保留的正面反證

為避免把 R5 全盤否定，以下是有來源核對支持、應保留的事實：

1. **原始定義本文保留**：R4→R5 的 43 條 requirement 文字、15 條 hard gate 定義、26 條 WP 定義本文沒有被改（逐欄比較非 state 欄為 0 changes）；原 165 個 case IDs 亦保留並擴為 207。這是「IDs/文字保留」，但不能推導為「語意/義務已履行」。
2. **真實可玩的本地工程**：4 個可進遊戲入口（Breakwater、Windforge、Holdout、Sealed holdout）、Three.js/TS/Vite/WebGL2、GLB loader、Web Audio、HUD、input/save/restart、38 unit tests、68 Chrome E2E assertions、10 個 Godot headless checks、4 個 sealed unit tests、實際 GTX1080 ANGLE/D3D11 capture 均存在。
3. **真實的本地結構完整性措施**：`verify_ambp.py` 1,986 checks pass、85 structural mutations + 7 product mutations rejection、LF/CRLF manifest normalization、R4 archive digest、secret scan negative fixture、evidence file hash/size binding 均有實際 artifact。這是「本地工程證據」的正面反證，不是「formal acceptance」。
4. **R5 的 optional 中確有真正 non-gate items**：store submission/public store listing（OPT-05）本來就是另案 Owner 授權；若 Owner 已明確選定 MIT，外部法律意見（OPT-03）本身也可 optional（但不能取代 Owner license decision）。這兩項不應被判為阻斷。
5. **A 的真實 keyboard journey**：304 key events、15 waypoints、無 teleport/direct-state mutation、3 cells/3 breakers/win/restart reset 是 A 的真實局部成果；它不能被說成完全假造，但需要擴展到完整 10-20 分鐘、failure/retry/save/replay 與真實視覺閉環。
6. **C 的 commitment 機制**：payload/key commitment hash、seal/reveal receipt、capability/recipe digest、4 個單元測試是真實的 local cryptography-style commitment；但 local simulated custodian/key-in-repo/external-to-be-optional 使其不能證明 external holdout 的泛化目的。


---


## 11. Owner / external 未決總表

| 類別 | 未決事項 | 為何不能由本機自決 | 影響 |
|---|---|---|---|
| Owner — scope/GDD | 60 PG 的 required/N-A triage、角色/rig/animation/controller 是否列入遊戲 scope | Blueprint L904 及 L169 明確要 per-GDD / per-trigger，不應由 R5 單方面改成 60/60 all required，也不應無憑證 N/A | WP05/10/19、REQ-012/044、全部 PG 行 |
| Owner — art | Art Contract、Reference/Target/Golden 偏好與參考圖權利、M1 visual pilot 核准 | 非專業 Owner 不必填技術參數，但 style/rights/scope/主觀偏好由 Owner 授權；maker 不能自定 visual target 並自稱 Gold | WP07/08/08a/13/14/17、HG08-10、O3/O4 |
| Owner — external providers/API | Greenware/Material Maker/LYGIA/Blender/Godot/DeepSeek 或替代 judge 的安裝、授權、資料傳輸、費用與 pin | 涉及第三方 license、API key/隱私/成本、provider qualification；本機不能假設授權 | WP03/05/06/14/18、HG06/07、TRC/adapter |
| Owner — GPU/CI governance | GTX1080/ANGLE/D3D11 profile、解析度、p99/memory/cold-hot budget、GitHub ruleset/required checks/merge queue | Owner 要 agreed profile；remote ruleset 屬 GitHub admin 權限，不是 local verify 可讀 | HG12/14、WP21、release policy |
| AES external authority | trusted runner 註冊、host attribution/J5、authentic FSAR/acceptance_binding、same-digest Mission Gate receipt、LKG/rollback acceptance | Blueprint L468/L710/L728 明確 structural audit/self-sign/unattested host 必拒；本機 receipt 不能製造 | HG15、WP16/22/23、REQ-024/056、FINAL |
| External custodian | Benchmark C 真正 independent manager、題目/key、freeze timestamp authority | 未見題目/外部包/管理人；local simulated custodian 不能證 unseen generalization | WP20、REQ-049、HG15/C external seal |
| Independent review | visual/semantic blind judge、240-case calibration、severe recall/swap/A-A、負向 placeholder corpus | R5 沒有；metrics 不能代替 human/independent reviewer，且 maker 與 judge 不能共用 context | O3/O4、HG08-10、WP14/15、R3-F05 |
| Rights/OSV/REUSE | Owner license decision 原文、online OSV/離線 vulnerability DB、REUSE CLI/等效結果、法律意見（可 optional） | `rights/osv/reuse` 本地有 unavailable/failed 實況；local static 不能冒稱 OSV/REUSE 或法律認證 | HG07、WP00/03/21/23、R3-F07、HG14 |


---


## 12. 最小修補順序（給 Main / R6 整合）

1. **先停止 false closure**：把 generator/verifier 中所有 `PASS_LOCAL` 預設值改成由 evidence 推導；在 table 層把 HG15/WP22/REQ-024/R3-F09/FINAL、HG08-10/WP14、WP18/WP20、WP13 等正確降回 `NOT_VERIFIED`/`PARTIAL_LOCAL`/`HOLD` 或明確 `LOCAL_SMOKE_ONLY`，不得繼續以 `CLOSED_LOCAL` 呈現。
2. **修 exact-case/evidence coverage**：讓 `AMBP/acceptance/cases.tsv` 的 207 個 raw 真存在或改為 not-run；`evidence-index.tsv` 要覆蓋 207 cases/57 reqs（或同步下修 cases 表狀態）；`verify_ambp` 要拒 missing raw、拒非 exact index、拒 subset gate reinforcement；`r5-gate-reinforcement` 要包含每個 `AC-HG-XX` 與自己 gate 的所有案例，以及 A4 design 所列 R5 closure cases。
3. **修 PG 語意**：撤回 `REQ-044` 的「all 60 required」單方面改寫，恢復 Blueprint L904 的 required/N-A triage；去掉 `consumePg` 無條件 `consumed: true`；C2/C3 只能記 spec/anchor 或未實作，不得算 runtime consumed；移除 `PG58/59/60` 的 RNG 偽 metric 或改成真實 capture/regression/profile；required PG 要有實際 scene consumer。
4. **修 visual/semantic gate**：拆分 `QA-08`：capture/metrics 只能 auxiliary；建立真正 blind independent judge/calibration/negative corpus；未達 O3/O4/HG08-10/WP14 保持 HOLD；reference/target/golden 分離與 Owner approval provenance 補齊。
5. **修 A/B/C**：A 重跑 600-1200s 完整 journey + fail/retry/save/replay；B 接回 CNPGP 原版 Windforge baseline/save + old/new paired art review；C 改真正 external independent custodian（key 不在 repo、freeze 可驗早於 reveal、無 leakage/retune）；全部不得用 unit/headless/local simulated 替代。
6. **修 external optional 邊界**：OPT-01 拆成「external audit optional / independent visual reviewer required」；OPT-02、OPT-04、OPT-06 改為 required gate 或明確 not-verified blocker；只保留 OPT-05 及條件式 OPT-03 legal opinion 為真正 optional；B 的 legacy rights/provider authorizations 回歸 Owner CR。
7. **修 TRC/tool identity**：還原 QA-05=FFmpeg、另建 GPU capture ID；ASSET-11/GAME-05/QA-08 標為 local adapter 且不得替代 Greenware/原版 B/external C/independent judge；CTL-03 標明 pa-ases 0.1.0 local runtime，不把 0.5 skill 當 executable；evidence path 全部對齊 R5。
8. **最後才做正式 promotion/acceptance**：在 local exact-case 修完後，仍應保留 `can_accept_mission=false`, `host_authenticity_verified=false`；只有 AES trusted runner/authentic FSAR/same-digest Mission Gate receipt/owner authority 才可把 HG15/WP22/FINAL 升為 PASS/ACCEPTED。未取得前，任何 `MAIN_PRIMARY_RELEASED_V0_2_0`/publication 只能是一般 product release 事實，不得被讀成 APGGE full-scope acceptance。


---


## 13. 最終 A4 回報摘要

- **輸出檔案**：`workstreams/loop-r6/A4-source-drift-audit.md`（本檔）。
- **總裁定**：`REJECT_FULL_SCOPE_SOURCE_DRIFT`；R5 有真實 local 工程成果，但不可支持 full-scope formal acceptance。
- **最嚴重四項**：
  1. 60 PG 從 Blueprint L904 的 required/N-A triage 被改成 60/60 all required；`pg-runtime.ts` 的 consumed 是無條件計數，36/60 沒有真實 scene consumer，PG58/59/60 以 RNG/spec 冒充 capture/regression/profile。
  2. 視覺獨立性被 `LOCAL_DETERMINISTIC_ORACLE_ONLY` + color/luma/edge thresholds + 5 張靜圖取代；O3/O4/HG08-10/WP14 全 PASS，但無 blind reviewer/calibration/negative corpus。
  3. A/B/C 驗收目的被縮小：A 28.57s 取代 600-1200s；B 新 toy Godot bench 取代原版 Windforge remake；C local simulated custodian + repo 內 key/freeze=reveal 取代 external holdout。
  4. HG15/WP22/REQ-024/R3-F09/FINAL 在明示 `can_accept_mission=false`、無 authentic FSAR/Mission Gate/J5 下仍 `PASS_LOCAL`/`CLOSED_LOCAL`，並把 J5/host、ruleset、OSV 降為非阻斷 optional。
- **證據覆蓋缺口**：207/207 raw 檔缺失；evidence index 僅 17 cases / 13 reqs；15 HG 強化表漏掉自己的 `AC-HG-XX`；`verify_ambp.py` 只驗 subset/欄位，不驗 exact coverage。
- **Owner / external 未決**：Owner art/GDD/profile/license/provider 與外部 judge、B 原版授權、C 獨立 custodian、AES trusted runner/FSAR/Mission Gate、GitHub ruleset/OSV 等，詳第 11 節。
- **本 lane 唯一寫入**：本檔；未修改 canonical、source、AMBP 或 repo 其他檔案。

