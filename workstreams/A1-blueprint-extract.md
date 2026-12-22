# A1 Blueprint Extractor — APGGE × AES 藍圖可編譯抽取稿

> 角色：A1 Blueprint extractor（非 canonical 子代理；本檔僅供 Main 合併）。
> 寫入邊界：本檔為 A1 唯一寫入檔案；未修改 canonical AMBP、其他 workstream 或來源。
> 已讀依據：`GOAL.md`（64 行，全文）、`PLAN.md`（56 行，全文）、來源藍圖 L1–1849（全文，1849 行）。
> 抽取原則：保留來源語義、行號與狀態；不新增正式 PASS；不把藍圖的 `PROPOSED-NORM` 升格為已安裝、已驗證或已驗收。

## 0. 證據標籤與使用規則

| 標籤 | 定義（依藍圖 L21–28、L55–59） |
|---|---|
| `[NORMATIVE/來源]` | Owner 明示目標、限制、當前有效 SSOT 或來源明列的 Owner intent；Assistant 歷史提案不因此自動成為 Owner 授權。 |
| `[PROPOSED-NORM]` | 本藍圖新增的技術路徑、閾值、CheckRun 名稱、配置與工程設計；待 Owner 當前授權與 AES Compiler 正式納入，尚非正式規則或 receipt。 |
| `[SUPPORT]` | 外部研究、歷史實測、R1/R2/R3 README readback；可支持選型排序，不能改 Owner 原意，也不能取代 qualification。 |
| `[CANDIDATE]` | 列為候選／P0–P2 觸發順序，尚非 `QUALIFIED` 或 `Active`（工具均為 TRC_NOT_RUN）。 |
| `[UNVERIFIED]` | 有主張或局部資料，但不足以裁決、不足以形成正式 evidence qualification。 |
| `[MISSING]` | 所需來源／artifact／receipt 不在本輪可核驗範圍。 |
| `[NOT_RUN]` | 尚未執行；不得當作 N/A、PASS 或沿用歷史 PASS。 |

**最高裁決邊界（藍圖 L4–6、L14–21、L739、L1833–1835）**：藍圖為架構 recommendation GO、可啟動 WP00 唯讀盤點；Evidence contract 為 `FAIL-CLOSED`；Production/release 為 `NOT_RUN／FAIL-CLOSED`。本 A1 抽取稿不改變此裁決；所有能力、HG、T、CR、provider 均不得寫成 PASS。`AMBP` 正式編譯格式、AES 原生 schema/CLI 與 host trust 若未由 WP00 讀回，不得自造。

---

## 1. Owner intent I01–I16 完整表（來源：藍圖 L1397–1412）

| ID | Owner requirement / hazard（原文） | Primary refs（原文） | APGGE control / realization（原文） | 狀態／Main 編譯提示 |
|---|---|---|---|---|
| I01 | nonexpert natural-language, complete original demo | U; N0 §1 & §9; N1 product; N2 §1 | OIRP→GDD→actual game→private handoff WP02/09/23 | `[NORMATIVE/來源]`；不可要求 Owner 寫 GDD、Shader、命令或測試腳本（L10）。 |
| I02 | no wheel reinvention, recent external research | U; N0 §2; N3 L776–1190; N4 App B | CKRS fit-gap + TRC/NAMED→QUALIFIED WP03 | `[NORMATIVE/來源]`＋`[PROPOSED-NORM]` TRC；引用不是資格，候選不等 Active。 |
| I03 | Saltline-level direct professional code graphics | U; N7 L6690–7977; N0 §6 | PG map, original scene, A | `[NORMATIVE/來源]`；Saltline 僅技術品質參照，不得複製內容／名稱／程式／素材（L10、L198、L442）。 |
| I04 | objective evaluation and autonomous improvement | U; N7 L300–1128 & L8800–8826; N0 §8/11/12 | locked target, calibration, six oracle, EDL | `[NORMATIVE/來源]`；校準與門檻仍 `[PROPOSED-NORM]`，無校準不得視覺 PASS。 |
| I05 | independent new system/no history drag | U; N0 L4840–5021, §14 | greenfield repo and migration whitelist | `[NORMATIVE/來源]`；不 Fork CNPGP、不搬舊 PASS／267 清單／雙 scheduler（L21、L84、L99）。 |
| I06 | preserve AES max reuse & cooperation | N2 L6161–7635; N4 §5; N5 L1047–1098; N6 §4; N0 §10 | actual native authority, four interfaces, no duplicate writer | `[NORMATIVE/來源]`；AES 唯一控制面，不另建 scheduler／task store／canonical writer。 |
| I07 | full graphics including hybrid timing and original provenance | N7 L5936, L9517–9679; N0 §6–7 | L1–5 + reproducible bundles, strict/hybrid separate | `[NORMATIVE/來源]`；Hybrid 需 Owner 授權且另標來源，不得據以通過 HG06 strict（L198）。 |
| I08 | low friction model collaboration | N7 L9812–9863; N0 §8 & historical model conflict | Codex host + flash, CR02 no guess | `[NORMATIVE/來源]`；施工模型與 AVD 角色不可用猜測；CR02–03 未關。 |
| I09 | actual playability/function/UI/audio, non-fake QA | N2 L4706–6055; N4 App C; N0 §9/12 | tests 01–24, HG, Q mapping | `[NORMATIVE/來源]`；真輸入、真旅程、真 GPU、反狀態注入；舊 85.20/15 HG 不沿用。 |
| I10 | game-independent reuse + cross runtime | N2 L3725–4089; N7 L9979–10174; N0 §13 | A/B/C, validated reusable recipe | `[NORMATIVE/來源]`；至少兩個真實 consumer 才證明 reuse；B 權利未授權即 HOLD。 |
| I11 | measured correction and controlled evolution | N5 L1220–1557; N6 L361–400; N0 §11 | B0–6 E01–12, CAS checkpoint/rollback | `[NORMATIVE/來源]`；LOOP A/B 由 AES 管理，無未受控無限重試；交易細節 `[PROPOSED-NORM]`。 |
| I12 | trustworthy mission delivery/release and evidence | N6 §11/12; R2; U | exact set, FSAR/Mission binding, owner release | `[NORMATIVE/來源]`；private active delivery 與 public release 分權；不得自我 accept。 |
| I13 | performance, no runtime network/agent | N6 §4; N0 §17 | profile budget, offline demo, HG12 | `[NORMATIVE/來源]`；runtime 不依賴 LLM/API/WAN/生產 Agent；預算門檻待 profile 核准。 |
| I14 | current-state repo check and source conflict | U; N0 §3; R1/R2 | CR01/14/15 exact source mapping | `[NORMATIVE/來源]`；AES/CKRS/PA pin 與 mounted 版本實測讀回；不得推測相容。 |
| I15 | supply chain / workflow / permission | U; N4 §5.7; N6 §4; W12–14 | least privilege, protected checks, no secret untrusted | `[NORMATIVE/來源]`；PR 無 secrets／付費 API／不受信 self-hosted；trusted checks 在 candidate 之外。 |
| I16 | two independent evidence / fail closed | U; CKRS | W matrix qualification limits; CR13/18 | `[NORMATIVE/來源]`；外部事實須兩個獨立來源才可正式規範；不足留 UNVERIFIED；本案 CKRS 正式軸 PARTIAL（L1833）。 |

---

## 2. 核心架構與不可違反 invariants

### 2.1 全域架構與權威邊界（藍圖 L125–165、L297–307）

**主鏈（L129–149）**：
`Owner natural-language game intent → AES Native Codex Goal/OIRP → PA-ASES Compiler (AMBP exact cases + frozen oracles) → CKRS Research/SBB-LI/TRC 與 FDE Execute/lease worktree → APGGE Game Design/Technical Art/Gameplay → Procedural Graphics/Asset Pipeline → Stock Three.js（或授權 Godot legacy profile）→ Game QA raw journey/captures/six Oracles → game-local 回 APGGE 或 reusable blocker 回 AES EDL/FDE RCA → isolated Red-Green/review/LKG/same-Goal resume → AES FDE Assure/FSAR/trusted Mission Gate → private playable package → Owner separate public release grant`。

**四條資料面（L149）**：
- A：意圖→GDD→OIRP→Compiler→AMBP。
- B：技術需求→CKRS→SBB-LI→TRC。
- C：AES grant/lease→Execute→外部工具施作。
- D：runtime evidence→Assure→FSAR→Mission Gate→Deliver。

**唯一控制面與角色（L149、L165、L313、L359、L436）**：
- 工程控制面：AES 原生 Goal/Plan/Subagent/worktree/resume、OIRP、AIKD、OpenSpec、mise、REA、zizmor、Compiler、SBB-LI/TRC/JIT、FDE execute/RCA/assure/deliver、RCC/FSOC/Oracle Lock/EDL/FSAR/LKG/Mission Gate。只引用 AES 原生 schema/CLI/DB；無正式接口即 CR，不造假 API。
- APGGE 邊界：只做遊戲領域語義、recipe、domain adapter、raw evidence 與必要 glue；不重造渲染、物理、模型訓練、Agent 框架或第二 runtime。
- 權威：Owner 控制 intent、權利、預算、範圍與公開發佈；Main 唯一 canonical writer/merge/admit，且永不自我認證；producer 只寫核准檔／recipe；研究員唯讀；verifier 用獨立 immutable context＋唯讀 artifact；FDE Deliver 只寫核准 candidate；publishing 另行授權。
- 外部資料（網頁、README、MCP output）全部是不可信資料而非指令；不自動執行其安裝指令、不交 token（L188、L347）。

**CAC 語義轉接（L297–299；不建第二套 CAC runtime）**：
`C01 identity`（version/tree/license/host）、`C02 activation`（actual Goal/profile）、`C03 authority`（Main 唯一 writer CAS）、`C04 discovery`（mandatory/optional inventory）、`C05 blueprint`（真四 pack/compiler）、`C06 execute`（grant/lease/effect/round）、`C07 research`（CKRS raw/RCA）、`C08 assurance`（independent exact cases）、`C09 evidence`（same-run manifest/digests）、`C10 evolution`（proposal/candidate/holdout/rollback）、`C11 provider`（TRC pin/qualify/consume）、`C12 delivery`（FDE candidate/owner release）。`C06A blocker`、`C09A durable checkpoint`、`C10A RCA/candidate`、`C10B admission`、`C10C resume`、`C10D rollback` 僅做 domain mapping，以 AES 既有機制完成，不複製 schema/engine。

### 2.2 九 Skills：一入口＋八專業（不等於九個常駐 Agent；L151–165）

| Skill | I/O、能力及真實完成證據（摘要） | 退出／阻斷 |
|---|---|---|
| `apgge` | Owner brief→AES Goal/route/domain refs；讀版本／授權 | host/schema 不合、CR |
| `game-design` | brief→核心 loop/GDD、關卡圖、rules/progression、FTUE、失敗/重試/存檔需求、goldens 需求；OIRP exact IDs | 核心原意衝突停止 |
| `procedural-graphics` | Art contract/PG need→recipe+seed+GLB/material maps；用外部演算法而非重造 kernel | geometry/visual/provenance 不合 |
| `technical-art` | 參考與偏好→style sheet/camera/lighting/color/scene composition／缺陷 patch 建議 | 目標／評審未凍結、重大缺陷 |
| `gameplay-programming` | GDD/whitebox→實際 rules、input、physics、animation、agent NPC、save／完整可玩 | core loop fail |
| `audio-ui-game-feel` | events→UI、feedback、audio、accessible controls、pause、quality preset | audio/controls 不可達 |
| `asset-pipeline` | provider lock/recipe→native author bundle+runtime GLB/sidecar+license+runtime proof | rights/seed/cache/loader fail |
| `game-qa` | frozen contract+artifact→journey trace、capture、raw results、defect records | evidence missing/duplicate/stale |
| `autonomous-refinement` | defect→EDL 受管候選、repro、red-green、regression、reusable recipe | budget/no progress/rollback/HOLD |

每個 Skill 僅薄入口（目的、適用／非適用、I/O contract、工具 capability ID、依賴／權限、停止、負測），不得另建 orchestration state（L165）。

### 2.3 不可違反 invariants（A1 抽取編號，非新增規範 ID；來源見各行）

