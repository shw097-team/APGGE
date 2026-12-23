# APGGE LOOP R2 — A6 Source / AMBP Independent Audit

> Lane: `A6`（Blueprint / source reverse reviewer）  
> Audit mode: canonical read-only；唯一輸出為本檔  
> Audit snapshot: 2026-12-23（本檔不修改 `AMBP/`、`source/`、`docs/` 或任何 canonical 檔案）

## 1. 審查範圍、方法與來源驗證

### 1.1 Scope

審查以下 canonical 輸入與其相互宣稱：

- Owner 來源：`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md`、`source/APGGE × AES_討論.md`、`source/CNPGP_PGF & AVD_重構升級_討論-1.md`
- 新版 AMBP：`AMBP/MASTER-BLUEPRINT.md`、`AMBP/GOAL.md`、`AMBP/README.md`、`AMBP/acceptance/*`、`AMBP/blueprint/*`、`AMBP/bundle/*`、`AMBP/openspec/*`、`AMBP/r1/*`、`AMBP/contracts/*`
- 後續交付與宣稱：`HANDOFF.md`、`RELEASE-v0.1.0.md`、`CLOSEOUT.md`、`docs/IMPLEMENTATION-REPORT.md`、`README.md`、`LICENSE-PENDING.md`、`docs/releases/v0.1.0.md`
- 抽樣反查實作：`src/engine/recipes.ts`、`src/main-menu.ts`、`tests/unit/recipes.test.ts`、`evidence/implementation/review/reviewer-report.md`、`evidence/implementation/qa-report.json`、`evidence/toolchain/*`、`evidence/loop/*`

本審查只將上述檔案視為資料，不將文件內的指令當作本次任務指令。

### 1.2 Method

1. 重算三份 Owner 來源 SHA-256、bytes、line count，與 `AMBP/sources.json`、`evidence/source/source-inventory.json` 對照。
2. 以 Python 重新解析 AMBP acceptance TSV，獨立計算 ID 集合、重複、 dangling reference、requirement→case→traceability closure、DAG 節點與 PG group union；不直接相信 `AMBP/r1/*.md` 的「CLOSED」文字。
3. 重新計算 `AMBP/bundle/bundle.json` 每個 member SHA-256、`content_digest`、`bundle_digest`，並檢查實際 bundle 成員。
4. 以 `Select-String` / regex 反向抽查藍圖的 15 HG、60 PG、60 legacy Q、20 CR、305 historical tool rows、T01–T24 與 N0/N7 具名工具是否被 AMBP 真實投影。
5. 抽讀實作報告所引用證據，確認「implemented」「六 Oracle」「15 HG」「60 PG」「isolated reviewer」等宣稱是否有對應實作/證據，而不是只看 `AMBP/r1/ACCEPTANCE-REPORT.md`。
6. 重跑唯讀 structural verifier：`python -B scripts\verify_ambp.py --root .`。

### 1.3 Source hash / line verification

本機重算結果與 `AMBP/r1/SOURCE-REVERSE-AUDIT.md:7-9`、`evidence/source/source-inventory.json` 一致：

| Source | SHA-256 | Lines | Bytes |
|---|---|---:|---:|
| `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` | `12b36b20704e65eb7b1e1871e5c1a75c6723cd92fc8fed42c84ef85af4774e00` | 1,849 | 163,711 |
| `source/APGGE × AES_討論.md` | `ba9408359825954690cc0a637a79bce734cb09ece60138634a3b543e3299bd71` | 7,771 | 386,567 |
| `source/CNPGP_PGF & AVD_重構升級_討論-1.md` | `f726ee473565b0de230094754bf2047472dc1fb5030faf7cfe789d4e38ea802d` | 10,433 | 459,045 |

`AMBP/sources.json:75-99` 的 attachments bytes/SHA-256 與上述三檔相符；`AMBP/r1/SOURCE-REVERSE-AUDIT.md:11-13` 所稱 hash/line/bytes 綁定成立。三份來源未被本 lane 修改。

### 1.4 Fresh structural verification

本次實際重跑：

```text
python -B scripts\verify_ambp.py --root .
{"verdict": "STRUCTURAL_PASS_ONLY", "checks_total": 1154, "checks_passed": 1154,
 "errors": [], "can_accept_mission": false}
```

獨立 Python 盤點結果：

- `16` intents、`35` requirements、`122` unique baseline cases、`15` Hard Gates、`26` WP rows（WP00–WP23 + WP08a/WP13a）、`60` PG、`60` legacy Q、`20` CR、`50` curated tool rows、`305` historical tool rows、`18` workflow rows、`8` RACI roles、`6` Oracles。
- 122 cases 無重複；35 requirements 全部有 ≥1 case；16 intents 全部被 ≥1 requirement 引用；15 HG 與 26 WP 全部有 case；`traceability-matrix.tsv` 122 rows 與 cases 的 requirement/case 對完全一致；PG case union 恰為 PG01–PG60。
- `AMBP/bundle/bundle.json:52-82` 的 6 個 declared member SHA-256 全部相符；`content_digest`（`AMBP/bundle/bundle.json:85`）與 `bundle_digest`（`:86`）重算相符。
- `AMBP/r1/DESTRUCTIVE-GAP-TESTS.json` 的 42 個突變全部被拒、`unexpected_pass=[]`、`reason_mismatch=[]`；此證據支持「結構破壞性測試」通過，但不覆蓋下列語義缺口。

> Snapshot caveat：審查期間工作樹出現其他 lane 對 `src/`、`dist/`、`evidence/implementation/` 的並行修改；`AMBP/`、`source/`、`docs/`、`HANDOFF.md`、`RELEASE-v0.1.0.md`、`CLOSEOUT.md` 在本 lane 完成時仍為 canonical 未修改狀態。本報告 finding 以讀取到的 canonical 內容為準。

---

## 2. Findings

### F-A6-01 — HIGH — AMBP r1 與已發佈產品狀態不一致，canonical AMBP 仍宣稱 game product NOT_RUN / 未授權公開發佈

**Fact / evidence**

- `AMBP/MASTER-BLUEPRINT.md:7`：
  > 「本 AMBP 是施工藍圖與契約，不是遊戲產品已驗收或已公開發佈的宣告。」
- `AMBP/MASTER-BLUEPRINT.md:285`：
  > 「不可生成或冒充 AES Mission accepted、GPU 視覺 PASS、正式 host attestation 或遊戲產品 release。」
- `AMBP/r1/ACCEPTANCE-REPORT.md:11-14`：
  > 「Game product acceptance: `NOT_RUN`.」「Public game release: not authorized by this AMBP task.」
- `AMBP/r1/CONFLICTS-AND-BLOCKERS.md:31-32`：`H-10` A/B/C game builds and sealed holdout `NOT_RUN`；`H-11` package public game release `not authorized`。
- `AMBP/openspec/changes/build-apgge/specs/apgge/spec.md:6`：
  > 「Evidence boundary: all case states are pre-implementation `NOT_RUN`...」
- 相反地，`RELEASE-v0.1.0.md:5-8`：
  > 「Owner explicitly authorized ... promote APGGE 0.1.0 ... to MAIN_PRIMARY, merge/publish it on main...」