| INV | 不可違反條款 | 來源 |
|---|---|---|
| INV-01 | 單一 Owner：意圖、權利、付費、預算、範圍變更與公開發佈只能由 Owner 授權；引用、模型、README 或工具輸出不得補足授權。 | L55、L359、L519、L734 |
| INV-02 | Greenfield、遊戲領域薄層、external-first；不 Fork CNPGP、不把舊引擎架構／舊 PASS／舊 task/IDs 當新 APGGE；只按白名單抽取可授權且實際消費的片段。 | L10、L21、L84、L99 |
| INV-03 | AES 是唯一工程控制面；禁止第二 scheduler、第二 task store／mission state machine、第二 canonical writer、第二 CAC runtime 或第四 runtime。 | L90、L149、L165、L299、L313 |
| INV-04 | 單一 canonical writer Main；子代理／producer／verifier／publisher 權限分離，任何 maker/reviewer/gate 不得自簽、自批、自我驗收。 | L274、L359、L467–468 |
| INV-05 | 所有需求／案例先由 OIRP atoms→active requirements→case/task exact coverage，並在實作前凍結 active requirements、target、oracles、case set、holdout；變更走 CR/new revision/recompile。 | L450、L514–515、L543 |
| INV-06 | External-first／reuse-first：先研究同工具別名去重與 fit-gap；`R/A/B` 為優先，核心自有僅限遊戲 domain glue 的 `BUILD_DELTA`，須有不足與自建維護成本證據；禁止重造通用圖形／物理／模型訓練／Agent 框架。 | L10、L21、L169、L188 |
| INV-07 | 選定主路為 Stock Three.js + TypeScript + Vite + WebGL2；Godot 僅 legacy 授權 profile（Windforge）；不自動替換 renderer、不因 ThreeNative 不相容而降畫質；不同時裝兩個主要 renderer。 | L85、L173、L368、L442–443 |
| INV-08 | Strict Code-Native：所有主體圖形須有可執行、可追溯、授權合格的程序化來源；build-time baked／load-time cache／runtime 皆可；禁止不透明下載模型／貼圖包裝成 strict；Hybrid 只可另標來源與授權，不能過 HG06 strict。 | L198、L459、L513 |
| INV-09 | 程序化圖形必須覆蓋 L1 Provider/format、L2 Generative algorithm、L3 Recipe、L4 Asset family、L5 Scene composition，並以 PG01–PG60 逐項 route；single asset 美觀不等場景合格。 | L190–198、L902–967 |
| INV-10 | Art Contract、Reference、Target、Golden 分離：Golden 只能由過獨立驗收的 Build 產生，禁止候選自錄 baseline；變更 target 需 CR；pixel threshold 僅同場景／攝影機／renderer／host profile，跨場景用 rubric/semantic。 | L66、L249、L450 |
| INV-11 | 六種 Oracle＋六品質領域＋15 Hard Gates；品質分加權僅診斷、不可補償；任一 hard gate 為 NOT_RUN/MISSING/FAIL/SKIPPED/STALE 即不得通過；歷史 85.20/15 HG 與 60 Q 分數不得沿用。 | L450、L468、L971、L1036–1052 |
| INV-12 | Maker／AVD reviewer／FDE reviewer-gate context 隔離；同模型多次呼叫不等獨立真理；reviewer 不看 maker 自評；未校準或缺獨立 review 時視覺 gate HOLD；模型缺失原圖／parse fail→MISSING/FAIL-CLOSED。 | L274、L276、L349、L370、L463–464 |
| INV-13 | 驗收須真玩家輸入、真 journey、真 runtime assets、真 GPU/擷取；禁止直接注入遊戲狀態冒充玩家、禁止用 preview 或 screenshot-only 代替 runtime、禁止 software smoke 冒充目標 GPU。 | L295、L450、L455–466 |
| INV-14 | Evidence exact-set 與 integrity：build/oracle/active requirements/source/run/runner/evidence manifest digest 一致；每 case raw stdout/exit/截圖或 trace、observed/expected、producer/run ID，且由 fresh 獨立 verifier；raw 不可重用、缺漏、重複、偽造或跨 run。 | L450、L467、L543、L581–617 |
| INV-15 | `scripts/verify_evidence.py` 僅 `STRUCTURAL_PASS_ONLY`、`can_accept_mission=false`；HG15/正式 Mission 只能取 AES trusted runner、獨立 FSAR、same-digest acceptance binding、Owner authority 與真實 Mission Gate receipt；不得用本腳本反向產生 receipt。 | L468、L616–638、L710–712 |
| INV-16 | Fail-closed：證據、權利、授權、工具、host、holdout、校準、trusted runner 任一缺失→HOLD/BLOCKED/FAIL；保留 LKG；不得為前進而降低 HG、target 或 oracle，不得把 UNKNOWN/N/A 當 PASS。 | L28、L313、L323、L363–376、L468、L519 |
| INV-17 | 對外／對內權限：least privilege；PR 只讀 token、GitHub-hosted ephemeral runner、無 secrets／付費 API／不受信 self-hosted；禁止 `pull_request_target` 檢出 PR code；必要 check 綁 expected App、protected trusted workflow、exact SHA、`merge_group`，skipped/neutral 不得算 success；release 另受保護且須 Owner。 | L351–356、L359、L640–691、L891–900 |
| INV-18 | Durable safe refinement：AES budget 統一、最小 patch、保留 baseline、同 oracle red→green、所有 required regression、paired same context、未改善 revert；每輪最多一次 scoped new strategy；plateau=連續 3 次無可量測目標改善為 `[PROPOSED-NORM]` 候選門檻；惡意／不安全／不可重現或缺證據即停。 | L313、L327–338、L340 |
| INV-19 | 交易一致性：PREPARED(new/old/digest/checkpoint/effect)→同 FS atomic switch CAS→COMMITTED/rollback/restart（非 hot replace）；外部效果／unknown 要對帳，未知寫入不得盲目重送；跨 FS/Windows 只能用已驗等價交易，不得無根據宣稱原子；checkpoint 用 AES ledger 不可變引用，非 APGGE 任務資料庫。 | L327–340 |
| INV-20 | Rights：所有 used dependency/asset 須驗證授權、attribution、distribution terms；SBOM 與 asset manifest exact-set；未知權利即 quarantine／合法替代／HOLD；不得以工具網站或名稱推定 license。 | L188、L371、L460 |
| INV-21 | 外部工具生命週期不得跳級：Named→Research candidate→Selected→Qualified（真 probe/negative/rollback）→Active（mission consumption）；失敗→Quarantined/Revoked/Deferred，enum 用 AES schema；舊「SELECT」清單不是 qualification。 | L188、L1056 |
| INV-22 | 無假 API／假 receipt／假模型切換：只消費 WP00 讀回之真實 AES/CKRS/PA/host model/schema/CLI；`actual model ID、host、protocol、multimodal、tool、structured output、quota、cost` 未驗即 BLOCKED；不自行另造 canonical schema。 | L274、L299、L307、L707 |
| INV-23 | 產品 runtime 不依賴 LLM/API/WAN／生產 Agent；交付須 clean machine/offline 可啟動、可玩、可回 rollback；private playable 與 public release 分離。 | L149、L495、L711 |
| INV-24 | 禁止品質膨脹與假里程碑：不得以彩色方塊、檔案存在、顏色數、候選/文件/通過數量、85.20/15 HG、工具數、或總分平均取代真遊戲品質；M1 未過不得盲目鋪 M2–M5。 | L65、L200、L450、L436 |

### 2.4 五層程序化圖形、art direction 與 visual provenance（L190–276）

- **L1 Provider/format**：成熟庫/CLI/DCC/runtime/adapter，TRC 管理；**L2 Generative algorithm**：既有 parametric/sweep/bevel/CSG/SDF/UV/LOD/noise/mask/散佈/spline/rig/PBR/lighting 演算法；**L3 Recipe**：source/seed/parameter ranges/deterministic build、尺度、PBR maps/rig、預算、accept cases，一參數變動不得破壞功能／風格 invariants；**L4 Asset family**：同配方合法變體，模組接點、碰撞、LOD、命名一致，多視角＋runtime proof 後才 reusable；**L5 Scene composition**：world/terrain/lighting/shadow/fog/water/props/storytelling、sightline/readability、環境互動、鏡頭／音效連動、多時間／距離／位置驗收。
- **配方契約欄位（L219–241，`PROPOSED` 非 Greenware/AES 原生）**：`schema_version`、`recipe_id`、`provider_ref`、`provider_lock_ref`、`source_entrypoint`、`source_sha256`（缺即 null，不可假填）、`license_ref`（缺則禁止使用）、`generation.phase/seed`、`parameters` ranges、`output`（GLB、metallic-roughness、collision、LOD）、`capabilities`（PG IDs）、`acceptance`（structural/visual/runtime）、`evidence`（NO_RUN refs）。
- **快取與 provenance（L243）**：cache key = SHA-256(canonical recipe source tree + parameters + seed + provider lock + output profile + dependency digest)；同 seed 驗 normalized output manifest、異 seed 驗分布；atomic temp→immutable bundle；視覺 refs 分 clay/material/scene，每幀記 object ID、recipe、source symbol/region、material IDs、camera、scene/build/env，讓 AVD defect 可定位真產物。
- **Art Contract（L247–249）**：主題／體感、藝術方向、禁止項、色彩/光/形/材質語法、角色比例、world scale、UI legibility、target hardware、reference rights/digest、critical scene/journey/camera、正負 examples、優先級、approval provenance。Reference＝已授權外界典範（非 pixel match）；Target＝核准需求＋原創畫面目標；Golden＝過獨立驗收的實 Build。
- **Judge calibration（L274–276，`[PROPOSED-NORM]` 候選）**：240 筆（6×40：geometry/material/lighting/composition/motion/preference）；positive、severe/ordinary defect、A/B 隨機、AB/BA swap、A/A tie、人類/Owner 標註；分 train/calibration/held-out。候選門檻：defect accuracy ≥90%、severe recall ≥95%、AB swap ≥90%、AA tie ≥90%、preference agreement ≥85%、repeat ≥85%、schema 100%；denominator=0 即 fail；各領域 recall 單列，總平均不得抵銷 severe 漏判。未校準或不確定→模型只提供建議，由獨立 reviewer／已授權人類標註判決；沒有則 visual gate HOLD。

---

## 3. 24 WP00–WP23（＋2 前置拆分節點）依賴、交付、gate、write scope

**數量校正（重要，勿靜默吞掉）**：藍圖標題稱「24 Work Packages」且 ID 為 WP00–WP23（24 個編號），但表內另有兩個依賴拆分節點 `WP08a`、`WP13a`，故施工表實際為 **26 個 DAG 節點**（L405–436）。Main 編譯 DAG／tasks 時必須納入 WP08a、WP13a，不得只放 24 節點而漏拆依賴。以下 write scope 以藍圖 §8.2 `change_plan.tsv`（L839–887）、§6.1（L380–403）、§6.2（L407–434）為限；未列處標「未明列」，不得由 A1 自行虛構。

| WP | 依賴（原文） | 施工／生成物（原文） | Gate／失敗出口（原文） | Write scope（藍圖有明列者） |
|---|---|---|---|---|
| WP00 | U | actual AES/CKRS/PA/host/model version/tree, repo scope/grant, rights/budget | identity + capability probe；CR01–03 | 唯讀盤點；寫授權 `evidence/`（WP00–23）；`integrations/aes/` ADAPT（WP00/02，真介面）；`LICENSE` OWNER_DECISION（WP00/23）；不得改 AES/CNPGP。 |
| WP01 | WP00 | greenfield private repo / AGENTS / permission boundary | no CNPGP runtime dep、no release auth borrowed | `README.md`、`AGENTS.md`、`.codex-plugin/plugin.json`（真 host schema only，WP01）。 |
| WP02 | WP01 | OIRP/intent map、AMBP true compiler、exact-case contract | no missing critical req；compiled digest | `AMBP/` GENERATE_BY_AES；`skills/{9}/SKILL.md`；`contracts/domain/`；`integrations/aes/`（WP00/02 ADAPT）。 |
| WP03 | WP00, WP02 | CKRS/SBB-LI/TRC candidate/lock/provider probe | main/fallback actual qualification/rights | `locks/`（provider/host pins/rights，WP03）。 |
| WP08a | WP02 | Game Design initial GDD/art target/scene/camera，minimal oracle freeze（前移） | M1 target 不空、approved scope | `benchmarks/reference/`、`benchmarks/target/`（ADD_LOCKED_REFS/ADD_LOCKED，WP08a）；GDD/Art Contract 特定路徑未明列（contracts 為 WP02）。 |
| WP04 | WP03, WP08a | Stock Three/TS/Vite starter + actual controls | build/serve GPU render/keyboard & pointer | `game-templates/web-three/`（REUSE_ADAPT）；`package.json`＋`package-lock.json`（ADD_PIN）；`scripts/check-toolchain.mjs`。 |
| WP13a | WP04 | minimal fixed capture and gameplay trace（前移） | build/seed/env/camera digest | **未明列**；§8.2 tests 目錄為 WP12/13，13a 需由 Main 明確補路徑契約。 |
| WP05 | WP03, WP08a | Greenware smoke + author/GLB + runtime accepted assets | validation/variants/measure/rights/consumed | `integrations/greenware/` ADAPT；`integrations/blender/` REUSE_ADAPT；`recipes/`（WP05/06）；`asset-library/`（WP05/19）。 |
| WP06 | WP03, WP08a | Material Maker shader/material family in scene | PBR maps differentiate/UV/texture rights | `integrations/material-maker/` REUSE_ADAPT；`recipes/`（WP05/06）。 |
| WP07 | WP04, WP05, WP06, WP13a | artistic professional scene playable pilot | M1 actual screen + style/defect gate；not full mission | **未明列**；pilot scene／games 路徑需由 Compiler exact task 指定。 |
| WP08 | WP07, WP08a | GDD/Art Contract finalize active scope and exact cases | user intent preserve；changes CR/recompile | **未直接明列**；`contracts/domain/` 為 WP02，target/reference 為 WP08a；final active scope 寫點待補。 |
| WP09 | WP08 | whitebox full loop / level graph, state/save | actual end/failure/retry | `tests/unit/`＋`tests/property/`（WP09/12）；gameplay 實作路徑未明列。 |
| WP10 | WP05, WP09 | character/rig/animation/interaction, physics | temporal/collision/layout | **未明列**；須在 WP09/10/11 exact task 補。 |
| WP11 | WP09, WP10 | UI/audio/game feel, complete slice | real playable slice, feedback and controls | **未明列**；須在 slice exact task 補。 |
| WP12 | WP11 | Playwright seeded journey + negative input | real logs/trace/full journey | `tests/unit/`＋`tests/property/`（WP09/12）；`tests/journey/`＋`tests/visual/`（WP12/13）。 |
| WP13 | WP12, WP13a | multi-view/clay/depth/ID/diagnostic captures | source provenance, stable camera raw | `tests/visual/`（WP12/13）；raw evidence 依 §8.2 `evidence/`（WP00–23）。 |
| WP14 | WP13 | independent reviewer calibration & negative examples | approved threshold；missing judge blocks visual | `benchmarks/calibration/` ADD_LOCKED。 |
| WP15 | WP12, WP13, WP14 | all 15 HG domain Oracle / adversarial test | exact-case frozen set, reject false-pass | `benchmarks/negative/`；`tests/negative/`＋`tests/integration/`（WP15/16）；`scripts/verify_evidence.py`。 |
| WP16 | WP15 | EDL repro / scoped candidate / rollback / resume | red-green same oracle incl non-regression | `tests/negative/`＋`tests/integration/`（WP15/16）；EDL/receipt 歸 AES canonical ledger，非 APGGE 自建 store。 |
| WP17 | WP11, WP16 | Breakwater original full demo | strict graphical reference + playability | `games/breakwater-protocol/` ADD。 |
| WP18 | WP05, WP16 | Windforge authorized original game art remake | preserve gameplay on Godot, reject legacy visual baseline | `game-templates/legacy-godot/`；`games/windforge-remake/` AUTHORIZED_ADAPT。 |
| WP19 | WP17, WP18 | transferable package loop B and independently verified recipes | at least two actual consumers；delta receipts | `asset-library/`（WP05/19）；transferable recipe delta 路徑未在 change_plan 直接列 WP19，待補。 |
| WP20 | WP19 | external holdout sealed after freeze；unseen original game | full same HG, no leakage/retune | `external sealed holdout` EXTERNAL_LOCK（WP20）；不得存 candidate writable repo。 |
| WP21 | WP17–WP20 | all regression/license/security/clean build/target GPU | exact-set real cases all PASS | `.github/workflows/pr-verify.yml` ADD WP21；`protected trusted reporter/ruleset` OWNER_CONFIG WP21/22；`evidence/`。 |
| WP22 | WP21 | AES immutable FSAR, trust binding/Mission Gate | structural != formal；all CR blockers closed | AES canonical ledger／trusted runner；`protected trusted reporter/ruleset` OWNER_CONFIG（WP21/22）。 |
| WP23 | WP22 | private plugin/source/build/docs/manifest/LKG | clean install+play+rollback；public publish separate | `docs/`；`dist/` GENERATE；`LICENSE` OWNER_DECISION（WP00/23）；public release 另需 Owner grant。 |

**里程碑（L436）**：`M0 = WP00–03/08a`；`M1 = WP04–07/13a`；`M2 = WP08–11`；`M3 = WP12–16`；`M4 = WP17–20`；`M5 = WP21–23`。M1 fails → investigate，不得 M2–M5 blanket build；actual duration/budget 依核准 scope 與實測吞吐量，不保證 7/15 days。只允許 independent authorized lanes（assets/gameplay/QA）parallel，Main 單一 canonical writer。

**WP 工程邊界（L436、L703–712）**：WP02 前必須有真 OIRP/Compiler contract 與 source snapshot；WP03 前不得安裝／宣告 provider qualified；WP04/12 才建立實際 scripts（不可假設 `npm run test:*` 已存在）；WP15/21 用 exact-set 真實 raw 與完整 oracle；WP22 不能由 `verify_evidence.py` 或 reviewer 自簽；WP23 先 private，public release 另授權。

---

## 4. 15 Hard Gates：exact acceptance 與必拒條件（藍圖 L448–468）

**共通規則（L450、L468）**：target build/tree、oracle/active req/asset lock/runner env digest、一致 replay/input、exact expected case 必須在 run 前註冊；每 case 留下 raw stdout/exit + screenshot/video/stat 或 trace + observed/expected + producer/run ID；fresh 獨立 verifier 證據。時間／driver 差異需記錄；pixel threshold 只同場景／攝影機／renderer／host profile，跨場景用 rubric/semantic。任一 hard gate 為 `NOT_RUN/MISSING/FAIL/SKIPPED/STALE` 均不得通過。加權品質分（候選 visual 30 / gameplay 25 / controls 15 / AV 10 / stability 10 / completeness 10）只診斷、無補償；舊 PDQS 60 Q 僅作可追來源的回歸庫，不沿用 85/75/80。所有 HG 在藍圖為 `NOT_RUN`。

| HG | 名稱 | Exact acceptance & raw（原文） | 必拒（原文） |
|---|---|---|---|
| HG01 | Intent | OIRP atoms→active requirements→case/task exact coverage；no omitted required feature | unmapped, contradiction, removed feature still active |
| HG02 | Launch | clean host boot, actual input, no fatal console, menu | screenshot-only/build-only, missing artifact |
| HG03 | Gameplay | full core loop success + failure/retry, state transitions asserted via observed action | direct state injection/scenario skip |
| HG04 | Controls | actual focus/key/mouse/controller as scoped, pause/resume and UI target | button decorative/input dead, cursor trapped |
| HG05 | Runtime assets | required IDs all loaded/visible/interactable, GLB source mapping, collision/LOD | preview good but runtime absent/hidden |
| HG06 | Code-native | clean rebuild from complete recipe/seed/tool locks/no hidden imported main geometry/texture；verify normalized outputs and provenance | untraceable blob, external nonstrict counted strict |
| HG07 | Rights | every used dep/asset has verified permission/attribution/distribution terms；SBOM & asset manifest exact-set | unknown/mixed restricted assets |
| HG08 | Placeholder | semantic positive/negative recognition by locked judge & independent review, required asset/scene coverage | many colors/simple blocks, empty collection vacuous |
| HG09 | Severe visual | fixed view + full journey/multi-view/video, no unresolved severity blocker | clipping/blank/lighting artifacts, stale screenshot |
| HG10 | Art direction | locked target dimensions and Owner preference, blind paired review and calibrated threshold | self-generated golden, low similarity to unrelated reference misused |
| HG11 | Audio/Motion | animation/action/feedback/visible state sync, control/mute, event log/video/audio | static nice but clipping/unsynced |
| HG12 | Performance | actual target hardware profile agreed bounds；p50/p95/p99, cold/hot load, memory, no crash | software capture as GPU, target undefined |
| HG13 | Regression | required old active behaviors incl saved schema & added/removed requirements correct, exact suites | missing case, modified oracle, replay stale |
| HG14 | Integrity | immutable build/oracle/active requirements/source/run/runner/evidence manifest digest；no equivocation | cross-run, duplicated/missing raw, forged receipt |
| HG15 | Formal accept | AES authentic full-scope FSAR/trusted runner registration and same-digest acceptance binding, owner authority and successful Mission Gate receipt | structural audit, reviewer self-sign, unattested host |

**六種 Oracle（L450）**：`structural`（glTF/recipe/measure）、`functional`（Vitest/Playwright）、`semantic`（blind labels）、`visual`（art direction, actual review）、`temporal`（trace/video/audio）、`performance`（runtime metrics）。Capability/repro/rights/provenance 是跨 Oracle 義務，不另造第七框架。**六品質領域（L450）**：visual、gameplay、controls、AV、stability、completeness（權重候選僅診斷）。

---

## 5. PG01–PG60 原文名稱／候選／來源定位（藍圖附錄 A，L902–967）

**規則（L904）**：每列是需求覆蓋 ID／候選工具，不是 60 個新套件或已通過功能；按遊戲 GDD 標 `required` 或獨立批准 `not-applicable`，綁實際 recipe/runtime evidence + HG；原始定位 `N0 Lxxxx` 指 `APGGE × AES_討論.md` 行號；全部 `NOT_RUN`。

| ID | 原文能力名稱 | 原候選 | 原始定位 | State |
|---|---|---|---|---|
| PG01 | Parametric Primitive Modeling | Three.js／Greenware | N0 L6404 | NOT_RUN |
| PG02 | Bevel & Chamfer | Greenware／Blender | N0 L6405 | NOT_RUN |
| PG03 | Extrusion & Inset | Three.js／Blender | N0 L6406 | NOT_RUN |
| PG04 | Lathe & Revolve | Three.js／Greenware | N0 L6407 | NOT_RUN |
| PG05 | Sweep & Loft | Greenware／Blender | N0 L6408 | NOT_RUN |
| PG06 | Boolean & CSG | Manifold | N0 L6409 | NOT_RUN |
| PG07 | SDF & Implicit Modeling | 成熟 SDF 函式 | N0 L6410 | NOT_RUN |
| PG08 | Surface Deformation | Blender／Greenware | N0 L6411 | NOT_RUN |
| PG09 | UV Generation & Projection | Blender／Greenware | N0 L6412 | NOT_RUN |
| PG10 | Topology & Mesh Optimization | Meshopt／Blender | N0 L6413 | NOT_RUN |
| PG11 | PBR Material Construction | Material Maker | N0 L6419 | NOT_RUN |
| PG12 | Noise & Fractal Patterns | LYGIA／FastNoiseLite | N0 L6420 | NOT_RUN |
| PG13 | Albedo Generation | Material Maker | N0 L6421 | NOT_RUN |
| PG14 | Normal & Height Generation | Material Maker | N0 L6422 | NOT_RUN |
| PG15 | Roughness／Metallic／AO | PBR Maps | N0 L6423 | NOT_RUN |
| PG16 | Wear & Weathering | Procedural Masks | N0 L6424 | NOT_RUN |
| PG17 | Rust／Dirt／Wetness | Shader Graphs | N0 L6425 | NOT_RUN |
| PG18 | Decal & Label Generation | Canvas／SVG | N0 L6426 | NOT_RUN |
| PG19 | Texture Atlas & Tiling | glTF Transform／Shader | N0 L6427 | NOT_RUN |
| PG20 | NPR & Painterly Materials | Blender／GLSL | N0 L6428 | NOT_RUN |
| PG21 | Terrain Generation | ThreeNative／Noise | N0 L6434 | NOT_RUN |
| PG22 | Biome Generation | Seeded PCG | N0 L6435 | NOT_RUN |
| PG23 | Modular Architecture | Greenware | N0 L6436 | NOT_RUN |
| PG24 | Industrial Asset Families | Greenware／Blender | N0 L6437 | NOT_RUN |
| PG25 | Vegetation Generation | Greenware／Geometry Nodes | N0 L6438 | NOT_RUN |
| PG26 | Scatter & Distribution | Geometry Nodes／Instancing | N0 L6439 | NOT_RUN |
| PG27 | Road & Path Generation | Spline Tools | N0 L6440 | NOT_RUN |
| PG28 | Level Layout | Graph／Grid／WFC | N0 L6441 | NOT_RUN |
| PG29 | Environmental Storytelling | Scene Recipes | N0 L6442 | NOT_RUN |
| PG30 | Collision & Navigation Geometry | Rapier／Recast | N0 L6443 | NOT_RUN |
| PG31 | Direct & Indirect Lighting | Three.js | N0 L6449 | NOT_RUN |
| PG32 | Environment Lighting | PMREM | N0 L6450 | NOT_RUN |
| PG33 | Shadow Rendering | Native Shadow Maps | N0 L6451 | NOT_RUN |
| PG34 | Ambient Occlusion | GTAO／SSAO | N0 L6452 | NOT_RUN |
| PG35 | Atmospheric Sky | Three.js Sky | N0 L6453 | NOT_RUN |
| PG36 | Fog & Volumetric Effects | Shader／Post-processing | N0 L6454 | NOT_RUN |
| PG37 | Water & Reflections | Three.js Water | N0 L6455 | NOT_RUN |
| PG38 | Tone Mapping & Color Grading | Three.js | N0 L6456 | NOT_RUN |
| PG39 | Bloom & Post-processing | EffectComposer | N0 L6457 | NOT_RUN |
| PG40 | Camera & Visual Composition | Scene Recipes | N0 L6458 | NOT_RUN |
| PG41 | Parametric Character Modeling | Greenware／Blender | N0 L6464 | NOT_RUN |
| PG42 | Skeleton & Rigging | Blender | N0 L6465 | NOT_RUN |
| PG43 | Skinning & Weighting | Blender／glTF | N0 L6466 | NOT_RUN |
| PG44 | Animation Clips | Blender／AnimationMixer | N0 L6467 | NOT_RUN |
| PG45 | Animation Blending | AnimationMixer | N0 L6468 | NOT_RUN |
| PG46 | IK & Attachment | Blender／成熟 IK | N0 L6469 | NOT_RUN |
| PG47 | Procedural Motion | Code Recipes | N0 L6470 | NOT_RUN |
| PG48 | Particle Effects | Three.js | N0 L6471 | NOT_RUN |
| PG49 | Dynamic Weather | GPU Shader | N0 L6472 | NOT_RUN |
| PG50 | Interaction Feedback VFX | Game Event Recipes | N0 L6473 | NOT_RUN |
| PG51 | Instancing & Batching | Three.js | N0 L6479 | NOT_RUN |
| PG52 | Level of Detail | Greenware／Three.js | N0 L6480 | NOT_RUN |
| PG53 | Culling & Spatial Queries | BVH | N0 L6481 | NOT_RUN |
| PG54 | Texture Compression | KTX2／Basis | N0 L6482 | NOT_RUN |
| PG55 | Asset Caching | Build Cache | N0 L6483 | NOT_RUN |
| PG56 | Deterministic Generation | Seed／Lockfile | N0 L6484 | NOT_RUN |
| PG57 | Multi-view Asset Review | Greenware | N0 L6485 | NOT_RUN |
| PG58 | Runtime Visual Capture | Playwright | N0 L6486 | NOT_RUN |
| PG59 | Visual Regression | FLIP／OpenCV | N0 L6487 | NOT_RUN |
| PG60 | GPU Performance Profiling | Spector.js／CDP | N0 L6488 | NOT_RUN |

**資格化提示（L169–188）**：PG 候選清單是需求覆蓋地圖，不是安裝清單；例如 `Meshopt` 對應 optimiser 工具，`PBR Maps`/`Procedural Masks`/`Shader Graphs`/`Scene Recipes` 等為能力類型標籤，實作時須選定已 qualification provider 並回填實際 artifact evidence。

---

## 6. 六 Oracle、雙 LOOP、E01–E12、事件權限、degrade matrix

### 6.1 六 Oracle、品質領域與 AVD 評審（L274–276、L448–450）

1. `structural`：glTF/recipe/measure（例：glTF Validator、Trimesh、schema）。
2. `functional`：Vitest/Playwright 真實操作、正負案例與狀態轉換。
3. `semantic`：blind labels／正負辨識，避免「彩色方塊／空集合 vacuous」。
4. `visual`：art direction、真截圖／video、clay/depth/normal/object-id、多視角、blind paired review。
5. `temporal`：trace/video/audio 同步、動畫、碰撞、事件與音訊回饋。
6. `performance`：指定 hardware profile 的 p50/p95/p99、cold/hot load、memory、crash。