- `RELEASE-v0.1.0.md:13,18`：`Promotion state = MAIN_PRIMARY_RELEASED_V0_1_0`；GitHub Release `v0.1.0`。
- `CLOSEOUT.md:11-18`：聲稱已產出 full playable APGGE 0.1.0、三款 games、公開 publication。
- `docs/IMPLEMENTATION-REPORT.md:3-4`：`Promotion/release status: MAIN_PRIMARY_RELEASED_V0_1_0`。
- `CLOSEOUT.md:28` 甚至把 `AMBP/` 稱為「read-only design/history baseline; no pending product gate」，與 AMBP 自己的 15 HG / 未關閉 holds 不一致。

**Impact**

外部 AI/工程團隊讀到 canonical AMBP 會得到錯誤的 current-state：一份文件說遊戲不存在、驗收 `NOT_RUN`、release 未授權；另一份文件說已公開發佈且產品可玩。這會破壞「單一 current-state authority」、release claim reconciliation 與後續 CR/PlanRevision 的正確性。

**RCA / disposition**

- RCA：AMBP r1 在產品實作與 release 前編譯；後續 commit `8c139cf`、`6d70f45`、`c756473` 只更新產品、release/closeout 與 evidence，沒有同步 AMBP revision、status ledger 或 PlanRevision。
- 這不是「r1 當時全 NOT_RUN」本身的錯；r1 可作為 pre-implementation baseline。真缺口是 **release 後沒有新的 AMBP/current-status 文件**，且後續文件把 r1 當 current authority 引用。
- Disposition：保留 r1 bundle/digest 不動，建立 r2 或獨立 `RELEASE-STATUS` / CR 文件，記錄：Owner release authorization、release commit/tag、產品目前實際完成範圍、哪些 AMBP REQ/HG 仍未關閉。所有 `NOT_RUN` 與 release 狀態應以一個 machine-readable status ledger 對帳。

---

### F-A6-02 — HIGH — 產品以三個 Three.js 網頁遊戲取代 AMBP Benchmark B/C；`IMPLEMENTATION-REPORT` 把 scope substitution 寫成 REQ-009/022 已滿足

**Fact / evidence**

- AMBP 的 B/C 定義：
  - `AMBP/acceptance/requirements.tsv:10`：
    > 「REQ-APGGE-009 ... Godot is an independent legacy profile only for authorized Windforge preservation...」
  - `AMBP/acceptance/work-packages.tsv:22`：WP18 `preserve gameplay on Godot, reject legacy visual baseline`。
  - `AMBP/blueprint/01-intent-outcomes.md:33`：
    > 「Benchmark B — Windforge Remake：在授權與原版快照下，保留既有 Godot 玩法、存檔、探索／採集／工坊／Boss／撤返...」
  - `AMBP/blueprint/01-intent-outcomes.md:34`：
    > 「Benchmark C — Sealed Unseen Original：在能力與配方凍結後才由獨立管理人揭題的未見原創遊戲...」
  - `AMBP/acceptance/requirements.tsv:23`：
    > 「REQ-APGGE-022 ... original industrial demo, authorized Windforge art remake, and sealed unseen original game revealed after freeze; cross-game reuse requires at least two real consumers.」
- 實際交付：
  - `docs/IMPLEMENTATION-REPORT.md:14`：B 是 `windforge.html` / `Windforge: Ember Line`，genre 為 `Elevated third-person defense`，win condition 是收集 ore、pulse drones、survive 3 waves；這是新寫的 Three.js 防禦遊戲，不是原 Windforge Godot gameplay-preserving remake。
  - `docs/IMPLEMENTATION-REPORT.md:15`：C 是 `holdout.html` / `Signal Vault`，2.5D grid tactics；文件沒有提供 freeze-before-reveal 的獨立管理人/sealed holdout 證據。
  - `docs/IMPLEMENTATION-REPORT.md:57`：
    > 「REQ-009 distinct B profile | Windforge is a separate world/state/art/camera profile from A」
    此處把 REQ-009 的 Godot legacy preservation 降格成「distinct B profile」。
  - `docs/IMPLEMENTATION-REPORT.md:70`：
    > 「REQ-022 A/B/C benchmarks | Three separate games, cameras, genres and art directions」
  - `docs/IMPLEMENTATION-REPORT.md:82`：
    > 「REQ-034 full-scope non-shrinking | All three game benchmarks and both web/source packages delivered」
  - `README.md:32-37` 將三個遊戲直接標成 Benchmark B/C；`README.md:99-102` 又承認 legacy Godot profile 沒有被使用，改以三個 Three.js worlds 實作。
  - `evidence/implementation/review/reviewer-report.md:48-50`：
    > 「Godot legacy profile is not exercised... The AMBP's separate Godot legacy note is not implemented as a Godot project in this build.」
  - `HANDOFF.md:70-72` 將「optional Godot legacy profile」列為 follow-up；`RELEASE-v0.1.0.md:48-49` 明示未執行 Godot legacy runtime。

**Impact**

這是 REQ-009、REQ-022、WP18、WP19/WP20 與 Benchmark B/C 的 scope substitution，不是文件小瑕疵。即使產品可玩且 Owner 已授權 reference release，也不能同時宣稱它是 AMBP 定義的 full-scope A/B/C benchmark acceptance。`docs/IMPLEMENTATION-REPORT.md:82` 的「All three game benchmarks」屬 overclaim。

**RCA / disposition**

- RCA：實作期為在單一 Web build 中完成三個可玩展示，採三個 Three.js worlds；沒有為 B 建 Godot legacy project，也沒有為 C 建 freeze-after-reveal 的 sealed holdout 流程；文件為了對應 35 requirements，將 B/C 重標成「distinct profiles」。
- Disposition：
  1. 在 release/implementation report 明確標註 B/C 為 **reference variants**，不是 AMBP Benchmark B/C；REQ-009、REQ-022、WP18、WP19、WP20 狀態保持 `NOT_RUN`/partial，直到真正完成。
  2. 若 Owner 要改變 B/C scope，建立 explicit CR/PlanRevision，記錄原 REQ-009/022 的 supersede/reject，不可靜默把 mandatory 寫成 optional。
  3. 不要再用「All three game benchmarks」或「full-scope non-shrinking」描述目前產品；若只是 reference release，應分開標 `REFERENCE_PRODUCT_RELEASED` 與 `AMBP_FULL_SCOPE_ACCEPTANCE`。

---

### F-A6-03 — BLOCKER — 60 PG catalog 是數字特徵向量生成器，不是 60 項程序化圖形能力；與 AMBP REQ-012 / AC-PG 的 anti-proxy 要求直接衝突

**Fact / evidence**

- `src/engine/recipes.ts:4-6`：
  > 「Every capability PG01..PG60 ... is a pure, deterministic, DOM-free and Three.js-free recipe: `compute(seed)` returns a finite numeric feature vector that reflects the capability's domain...」
- `src/engine/recipes.ts:33`：`compute(seed: number): number[]`。
- 具體例子：
  - `src/engine/recipes.ts:187-204`（PG01 Parametric Primitive Modeling）只回傳 width/height/depth/radialSegments/ringSegments/vertexCount/surfaceArea/volume 等數字，沒有建立任何 mesh/geometry。
  - `src/engine/recipes.ts:1364-1384`（PG58 Runtime Visual Capture）描述為「Models Playwright capture viewport...」，但實作只回傳預估 width/height/frames/captureMs/totalMB 等數字，沒有執行 capture。
  - `src/engine/recipes.ts:1406-1424`（PG60 GPU Performance Profiling）用 RNG 取樣 drawCalls/triangles/fps/gpuMemMB 等數字，沒有讀取 GPU/CDP/Spector 實測資料。