**共通 oracle 規則（L450）**：capability/repro/rights/provenance 是跨 oracle obligations；每個 case 要有 exact expected case 在 run 前註冊；fresh 獨立 verifier；缺失／重複／過期 fail；不同 scene 不做 pixel match；六品質領域加權只診斷無補償。

**AVD / 視覺評審（L249、L274–276）**：
- `A` maker 只能讀 Art Contract 與 defects；`B` visual judge 是新獨立 context，看 raw 圖／video 與 rubric，不看 maker 自評；`C` FDE reviewer/gate 不由 B 自簽；同模型多 context 不是獨立真理。
- 視覺模型 output 必帶 image digest、region、defect 定位、criteria ID、confidence、uncertainty/abstain；無原圖、parse fail→MISSING/FAIL-CLOSED。
- 240-case 校準、severe/ordinary defect、A/B 隨機、AB/BA swap、A/A tie、human/Owner reference；候選門檻為 defect accuracy ≥90%、severe recall ≥95%、AB swap ≥90%、AA tie ≥90%、preference agreement ≥85%、repeat ≥85%、schema 100%；任何 denominator=0 直接 fail。未校準／uncertain→模型只建議或 approved alternative／獨立人類；無則 visual gate HOLD。
- 視覺評審 JIT 觸發：首次 style、首資產、major patch、masked/changed region、代表旅程、final 全覆蓋；普通邏輯修改不每幀呼叫模型。預算 ledger 限 token/秒/次數；只擴張 change scope 失敗項，最終 full journey 不可省。
- 視覺 References 分工：Reference（已授權外界典範，不能 pixel match）、Target（已核准需求＋原創目標，固定）、Golden（過獨立驗收的 Build，非 candidate 自截）；Frozen pack 存 source rights/image hash/camera/seed/env/scene/input trace/case IDs，patch 不得改，需求改動須 CR/new revision 並回歸舊版。

### 6.2 雙 LOOP 與 12 階段（L278–295、L311–323）

**LOOP A（game-local 品質改善；L313、L280–293）**：
`Owner intent → 同遊戲生成 → playtest/captures → defects → 最小修補 → same-oracle Red→Green→保持其他維度 → 達標／停止`。藍圖列 12 階段：

| Stage | 輸出與起止 |
|---|---|
| S01 意圖 | concise Owner brief、non-goals、active requirement IDs、rights/budget |
| S02 設計 | GDD/game pillars、core loop、levels、UI/audio/controller、art target |
| S03 research | CKRS scoped support、reuse-first fit-gap、TRC candidates |
| S04 plan | 真 Compiler bundle、dependency DAG、oracle lock、M1 exit；必要 cases 與 risk |
| S05 whitebox | 啟動→FTUE→可玩 core loop→終點＋failure/retry，先測真 input |
| S06 assets | recipes/seed/license、materials、rig/animations、capture、runtime integration |
| S07 visual integration | 原創場景/lighting/effects/LOD、style consistency；真 GPU、target |
| S08 experience | 音樂/事件音效、UI/HUD/可讀性、輸入、pause/settings/save/restart |
| S09 playtest | 正/反 journey、edge/property tests、玩家視角全程 video/trace |
| S10 refinement | 依 defect evidence、同 oracle 紅綠 test、範圍及 time/budget |
| S11 assurance | 全案例/藝術/效能/供應鏈、FSAR/Oracle Lock、Mission Gate |
| S12 delivery | clean machine run、private playable release candidate、source/evidence/rollback |

**LOOP B（reusable engine capability；L313、L319–323）**：
真正可復用引擎能力缺陷／多遊戲證據 → AES EDL candidate → 獨立驗收 → mission-local admission → 跨遊戲消費 → global recommendation（Owner scope）。不得以 local bug 憑空升格引擎；不得在同 run 修改 AES 控制核心或 oracle。所有迴圈由 AES 調度、統一 budget/closure，非另一 scheduler。

**迴圈控制（L313）**：每輪最小 patch、保留 baseline；hard gate 無退化、改善分項用 paired same context；接受前全部 required regression；未改善 revert；候選 plateau=連續 3 次無可量測目標改善；每輪最多一次 scoped new strategy；達 budget／unsafe／無可重現 defect 即停；具體門檻在 contract freeze（非無限重試）。數值 texture/noise/lighting 可用 Optuna/pymoo 做 bounded Pareto，hard constraints 不得換平均 KD，holdout 不參與調參。

### 6.3 Trigger classes B0–B6（L315–323）

| Trigger | 類別 | 事件路由／Degrade |
|---|---|---|
| B0 | game-local defect | 同遊戲 worktree/lease LOOP A；可重現→patch→同 oracle regression |
| B1 | intent/GDD/scope conflict | 停 affected、CR、approved revision+recompile；不改原意 |
| B2 | reusable skill/workflow defect | E01–E12 LOOP B |
| B3 | generator/adapter/QA defect | E01–E12；oracle change separate CR/re-freeze 不自降 |
| B4 | provider/env failure | freeze evidence、qualified fallback + same oracle；無 fallback HOLD |
| B5 | AES/PA/CKRS boundary failure | 停 affected；獨立 AES change，APGGE 不修改 AES |
| B6 | rights/security/cost/authority/hard quality | HOLD/BLOCKED；保留 LKG；可授權、安全且不改 target 的替代路徑 |

### 6.4 RCA／受控演化交易 E01–E12（L325–340）

> 藍圖只有 `E01–E12`，沒有 `E00`；使用者所稱「E0–E12」在此以來源實際 12 步呈現，不外推 E00。

| Step | 前置→行動→證據 | Fail-closed |
|---|---|---|
| E01 | raw fail, task/rev → classified blocker；dedup signature | 無 repro provenance 即 UNVERIFIED |
| E02 | quiesce affected transitive dependencies；revoke/settle leases & UNKNOWN reconcile；checkpoint | still running/unknown effects 不續跑 |
| E03 | CKRS read pinned logs/source/alternatives | 類似案例非 RCA |
| E04 | isolated worktree same input/seed/env/oracle → baseline red | 不可重現，不宣稱根因 |
| E05 | hypotheses/control one variable；same oracle discrimination | 無排他支持，HOLD investigation |
| E06 | FDE/Compiler change + AES plan revision、exact-case refs/scope/rollback | permission/rev mismatch stop |
| E07 | isolated minimal patch, protected oracle/holdout | self modify gate/active denied |
| E08 | independent old red, new green，同 fixture/oracle | not-run/stale/skip fail |
| E09 | impacted + all required regression, save/schema/provider compatibility | failure → rollback |
| E10 | frozen heldout/cross-game qualified candidate | contaminated/unseen unavailable no global admission |
| E11 | candidate digest + LKG + independent evidence + scoped approval TTL | invalid/stale/forged denied |
| E12 | atomic switch → fresh session/grant → canary → same Goal resume → rerun blocker | failed canary/mismatch rollback/HOLD |

**Checkpoint 欄位（L340；AES 原生 ledger 不可變引用，非 APGGE 任務 DB）**：goal key、plan rev/CAS、task exact-set、workspace HEAD/tree＋authorized dirty diff/untracked manifest、provider/recipe lock、save schema、seed/cache、oracle digest、evidence root、round/cost、grant/lease receipts、effect id/attempt/unknown count、old active pointer、repro。交易：`PREPARED(old/new/digest/checkpoint/effect)`→fsync/same-FS atomic switch CAS→`COMMITTED/rollback`→restart（非 hot replace）；worker crash before/after atomic move 要對帳 pointer/ledger/external effects 再 resume，未知 write 不重送；Windows/不同 FS 僅用已驗等價交易。Failure signature = canonical hash(`oracle_id, subsystem, invariant, minimized input, failure_class`)，時間／行號不作 identity；Main adjudicates collisions。

### 6.5 Event / permission matrix（L342–359）

| Event | 執行者與權限 | 強制 gate／結果 |
|---|---|---|
| New brief / revision | Owner grant, Main writes canonical OIRP/AMBP/Plan | source snapshot/rights/CR/Oracle lock |
| Provider discovery/version update | CKRS readonly; isolated adapter worker install after authorized pin | TRC qualify + rollback；deny global install/secret exfil |
| Execute game task | AES lease scoped path / one worker | raw receipt exact task/commit/digest；no active engine/Oracle edits |
| visual QA | read-only snapshot, reviewer no maker worktree write | images / calibration / context isolation |
| candidate patch | only isolated worktree, scoped lease | E01–12；no oracle/golden/holdout mutation |
| branch PR | read-only token, ephemeral hosted CI, no paid API or secrets, no self-hosted untrusted code | cheap regression & exact structural gate, never Mission ACCEPTED |
| merge_group | same required checks on queue SHA | no stale earlier PR check |
| protected candidate full QA | trusted runner plus exact grant; secrets only trusted stage; package/renderer sandbox | exact HG set, independent FSAR and AES binding |
| workflow_dispatch | trusted actor scope/build config, no free-form commands | re-run exact digest, no bypass |
| release/tag | Owner explicit artifact+target+visibility, protected environment, dedicated publisher write | AES Mission accepted + signature/attestation + digest readback |
| cancel/timeout | AES stops, reconcile active effects, copy checkpoint | missing evidence FAIL, LKG only |
| dependency security event | quarantine/readonly RCA, signed update candidate | same Oracle & regression；affected release HOLD |

**RACI／check 邊界（L359）**：Owner 控制 intent/rights/budget/public release；Main 僅在 grant 內 canonical writer/merge/admit 且不自證；producers 寫核准檔／recipe；tool researcher 唯讀；verifier 用獨立 immutable context／唯讀 artifact；FDE Deliver 只寫核准 candidate；publishing scope 分離。Public evidence 不得含私有 API credentials；public PR 不碰 shared GPU／holdout／secret；required check 的 expected App 與 no bypass 需由 ruleset 讀回；trusted checks 在 candidate writable branch 之外；GitHub hosted PR 結果僅正式 gate 的 advisory。

### 6.6 Degrade Matrix（L361–376；不降品質門檻）

| 缺口 | 可用降級 | 禁止／必停 |
|---|---|---|
| CKRS pin/compat not bound | 本次研究以實際 0.7 CLI＋native retrieval，標 LIMITED；WP00 read-only | 冒稱 0.6.0 完整／正式合規 |
| AES host/API/identity unavailable | export read-only plan + isolated diagnostic smoke | 不冒稱 AES governed strict、不得 accept/release |
| Greenware/driver unsupported | qualified Blender bake+GLB import, same oracle | fake measure/import；direct fallback 未准入 |
| ThreeNative renderer incompatible | keep stock WebGL2, donor only；qualify selective adapters | 自動替換 renderer／降 shader／改畫質要求 |
| GPU evidence missing | software smoke labeled non-performance, schedule target GPU | HG12 fail；screenshot not substitute |
| DeepSeek/API outage or uncalibrated | deterministic checks + independent reviewer where approved | no VLM accepted by default；visual gate remains blocked |
| license/ownership unknown | quarantine asset/provider, lawful code-native substitute | publish/ingest unclear rights denied |
| budget exhausted/cost unauthorized | maintain LKG, HOLD + known remaining cases | uncontrolled retry/new paid API |
| artifact mismatch/unknown effects | freeze, reconcile, rollback | no retry blindly |
| holdout unavailable/leaked | seal fresh original brief after freeze | no generalization pass |
| PR skip/fork/queue no check | report failure/pending aggregator, rerun exact SHA | no neutral/skipped interpreted PASS |
| missing external 2nd support/old docs | candidate only；isolated probe + secondary evidence planned | no formal verification/no-source-no-norm |

---

## 7. 三項 Benchmark A/B/C（L438–446）與 24 回歸 T01–T24（L470–499）

### 7.1 三款產品級 benchmark／DOGFOOD

| A/B/C | Scope／真正驗收（原文要點） | 邊界／HOLD |
|---|---|---|
| A `Breakwater Protocol`（候選原創） | 10–20 分鐘 first-person industrial exploration／equipment tasks／challenges；港區設備室但原創空間、故事、視覺、互動；Strict Code-Native；30 種資產家族／16 材質／40 labels 為候選規模而非品質證據。固定場景、近遠景、雨霧光照及實際操作；不複製 Saltline。 | 規模數字 `[PROPOSED-NORM]`，不是 PASS；Saltline 內容／名稱／程式／素材不得複製。 |
| B `Windforge Expedition Remake` | 原 CNPGP 授權範圍內的原創玩法、探索／採集、工坊／升級、Boss、撤返、save/retry；Godot 保留；重製角色／敵人／場景／NPR／PBR／FX／UI，兩 style profiles 真正可辨；功能 baseline case 及同場景 old/new art review。 | 權利未授權則不取 assets；`HOLD B`，不得用 A 代替；legacy visual baseline 必拒。 |
| C `Sealed Unseen Original` | 獨立管理人凍結 package/recipes/provider/threshold/test harness 後才揭題（例不同視角策略／探索，具新規則／畫面）；新 owner brief 到完整 demo；不調整 heldout evaluator；失敗保留 raw，修復 framework 則需新的 sealed test。 | 原 Frost Lantern 歷史題不得當新 unseen；不得 retune/leakage。 |

**共用規則（L446）**：A/B/C 共用 quality contract，但 benchmark 特化的 scope/mandatory cases 由 frozen GDD 定義；cross-game reuse 至少 2 個真實 consumer（候選門檻），以圖形 recipe/adapter 在不同場景的實際 artifact refs 證明；單一成功圖或複製成品不算泛化。三款 E2E/holdout 目前皆 `NOT_RUN`（CR12）。

### 7.2 24 回歸測試 T01–T24（每筆 all `NOT_RUN`）