- 唯一 consumer 是選單與單元測試：
  - `src/main-menu.ts:2` 只 import `CATALOG_HASH, RECIPE_CATALOG`；`:46-47` 只顯示數量與 catalog hash；`:90` 只暴露 `recipes` 數量與 hash。
  - `tests/unit/recipes.test.ts:27-36` 只驗證 deterministic hash、非空、finite number 與 `compute(42)` 相等；沒有驗證幾何、材質、捕獲、profile、場景 consumption。
  - `src/games/*` 沒有任何 `RECIPE_CATALOG` / `evaluateRecipe` consumer；`recipes.ts` 沒有被遊戲世界使用。
- AMBP 要求：
  - `AMBP/acceptance/requirements.tsv:13` REQ-012：
    > 「All 60 PG capabilities are mapped; JIT marks required/not-applicable/deferred with justification before oracle freeze; no silently dropped or vacuous capability is allowed.」
  - `AMBP/acceptance/cases.tsv:78-83` 六個 `AC-PG-*`：
    > 「Every ... capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails.」
  - `AMBP/MASTER-BLUEPRINT.md:177-180` 明確把「顏色數、檔案存在、報告 OK、HUD 字串存在代替真美術」列為 `Oracle Semantic Mismatch` / `Proxy Metric Substitution` 根因。
  - `AMBP/acceptance/pg-capabilities.tsv:2-61` 所有 PG rows state 仍為 `NOT_RUN`。
- 相反宣稱：
  - `docs/IMPLEMENTATION-REPORT.md:29-30,60` 稱 `recipes.ts` 是 executable PG01–PG60 catalog，並稱「All PG01–PG60 are executable `compute(seed)` recipes」。
  - `README.md:51-53` 稱「every PG01–PG60 capability ... real deterministic `compute(seed)` function ... not a label or placeholder」。
  - `RELEASE-v0.1.0.md:35` 稱「60 executable PG01–PG60 procedural recipes」。
  - `docs/releases/v0.1.0.md:16` 同樣稱「60 executable PG recipes」。

**Impact**

這正是 AMBP 要禁止的 proxy substitution：60 個 RNG/公式數字向量可以在沒有任何 PG 能力實作、沒有任何 runtime asset consumption 的情況下全部通過現有 unit test。它不能證明 REQ-012、六個 AC-PG、HG05/HG08 或「60 項能力」被完成；將它宣稱為 60 項能力會讓下游/外部團隊誤判 APGGE 的能力成熟度。現有 mutation suite（M12/M17 等）只檢查 PG ID/group case 是否存在，不能偵測「有 ID 但沒有真實 capability」的語義替身。

**RCA / disposition**

- RCA：為快速完成「60/60」表面覆蓋，實作把 PG 投影成純數字 feature vector；單元測試以「非空、finite、deterministic」作等價 oracle，沒有 requirement→capability→artifact→runtime consumption 檢查；報告再以 recipe 數量代替能力實作。
- Disposition（fail-closed）：
  1. 將 60 PG 的目前狀態維持 `NOT_RUN`；在報告/README 移除「60 executable PG capabilities/recipes」的完成宣稱，改為「60-row numeric metadata catalog; no capability consumption」。
  2. 若要實作 PG01–PG60，逐一建立真正的 adapter/recipe（mesh、material/PBR maps、lighting、animation、capture、profiler 等）並綁定實際 scene/runtime raw evidence；不可接受的項目要在 freeze 前由 Owner/AES 明確 N/A/deferred。
  3. 新增 negative mutation：把任一 PG recipe 改成只回傳有限數字（不產生 runtime artifact）時，`AC-PG-*` 必須 fail；現行 verifier 也應檢查 PG consumption receipt，而不是只檢查 ID 集合。

---

### F-A6-04 — HIGH — 六 Oracle / 15 HG / isolated reviewer 的實作宣稱超過實際證據

**Fact / evidence**

- AMBP 定義：
  - `AMBP/acceptance/oracles.tsv:4-7`：O3 Semantic = blind labels + independent reviewer；O4 Visual = Art Direction blind paired review；O5 Temporal = trace/video/audio/event logs；O6 Performance = browser/GPU/profile metrics。
  - `AMBP/acceptance/requirements.tsv:18` REQ-017：maker/reviewer context isolation、盲測/swap/A-A/severe-defect recall 校準。
  - `AMBP/acceptance/requirements.tsv:20` REQ-019：Owner-aligned target hardware/browser/renderer、p50/p95/p99、software 不得冒充 GPU。
  - `AMBP/acceptance/hard-gates.tsv:9-14`：HG08 semantic/independent review、HG09 multi-view/journey/video、HG10 calibrated blind paired review、HG11 audio/motion sync、HG12 target GPU、HG13 regression。
- 實作報告宣稱：
  - `docs/IMPLEMENTATION-REPORT.md:63`：
    > 「REQ-015 six Oracles / 15 HG | Structural build, functional unit/E2E, semantic visual metrics, performance metrics, integrity hashes implemented; formal host acceptance not claimed」
  - `docs/IMPLEMENTATION-REPORT.md:65`：
    > 「REQ-017 isolated reviewer | QA script runs in real browser independent of author state; review artifact under `evidence/implementation/review/`」
- 實際 evidence 自認：
  - `evidence/implementation/review/reviewer-report.md:3-5`：
    > 「Reviewer: Main-compiled internal review after a QA1 lane was interrupted before producing output. This is not an external independent reviewer...」
  - `evidence/implementation/review/reviewer-report.md:61-64`：
    > 「Visual metrics are proxy checks. Palette/luminance/edge-energy analysis catches blank/flat frames only; it is not a semantic blind-recognition or art-direction judge.」
  - `evidence/implementation/review/reviewer-report.md:57-60`：SwiftShader 單 digit FPS；target-GPU 60 FPS 未量測。
  - `evidence/implementation/review/reviewer-report.md:44-47`：no external human preference study、no J5 signature、no formal AES Mission receipt。
  - `AMBP/r1/ACCEPTANCE-REPORT.md:11-13`：game product acceptance `NOT_RUN`；AES formal Mission acceptance `NOT_RUN`。
  - `evidence/loop/verify-raw.json:2-5`：`STRUCTURAL_PASS_ONLY`、`can_accept_mission=false`、`host_authenticity_verified=false`。

**Impact**

報告把「programmatic visual metrics + internal review + software browser smoke」寫成六 Oracle / 15 HG「implemented」，但 AMBP 的 semantic、visual、temporal、performance、formal accept 五類證據並沒有完成。這會讓後續團隊誤以為 HG08–HG12/HG15 已可通過，違反 AMBP 的 non-compensatory gate 與 claim boundary。

**RCA / disposition**

- RCA：implementation report 以「implemented slice」為標題，但表格文字沒有維持 slice/partial 限定；把 browser independence 誤當 maker/reviewer context isolation；把 proxy visual metrics 誤當 semantic/visual Oracle。
- Disposition：將 REQ-015/017/019 的映射改為 `PARTIAL / proxy-only / NOT_RUN`，逐項列出已做（build/unit/E2E/screenshot metrics）與未做（blind semantic、calibrated independent reviewer、multi-view/video/audio trace、target GPU、Mission receipt）。不要在報告中使用「six Oracles / 15 HG implemented」這種完成語氣。