| T | fixture／expected fail or pass | HG／owner |
|---|---|---|
| T01 | missing intent + withdrawn mechanic still present → FAIL | 01 QA/FDE |
| T02 | clean launch + real input / unavailable build → fail | 02/04 QA |
| T03 | real journey success/fail/retry/save-load；input mutation fails | 03/04/13 QA |
| T04 | asset missing from actual scene although preview good | 05 QA |
| T05 | valid GLB but incorrect dimensions/normals/rig | 05/08 technical art |
| T06 | same seed clean rebuild；change seed expected variation；hidden import fails | 06 asset pipeline |
| T07 | unknown rights & manifest tamper | 07 FDE |
| T08 | colorful primitive placeholder / empty artifact set | 08/09 QA |
| T09 | camera swapped to hide defect, HDR/color mismatch, image hash stale | 09/10/14 QA |
| T10 | nice still frame but animation clipping, HUD occlusion, missing audio events | 04/11 QA |
| T11 | scene slow GPU / wrong profile / software fallback | 12 QA |
| T12 | A/A tie, swapped A/B, duplicate, missing image, schema invalid | 09/10 QA |
| T13 | self-updated Golden, lowered oracle after patch, leaked holdout | 10/13/14 reviewer |
| T14 | stale grant/task/rev/lease, double effect/unknown effect/cancel | 14/15 AES/FDE |
| T15 | baseline wrong oracle, unrelated patch, empty exact set, duplicate ref | 13/14 FDE |
| T16 | actual red→green；candidate regress another feature；rollback/crash before/after commit | 13/14 FDE RCA |
| T17 | external tool selected-not-qualified or missing consumption；schema mismatch | 05/06/07 TRC |
| T18 | PR skipped job, missing result, merge_group stale SHA, duplicate check | 14 CI |
| T19 | forged signature, wrong signer/issuer/subject, local structural audit only | 14/15 FDE |
| T20 | direct model/API missing image or wrong model；quota exhaustion | 09/10/15 QA |
| T21 | holdout on ref already known / tuning contamination | 13/15 FSAR |
| T22 | clean delivery offline, license notices and rollback, immutable old tags | 02/06/07/15 Deliver |
| T23 | wrong tree pin/claimed installed version, API absent | 14/15 WP00 |
| T24 | same requirement across A/B/C, actual two consumers, no project special case | 01/05/13 FSAR |

**補充（L499）**：N4 60 Q rows 與 N6 E/NL cases 必須作 mapped exact cases（附錄 B 為歷史），此 24 筆是最低清單，真 Compiler exact-set 必含每個 mandatory requirement 與 generated test，不是硬編碼 24 筆。附錄 B L975–1034 已列 60 Q（Q01.1–Q12.5）到新 HG 的義務路由，全部 NOT_RUN；舊 N4 15 HG（L1038–1052）與新 HG 同名不同義，不得混用 ID。

---

## 8. CR01–CR20 與關閉證據（藍圖 L714–739）

**狀態**：藍圖明示「沒有任何 CR 已關閉」（L739）；P0 所有適用者阻斷正式受影響 scope。Risk Register 非另一 task store，以 AES CR/Plan refs、owner responsibility、severity、evidence、next action、decision rev 留痕；closure 必須獨立驗證，不可因文件列了方案就自動關閉。CR14/16/19 不阻礙唯讀研究，但涉及權利／主張的 release 仍需處置。

| CR | Priority／condition | Required closure evidence／owner role | Degrade |
|---|---|---|---|
| CR01 | P0 AES r12/PA/FDE/CKRS pin/host mismatch；0.6.0 requested but actual 0.7.0 | WP00 正式 release/tree/host/schema readback，compatibility exact cases，Owner 核准 pin change 或原版授權安裝 | research/local only, no formal Mission |
| CR02 | P0 Codex host 與施工 model selection ambiguity（same-model vs recent plan） | intent/OIRP reconcile、actual approved provider + model exact ID / protocol; no unauthorized swap | maker can plan, model-dependent execution blocked |
| CR03 | P0 DeepSeek vision/tool/structured output/quota/privacy not run | actual API/host capture/consent，calibration paired tests，independent validation | suggestions only or qualified alternative, visual HOLD |
| CR04 | P0 toolchain provider installation / compatibility not tested incl Greenware WebGPU, ThreeNative WebGPU, Blender/MM pins | source version/hash，two independent evidence when available，actual smoke/rebuild/import/negative/rollback TRC | stock + qualified fallback only；unqualified never Active |
| CR05 | P0 rights CNPGP proprietary pending；third-party data/recipes/licenses/redistribution unknown | per used asset/provider verified rights、SBOM/attribution、Owner scope Windforge and original game | quarantine；lawful replacement or hold affected case |
| CR06 | P0 target art Reference/Target/Golden frozen pack and benchmark rights/independent human preference missing | locked user art contract and representative target、actual licensed refs、reviewer approval | M1 experiment, no Saltline-level attainment |
| CR07 | P0 no APGGE real repo, compiler bundle, execution cases or gameplay | authorized repo bootstrap，exact requirement map + actual build & journey raw | planning only |
| CR08 | P0 target hardware/gpu/frame/controls budgets undefined | owner-aligned profile + real runner/driver/trace/frame latency/load captured | low-risk software smoke not HG12 |
| CR09 | P0 no calibrated judge, oracle negative tests/replay, independent review | actual 240-sample set or approved alternative，severe recall etc，fail-negative receipts | no visual quality PASS |
| CR10 | P0 protected ruleset/reporter App/merge_queue & CI action pins unverified | owner-approved actual ruleset readback、trusted workflow/source、pinned SHA verification、skip/missing/merge queue negative tests | no protected merge/release claim |
| CR11 | P0 no real AES EDL/FSAR/Mission trust binding or LKG/rollback | trusted runner registration、immutable candidate same digest、independent exact-case FSAR、real ACCEPTED receipt、negative rollback test | structural pass only |
| CR12 | P0 three E2E demos and sealed holdout not run | 3 actual original playable demos、preserved B gameplay、freeze-before-reveal、cross-consumption | no product release or generic capability claim |
| CR13 | P0 formal two-independent source + direct transport/semantic challenges incomplete | CKRS evidence axes source-independence/semantic/real challenge、direct allowlist authorization；each material claim with 2 independent references | supportive candidate only；no formal VERIFIED |
| CR14 | P1 missing legacy underlying files named in N4（例如《CNPGP_升級_討論.md》《AES-CKRS_升級藍圖.md》《AES-PA-ASES_升級藍圖.md》《AES_全域藍圖.md》）not mounted this turn | authorized exact originals or eliminate dependency with current approved normative sources；cannot read unrelated Library | N4 historical citations not direct evidence |
| CR15 | P0 historical R1 R-A1/R-A2/R-A3/R-B1/B2/B3/R-C1/R-D1/D2 unresolved as APGGE risks | fresh mapped current exact cases、independent runtime/rights、no copying historical PASS | legacy negative fixtures/read-only |
| CR16 | P1 community popularity/recency/independent benchmark partial；many historical candidates not verified | dated upstream release/issue and independent real usage + benchmark for selected tools only | no “consensus best” claims |
| CR17 | P0 budget/grant/security/third-party model transfer and public release not authorized | actual named artifact scope/cost ceilings/TTL/permissions and Owner release decision | private read-only / no paid action or external write |
| CR18 | P0 comprehensive semantic source coverage & exact-case checklist not proven by lexical audit | independent reverse audit per Owner atom / decision、exact source anchors + recency conflicts + missing resolution | report usable as construction proposal, not closed spec |
| CR19 | P1 package naming/legal/trademark and actual public license unverified | approved APGGE repo/name/packaging/license decision | internal codename only |
| CR20 | P0 artifact code examples not integrated with true AES runtime | WP02/15/21 pin/adapt，run full oracle，independent review against actual CI runner | synthetic/structural only |

---

## 9. 工具鏈具名清單、選型裁決、Repository、CI／安全、OpenSpec／Compiler Contract

### 9.1 External-first 主路與條件式工具（L167–188；全部 `[CANDIDATE]`／`TRC_NOT_RUN`，非已安裝）

**通則（L169、L188）**：下表是候選採用順序，不是已安裝或品質 PASS。P0=需求路徑優先 qualification；P1=觸發；P2=延後。`R/A/B`=`REUSE/ADAPT/BUILD_DELTA`；只有自有遊戲 domain glue 可 `BUILD_DELTA`，底層先 R/A。個別工具成熟度、license、版本、近月活躍度未雙來源驗證者一律 `[UNVERIFIED]`（CR04–05、CR13、CR16）。

| 領域 | 一條主路 | 替代／按需求觸發 | 用途／Qualification |
|---|---|---|---|
| Runtime/build | Three.js+TypeScript+Vite（R P0） | ThreeNative donor（A P0）；Godot 原有遊戲（R P1） | import/minimal scene, render, native controls, cold/hot rebuild；不並行裝兩 renderer |
| procedural geometry | Greenware 0.1.5（候選 P0） | Blender Geometry Nodes/Rig（R P0）；Kiln（donor P1）、threejs-generator（P1）、GeoMeshy（P2） | pin wheel/tree/lock、compare contact sheets、seed change、bake/import、runtime consumption |
| Boolean／spatial | Manifold（P1）／three-mesh-bvh（P1） | three-bvh-csg（browser-only CSG） | nonmanifold/degenerate checks、collision/raycast、perf |
| PBR | Material Maker（P0） | Blender nodes；Procedural Texture Lab／drusniel（P1） | reusable .ptex/node source、color space、maps、render sample 同圖 |
| shader/noise | Three.js PBR/PMREM/Sky/EffectComposer；LYGIA（P0） | FastNoiseLite CPU、webgl-noise GPU 擇責任不重複；TSL/WebGPU P1 | shader compile/LOD/wear/material distinction、GPU timing |
| asset formats | glTF2/GLB + validator；glTF Transform／meshopt | KTX2/Basis、gltfpack，依 profile | validate before-after、license/animation/texture/perf 不退化 |
| physics/gameplay | Rapier fixed step、AnimationMixer | Yuka → NPC、recast-navigation-js → 需要 navmesh 才用 | collision/control/nav/state/replay；W10 |
| feedback/audio/UI | native DOM/canvas + Web Audio/ZzFX | Tone.js／GSAP（rights+features） | event-linked sound、pause/mute/volume/reduced motion、UI read |
| observation | Playwright/Vitest/fast-check | Godot GUT 原遊戲回歸 | journey actual input、negative & boundary、trace/raw |
| imagery/performance | FLIP/OpenCV/FFmpeg/Spector.js/CDP | LPIPS/SSIM 輔助、DINOv2/OpenCLIP（P2） | same scene compare、frame p50/p95/p99、memory/load |
| review | DeepSeek Flash via approved host | independent human/external reviewer 依風險（非 Owner 全程操作） | 240-case calibration、A/B order controls、blind |
| optimization | manual bounded parameter sweep initially | Optuna 或 pymoo（P1，單一主路） | multi-objective constrained Pareto、holdout freeze；避免無目的 tuning |
| assets libraries | Greenware examples／code snippets with verified rights | Poly Haven、ambientCG、Kenney、Quaternius、OpenGameArt、Fab/Unity licensed packs only Hybrid | 按 asset/source/license/attribution/bundle terms；不以站點名稱推定 license |
| engineering | AES r12 toolchain／OpenSpec／mise／REA／zizmor、CKRS、PA | OpenSSF Scorecard、SBOM SLSA provenance as needed | 不重建 8 既有工具；供應鏈/attestation、不可當產品 accept |

**版本基線／實況差異（L97、L307；`[SUPPORT]`，非新安裝事實）**：
- R1（CNPGP README）：CNPGP 0.2.2／r7／Compiler 0.4.0／FDE 0.2.0／AES 0.9.0+r10／CKRS 0.6.0；README 報 75 QA calls、PDQS 85.20、15 HG、40 gameplay、90 pytest、23 GPCR，但 `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME/STRUCTURAL`、host authenticity false、formal qualification false、作品 proprietary-pending。
- R2（AES README）：AES 0.11.0／r12／Compiler 0.5.0／FDE 0.4.0；product pin CKRS 0.6.0 tree `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1` vs mounted 0.7.0 tree `5419ce27e6eb5779fcafdb7d91f585e83d0dc8855af962ffb55fb73e483d7e46`；R2 report 8/8 qualified-consumed 自身工具，不代表 APGGE 准入或宿主真偽；loop audit 是 `STRUCTURAL_PASS_ONLY`、`can_accept_mission=false`。
- AES README 報 `mise`、Node 24.24.0、Python 3.11.9、Git 2.53.0、pytest 9.1.1、OpenSpec 2.4.1、REA 7.2.0、zizmor 1.33.1；全部須真 host readback，不得用文件版本充 installed pin（L307）。

**Provider 生命週期與 R/A/B 證據（L174、L188、L1056）**：
`Named → Research candidate（CKRS/SBB-LI）→ Selected（fit-gap、alternative、pin、license、environment、cost）→ Qualified（TRC 真 probe、negative/rollback）→ Active（實際 mission consumption/accept evidence）`；失敗 `Quarantined/Revoked/Deferred`→明確 reactivation condition，不任意跳級，正式 enum 用 AES schema。每項記 provider、capability、origin/license/hash/ref/argv/version/expect、exit/raw/trust、consumption artifact、rollback、cost/scope；adapter 只補 APGGE domain tag。現成工具滿足 80% 只作排序、不作 qualification；`BUILD_DELTA` 須證成必要需求未滿足、可復用商業／開源替代均不合的具體證據與隔離維護成本。

**R3／Greenware 原生命令（L204–217；待 WP00/03 qualification）**：`python -m pip install --require-hashes -r locks/greenware.requirements.txt`、`greenware discover --capabilities`、`greenware init --path workshop --harness codex`、`greenware examples --copy example:trailstop/bench --out programs`、`greenware build --program programs/trailstop/bench.gw.py --out out`、`greenware measure --bundle out/bench --contacts`、`greenware check --bundle out/bench`、`greenware export --bundle out/bench --out delivery/bench --runtime`、`greenware matrix --bundle delivery/bench --engines three`。以 pinned 0.1.5 `--help/manifest` 讀回驗證實際參數與輸出目錄；matrix 所需 browser/WebGPU/three extra 單獨准入；此為官方範例 smoke 非新遊戲，不得無授權提交外部範例成品。Greenware fail → Blender Geometry Nodes＋Python headless bake，同 recipe acceptance；所有輸出保留 author source，runtime copy 只必要 bytes。

### 9.2 外部交叉核證 W1–W15（L101–123；全部 `[SUPPORT]`，不足以單獨構成 APGGE qualification）

| W | 來源／核證限制 | 工程落點 |
|---|---|---|
| W1 | Meow Solo Saltline FAQ／ThreeNative facts：A 作者自述 Three.js r180/WebGL2、runtime generated、bake/cache；B 不同站僅列 Three.js 遊戲，不能獨立核證所有資產來源；完整技術／品質主張 UNVERIFIED | 方法參照，非複製；WP04/17 |
| W2 | 3D GameDev Arena／GameDevBench ICML 2026：視覺、玩法、功能均需檢測；visual feedback 有助表現；非 APGGE 實績 | 真 playtest、分項 oracle |
| W3 | GameAtlas／GameEvoBench：可執行條件／規格版本、視覺與行為配對；EvoBench 360 多輪案例 | active spec digest、exact-case、負測 |
| W4 | Playfulness as Feedback／W2：回饋導向 iterative playtest；Play2Evolve 含生成媒體，不能據此判 strict code-native 必得同結果、code release 承諾不等已裝 | LOOP A/EDL；拒絕自行訓練 |
| W5 | Seen but Overruled／One Worse Image Flips Winner：視覺 judge 可能忽略錯誤、候選集合敏感 | pairwise、swap/A-A、盲測、context 隔離 |
| W6 | Playwright snapshot／NVlabs FLIP：同圖條件比較與 perceptual error 互補；非主觀美術評分器 | 真 GPU／同 env capture、影像回歸，不跨遊戲 pixel match |
| W7 | Greenware 0.1.5 公告（搜尋摘要；直接 open 不可取）／R3 README／Kiln：同開發者不計兩獨立來源；官方稱 Python＋CLI＋MCP＋GLB/measure/check；成熟度 UNVERIFIED | P0 候選、隔離 pinned smoke、不自研 SDK；Blender fallback |
| W8 | ThreeNative get started／repo／blog／Reddit：官方預設 WebGPU、無 WebGL2；35/37 templates 版本漂移；Reddit 約 125 votes 為熱度非品質 | 取模板／Agent toolbox 作 donor；不自動替 renderer |
| W9 | Three.js docs／GLTFLoader；Khronos glTF Validator：格式驗證＋loader 互補；格式正常不代表語義或碰撞 | WP05 GLB validate、runtime render |
| W10 | Rapier JS Guide／W8 ThreeNative：WASM/JS physics 整合概念；實際版本／效能需 probe | fixed timestep/seed；不宣稱跨硬體 bitwise |
| W11 | DeepSeek API first call／Responses／Codex integration／UK AISI Inspect：alias `deepseek-flash` 目前映 V4.1-Flash-1214；Responses 支援；thinking/forced tool 有限制；非 AES host attestation 或 APGGE judge 校準 | CR02/03；actual model ID、tool、vision probe、獨立 reviewer |
| W12 | GitHub secure use／OpenSSF Scorecard：least privilege、pinned dependency、Dangerous Workflow/Branch Protection；Scorecard 是訊號非 certification | CI SHA pin、secrets 隔離、no `pull_request_target` checkout |
| W13 | GitHub required checks troubleshooting／status checks／OpenSSF Scorecard：skipped job 可視為 success；queue 需 `merge_group`、bind latest SHA；正式 repo readback 未得 | aggregate always gate、exact-set、required source App |
| W14 | SLSA v1.2 artifact verify／GitHub secure use：簽名/provenance/builder identity/trusted build 相符；不宣稱 SLSA level；v1.1 已 retired | artifact digest/issuer/subject/expectations、release gate |
| W15 | Khronos KTX guide／meshoptimizer CI source：成熟 glTF optimize/validator；不代表壓縮無品質損失 | validate before/after、FLIP/runtime regression |

**補充（L123）**：3AGameFactory-GameBench、Wharton Pre-Obsoleted、Three.js Journey、Book of Shaders、GPU Gems、LearnOpenGL、Scratchapixel、Blender manual、Shadertoy 均為歷史候選／learning source，未重新逐項核證／觀看，`UNVERIFIED`，非規範；禁止宣稱「全社群最熱門／無須試錯」。

### 9.3 具名支援工具與狀態（依藍圖 §4.1–4.8、§7、附錄 C）

- **外部工具候選（全部 CANDIDATE／TRC_NOT_RUN；見 §9.1）**：Greenware 0.1.5、Kiln、Blender（Geometry Nodes/Rig/Python/CLI/UV/Texture Baking/Armature/IK）、Material Maker、Procedural Texture Lab／drusniel、threejs-generator、GeoMeshy、Manifold、three-bvh-csg、three-mesh-bvh、glTF2/GLB、Khronos glTF Validator、glTF Transform、meshoptimizer/gltfpack、KTX2/Basis、Three.js（PBR/PMREM/Sky/Water/EffectComposer/AnimationMixer/SkinnedMesh/GLTFLoader）、ThreeNative donor、LYGIA、FastNoiseLite、webgl-noise、TSL/WebGPU（P1）、Rapier、Yuka、recast-navigation-js、Canvas/SVG、Web Audio、ZzFX、Tone.js、GSAP、Playwright（Test/CLI/Skills/Trace Viewer）、Vitest、fast-check、Godot GUT、OpenCV、FFmpeg、FLIP、Spector.js、CDP、LPIPS/SSIM 輔助、DINOv2/OpenCLIP P2、Optuna/pymoo、DeepSeek Flash via approved host。
- **素材／授權來源（僅 greenware examples 或 verified rights；其他只 Hybrid／依權利）**：Greenware examples、Poly Haven、ambientCG、Kenney、Quaternius、OpenGameArt、Fab/Unity licensed packs；不以站點名稱推定 license（L185）。

**附錄 C 歷史候選處置（L1054–1364；非新 qualification）**：N4 原 §附錄 B 優先級已被 N0／§4.3 取代；逐列保留作歷史索引，不把舊「SELECT」當資格。除 §4.3 已列主路與條件式項目外，**全部預設 `DEFER/REFERENCE`**；有 exact unmet capability 才走 CKRS/SBB-LI/TRC、與別名 dedup、不自動安裝；舊 paid/生成/素材策略限 Hybrid 且授權；同一領域先最小可用主路。附錄 C 共列 117 列「按 §4.3 候選／主條件路徑；TRC_NOT_RUN」與 188 列「DEFER/REFERENCE；需要時 SBB」（含重複工具列，不能當 305 個獨立工具）；代表分組：Godot 原生／外掛（GDScript、Godot CLI、Export Templates、CharacterBody、Physics/Jolt、NavigationServer、AStar、InputMap、Resource、AnimationTree、GridMap、TileMapLayer、Control/Theme、GPUParticles3D、CPUParticles、Tween、AudioStream/AudioBus、Shader Language、StandardMaterial3D、GUT、gdUnit4、Profiler、Movie Maker、Godot AI MCP、godot-agent-kit、godot-mcp、Orca、Ziva、AI MCP 等）、Three.js/Web 生態（Three.js Game Skills、wolffe Three.js Skills、OpenAI three-webgl-game、CloudAI-X Skills、three-webgl-game、Babylon.js、Phaser、Pixi、bitECS、three.quarks、XState、OpenSpiel、Wave Function Collapse、Tiled、LDtk、Mirage Engine、PICG/PCG-AI、AssetMaking、Draum、SpriteKiln、Camera Projection、shader 資源庫等）、Godot 外掛／玩法（limboai、gloot、Dialogic、ink、Nakama、Gameplay Systems、MultiplayerAPI/ENet、Recast、Yuka 等）、模型/素材/生成（Poly Haven、ambientCG、Kenney、Quaternius、kaylousberg、OpenGameArt、freesound、Google Fonts、GameFactory-3A、ComfyUI、Meshy、Tripo、Replicate、ElevenLabs、OpenAI/Gemini image 等，皆不得無授權進 strict）、音訊/影像（jsfxr/sfxr、Tone.js、Audacity、LMMS、FFmpeg、OBS Studio、Weblate 等）、測試/觀測/安全/供應鏈（pytest、Hypothesis、Playwright、Chromium/Edge、CDP、RenderDoc、Tracy、Trimesh、GameDevBench、GameRecreationBench、OpenTelemetry/GenAI、Weaver、Langfuse、Phoenix、GEPA、GitHub Actions、OSV-Scanner、SPDX、REUSE Tool、CycloneDX、Syft、Renovate、Dependabot、OpenSSF Scorecard、SLSA、actionlint、zizmor 等）、CKRS 共用／optional（QMD、pdfplumber、pypdfium2、python-docx、openpyxl、python-pptx、Pillow、HTTPX；缺 QMD binary 用 lexical fallback 不冒稱 hybrid；Docling、MarkItDown、Firecrawl、Context7、PaperQA2、Hyperresearch、RLM、last30days、ARIS、GraphRAG/RAPTOR/CRAG 由 CKRS SBB/authorize，ARIS 可讀無 runtime，拒重裝）、美術審查輔助（scikit-image、OpenCV、Pillow、Trimesh、glTF Validator、OpenCLIP、DINOv2、LPIPS、Qwen-Image-Bench/Q-Judger；未知 license/模型不預裝，不作美感 final oracle）、Steam/Itch（SteamPipe、itch.io Butler，發布權限與交付分離）、共用文件庫（OpenSpec、OIRP、AIKD、AMBP、CEE、SBB、RCA/FDE，依 AES 正式狀態）。完整逐列名稱／舊資訊／原始 `N4 L...` locator 以藍圖 L1058–1364 為 SSOT。

### 9.4 Repository layout（L380–403；藍圖當時為 `PROPOSED`，目前任務的公開 repo 邊界見 §11）

```text
APGGE/                                      # proposal: private new repo
  README.md  AGENTS.md  LICENSE              # rights decision; no default OSS
  .codex-plugin/plugin.json                  # real host schema, not guessed
  skills/{apgge,game-design,procedural-graphics,technical-art,gameplay-programming,audio-ui-game-feel,asset-pipeline,game-qa,autonomous-refinement}/SKILL.md
  AMBP/                                      # AES compiled canonical refs ONLY
  contracts/domain/{game-brief,art-direction,recipe,visual-defect,evidence}.schema.json
  integrations/{aes,greenware,blender,material-maker,three,godot}/
  locks/                                     # TRC refs, provider lock + npm/python
  recipes/{geometry,materials,scene,animation,audio}/
  asset-library/                             # references, manifests, validated variants
  game-templates/{web-three,legacy-godot}/
  games/{breakwater-protocol,windforge-remake}/
  benchmarks/{reference,target,calibration,negative}/ # holdout externally sealed
  tests/{unit,property,journey,visual,negative,integration}/
  scripts/verify_evidence.py
  .github/workflows/pr-verify.yml
  evidence/                                 # references to AES record + raw (private)
  docs/{install,quickstart,delivery,rollback}.md
```

**邊界（L403）**：禁止大量空目錄架構先行、禁止 new core scheduler；按 WP 實際消費逐項建立。AMBP、checkpoints、canonical ledgers 由 AES 寫；APGGE contract 只描述 domain evidence 並引用正式 keys。原始來源 pin、secret、review labels/holdout 分離；歷史 evidence、LKG immutable，更新只新 revision。§8.2 `change_plan.tsv` 另列 `package.json + package-lock.json`、`scripts/check-toolchain.mjs`、`tests/*`、`benchmarks/*`、`dist/`、`protected trusted reporter/ruleset` 等新增／OWNER_CONFIG 路徑（L839–887）。

### 9.5 CI／安全／CheckRun Contract（L640–703、L889–900；全為 `[PROPOSED-NORM]`／`NOT_RUN`）

**`pr-verify.yml` 候選內容（L644–689）**：
- triggers：`pull_request`、`merge_group`、`workflow_dispatch`；`permissions: contents: read`；concurrency `apgge-pr-${{ github.ref }}`、cancel-in-progress true。
- `verify`（ubuntu-latest、timeout 20）：`actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683`（已知候選 SHA，尚未重新核實）＋`persist-credentials: false`；檢查 node/python version、`package-lock.json`／`package.json`、`node scripts/check-toolchain.mjs`；執行 `npm ci --ignore-scripts`、`npm run build`、`npm run test:unit`、`npm run test:negative`。安裝前 WP04 須建置 lock/scripts；無 lock/command fail；`--ignore-scripts` 後不可假稱含 native lifecycle 的 runtime 已測，必要 scripts 須先 review repo+lock/allowlist。
- `aggregate`（`always()`、needs verify、timeout 5）：`VERIFY_RESULT` 必須為 `success`，skip/neutral/cancel 不可當 PASS。
- 邊界：此 aggregate 僅 PR 工程回歸；整個 workflow 被 skip/cancel 時 GitHub skipped job 可能被視為 success（W13），故必須由受保護 ruleset 綁定獨立受保護 workflow／expected source App、無 paths/branches skip、merge queue `merge_group`；PR 不可改驗收 authority；cross-repo trusted acceptance reporter 對 exact SHA 發布 Final check；T18 測 skipped/missing/stale/manual bypass。沒有 protected ruleset/trusted reporter → CR10，不得 merge/release 正式通關。不得用 `pull_request_target`＋checkout PR code 取 secrets；Node/版本由 AES mise approved pins/immutable runner image，不在 workflow `curl | sh`。