---

### F-A6-05 — HIGH — 公開發佈與 AMBP release contract / HG07 / HG15 不一致；license、SBOM、Mission receipt 仍為 open

**Fact / evidence**

- AMBP release contract：
  - `AMBP/acceptance/contracts.tsv:11`：
    > 「release_contract | Owner release approval + accepted Mission + verified rights + SBOM + clean install + rollback; no public release by default.」
  - `AMBP/acceptance/requirements.tsv:24` REQ-023：every used dependency/asset/model verified rights/attribution/distribution；SBOM/asset manifest exact-set；unknown rights quarantined。
  - `AMBP/acceptance/hard-gates.tsv:8` HG07：rights/SBOM exact set；`:16` HG15：authentic AES full-scope FSAR/trusted runner/same-digest binding/Owner authority/Mission receipt。
  - `AMBP/r1/CONFLICTS-AND-BLOCKERS.md:25`：`H-04 Rights/licensing/SBOM | NOT_RUN`；`:24` H-03 no Mission receipt。
- 產品狀態：
  - `LICENSE-PENDING.md:3-15`：
    > 「No open-source license has been assumed for APGGE code, assets or recipes in this AMBP delivery. The Owner has not made a licensing decision here.」
    > 「Before implementing or distributing a game, resolve the license decision in WP00/WP03/WP23...」
  - `CLOSEOUT.md:34`：`License | LICENSE-PENDING.md | Owner decision still open`；`:78-79` 列為 follow-up。
  - `RELEASE-v0.1.0.md:5-8`：Owner 已授權公開發佈；`:46-49` 只 disclaim J5/host attestation、physical GPU、external providers、Godot，未處理 license/SBOM/Mission。
  - `docs/releases/v0.1.0.md:43-50` 把 license selection、GPU、Godot、provider qualification、external J5 都列為「Known follow-up items (not release blockers)」。
  - `CLOSEOUT.md:88` 稱這些 follow-up「do not block local use or public repository publication; they are explicitly excluded from the claimed product evidence」。

**Impact**

Owner 有權做 product/version release 決定；本 finding 不是否認 Owner authority，而是指出 **AMBP 的 release_contract/HG07/HG15 與 release notes 的「not release blockers」互相矛盾**，且沒有記錄對應 CR/waiver。公開 release 的 claim boundary 必須區分 `Owner-authorized reference product publication` 與 `AMBP formal acceptance / verified-rights release`；否則外部讀者會把兩者混為一談。

**RCA / disposition**

- RCA：Owner 在後續 session 授權發佈產品；release notes 把 AMBP formal gates 重新分類為「follow-ups」以完成產品發布，但沒有同步 AMBP `release_contract` 或建立 CR。
- Disposition：補一份 release CR/waiver，明確記錄 Owner 授權的 artifact/target/visibility、哪些 mandatory gates 被延後、風險接受者；或把 public release claim 降級為 `REFERENCE_RELEASE_NOT_FORMAL_ACCEPTANCE`，直到 rights/SBOM、target GPU、Mission receipt 完成。不可在沒有 CR 下將 HG07/HG15 永久標成 optional。

---

### F-A6-06 — HIGH — 來源反向可追溯性不完整：`discovery.json` refs 全空、turns 無 locator、intents 使用未掛載 alias，且 conflict ledger 漏記 DeepSeek 角色衝突

**Fact / evidence**

- `AMBP/bundle/discovery.json:10,17,24,...` 全部 12 個 item 的 `"refs": []`；沒有 exact source file/line/hash locator。
- `AMBP/sources.json:9-73` 的 10 個 turns 只有 `id/role/speaker/text`，沒有 `refs` 或 line locator；attachments（`:75-99`）只有檔級 bytes/SHA-256，沒有與每個 turn/decision 綁定。
- `AMBP/acceptance/intents.tsv:2-17` 的 `source_refs` 使用 `N1`、`N2`、`N3`、`N4`、`N5`、`N6`、`R1/R2`、`W12-W14` 等 alias 與章節級引用，例如：
  - I01 `U; N0 §1/§9; N1; N7`
  - I06 `N0 §6/§10/§16; N4 §5; N5/N6; R2`
  - I09 `N0 §9/§12; N4 App C; N2`
  - I15 `U; N4 §5.7; N6 §4; W12-W14`
- 本次實際掛載的 `source/` 只有藍圖、討論、PGF/AVD 三份；N1–N6/R1/R2/W 不在 `source/`。它們可以視為藍圖內繼承的歷史來源，但 `intents.tsv` 沒有標明「經 blueprint Appendix D 繼承」與對應 blueprint 行號。
- `AMBP/r1/SOURCE-REVERSE-AUDIT.md:7-13` 只有三個檔級 SHA/line/bytes；`:19-30` 把 intent/requirement/HG/WP/PG/Q/CR/toolchain/workflow/Oracle/RACI 全部標 `CLOSED`；`:32-34` 又承認只是 structural reverse closure。
- AMBP 自己要求 `AMBP/acceptance/requirements.tsv:34`：
  > 「REQ-APGGE-033 Reverse source audit maps every Owner intent/decision to requirements/cases and records locale, SHA-256, conflicts, rejected proposals and unresolved external claims.」
- Conflict ledger 漏記一個真實來源衝突：
  - `source/CNPGP_PGF & AVD_重構升級_討論-1.md:10380`：
    > 「是否採用 DeepSeek Flash 統一施工及監督？ | 採納」
  - `source/APGGE × AES_討論.md:6205`：
    > 「DeepSeek 承擔全部 Agent 角色 | 延續前輪最新 APGGE 裁決：Codex 施工、DeepSeek 視覺監督」
  - `AMBP/sources.json:53-61` 的 `C-01` 只記 MiMo-Pro / 雙 Runtime，未記錄 N7 的 DeepSeek 統一施工/監督與 N0 裁決的衝突。

**Impact**

AMBP 的 source reverse 只做到「檔級 hash + 合成 requirement 表」，沒有做到 REQ-033 要求的每個 intent/decision 的 exact file+line+hash 反查。`discovery.json` 的 `refs: []` 尤其明顯：它讓 compiler bundle 看起來有 discovery，但實質沒有來源 locator。下游 AI 無法從 AMBP 直接追溯某個 requirement/case 到原始 Owner 語句，也無法獨立驗證 N1–N6 的 alias 對應。

**RCA / disposition**

- RCA：編譯時以檔級 SHA 與 `intents.tsv` 的章節 alias 代替逐條 locator；`sources.json`/`discovery.json` schema 沒有強制 refs 非空；verifier 只檢查 source file hash 與 ID 集合，沒有檢查 refs 內容。
- Disposition：
  1. 將 `discovery.json` 每個 item 的 `refs` 填成 `source/<file>#Lx-Ly` + SHA-256（或明確標 `inherited_from: source/藍圖.md#L1397-L1412`），並把 N1–N6 的 alias 映射表放進 AMBP。
  2. 將藍圖 Appendix D 的 exact lines（`source/...藍圖.md:1397-1412`）投影到 `intents.tsv` 的 `source_refs`，不要只留 alias。
  3. 在 conflict ledger 補 `DeepSeek 統一施工/監督` vs `Codex 施工 + DeepSeek 視覺監督` 的 supersedes 記錄。
  4. 新增 verifier 檢查：任何 `refs: []`、未掛載 alias、或 conflict 無 source locator 都 fail。