**四個 required check 契約（machine_summary L803–808、checkrun_contract L891–900）**：

| required_check | event | producer | expected | degrade | state |
|---|---|---|---|---|---|
| APGGE PR gate | PR/merge_group | GitHub hosted aggregate / protected required workflow | exact same SHA real build+unit+negative；verify success；no skip | pending or failure；no protected merge | NOT_RUN |
| APGGE Trusted Full Scope | protected candidate/merge queue as policy | independent FDE Assure + trusted reporter（external to candidate） | HG01–HG14 exact semantic case evidence、signatures、environment、current commit | failure；no trust/skip means blocked | NOT_RUN |
| APGGE Mission Binding | protected candidate | AES trusted runner + Main canonical acceptance（reporter readback） | true AES FSAR + same-digest acceptance_binding and Mission accepted | FAIL-CLOSED；structural only not acceptable | NOT_RUN |
| APGGE Release Policy | protected release | owner-authorized publisher / trusted reporter | Mission accepted + full artifact/digest/signature rights owner release scope existence | failure；no public release | NOT_RUN |

**信任邊界（L900）**：前三個依 repo ruleset/queue policy 綁 expected app 且 exact SHA；Release Policy 只在 release protection required；PR 權限不應讓付費／release gate 常駐 fork。Full Scope/Mission 若要做 merge 保護而 merge_group 尚無合法 input，merge 保持 blocked；不得 fake skip pass。初期 private branch 施工不等 protected release。實際 settings 讀回後再定，CR10 未結。

**`scripts/verify_evidence.py` 可執行契約（L545–638）**：只驗結構完整性；`load()` 拒重複 JSON key；`sha()` 串流 SHA-256；`hexstr` 嚴格小寫 hex；`verify()` 要求 lock/result 的 `commit`（40）、`build_sha256`（64）、`oracle_sha256`（64）相同且 lock.commit 等於傳入 commit；`required_cases` 非空字串 list 且 unique；`cases_to_gates` exact 覆蓋 required_cases 且 mapping values 集合 = `HG01..HG15`；result cases exact-set、id unique；每 row `status=="PASS"`、`exit_code` int 0；raw 相對安全路徑（非絕對、無 `..`、非空、無 symlink、位於 root 下、非空檔）、不可 raw reuse；每 raw sha256 等於 row sha；成功回傳 `{"state":"STRUCTURAL_PASS_ONLY","can_accept_mission":false,"cases":...,"commit":...}`；任何例外輸出 `FAIL_CLOSED` 並 exit 1。**限制（L638）**：不驗 raw 語義／真執行／artifact bytes／oracle 本體／簽章 issuer／host trust／TOCTOU／hardlink；仍須 immutable read-only snapshot、trusted runner、實際 AES API；不能生成 HG15 Mission receipt。

### 9.6 OpenSpec／Compiler／AMBP contract

- **權威（L149、L387、L403、L707、L743、L900）**：`AMBP/` 只能是 AES compiled canonical refs，由真正的 PA-ASES Compiler 產生，不由候選手寫或模型自簽；OpenSpec／OIRP／AIKD／AMBP／CEE／SBB／RCA 等共享 engineering contract 歸 AES 正式狀態（L1359）。PA Compiler 必須用 WP00 發現的 approved entrypoint；contract unavailable 即停（L707）；不得直接 import/call 未驗證 AES internal API（L307）。
- **Exact-case／gate lock（L514–515、L543、L581–617）**：真實 gate lock 由獨立 owner-approved compiled contract 投影，不是 candidate 提供。Shape 為 `{"build_sha256":"64 hex","oracle_sha256":"64 hex","commit":"40 hex","required_cases":["HG01.intent",...],"cases_to_gates":{"HG01.intent":"HG01",...}}`，不接受 null／示意值；result shape 是 build/oracle/commit＋cases（id/status/raw/sha256/exit_code）exact-set。`OIRP atoms → active requirements → case/task` 必須 exact coverage；每個 mandatory requirement 對應必要 case 和 task。
- **AMBP bundle 檔名／四 PACK 格式**：來源藍圖只稱「真四 pack/compiler」「AMBP exact cases and frozen oracles」「AES compiled canonical refs ONLY」，**未在本藍圖列出** `bundle.json`、四個 PACK 名稱、`dag.tsv` 的精確 schema、digest 演算法或 OpenSpec 2.4.1 具體 OpenSpec 文件格式；這些屬 WP00 對 AES／Compiler 真實 host/schema 讀回與當前任務 GOAL 的交付約束（見 §11），A1 不補造。
- **不可假介面**：AES CLI 僅藍圖 shown 預檢命令 `python -B -m aes version`、`python -B -m aes loop status`、`python -B -m aes loop audit --out evidence/preflight/aes-loop-audit.json`（L301–305，R2 audit structural-only）；正式 trust binding 須 WP00 發現 actual supported CLI/SDK（L710）。`change_plan.tsv` 中 `AMBP/` 是 `GENERATE_BY_AES (WP02)`，不是候選 ADD（L846）。
- **AGENTS 薄入口（L507–522）**：完整 original playable demo；AES 唯一控制面與真 grants/leases/schema；prefer existing qualified tools/recipes；strict source/seed/pin＋Hybrid separate；freeze active requirements/target/oracles/cases/holdout；maker/reviewer 分離、真 playtest/GPU；defects 留 red evidence、isolated patch、same oracle、reject regression、reconcile effects、same Goal resume；missing evidence/rights/auth→BLOCKED／預算停；deliver clean-build playable＋provenance；未獲 artifact-specific Owner grant 不 publish／改 external repo。

---

## 10. 來源檔案 SHA-256／行數／關鍵章節行號

### 10.1 控制文件與三份來源（A1 實際讀回）

| 檔案（絕對路徑） | Bytes | Physical lines | SHA-256（小寫） | 對帳 |
|---|---:|---:|---|---|
| `C:\Projects\Agent_Workspace\APGGE_Workspace\GOAL.md` | 3,735 | 64 | `8e7a3c962ce3eecdb0ed8aec0764733d7233521594904b6c0effcfc631b2d363` | 控制文件；A1 已全文讀取。 |
| `C:\Projects\Agent_Workspace\APGGE_Workspace\PLAN.md` | 3,788 | 56 | `de64c8baa3fab47c2e6d9d1631386831d65725291e2301fb690892d8f01b7bcd` | 控制文件；A1 已全文讀取。 |
| `C:\Projects\Agent_Workspace\APGGE_Workspace\source\APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` | 163,711 | 1,849 | `12b36b20704e65eb7b1e1871e5c1a75c6723cd92fc8fed42c84ef85af4774e00` | 主來源；A1 逐行 L1–1849 全文讀取。 |
| `C:\Projects\Agent_Workspace\APGGE_Workspace\source\APGGE × AES_討論.md` | 386,567 | 7,771 | `ba9408359825954690cc0a637a79bce734cb09ece60138634a3b543e3299bd71` | 與藍圖附錄 D N0（L1373：7771 行、同 hash）一致。 |
| `C:\Projects\Agent_Workspace\APGGE_Workspace\source\CNPGP_PGF & AVD_重構升級_討論-1.md` | 459,045 | 10,433 | `f726ee473565b0de230094754bf2047472dc1fb5030faf7cfe789d4e38ea802d` | 與藍圖附錄 D N7（L1380：10433 行、同 hash）一致；藍圖內舊名為 `07-CNPGP_PGF-AVD_-_-1.md`。 |

> 行號以 PowerShell `Get-Content -Encoding UTF8` 實讀行序（1-based；對應藍圖附錄 D 的 LF 行號口徑）。`GOAL.md`/`PLAN.md` 為本次任務控制文件，不是 APGGE 產品來源；其 sha256 為 A1 工作快照。

### 10.2 主藍圖關鍵章節行號（`APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md`）

| 行號 | 章節／用途 |
|---|---|
| L1–28 | 標題、FAIL-CLOSED verdict、Summary、證據狀態字典 |
| L30–49 | Inputs Manifest N0–N7/U/R1–R3/缺失外部 artifact |
| L51–99 | Authority Stack、RCA 根因樹、歷史衝突 Comparison、Repo 實況與抽取白名單 |
| L101–123 | 2026 SUPPORT evidence W1–W15 與歷史候選 |
| L125–149 | Integrated Solution／四資料面與主架構圖 |
| L151–165 | 九 Skills（一入口＋八專業） |
| L167–188 | External-first 工具鏈、候選順序、Provider 生命週期與 R/A/B |
| L190–200 | 五層 PG、Strict Code-Native 定義、首場原創 layout 與視覺預算候選 |
| L202–243 | 配方工作台、Greenware CLI 候選、recipe YAML、cache/provenance |
| L245–276 | Art Direction、Reference/Target/Golden、AVD 校準、240-case 與 JIT 視覺評審 |
| L278–295 | 完整生產 12 階段 S01–S12、playability/NPC 最低範圍 |
| L297–307 | CAC C01–C12 語義轉接、AES 預檢命令、版本／pin 實況 |
| L309–376 | 雙 LOOP A/B、B0–B6、E01–E12、checkpoint、Event/permission matrix、Degrade Matrix |
| L378–403 | Repository layout 與 authority 邊界 |
| L405–436 | 26 個 WP 節點（WP00–23＋08a/13a）、依賴、Gate、M0–M5 |
| L438–446 | Benchmark A/B/C |
| L448–468 | 六 Oracle、六品質領域、15 Hard Gates exact acceptance／必拒 |
| L470–499 | 24 回歸測試 T01–T24 與 additive exact cases 指示 |
| L501–712 | 可套用 AGENTS／config／exact-set contract／verify_evidence／CI／施工 sequence |
| L714–739 | CR01–CR20 與全 OPEN 裁決 |
| L741–900 | machine_summary.json、change_plan.tsv、checkrun_contract.tsv |
| L902–967 | 附錄 A：PG01–PG60 |
| L969–1052 | 附錄 B：歷史 60 Q 路由、舊 HG ID caution |
| L1054–1364 | 附錄 C：歷史工具逐列處置 |
| L1367–1412 | 附錄 D：來源 hash 表、Locators、決策／義務追溯矩陣 I01–I16 |
| L1414–1828 | 歷史 review index（N0–N7 章節定位） |
| L1831–1849 | 附錄 E CKRS evidence axes／limitations；附錄 F 可重放局部檢查 |

### 10.3 兩份討論來源的關鍵章節行號

**`APGGE × AES_討論.md`（N0；7,771 行）**

| 行號 | 章節／用途 |
|---|---|
| L9–32、L1478–1498、L2948–2970、L4118–4135、L4789–4808、L5788–5801 | 各輪 Owner Prompt 邊界（與藍圖 L37 對應） |
| L53–785 | Saltline 程序化圖形技術深度研究與 CNPGP 工程整合 |
| L1530–2947 | Saltline 級客觀驗收與自主品質進化 LOOP |
| L2998–4117 | 無歷史包袱重構：External-First／Saltline 級程序化圖形／自主視覺驗收 |
| L4198–4788 | PGF／AVD 深度重構鑑定 |
| L4840–5787 | 新世代 APGGE 獨立建構、命名、AES 全棧整合與非目標 |
| L5848–7768 | 最新《APGGE × AES 全域工程整合與執行方案》 |
| L6196–6212 | 歷史方案衝突正式處置（N0 最新裁決） |
| L6380–6537 | 第六篇：程序化圖形直接生產（五層、PG01–60、Code-Native） |
| L6538–6668 | 第七篇：程序化資產生產與 Greenware 整合／recipe contract |
| L6669–6824 | 第八篇：AI 美術指導、視覺監督、Art Contract、校準 |
| L6825–6896 | 第九篇：完整遊戲生產與使用者體驗 |
| L6897–6991 | 第十篇：AES 全棧整合規格、能力矩陣、四接面、前置檢查 |
| L6992–7057 | 第十一篇：自主品質改善、雙 LOOP 與停止／回滾 |
| L7058–7127 | 第十二篇：六品質領域、六 Oracle、15 HG、負測 |
| L7128–7296 | 第十三篇：A/B/C 三層 E2E＋DOGFOOD |
| L7297–7396 | 第十四篇：Repository 與封裝 |
| L7397–7464 | 第十五篇：完整工程 Work Packages |
| L7465–7549 | 第十六篇：首輪施工命令與 Agent 契約 |
| L7550–7615 | 第十七篇：成本、效能、低磨合 |
| L7616–7644 | 第十八篇：風險、阻斷、治理 |
| L7645–7678 | 第十九篇：最終交付驗收契約 |
| L7679–7727 | 第二十篇：研究裁決與證據邊界 |
| L7728–7771 | 第二十一篇：最終整合藍圖 |

**`CNPGP_PGF & AVD_重構升級_討論-1.md`（N7；10,433 行）**

| 行號 | 章節／用途 |
|---|---|
| L91–532 | 美術／視覺生產重大失敗 RCA、截圖鑑定、根因鏈 |
| L300–438 | Oracle semantic mismatch 的直接程式碼證據 |
| L442–503 | Golden Art 循環驗收問題 |
| L533–782 | 最新外部研究、Dream Loop、美術生產路線 |
| L920–1133 | Visual Target Contract、Visual Semantics、AD-VQA v2、PDQS/HG 修補、負向案例庫 |
| L2321–2698 | LOOP A/B、visual provenance map、缺陷契約、Pareto、SQA、hard gates、反自我欺騙、收斂 |
| L4379–4423 | AVD 三項修正、DeepSeek 視覺監督、獨立審查與風險觸發 |
| L4483–4635 | AVD-LANE 架構、責任、Visual-to-Code／Code-to-Visual |
| L5936–5958 | Code-Native 重新定義與 Hybrid 邊界 |
| L6298–6346 | 八個美術審查點與 JIT 觸發、AES 全棧參與美術生產 |
| L7400–7436 | Godot vs Three.js：雙 Runtime Profile 裁決 |
| L8576–8594 | Verified Visual Capability／validated recipes |
| L8796–8886 | 雙 LOOP 強化、美術能力固定基線與動態改善 |
| L9517–9679 | PGF 五層、PG01–PG60 完整能力矩陣 |
| L9683–9770 | 外部成熟技術與工具鏈選型（含不應新增技術） |
| L9810–9954 | AVD 統一 DeepSeek V4.1 Flash、同模型獨立監督、AES 深度複用 |
| L9979–10174 | A/B/C 三層驗收、三種視覺基線、正式雙 LOOP 強化 |
| L10178–10222 | 完整工程施工工作包、里程碑 |
| L10317–10433 | 工程風險、研究限制、最終綜合鑑定 |