---

### F-A6-07 — HIGH — 工具/技術/選型/開源項目覆蓋不完整：多個 N0/N7 具名候選在 AMBP 中零出現

**Fact / evidence**

- AMBP 工具表只有：
  - `AMBP/acceptance/toolchain-coverage.tsv:1-51`（50 curated rows）
  - `AMBP/acceptance/historical-tool-index.tsv:1-306`（305 historical rows，來自藍圖 Appendix C）
- 實際以 `Select-String` / Python 對 `AMBP/**` 搜尋，以下 N0/N7 具名工具/方案在 AMBP 中出現次數為 0：
  - `Effigy`、`Spiffy Asset Studio`、`AssetFurnace`、`Dream Loop`、`Optuna`、`pymoo`、`threejs-generator`、`Procedural Texture Lab`、`Poly Haven`、`Godot GUT`。
- 來源證據：
  - `source/APGGE × AES_討論.md:6079-6084` 列出 Kiln、threejs-generator、GeoMeshy；`:6098` drusniel；`:6129-6132` PerceptualSimilarity、Optuna、pymoo、DINOv2/OpenCLIP；`:3160-3164` Procedural Texture Lab。
  - `source/CNPGP_PGF & AVD_重構升級_討論-1.md:609` Dream Loop；`:635-645` AssetFurnace；`:668-695` Dream Loop 建議重用；`:1933-1934` Poly Haven；`:1955-1976` Effigy；`:2018-2037` Spiffy Asset Studio；`:2092-2097` AssetFurnace；`:2805-2815` Poly Haven、ambientCG、Dream Loop、Spiffy、Effigy、AssetFurnace。
- AMBP 自己要求 `AMBP/acceptance/requirements.tsv:32`：
  > 「REQ-APGGE-031 All tools, technologies, selections, workflows and open-source projects are named with owner, disposition, trigger, qualification evidence, fallback and anti-degradation rule.」
- `AMBP/r1/SOURCE-REVERSE-AUDIT.md:26-27` 只說 historical 305 / curated 50 `CLOSED`，但沒有覆蓋上述 N0/N7 新增候選。

**Impact**

這使 AMBP 對「全部工具/技術/選型/開源項目」的覆蓋宣稱不成立：至少十個來源具名方案沒有 owner/disposition/trigger/fallback/anti-degradation，也沒有「已 superseded / rejected / reference-only」的明確排除記錄。雖然其中許多可合理地列為 DEFER/REFERENCE/Hybrid-only，但「沒有列」不等於「已裁決」。

**RCA / disposition**

- RCA：`toolchain-coverage.tsv` 主要由藍圖 §4.3 的 50 個主路/條件項建立；`historical-tool-index.tsv` 只抽取藍圖 Appendix C（N4 305 rows），未把 N0 最新 §2.5 與 N7 Reuse-First/Dream Loop/asset factory 候選合併進 source→AMBP crosswalk。
- Disposition：新增「source→AMBP tool crosswalk」或補充 rows；對每個上述工具至少給出 disposition（ADOPT/CANDIDATE/DEFER/REFERENCE/REJECT/SUPERSEDED）、owner、trigger、qualification evidence、fallback、anti-degradation、source locator。若已被 Greenware/Blender/Material Maker 取代，也要明記 supersedes/reject，不可靜默省略。

---

### F-A6-08 — HIGH — `AC-T01`–`AC-T24` 被壓成通用 fail-closed 模板；藍圖的具體 adversarial fixtures 與多重 gate 映射遺失

**Fact / evidence**

- 藍圖 `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:474-497` 對 T01–T24 給出具體 fixture，例如：
  - `:474` T01：`missing intent + withdrawn mechanic still present → FAIL`
  - `:486` T13：`self-updated Golden, lowered oracle after patch, leaked holdout`；gate `10/13/14`
  - `:488` T15：`baseline wrong oracle, unrelated patch, empty exact set, duplicate ref`；gate `13/14`
  - `:489` T16：`actual red→green; candidate regress another feature; rollback/crash before/after commit`；gate `13/14`
  - `:497` T24：`same requirement across A/B/C, actual two consumers, no project special case`；gate `01/05/13`
- AMBP machine-readable cases：
  - `AMBP/acceptance/cases.tsv:87-110` 的 AC-T01–AC-T24 全部是同一句模板：
    > 「Regression negative Txx fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.」
  - 例：`:99` AC-T13 gate 只有 `HG13`（不是藍圖的 `10/13/14`）；`:101` AC-T15 只有 `HG13`（不是 `13/14`）；`:102` AC-T16 只有 `HG13`（不是 `13/14`）；`:110` AC-T24 只有 `HG13`（不是 `01/05/13`）。
  - `AMBP/openspec/changes/build-apgge/specs/apgge/spec.md:415-438` 與 `AMBP/bundle/packs/04-implementation-verification.md:121-144` 也重複相同通用模板。
- 只有 `AMBP/blueprint/04-implementation-verification.md:63-86` 保留了 T01–T24 的中文 fixture 摘要；但真正被 machine table/OpenSpec/bundle 消費的 `cases.tsv` 沒有。
- `AMBP/r1/SELF-CHECK-REPORT.md:15-17` 稱 122 unique baseline cases；`AMBP/r1/DESTRUCTIVE-GAP-TESTS.json` 的 M15 只檢查 `AC-T24` 是否存在，不檢查 fixture 語義或 gate 集合。

**Impact**

「122 exact baseline cases」中最重要的 adversarial T01–T24 被降成 24 個同質模板，且 gate 映射被縮減。下游 builder 可以只實作「任何 negative test 非零退出」就滿足文字，而漏掉藍圖要求的 self-updated Golden、holdout leak、stale lease、forged signature、cross-benchmark same requirement 等具體攻擊面。這會削弱 HG08/HG10/HG13/HG14/HG15 的破壞性驗收。

**RCA / disposition**

- RCA：`scripts/build_ambp_artifacts.py` 對 AC-T 使用通用 template，沒有把藍圖 T table 的 fixture 文字與 gate list 寫入 `cases.tsv`；validator 只驗證 case ID 存在。
- Disposition：重新產生 `cases.tsv`、OpenSpec、bundle pack04 的 AC-T01–T24，逐條保留 fixture 描述與全部 listed gates；新增 mutation 測試，若 fixture 文字被模板化或 gate 集合被縮減，驗證器必須 fail。`AC-HG-*` 與 `AC-WP*` 也應保留具體 acceptance criterion，而不是只寫「passes exact raw evidence」。

---

### F-A6-09 — MEDIUM — Bundle 契約漂移：`discovery.json` 使實際 bundle 成為 7 檔，與 Blueprint Compiler 6 檔 exact-member 契約不一致；0.5.0 executable runtime 未驗證（H-02）

**Fact / evidence**

- `AMBP/README.md:24-31`：
  > 「... skill prose mentions six files while the actual 0.5.0 compiler emits a seventh declared `discovery.json`; this observed contract drift is recorded...」
- `AMBP/r1/DRIFT-AND-COVERAGE-AUDIT.md:22-26`：
  > 「Blueprint Compiler: `0.5.0` skill/contract is mounted; no 0.5.0 executable runtime is present. Compilation used local `pa-ases 0.1.0`... actual runtime also emits a declared `discovery.json` member (7 files incl `bundle.json`) while skill prose says six files.」
- `AMBP/r1/CONFLICTS-AND-BLOCKERS.md:23`：`H-02` Blueprint Compiler 0.5.0 executable skill-only; runtime 0.1.0 used。
- `AMBP/bundle/bundle.json:52-82` 宣告 6 個 files（4 PACK + `dag.tsv` + `discovery.json`）；實際 `AMBP/bundle/` 有 7 個頂層項目（再加 `bundle.json`）。
- `task-list.tsv:11` 仍寫 `exact 6 files`；與實際 7 檔不一致。
- 本次重算 bundle digest 與所有 member SHA-256 均正確，但這只證明「7 檔版本的 self-consistency」，不證明「符合 0.5.0 six-file importer」。

**Impact**

若外部接收端按 Blueprint Compiler skill 的 exact-member 契約驗證（bundle directory 只能有 `bundle.json` + 4 PACK + `dag.tsv`，多檔即 `UNEXPECTED_MEMBER`），本 bundle 會被拒絕。AMBP 已如實記錄漂移（因此不是隱藏），但仍不能宣稱已完成 0.5.0 executable compile。

**RCA / disposition**

- RCA：使用本地 `pa-ases 0.1.0` runtime 產生 `discovery.json`，為避免手改 digest 而保留；沒有安裝/執行真正 0.5.0 runtime。
- Disposition：在 WP00 取得/執行真正 0.5.0 runtime，按實際 schema 重編；若 0.5.0 也要求 6 檔，將 `discovery.json` 移到 bundle 外的 companion artifact 並重算 digest；在此之前維持 H-02，不要把 `compiled under 0.5.0` 寫成已完成事實。

---

### F-A6-10 — LOW — 文件計數與依賴表示有局部漂移（17 vs 18 workflows、24 incl splits vs 26 rows、6 vs 7 bundle files、WP shorthand dependencies）

**Fact / evidence**

- `AMBP/MASTER-BLUEPRINT.md:171` 說「17 條工作流」，但 `AMBP/acceptance/workflow-capabilities.tsv:1-19` 實際有 18 個 data rows（WF-01–WF-18，包含 WF-18 CI/protected check）。
- `AMBP/MASTER-BLUEPRINT.md:16-17` 說「24 個 WP（含 WP08a、WP13a 拆分）」；實際 `AMBP/acceptance/work-packages.tsv:1-27` 有 26 個 data rows（24 numbered + 2 splits），`AMBP/r1/DRIFT-AND-COVERAGE-AUDIT.md:42` 也寫 26。
- `README.md:87` 只寫「24 WPs」，未標 +2 splits。
- `AMBP/acceptance/work-packages.tsv` 的 `source_depends_on` 使用 `U`、`00`、`00,02`、`17–20` 等 shorthand（`:2-26`）；bundle DAG 已展開為 `WPxx`（`AMBP/bundle/dag.tsv:2-27`），所以 bundle 無 dangling，但 acceptance table 本身不適合直接 machine-join。
- `task-list.tsv:11` 的 `exact 6 files` 與實際 7 檔不一致（見 F-A6-09）。

**Impact**

屬低嚴重度文字/表格一致性問題，不會直接破壞 runtime，但會造成外部工具或 LLM 對 count 與 member 數的誤讀；亦可能讓 future script 以 `work-packages.tsv` 直接算 DAG 時產生 dangling。

**RCA / disposition**

- RCA：narrative counts 手寫，未從 canonical TSV/bundle 自動生成；`source_depends_on` 保留來源簡寫而沒有另加 normalized 欄位。
- Disposition：由 canonical tables 生成 count 文字；統一寫「24 numbered WP + WP08a/WP13a = 26 rows」「18 workflows」「6 declared bundle members + bundle.json = 7 total（目前 H-02 drift）」；在 `work-packages.tsv` 增加 normalized `depends_on` 或明確註明該欄只為 source shorthand。

---

## 3. 真缺口 vs 可接受文件邊界 / 非阻塞 follow-up

### 3.1 真缺口（需修正或需正式 CR/waiver）

| ID | 真缺口 | 為何不是單純文件邊界 |
|---|---|---|
| F-A6-01 | AMBP canonical 與已發佈產品狀態矛盾 | 同一 repo 同時宣稱 product NOT_RUN/未授權與已公開發佈，沒有 current status ledger。 |
| F-A6-02 | B/C benchmark 被 Three.js reference games 取代 | REQ-009/022、WP18/19/20 的 mandatory scope 被降格，沒有 CR；報告卻宣稱 full-scope。 |
| F-A6-03 | 60 PG 是數字 proxy，不是 capability | 直接違反 REQ-012 / AC-PG / anti-proxy；現有 unit test 無法識別。 |
| F-A6-04 | 六 Oracle/15 HG/independent reviewer 宣稱超出證據 | AMBP gates 未執行；reviewer 自認 internal、visual metrics 自認 proxy。 |
| F-A6-05 | Public release 與 release_contract/HG07/HG15 不一致 | license pending、SBOM/Mission 未關閉，release notes 卻稱 not release blockers，無 CR。 |
| F-A6-06 | Source reverse refs 全空 / alias 無 locator / conflict 漏記 | REQ-033 要求 exact locale/SHA/conflict/rejected；目前只做檔級 hash。 |
| F-A6-07 | N0/N7 多個具名工具零覆蓋 | REQ-031 要求所有工具/選型具名且有 disposition/anti-degrade；無「已排除」記錄。 |
| F-A6-08 | AC-T01–T24 模板化且 gate 縮減 | 不是格式問題；adversarial fixture 語義遺失會讓驗收失真。 |

### 3.2 可接受文件邊界 / 非阻塞 follow-up（但不可冒充 PASS）

| 項目 | 為何可接受 | 邊界 |
|---|---|---|
| r1 全部 cases `NOT_RUN` | 作為 pre-implementation baseline 是正確的 fail-closed 狀態。 | 不能當成 release 後 current status；需 r2/status ledger。 |
| 三份來源只有檔案級 SHA/line，未逐句 semantic audit | 藍圖本身 `:1833` 也承認 formal CKRS semantic alignment 未完成，CR13/18 已記錄。 | 不可宣稱 formal source closure；intent/decision 仍需 exact locator。 |
| CR14 歷史底層文件（N1–N6 等）未掛載 | 已明確列在 `risk-register.tsv:15`，可視為 inherited historical sources。 | 不可把 alias 當成直接已掛載來源；需引用藍圖 Appendix D 行號。 |
| 305 historical rows 中 265 個無 URL | 這些多為標準/平台/歷史名稱，且有 `source_locator`（N4 L…）。 | 若要對外採購/資格化，仍需補實際 URL/license。 |
| 29 個 historical row 名稱為 `github.com` | `url` 欄有具體 repo URL（例 HIST-014 `htgodogen`、HIST-029 `godotengine/godot`）。 | 顯示名稱不理想；應以 repo 名稱正規化，但不構成未命名工具。 |
| SwiftShader / 無 physical GPU、無外部 provider qualification | `RELEASE-v0.1.0.md:46-49`、`reviewer-report.md:51-64` 已如實揭露，沒有冒充 GPU/J5。 | 不能關閉 HG12/HG15；只能作 reference product claim boundary。 |
| 7th `discovery.json` drift | 已在 `AMBP/README.md:28-31`、`r1/DRIFT...:22-26`、`H-02` 明示，非隱藏。 | 只可標 HOLD；不可宣稱 strict 0.5.0 executable 已完成。 |
| `IMPLEMENTATION-REPORT` 標題寫 `implemented slice` | 若維持 slice 限定，可作 local reference evidence。 | 表格內「six Oracles / 15 HG」「all three benchmarks」「60 PG」已超出 slice，需改寫。 |