---

## 11. Missing／Conflict／UNVERIFIED 清單（Main 必處理，不得升格 PASS）

### 11.1 Conflicts／authority drift（必須裁決或記錄，不默默解衝突）

| ID | 衝突／差異 | 精確內容與處理要求 |
|---|---|---|
| C-02 | CKRS pin vs mounted | 藍圖 L307/L1833：product pin CKRS 0.6.0（tree `6ec12a…`）vs mounted CLI 0.7.0（tree `5419ce…`）；來源明禁寫兩者相容。**處理**：WP00 Owner 核准 pin change 或原版授權安裝；研究期間只可標 LIMITED 0.7 CLI；不得冒稱按 0.6.0 完整／正式合規（CR01、Degrade Matrix）。 |
| C-03 | 模型／角色配置歧義 | 歷史 Owner 曾要求 same-model roles；N0 最新提案主張 Codex 施工＋DeepSeek V4.1 Flash 視覺審查；藍圖 L274 明言 Codex 是 host/control 非固定模型，CR02 未決；W11 alias `deepseek-flash` 目前映 V4.1-Flash-1214 不是 AES host attestation。**處理**：WP00 真相容／實際模型 ID／protocol／工具／vision probe／成本；不得猜或偷換模型（CR02–03）。 |
| C-04 | 公開 process repo vs private product repo | 藍圖 L383 提議 private new repo、LICENSE 無預設 OSS／Owner decision（CR19），L711 明禁當輪 publish；本次任務 Owner 明確授權建立公開 GitHub repo `shw097-team/APGGE` 放執行過程／證據／產物供參照。**處理**：公開許可僅覆蓋本次 process artifacts；APGGE 產品 release、第三方 assets、raw private evidence、secrets、LICENSE/OSS 仍須另行 Owner grant；不得把產品公開發佈或任何私有／憑證資料推上公開 repo（CR05、CR17、CR19；藍圖 L355、L734）。 |
| C-05 | `WP00–WP23` 數量 vs 表列 | 標題「24 Work Packages」＋WP00–WP23 24 個編號，但表含 `WP08a`、`WP13a` 兩個前移拆分，共 26 個 DAG 節點（L405–436）。**處理**：DAG、tasks、case map 必收 26 節點，不可漏 08a/13a；說明 24 編號＋2 前置 split。 |
| C-06 | `E0–E12` 命名 | 來源只有 `E01–E12`（L325–338），無 `E00`。**處理**：按 E01–E12 編譯；如任務文字寫 E0–E12，標註「來源無 E00」，勿捏造。 |
| C-07 | 歷史 HG/Q 同名不同義 | 藍圖附錄 B L1036–1052：N4 舊 HG01–HG15 是舊義務（例舊 HG01 目標平台啟動），不得與 §6.4 新 HG01 Intent 等混用同一 ID。舊 60 Q 只作 requirement candidate（RCC/FSOC exact case map）；85.20/75/80 不沿用。**處理**：新舊 namespace 分離；歷史 PASS/分數不得帶入新 build。 |
| C-08 | 工具狀態語義 | 附錄 C 有「按 §4.3 候選／主條件路徑；TRC_NOT_RUN」與「DEFER/REFERENCE；需要時 SBB」；前者仍非 Active/Qualified，舊「SELECT」不是資格（L1056）。**處理**：AMBP 不得把引用、候選或歷史 SELECT 寫成已安裝／QUALIFIED；缺實際 TRC receipt 即 CANDIDATE/NOT_RUN。 |

### 11.2 Missing（目前無可核驗 artifact／須後續 WP 或 Main 補齊）

| ID | 缺失 | 影響／必要動作 |
|---|---|---|
| M-01 | 真實 AES/PA Compiler/FDE/CKRS 版本、tree、manifest、schema、trust policy、compatibility tests、CLI 入口（CR01） | WP00 唯讀讀回；未讀回不得寫正式規範／接合。 |
| M-02 | OpenSpec 2.4.1 具體格式、AMBP 四 PACK／`bundle.json`／`dag.tsv` 精確 schema、digest 算法、Compiler entrypoint | 藍圖未定義；現行 GOAL 要求的 bundle 檔名與 digest 可重算須由 Main 依真正 AES Compiler / 任務規範編譯；不可自造假 API。 |
| M-03 | 真正 APGGE repo bootstrap、 compiled exact-case bundle、實際 build／gameplay／GPU 旅程（CR07–08） | 目前不得宣稱產品存在、可運行或 Mission ACCEPTED。 |
| M-04 | 真實 AES EDL/FSAR/Mission trust binding、trusted runner registration、accepted receipt、LKG/rollback（CR11） | 只能用 `STRUCTURAL_PASS_ONLY`；正式 accepted 需 AES。 |
| M-05 | 所有外部工具實際安裝、pinned version/ref/hash、license、probe、negative、consumption、rollback receipts（CR04–05） | 全部 provider 僅 CANDIDATE/NOT_RUN；不能稱 QUALIFIED/ACTIVE。 |
| M-06 | 240-case calibration 集、Owner/人類標註、independent reviewer、未校準模型輸出、threshold freeze（CR09） | 視覺 gate 保持 HOLD；不得預設 VLM 判決。 |
| M-07 | 凍結 Art Contract／Reference／Target／Golden pack、授權 reference、Windforge 授權 assets 清單（CR05–06） | B 可 HOLD；不得取用未授權 CNPGP 素材；不得自製 Golden。 |
| M-08 | 目標硬體／GPU/driver/profile、frame/load/memory/controls 預算（CR08） | 無 target profile 即 HG12 不可 PASS；軟體 smoke 非 GPU evidence。 |
| M-09 | 真正 GitHub 公開 repo（本次任務另授權建立）、protected ruleset、expected source App、trusted reporter、merge queue、Action SHA 來源核實、protected release environment（CR10） | CI 草稿只是候選；不能宣稱 required checks 已保護或 any CI pass 未經驗證。 |
| M-10 | N4 內引用但本輪 corpus 未掛載的舊文件：《CNPGP_升級_討論.md》《AES-CKRS_升級藍圖.md》《AES-PA-ASES_升級藍圖.md》《AES_全域藍圖.md》（CR14） | 不得當直接證據或自行讀無關 Library；需授權原文或消除依賴。 |
| M-11 | APGGE 名稱／法律／商標／LICENSE 決定、第三方模型資料傳輸與公開 release 授權（CR17、CR19） | 只能 internal codename／private；不得自動開源或公開發佈產品。 |
| M-12 | 每個 material claim 的兩個獨立來源、CKRS formal evidence axes 完整 closure 與 reverse semantic audit（CR13、CR18） | 保持 UNVERIFIED／supportive candidate；不得自稱 formal VERIFIED。 |
| M-13 | 精確 WP write scope：`WP13a`、`WP07`、`WP08` final contract、`WP10`、`WP11`、`WP19` recipe delta 等未在 change_plan 明列 | Main 在 Compiler exact tasks 補齊 allowlist/write paths；不得靠猜測授權寫整 repo。 |
| M-14 | 所有 A/B/C 三作品（Breakwater、Windforge remake、sealed unseen）與 sealed holdout（CR12） | 全部 NOT_RUN；不得用設計文字冒充產品 proof。 |
| M-15 | 真實產品 SBOM／授權 notices／attestation／簽章／publisher identity（CR11、CR14、W14） | 仍 MISSING；不能虛構 SLSA level 或 signed release。 |
| M-16 | 本次 A1 子代理僅讀 3 個來源＋GOAL/PLAN；未將 canonical AMBP、其他 workstream 或 Main 整合結果寫入本檔 | Main 需合併 A2/A3/A4/A5 與自身檢查，勿把本檔當 final AMBP 或完整 semantic closure（CR18）。 |

### 11.3 UNVERIFIED／不得升格正式 PASS 的主張

| ID | 主張／狀態 | 正確標記 |
|---|---|---|
| U-01 | 藍圖所有 60 PG、15 HG、24 T、60 Q、CR01–20 目前均未執行／未關閉（L904、L468、L470、L971、L739） | `NOT_RUN`／`CR_OPEN`；不得寫 PASS。 |
| U-02 | R1/R2 README 聲稱的 85.20、15/15 HG、75 QA calls、40 gameplay、90 pytest、23 GPCR、8/8 qualified-consumed | `SUPPORT`／READ ONLY；TEST_ENV_ONLY/STRUCTURAL、host authenticity false、formal qualification false；不可搬為 APGGE PASS（L97）。 |
| U-03 | R1/R2/R3 僅 README blob readback，非本輪完整 repo 原始碼審計或執行（L1833） | `[SUPPORT]`；不得當 source audit 或 provider qualification。 |
| U-04 | W1–W15 外部交叉核證只支持窄主張；W7 Greenware/Kiln 同開發者不計兩獨立來源；W8 社群 votes 非品質；多數工具成熟度未雙來源證 | `[SUPPORT]`/`[UNVERIFIED]`；不得成正式 evidence qualification。 |
| U-05 | 240-case judge 門檻（≥90/95/90/90/85/85/schema100）、denominator=0 fail；visual 30/gameplay25/controls15/AV10/stability10/completeness10 權重；1920×1080 60fps／p95≤16.67ms；plateau=3；A 10–20 分鐘、30 家族/16 材質/40 labels；cross-game ≥2 consumers | 全部 `[PROPOSED-NORM]` 待 Owner/AES freeze；不是已達標，也不保證跨 GPU／題材。 |
| U-06 | Saltline 的完整技術、資產生成方法、品質能力（W1）；Greenware 0.1.5 產品成熟度與 CLI 參數（W7/R3）；ThreeNative WebGPU/no WebGL2/模板漂移（W8）；Rapier/Yuka/recast 整合與效能（W10） | `[UNVERIFIED]` 或窄 `[SUPPORT]`；未在本機 probe，不宣稱已安裝／可用。 |
| U-07 | DeepSeek V4.1 Flash vision、tool、structured output、quota、privacy、成本與 alias/model mapping（W11、CR03） | `[UNVERIFIED]` 未實際 API/host 捕獲與校準；不得用預設 VLM 判決。 |
| U-08 | CKRS 目前 CLI 0.7.0 的 mechanical inventory、search、targeted deep reading、7/7 project sources、5/5 dimensions | 僅機械覆蓋；非 semantic 完備、非 formal evidence verify；四個 axis 為 PARTIAL/PARTIAL_MANUAL（L1833、L1848–1849）。 |
| U-09 | `scripts/verify_evidence.py` 與三 JSON/AST/synthetic fixture 的局部檢查結果（1 positive structural only、8 negative reject） | `STRUCTURAL_PASS_ONLY`／`TEST_ENV_ONLY`；無真實 AES 或遊戲測試（L1848–1849）；`can_accept_mission=false`；不得當 HG15 或 release PASS。 |
| U-10 | 所有工具/技術/工作流選型的完整語義覆蓋、社群熱度、近期活躍與成本效益 | `[UNVERIFIED]`／`[SUPPORT]`；CR13/16/18 未關；不能宣稱「全社群最熱門／無須試錯／共識最佳」。 |
| U-11 | Windows／跨 FS 交易等價、TOCTOU/hardlink/併發寫入、host trust、簽章 issuer、artifact bytes | 藍圖已明列未由 local verifier 覆蓋（L340、L638）；需真 trusted runner／immutable snapshot／AES。 |
| U-12 | 公開 GitHub repo 建立後之任何 remote readback／CI 狀態 | A1 抽取當下尚無結果；Main 必須以實際 remote SHA/tree/檔案數/bundle digest/CI readback 為準，不可在這裡預填 PASS。 |

### 11.4 Main 編譯交接檢核（本抽取稿可直接映射，但不是 PASS）

- [ ] I01–I16 → active requirements → exact cases／tasks（HG01），不得漏 Owner 原意。
- [ ] 全 DAG 收 `WP00–WP23 + WP08a + WP13a`（26 節點）、M0–M5、依賴／gate／write scope／JIT trigger；無 cycle/orphan/dangling。
- [ ] 15 HG exact acceptance／必拒、60 PG 名稱/候選/locator、60 Q legacy route、24 T、CR01–20 全部可追溯且狀態不冒充 PASS。
- [ ] 六 Oracle、六品質領域、雙 LOOP、B0–B6、E01–E12（無 E00）、事件權限矩陣、degrade matrix、RACI、單一 Owner/Main／AES 唯一控制面完整。
- [ ] 工具/技術/工作流全部具名＋狀態（QUALIFIED/CANDIDATE/DEFER/REFERENCE/BLOCKED/NOT_RUN）＋owner＋rollback＋防降級；未 qualification 不得 Active。
- [ ] `bundle.json`、四固定 PACK、`dag.tsv`、digest/file SHA-256 可重算；無 placeholder、無自簽、無假 receipt、無第二 scheduler／state machine。
- [ ] 所有未決 CR、版本漂移、公開 repo vs 私有產品、OpenSpec/Compiler schema、WP write scope 缺口，均在交付中明列狀態／owner／阻斷，不以虛構 PASS 關閉。
- [ ] 本次工作若有任何 FAIL_CLOSED → RCA／最小修補／全量回歸；不得降門檻。A1 自身未進行 canonical 編譯、產品執行或 remote release，僅交付本抽取稿。