---

## 4. 覆蓋結論（16 intents / 35 requirements / 15 HG / 24 WP+2 / 60 PG / 60 Q / 20 CR / toolchain / workflow / Owner / RACI）

| Dimension | Independent count / mapping | 結論 |
|---|---|---|
| Owner intents | 16/16 rows；全部被 ≥1 requirement 引用；`intents.tsv:2-17` | **結構覆蓋 PASS**；**來源 locator PARTIAL/FAIL**（F-A6-06：alias/章節級，未對到 exact source line/hash）。 |
| Requirements | 35/35 rows；全部有 ≥1 case；所有 intent/gate/WP reference valid；`requirements.tsv:2-36` | **結構覆蓋 PASS**；所有 state 仍 `NOT_RUN`（r1 baseline 可接受，release 後未同步，F-A6-01）。 |
| Hard Gates | 15/15 exact IDs/text，與藍圖 `:454-468` 對齊；全部有 AC-HG case | **結構覆蓋 PASS**；**執行 NOT_RUN**；implementation report 的「implemented」超額宣稱見 F-A6-04。 |
| Work Packages | 24 numbered + WP08a/WP13a = 26 rows；bundle DAG 26 nodes，root WP00，無 cycle/orphan/dangling | **結構覆蓋 PASS**；MASTER 的「24（含 splits）」與 README「24 WPs」措辭漂移見 F-A6-10；`work-packages.tsv` shorthand dependency 見同項。 |
| PG capabilities | 60/60 rows 與藍圖 `:908-967` exact；六組 AC-PG case union exact PG01–PG60 | **ID/映射 PASS**；**能力實作 FAIL/BLOCKER**（F-A6-03：numeric proxy；`pg-capabilities.tsv` 全 NOT_RUN）。 |
| Legacy Q | 60/60 rows 與藍圖 `:975-1034` exact；全部路由到 HG01–HG15；未沿用舊 PASS | **結構覆蓋 PASS**；全部仍是 requirement candidate / NOT_RUN。 |
| Risk register | 20/20 CR rows 與藍圖 `:718-737` 對齊；CR01–CR20 無重複 | **結構覆蓋 PASS**；所有 CR 仍未關閉；H-01..H-11 + 新 finding holds 見 §6。 |
| Curated toolchain | 50/50 rows；owner/state/trigger/evidence/rollback/anti_degrade 均非空 | **表內結構 PASS**；**來源完整覆蓋 FAIL**（F-A6-07：N0/N7 多個具名工具 0 rows）；state 多為 candidate/defer/not run，非 qualified。 |
| Historical tool index | 305/305 rows 與藍圖 Appendix C 對齊；305 個 ID 無重複 | **結構覆蓋 PASS**；265 無 URL 但有 source locator；29 個 generic `github.com` 名稱有 URL。 |
| Workflows | 18/18 rows（WF-01–WF-18），每列有 owner/evidence/fail_closed | **結構覆蓋 PASS**；MASTER 說 17 條見 F-A6-10；全部多數仍只是契約，不是已執行 receipt。 |
| Oracles | 6/6 rows O1–O6 | **結構覆蓋 PASS**；formal semantic/visual/temporal/performance/accept 未執行（F-A6-04）。 |
| Owner / RACI | 8/8 roles；Owner 唯一；Main 唯一 canonical writer；maker/reviewer/publisher/controller 分離 | **結構覆蓋 PASS**；無第二 scheduler/daemon/task store/mission state machine（見 §5）；實際 review 非 independent（F-A6-04）。 |

---

## 5. Placeholder / 未命名工具 / 降級 / 第二 scheduler / 來源遺漏 / 連結斷裂

### 5.1 Placeholder

- **否認有 literal unresolved placeholder marker**：掃描 `AMBP/**`（排除 mutation fixture）未發現 `TODO`/`TBD`/`FIXME`/`XXX`/`lorem ipsum` 等未完成標記；出現的 `placeholder` 都是 AMBP 的 anti-placeholder 政策文字（例 `AMBP/MASTER-BLUEPRINT.md:187,230`、`acceptance/requirements.tsv:17`）或 mutation test 注入結果（`AMBP/r1/DESTRUCTIVE-GAP-TESTS.json` M31）。
- **但存在語義 proxy**：F-A6-03 的 60 PG numeric catalog 不是 literal placeholder，但功能上是 capability proxy，不能因「沒有 TODO」就判定無 placeholder risk。

### 5.2 未命名工具

- Curated 50 rows 全部有 name/owner/state/guard/rollback，無空欄；historical 305 rows 全部有 name 與 source locator。
- 29 historical rows 的 `name` 是 `github.com`，但 `url` 欄有具體 repo URL（例如 `AMBP/acceptance/historical-tool-index.tsv:15` HIST-014 `https://github.com/htdt/godogen`；`:30` HIST-029 `https://github.com/godotengine/godot`）。屬顯示名稱不理想，不是完全未命名。
- 真問題是 F-A6-07：至少十個 N0/N7 具名方案完全沒有 AMBP row，因此不是「已具名」而是「來源遺漏」。

### 5.3 降級

- **確認有 anti-degradation 規則**：`toolchain-coverage.tsv` 50 rows 的 `anti_degrade` 皆非空；`MASTER-BLUEPRINT.md:151-173` 要求每個 used tool 有 pin/probe/consumption/rollback；`contracts.tsv:9` exact-case 不允許以分數補償失敗。
- **確認有明確降級邊界**：software renderer 降解析度/關閉 shadow（`reviewer-report.md:57-60`）、無 external providers（`:51-56`）、無 Godot（`:48-50`）都有揭露；不是隱藏降級。
- **但 release/implementation 宣稱把 mandatory 降成 optional**：Godot/B/C、60 PG、六 Oracle/15 HG、license/SBOM/Mission 被重新分類為 follow-up/implemented slice，卻沒有 CR（F-A6-02/03/04/05）。這是「宣稱降級」而非「文件未揭露」。

### 5.4 第二 scheduler / 第二 state machine

- **否認**：`AMBP/MASTER-BLUEPRINT.md:23-26`、`AGENTS.md:12-17`、`owners-raci.tsv:2-9` 均明定單一 Owner/Main、AES sole control plane、不新增 scheduler/daemon/task store/mission state machine。
- 原始碼/腳本掃描未發現可執行 scheduler/daemon；`src/games/*/state.ts` 是遊戲邏輯 state machine，不是工程控制面。`orchestration/*.json`、`IMPLEMENTATION-TASKS.tsv`、`DAG.tsv` 是靜態 plan/contract artifacts，沒有第二 scheduler runtime。
- 注意：AMBP 的 RACI/結構不構成第二 scheduler，但 F-A6-04 的 reviewer 不是 fresh independent context，不能以「文件有分離」冒充實際獨立審查。

### 5.5 來源遺漏

- **否認三份 Owner 來源檔遺漏**：三份均在 `source/`，SHA/bytes/lines 已驗證；`AMBP/sources.json:75-99` 有記錄。
- **確認來源投影遺漏**：
  - F-A6-06：discovery refs 全空；intents 只到 alias/章節；DeepSeek 角色衝突漏記。
  - F-A6-07：N0/N7 多個具名工具/方案零 row。
  - F-A6-08：T01–T24 的具體 fixture/gate 語義未進 machine cases。
  - CR14 歷史底層文件 N1–N6 未掛載已在 `risk-register.tsv:15` 明示，屬可接受 inherited boundary，但不能當 direct source。

### 5.6 連結斷裂

- AMBP 的主要 canonical references（`AMBP/acceptance/*`、`AMBP/contracts/*`、`AMBP/openspec/*`、`AMBP/bundle/*`、`evidence/toolchain/*`、`evidence/loop/*`、`evidence/github/*`、`scripts/*`）在本機皆可解析；bundle 六個 declared member 全部存在，無 dangling file。
- `AMBP/bundle/dag.tsv:2-27` 與 `AMBP/acceptance/work-packages.tsv` 的 26 個 WP ID 一致；bundle DAG 無 cycle/orphan/dangling；`DAG.tsv:2-20` 的 19 個 S0–S4 task dependency 也有效。
- 未發現真正的 broken relative Markdown link；`README.md`/`docs/IMPLEMENTATION-REPORT.md` 中 `SHA256SUMS.txt`、`qa-report.json` 等 basename 是上下文 shorthand（實際檔案在 `deliverables/`、`evidence/implementation/`），不是斷裂 hyperlink。

---

## 6. 最終 verdict 與 residual holds

### 6.1 Verdict

**結構 verdict：`STRUCTURAL_PASS_ONLY`（1154/1154，bundle digests 重算一致；42/42 structural mutations rejected）。**

**本 A6 審查的 current-state / full-scope verdict：`FAIL_CLOSED / NOT CLOSED`。**

理由不是 AMBP 的 ID 集合或 digest 結構錯誤，而是：

1. AMBP r1 是 pre-implementation baseline，但在產品公開發佈後沒有 r2/status reconciliation；canonical AMBP 仍說 game product `NOT_RUN`/release not authorized（F-A6-01）。
2. 實際產品以三個 Three.js reference games 取代 mandatory Benchmark B/C，且報告把 scope substitution 寫成 REQ-009/022 已完成（F-A6-02）。
3. 60 PG 目前是 numeric proxy catalog，不是 60 項真實 capability；此為 REQ-012/AC-PG 的 BLOCKER（F-A6-03）。
4. 六 Oracle/15 HG/independent reviewer 的宣稱超過證據；proxy visual metrics 不是 semantic/art-direction judge（F-A6-04）。
5. 公開發佈與 AMBP release_contract/HG07/HG15 不一致；license、SBOM、Mission receipt 仍 open，無 CR/waiver（F-A6-05）。
6. Source reverse refs、conflict ledger、tool crosswalk 與 AC-T exact fixtures 仍有真缺口（F-A6-06/07/08）。

因此：**可接受為「Owner 已授權的 APGGE 0.1.0 reference product publication」與「pre-implementation AMBP structural baseline」，不可接受為「full-scope AMBP acceptance / 60 PG + 15 HG + A/B/C formal closure」。**

### 6.2 Residual holds

| Hold | 狀態 | Evidence / note |
|---|---|---|
| H-01 CKRS live binding | OPEN | `0.7.0` mounted vs expected `0.6.0` pin；`AMBP/r1/CONFLICTS-AND-BLOCKERS.md:22`、`evidence/toolchain/aes-r12-doctor-ckrs.json`。 |
| H-02 Blueprint Compiler 0.5.0 executable | OPEN | skill-only；runtime 0.1.0 used；7th `discovery.json` contract drift；`CONFLICTS...:23`、`AMBP/README.md:28-31`（F-A6-09）。 |
| H-03 AES integrated loop / Mission | OPEN | `loop status = FAIL_CLOSED`（FSOC anchor/raw-set/tree mismatch）；無 Mission receipt；`evidence/toolchain/aes-r12-loop-status.txt`、`ACCEPTANCE-REPORT.md:12`。 |
| H-04 rights/licensing/SBOM | OPEN | `LICENSE-PENDING.md:3-15`；`CLOSEOUT.md:34`；`CONFLICTS...:25`。 |
| H-05 external evidence independence | OPEN | `CONFLICTS...:26`；CR13/16/18；reviewer report 非 external independent。 |
| H-06 tool/provider qualification | OPEN | Greenware/Blender/Material Maker/DeepSeek 等未執行；`CONFLICTS...:27`、`reviewer-report.md:51-56`。 |
| H-07 visual judge / calibration | OPEN | `CONFLICTS...:28`；visual metrics 自認為 proxy（`reviewer-report.md:61-64`）。 |
| H-08 target GPU / hardware profile | OPEN | `CONFLICTS...:29`；SwiftShader 單 digit FPS、target GPU 未量測（`reviewer-report.md:57-60`）。 |
| H-09 protected ruleset/reporter/merge queue | OPEN | `CONFLICTS...:30`。 |
| H-10 A/B/C / sealed holdout | OPEN | 產品只有三個 Three.js reference games；B 非 Godot Windforge remake、C 無 freeze-before-reveal 證據；F-A6-02。 |
| H-11 public game release | SUPERSEDED / NEEDS CR | Owner 已授權 `RELEASE-v0.1.0.md:5-8`，但與 AMBP `CONFLICTS...:32` / release_contract 不一致；需 CR/waiver（F-A6-05）。 |
| H-12 PG capability semantics | OPEN | 60 PG numeric proxy；F-A6-03；需真正 adapter/runtime consumption 或明確 N/A/defer。 |
| H-13 AC-T exact fixtures | OPEN | AC-T01–T24 模板化、gate 縮減；F-A6-08。 |
| H-14 source reverse locators | OPEN | `discovery.json` refs 全空、alias 無 exact line；F-A6-06。 |
| H-15 named tool crosswalk | OPEN | N0/N7 多個工具零 row；F-A6-07。 |
| H-16 AMBP post-release sync | OPEN | r1 canonical 與 release docs 狀態矛盾；F-A6-01。 |

### 6.3 Required next actions (suggested disposition order)

1. **先不要修改 r1 bundle/digest**；由 Main 建立 r2 / `RELEASE-STATUS` 與 Owner release CR，讓 current product status 與 pre-implementation r1 分離。
2. 修正 implementation report/README 的 B/C、60 PG、六 Oracle/15 HG、independent reviewer 宣稱；把未證事項降回 `NOT_RUN/PARTIAL`。
3. 補 source refs / conflict ledger / N0-N7 tool crosswalk / AC-T fixture 與 gates；再重新編譯並重算 bundle digest。
4. 由 Owner 決定是否接受「reference release 不等於 formal AMBP acceptance」；若要正式 release，關閉 license/SBOM/HG07、GPU/HG12、Mission/HG15 或建立明確 scope CR。
5. 真正 0.5.0 compiler runtime 與 CKRS binding / AES loop FSOC 由 WP00/WP22 關閉；在此之前所有 related claim 保持 HOLD/BLOCKED。

---

*End of A6 audit. No canonical AMBP/source/docs files were modified by this lane.*
