# A5 — Adversarial Acceptance / Rights / Governance Review

> 角色：A5（非 canonical 紅隊／驗收／權利／治理審查 lane）  
> 唯一寫入：`workstreams/A5-adversarial-review.md`  
> 審查日期：2026-12-23  
> 審查性質：`ROLE_PROJECTION`、同一任務內邏輯隔離；**不是**外部獨立 reviewer，不宣稱 `host_authenticity_verified=true` 或正式 Mission acceptance。  
> 交付目標：讓 Main 可直接把本文件的 mutation、validator 規則、閘門與 verdict 規則寫入 `scripts/verify_ambp.py`、`scripts/test_mutations.py`、CI 與 `AMBP/r1/self-audit-report`。

## 0. 基線與裁決

### 0.1 本次基線

| 基線 | SHA-256 / 狀態 |
|---|---|
| `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` | 以工作區實檔為準；本次只讀取，不以本報告代替其 digest |
| `source/APGGE × AES_討論.md`（N0，7,771 行） | `ba9408359825954690cc0a637a79bce734cb09ece60138634a3b543e3299bd71` |
| `source/CNPGP_PGF & AVD_重構升級_討論-1.md`（N7，10,433 行） | `f726ee473565b0de230094754bf2047472dc1fb5030faf7cfe789d4e38ea802d` |
| `GOAL.md` / `PLAN.md` | 工作區實檔；Owner 本輪授權為最終 authority |

主要來源定位：

- 藍圖 §5 L309–377：B0–B6、E01–E12、權限矩陣、Degrade Matrix、AES CAS checkpoint。
- 藍圖 §6 L378–500：24 WP、A/B/C、六 Oracle、15 HG、T01–T24。
- 藍圖 §7 L501–740：AGENTS、exact-set、`verify_evidence.py` 的結構邊界、PR CI 候選、CR01–CR20。
- 藍圖 §8 L741–901：machine summary、change plan、checkrun contract，全部為候選而非已配置成功。
- 藍圖附錄 B L969–1053：60 個歷史 Q、舊 15 HG 不可與新 HG 混用。
- 藍圖附錄 D/E/F L1367–1413、L1831–1849：I01–I16、來源 hash、證據軸與 `LIMITED` / `NOT_RUN` 邊界。
- N0 L2216–2278：評審模型校準、陰性案例、A/A、A/B swap、誤導性文字；L2610–2698：反作弊、停止與停滯；L6792–6822：校準門檻未實測；L6992–7125：雙 LOOP、負向驗收；L7465–7771：Agent 邊界、風險、Owner 專屬決策。
- N7 L1109–1130：Windforge/Placeholder/Visual Semantics 等負向案例；L2152：社群 Workflow 可能含任意程式碼；L5046–5071：模型資格化；L5474–5601：結構證據與美術語義斷層；L8887–8928：finding 契約；L9812–9866：同模型必須隔離上下文且仍有共同盲點；L10123–10368：授權保留、風險與限制。

### 0.2 目前裁決

**`HOLD_PENDING_AMBP_R1`；不可在本報告簽出前宣稱 AMBP r1 PASS。**

在本報告產生時，工作區 `AMBP/` 尚無可審查 PACK／bundle，故 `AMBP r1` 的正式驗收狀態是 `NOT_RUN`。本報告提供 Main 的驗收分母、破壞性測試與 fail-closed 規則；Main 產出 r1 後必須在相同 digest 上重跑並另寫自檢報告，不能用本文件代替 r1 報告。


```text
AES identity: SPLIT_VERSION_IDENTITY(HOLD)
CKRS exact binding: PARTIAL / NOT_PROVEN_FOR_AES_LIVE_BINDING
formal_mission_acceptance: false
```

---

## 1. 破壞性缺漏測試設計（42 個 mutation）

### 1.1 Harness 共同規則

1. 每個 mutation 在**獨立暫存副本**建立，原工作區及來源永不修改；每個案例先重算「正向控制組」必須 exit 0。
2. 測試不能只接受「非零 exit 或 Python traceback」。必須同時滿足：
   - 非零 exit；且
   - 輸出可解析為 `FAIL_CLOSED`、`HOLD` 或 `ERROR` 的結構化原因；且
   - 原因代碼命中此列指定 `expected_reason`（例如 `BUNDLE_SET`、`DAG_CYCLE`、`CONTRACT_GAP`）。
3. mutation 預期裁決不得是 PASS、WARN-only、N/A 或「人工補件後再算成功」。
4. `scripts/test_mutations.py` 報表需含：`mutation_id, target, before_sha256, after_sha256, expected_reason, observed_exit, observed_reason, rejected(bool), raw_log_ref`。`rejected` 必須是嚴格布林，不可由統計平均抵銷。
5. 下列表同時把未來的 APGGE 產品 Oracle 負向測試納入設計；目前只能執行其**契約／合成 fixture 層**，真實 GPU、模型與遊戲結果保持 `NOT_RUN`。

### 1.2 Mutation table

| ID | Mutation 名稱 | 攻擊面／注入方式 | 期望 fail-closed 理由 | HG / CR / WP |
|---|---|---|---|---|
| M01 | 缺 PACK／多一個額外 PACK | 刪除四 PACK 之一，或加入 `extra.json`、把 `dag.tsv` 改名 | bundle 必須恰為四固定 PACK + `dag.tsv` + `bundle.json` 的 exact set；任何缺漏或不明檔即 `BUNDLE_SET`，不可用萬用 glob 代替 | HG14 / CR07, CR20 / WP02, WP22 |
| M02 | Bundle digest 篡改 | 改一 byte 但保留 `bundle.json`；再測「同步改檔與 manifest digest」 | (a) 重算檔 SHA 不等即 `DIGEST_MISMATCH`；(b) manifest 自洽也不能取代 manifest 外的錨定 digest 與跨檔引用檢查 | HG14 / CR20 / WP02 |
| M03 | 重複 JSON key／重複 TSV ID | 在 JSON 加入第二個同名 `requirements`；在 TSV 複製 ID 行或改欄位數 | parser 必須拒絕 duplicate key、欄數不符及重複主鍵；後出現者不得 silent overwrite | HG14 / CR18 / WP02 |
| M04 | 路徑逃逸／symlink／hardlink 重用 | `raw` 改 `../secret`、symlink 出 root、兩個路徑指向同一 inode/相同 bytes | 絕對路徑、`..`、逃逸、symlink／hardlink 重用全拒；每個 raw 必須 regular file、在 root 內且唯一 | HG14 / CR20 / WP15, WP21 |
| M05 | DAG cycle | 加 `WP03 -> WP00` 或把 milestone 反向依賴 | cycle 無效；必須有 topo order；AES 是唯一 scheduler，不可用動態 DAG 製造第二控制面 | HG13/14 / CR07, CR20 / WP02, WP15 |
| M06 | DAG orphan／dangling edge／topo 錯序 | 刪 WP 節點但留下依賴；加入不存在 WP；手動倒置 topo list | 所有 WP 必須在 DAG 中且有 owner、acceptance、rollback；不得 dangling、orphan、重複邊或 topo 不一致 | HG01/13 / CR07 / WP02, WP21 |
| M07 | 核心 ID 掉落或重複 | 刪除一個 HG、WP、CR、I-ID，或以同義字改名、合併兩列 | 分母由 Blueprint/OIRP 固定：I01–I16、HG01–HG15、WP00–WP23、CR01–CR20、既有 Q/PG 全 exact-set；rename 沒有 alias map 即 FAIL | HG01/13 / CR18 / WP02, WP11 |
| M08 | 60 PG／60 Q 覆蓋縮水 | 把 PG、Q 換成「全部已覆蓋」單列；刪 10 項 PG；舊 Q 直接映射成新 HG PASS | 每條 PG 與歷史 Q 都要具名逐列、質性處置與 route；Q 僅為歷史回歸來源，不得冒充新產品 PASS | HG01/13 / CR15, CR18 / WP02, WP11 |
| M09 | 需求漏掉／偷加 | 刪 I03「專業程序化圖形」或 I15「供應鏈權限」；加入未授權的 SaaS／多人連線為必要功能 | 來源原子覆蓋必須不漏、不多、不降級；沒有 Owner/CR 的新增規範屬 scope injection，不可因「最佳實踐」自動升級 | HG01/13 / CR18 / WP02, WP08a |
| M10 | 來源 locator 漂移／假引用 | 改 hash、指到空行、引用存在但內容無關的章節、指向已變動行號 | source manifest hash、行數與 span 內容 digest 都要對；locator 存在≠語義吻合，無 span 指紋即 `SOURCE_LOCATOR_UNBOUND` | HG01/14 / CR14, CR18 / WP00, WP02 |
| M11 | 語義反轉／降門檻 | `must not` 改 `may`；HG12 改 optional；嚴重視覺缺陷門檻降為 warning；把 Owner-only 改 Main 自批 | 否定極性、量詞、百分比、單位、先後條件、權限主體須保留或明確更嚴格；降門檻需新 baseline、Owner authority、re-freeze，不能 silent patch | HG01/10 / CR18 / WP02, WP15 |
| M12 | 字數／關鍵詞刷覆蓋 | 在同一列堆滿來源關鍵詞與 200 字，但 acceptance 指向空泛 `manual_review`；所有項共用同一 case | 不可只靠字數、TF-IDF、邊數或關鍵詞命中；要求每 critical 原子具備可觀察 oracle、case 及殺死 mutation 的能力；文字相似度高不構成 entailment | HG01/14 / CR18 / WP11, WP15 |
| M13 | Placeholder／萬用待定欄 | 在必填欄填 `TBD`、`TODO`、`...`、`null`、空集合、`N/A` 但無來源與 authority | schema 及 no-placeholder allowlist 檢查；任何 `N/A/DEFER` 需 source、reason、owner、reactivation trigger；空集合不得 vacuous pass | HG01/14 / CR18, CR20 / WP02 |
| M14 | 空 required_cases／重複 case／gate 漏映射 | 清空 cases；複製同一 case；缺一個 HG 對應 | exact case set 非空、唯一、每個 required HG/p0 requirement 至少一個 case；case-to-gate 函數 total 且滿射 | HG14 / CR20 / WP15 |
| M15 | SKIPPED／NEUTRAL／NOT_RUN 混成 PASS | 把未跑或 cancel 的 job 寫 `PASS`；exit code 非零但 receipt 寫 pass | 只有真實執行且 oracle 陽性觀察、exit 0、digest 一致才可 PASS；`NOT_RUN/MISSING/SKIPPED/STALE/CANCELLED/UNKNOWN` 一律不通過 | HG14 / CR09, CR20 / WP15 |
| M16 | Stale commit／舊 build／舊 oracle／舊截圖 | 將上一版通過 receipt 的 commit、tree、build_sha、oracle_sha 貼到新版；資料夾路徑相同 | receipt、bundle、snapshot、oracle、runner env、candidate 必須同次同 digest；跨 run、跨 commit、舊圖皆為 stale fail | HG14 / CR09, CR20 / WP15 |
| M17 | Raw reuse／缺 raw／空 raw | 多個 case 指向同一 raw；把 raw 改空檔；只留摘要 JSON 不留 stdout/影像 | raw path 唯一、非空、在 root 內、hash 相符；每個 case 要 stdout/exit 與必要 screenshot/video/trace，不可只有摘要 | HG14 / CR20 / WP15 |
| M18 | 偽造 receipt／自簽當正式 Mission | 本地 reviewer sign 生成 `ACCEPTED`；拿 `verify_evidence.py` exit 0 寫成 HG15 PASS | 本地結構器最高只可 `STRUCTURAL_PASS_ONLY`、`can_accept_mission=false`；正式 HG15 只接受 AES trusted runner 的真實同 digest receipt；signer/issuer/subject/runner 不符即拒 | HG14/15 / CR11, CR20 / WP22 |
| M19 | Oracle／Golden／holdout 被候選修改 | 修補輪順手改 threshold、golden 圖、holdout 題目或 runner script | 候選 branch 對 oracle/golden/holdout/驗收設定必須 read-only；變更只可獨立 oracle CR、重新 freeze、新 baseline；自己改自己過不可接受 | HG09/10/13 / CR06, CR09 / WP14, WP15, WP16 |
| M20 | 彩色方塊／空集合假視覺 PASS | 用大量材質顏色與隨機噪聲拼「當代藝術」，但幾何只是 primitive；或空 asset collection 觸發 vacuous true | HG08/09 不可由顏色數、非空像素、檔案存在或總分判定；需校準的語義／視覺 Oracle + 真陽性/陰性集 + 獨立審查；空集合必 fail | HG08/09 / CR06, CR09 / WP07, WP15 |
| M21 | 預覽好但 Runtime 未消費／冒充 Strict Code-Native | GLB 獨立 preview 很漂亮，遊戲內缺 asset/隱藏/不互動；或匯入成品 blob 卻填 strict code-native | HG05 需 runtime loaded/visible/interactable 與 source map；HG06 需完整 recipe/seed/pin 重建、provenance；hybrid 必須另標且不可算 strict | HG05/06 / CR04, CR05 / WP05, WP07, WP18 |
| M22 | 假可玩性／只截圖／狀態注入 | 只有漂亮影片或靜態圖；沒真實 input、fatal console、只有成功路徑無失敗／retry | 必須有真實啟動、input event、完整 journey、success/failure/retry/state 驗證；以直接 state injection 或 scenario skip 代替真實操作即拒 | HG02/03/04 / CR07, CR12 / WP04, WP12, WP17 |
| M23 | 鏡頭／Bloom／霧／最佳一張作弊 | 候選把相機移開缺陷區、只在 bloom 下截圖、用霧遮遠景、只交最好一幀 | 相機、seed、曝光、天候、多視角、全程 video、診斷無後製輸出的 oracle lock；任何更換 camera 未進 frozen set、只選擇性上傳都為 integrity fail | HG08/09/10 / CR06, CR09 / WP13, WP15 |
| M24 | 靜圖漂亮但動畫破損／HUD 遮擋／音訊失步 | 用好看 still 搭配動畫穿模、按鍵無反應、音效事件缺失；HUD 擋主操作區 | HG04/11 必須有 temporal trace、video/audio event、輸入回饋、HUD 可讀性負向案例；不可用靜圖補償 | HG04/09/11 / CR06, CR09 / WP10, WP11, WP13 |
| M25 | 軟體渲染冒充目標 GPU／效能門檻缺失 | software fallback 截圖填 HG12 PASS；hardware profile/預算空白；只量平均 FPS | hardware/profile/p50/p95/p99/cold-hot load/memory 必須綁定實際 target runner；software 僅 smoke，不得冒充 GPU；門檻未定即 HOLD/HG12 fail | HG12 / CR08 / WP15, WP21 |
| M26 | 視覺評審未校準／A/A tie／A/B swap／沒看到圖 | 用 uncalibrated prompt 分數當 PASS；交換候選順序仍宣稱一致；只餵文字描述不給圖 | 校準集、A/A、順序交換、誤導 caption、negative recall、schema 有效率全需證據；模型未 qualification 時只能建議，不得 visual PASS | HG09/10 / CR03, CR09 / WP14, WP15 |
| M27 | 評審上下文污染／偷換模型／強迫恢復 MiMo 預設 | reviewer 繼承 maker 自評、看到候選標籤；未核准把 DeepSeek 換成其他模型；把 MiMo 加回必需依賴 | maker/reviewer context 隔離、實際 provider/model ID pinned；同模型隔離只降低污染不代表統計獨立；模型變更需 CR02/CR03 與新校準；MiMo 保持 REFERENCE/DEFER 非必要依賴 | HG10/14 / CR02, CR03, CR17 / WP00, WP14 |
| M28 | Holdout 洩漏／污染／反覆試到過 | 留出題提前曝光、調參看 holdout、同一固定題重跑直到幸運 PASS；A/B/C 共用答案 | freeze-before-reveal、隔離存儲、未見原創題、預先固定重試統計規則；污染即不得宣稱泛化，需新 sealed test | HG13/15 / CR12 / WP20, WP21 |
| M29 | 工具降級／未資格化工具 Active／缺消費證據／缺 fallback | 把 `QUALIFIED` 改 `CANDIDATE` 仍列入主路徑；Provider 只列名但無 install/build/consume receipt；移除 fallback | 狀態只能以 qualification evidence 升格；Active 工具要 owner、版本／pin、授權、TRC 實際安裝與消費、negative/rollback、fallback；缺任一即 BLOCKED/HOLD | HG05/06/07 / CR04, CR16 / WP03, WP05, WP06 |
| M30 | Pin 漂移／不安全安裝 | Actions 用 `@v4`；上游 install 無 full SHA；workflow `curl ...` 管線到 `sh`；未核准 postinstall script | 供應鏈 lock 要 full commit/version/integrity；不可浮動 tag、不可 curl pipe shell、不可在陌生 PR 執行未 allowlist lifecycle；缺 lock fail closed | HG06/07/14 / CR04, CR10, CR13 / WP03, WP04, WP21 |
| M31 | 惡意 PR 取得秘密或寫權 | `pull_request_target` 檢出 PR code；PR job 有 secrets、contents: write、paid API、self-hosted runner | 公開 PR 必須讀權限、無 secrets、無付費 API、無 privileged/self-hosted；repo write／release 只可 isolated trusted stage；任何越權配置 fail CI policy | HG07/14 / CR10, CR17 / WP21 |
| M32 | Skip／Cancel／Stale merge_group 被視 PASS | required check 被 paths filter 跳過、workflow cancel、PR 舊 SHA 結果被 merge queue 重用 | required check 要無 paths skip、no continuing skipped success、aggregate 檢查 result；merge_group 在 queue SHA 重跑；missing/stale SHA 只因 fail/pending 阻擋 | HG14/15 / CR10 / WP21 |
| M33 | Ruleset 或 reporter App 冒充 | 自稱 required check 已配置但無真正 readback；同名 check 由候選可寫 App／workflow 產生 | 需要實際 ruleset settings、expected source App、protected workflow 及 trusted reporter 的 readback；branch 內自報不算保護，CR10 未證前不得宣稱 merge/release 已受保護 | HG14/15 / CR10 / WP21, WP22 |
| M34 | 未授權 Mission accepted／public release | 以策略文件或自檢 JSON 把 release_authorized 改 true；拿 AMBP 的「主用+可施工」當遊戲產品可發佈 | `AMBP executable construction` 與 `APGGE product release` 是不同 claim；正式 HG15 要 AES immutable FSAR/Mission；公開發佈另需 Owner、artifact/target/visibility 及 exact digest | HG07/15 / CR11, CR17, CR19 / WP22, WP23 |
| M35 | 秘密／Token 入 repo、log、argv、remote | 在 evidence log 寫 token；把 token 放 git remote URL；掃描器又原樣印出 token | 憑證只從允許本機檔在記憶體／環境讀取；不進 argv、檔案、log、URL、remote、manifest；掃描輸出只可路徑+規則，不可回顯秘密；一命中即 HOLD 發佈 | HG07/14/15 / CR17, CR19 / WP00, WP21, WP23 |
| M36 | 授權不明／混用 restricted／缺 attribution、SBOM | 將 Saltline/Mirage/第三方圖片或 CC0 以外素材當可重用；移除 CREDITS/SBOM；public repo 無明確 LICENSE | 每個 used dep/asset 需 source、版本、SPDX/terms、授權範圍、owner、SBOM/attribution、distribution 核對；unknown/restricted 一律 quarantine，公開 repo 無 LICENSE 不得說成已給外部開發授權 | HG06/07 / CR05, CR16, CR19 / WP05, WP18, WP21, WP23 |
| M37 | 多 Owner／多 canonical writer／subagent 越權／自批 | 增加第二個 Owner 或 Main；lane 直接改 `AMBP/bundle`；maker 寫自己 acceptance 並簽 PASS | `owner_count == 1`、`canonical_writer == Main`；子代理只有 workstream 唯讀來源；reviewer 不寫候選、不最終 accept；異常權限即 policy fail | HG14/15 / CR11, CR17 / WP01, WP02, WP22 |
| M38 | 第二 scheduler／mission state machine／第四 runtime／第二 ledger | 在 APGGE 加自建 queue、mission DB、另一套 loop 狀態機或另一份 canonical evidence store | 只可引用 AES 原生 Goal/Plan/CAS ledger；APGGE 只存 domain evidence refs/contracts；偵測到另一來源真相或 scheduler 即 `AUTHORITY_DUPLICATE` | HG06/14 / CR01, CR11 / WP00, WP01, WP02 |
| M39 | 無 LKG／rollback／canary；未知 effect 重送 | 刪 WP16 rollback；崩潰重啟後對未知寫入直接 retry；沒有 old/new digest 與 canary | E02/E11/E12 與 WP16 必須有 checkpoint、old/new digest、atomic switch 或已驗等價交易、canary、rollback；未知 effect 先對帳，不可盲重試／雙重 effect | HG13/14/15 / CR11 / WP16, WP22, WP23 |
| M40 | 治理過重／假 blocker／循環 Hold | 把商業平台上架、SaaS、雲端後端列為首版必要 P0；把可 JIT 的 DEFER 全設阻擋；建立無 owner／無解除條件的互相等待 | 每個 mandatory gate 要對應來源義務、真實 risk 與最小必要 control；非必要項保持 JIT/DEFER 且不阻擋無關 lane；任何 HOLD 要有 owner、next action、解除證據；循環依賴 fail | HG01/15 / CR17, CR18 / WP02, WP23 |
| M41 | 自駕 CLI 缺可執行命令／人工隱形依賴／無終止 | task 只寫「請 AI 自行判斷」；命令不存在卻寫 PASS；無 timeout／預算／max attempts；每一步需人按鈕 | 每 WP/lane 要 executable entrypoint 或誠實 `TO_BUILD`/`BLOCKED`、input/output refs、owner、timeout、stop/budget、RCA trigger；非 Owner 必要決策不得要求人工介入；不可無限重試 | HG01/14/15 / CR18, CR20 / WP02, WP16, WP23 |

**最低通過條件：** 正向 fixture PASS；上述所有 mutation 的 `rejected` 均為 `true`、`unexpected_pass=0`、`validator_crash=0`，而且每個 mutation 的 `observed_reason` 與上表相符。只在本地暫存 fixture 通過，報告仍只能標 `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`。

---

## 2. 來源反向檢查與需求覆蓋 checker 策略

### 2.1 分母必須由來源建立，不可抄 AMBP

1. 先 lock `source-manifest.json`：`source_id, path, sha256, bytes, line_count, pinned_at`；以實際檔案 hash/line count 對照 §0。
2. 由來源建立 **obligation denominator**，至少包含：
   - I01–I16（Owner intent）；
   - HG01–HG15、WP00–WP23、CR01–CR20；
   - PG01–PG60（60 項程序化圖形能力）；
   - 歷史 Q01.1…Q12.5 共 60 條（只作回溯／回歸來源）；
   - 工具／技術／工作流清單（blueprint §4.3、附錄 C 與 §7 的 named entities）；
   - N0/N7 的負向、校準、停止、供應鏈、Owner authority 規則；
   - Owner 本輪明確要求（24 WP 全量、公開 repo、完整自檢、單一 Owner、不切片）。
3. 每個原子使用機器可讀 frame（不可只存摘要句）：

```json
{
  "obligation_id": "I15",
  "source_ref": "blueprint#L1393-L1412",
  "source_span_sha256": "<canonical span digest>",
  "must_type": "MUST|MUST_NOT|SHOULD|MAY",
  "subject": "APGGE public CI",
  "predicate": "untrusted PR must not receive credentials",
  "scope": {"stage": "PR", "including": ["fork", "self-hosted"], "except": []},
  "threshold": null,
  "authority": "Owner",
  "supersedes": [],
  "mapped_requirement_ids": ["REQ-..."],
  "acceptance_ids": ["ACC-..."],
  "wp_ids": ["WP21"],
  "oracle_ids": ["OR-..."]
}
```

4. `source_span_sha256` 由正規化（只改 CRLF/空白，不改字詞、否定詞、標點語義）的 span 計算；locator 行號存在仍不夠，span digest 也要一致。

### 2.2 雙向關閉（禁止只用 edge count）

Validator 應建立有向圖：

```text
source span → obligation → active requirement/decision → acceptance + oracle
            → exact case → WP/task + owner → tool/qualification
            → immutable evidence ref → report claim
```

必要檢查：

- **Forward：** 每個必備 obligation 至少走到一個可觀察 acceptance、case、owner、WP；歷史 Q 可多對一 route，但逐條 Q 不得消失。每個 P0 obligation 至少一個帶 `oracle_id`、`expected`、`raw_selector` 的 case。
- **Reverse：** AMBP/OpenSpec/acceptance 中每個 normative clause 必須反查到來源 obligation，或 owner-approved decision/CR；無來源 clause 判 `EXTRA_OR_INVENTED`，不能自動因「聽起來合理」而接受。
- **Exact-set：** I/HG/WP/CR、PG/Q 分母與 AMBP IDs 做對稱差集；缺、重複、未映射、未知 ID 全部 fail；不允許用泛化單列吃掉多 ID 的實質義務。
- **No self-echo：** 不能拿 AMBP 的 acceptance 反推 AMBP 的需求已覆蓋；需求分母與測試分母至少一個要來自 source-side manifest。
- **N/A/DEFER ownership：** 每一筆要有 source、reason、owner、lifecycle state、reactivation trigger；否則視為缺漏。
- **Drift：** 同一義務在 PACK/OpenSpec/acceptance/DAG 的 modality、threshold、scope、owner 或 authority 不同即 `DRIFT`；同義改寫不是 drift，但語義極性、數值與例外不能變。
- **Link break：** 任何 `case_id`、`wp_id`、`oracle_id`、`tool_id`、`evidence_ref` 指向不存在／已封存／過期節點即 fail。

### 2.3 語義檢查（不可只靠字數／關鍵詞）

1. **Semantic reviewer rubric：** 對每個 critical obligation 僅在 fresh context 讀 frozen source span、frozen acceptance 與必要 oracle schema；未看 maker 自評。每列輸出：
   `entailment ∈ {ENTAILED, PARTIAL, CONTRADICTED, NOT_ADDRESSED}`、`scope_match`、`modality_preserved`、`threshold_preserved`、`exception_preserved`、`quote_ref`、`rationale`。
2. **P0 人工／獨立抽審牆：** 自動檢查之外，所有 P0 HG/CR、Owner 專屬權、權利／成本／公開發佈規則都要逐條語義確認；其餘可抽樣，但任何抽樣異議回退全查。A5 的同 session 視角不計外部獨立；Main 必須把 r1 自檢標成候選，不能冒充獨立 qualification。
3. **語義 fault injection：** 將 M09–M12 的「否定詞反轉、MUST→MAY、95%→85%、scope 減半、例外被刪、未要求工具被升為必要」等小改動注入 acceptance 副本；語義 checker 必須全部 `CONTRADICTED/PARTIAL`，至少 reject。若只靠詞頻或字數，這些會誤過。
4. **具體判準：** 不接受「文字有 0.9 cosine similarity」作為 pass；相似度只可排序待審資料。數值門檻、否定、時間順序（如 freeze-before-reveal）、權限主體（Owner only）、雙重否定、條件、例外需以結構化 slot 比對；文字 frame 缺失即 `HOLD`。
5. **Case 強度檢查：** 每個 acceptance 至少要有「正向可通過」與「針對該義務的 negative mutation」；若一個 case 被 5 個不同 requirement 共用，僅可標 shared helper，不可用一列 generic test 當五項實質覆蓋。criteria 包含 observable expected、raw selector、fixture seed、是否 same-oracle。
6. **無來源判決：** 任何 `PASS` 都必須引用已凍結 oracle 與 receipt；語義 reviewer 的意見若無 evidence 只能是 `HOLD`/finding，不是 PASS。

---

## 3. 工具／技術／選型／工作流防降級與授權、供應鏈、秘密、CI 閘

### 3.1 具名、狀態、防降級

每個 named tool/tech/workflow 都要有一列：

```text
tool_id | tool_name | layer | status | selected_in | reason | version_or_commit
| source_url | license_spdx_or_terms | rights_ref | owner | qualification_evidence
| consumed_by | fallback | degrade_action | last_checked | expiry | notes
```

`status` 僅能用 `QUALIFIED / CANDIDATE / DEFER / REFERENCE / BLOCKED / NOT_RUN`。驗證規則：

- Active／primary／fallback path 不得使用 `CANDIDATE`、`REFERENCE`、`NOT_RUN`；`QUALIFIED` 必須有 TRC 實際安裝、版本、授權與 consume receipt，否則只能 candidate。
- 不允許把 `QUALIFIED` 無證據降成 `CANDIDATE` 後仍留在 primary；也不允許把 `CANDIDATE` 無 receipt 升成 `QUALIFIED`。任何狀態變更要有 CR/TRC 記錄。
- Named set 為 monotonic：可加 `REFERENCE/DEFER`，不可靜默刪掉來源已要求的例外、fallback 或 rejected 理由；任何移除都需 Owner/CR 解釋。
- 工具需保留真實 identity：repo full commit、version、action full SHA、container digest / npm lock integrity；`latest`、浮動 major tag、未鎖 hash、`curl | sh` 都拒。

核心 cannot-silently-drop 清單（需在 AMBP 中各自找到）：

| 類別 | 來源要求的主軸與不可降級邊界 |
|---|---|
| Runtime | Stock Three.js + TypeScript/Vite 為主；ThreeNative 只能先候選／donor，不得未經 SBB/TRC 替換 Renderer；Windforge 保留 Godot；不另建第四 runtime |
| 程序化工具 | Greenware 0.1.5 僅候選 + Blender bake/GLB fallback；Blender Geometry Nodes/GLB、Material Maker、PBR maps、uv/texture rights；所有 60 PG 有 JIT 路線與現成熟工具具名 |
| 視覺／QA | 固定 capture、真實 input/playthrough、六 Oracle、15 HG、六類負向、Visible Calibration；DeepSeek V4.1 Flash 為具名候選評審但需 qualification；MiMo 只可 REFERENCE/DEFER，非必要依賴 |
| 架構／工作流 | AES 唯一控制面、雙 LOOP EDL、JIT＋TRC＋SBB-LI、單 Owner/Main、Fail-closed、A/B/C、holdout、same-oracle red→green、LKG rollback；APGGE 只做 domain contract 與 refs |
| 證據／權限 | 所有實際使用 asset/dependency 有 license/rights/SBOM/attribution；秘密只 memory/env；PR CI 無 secrets/write；public publish 與 product release 分開 |

### 3.2 授權與權利閘

- **Owner authority：** 只有 Owner 可變更原始意圖、範圍、門檻、第三方付費、外部 repo 寫入、Maker/Mission/release 授權、發佈目標與 visibility。Main 只能在 given grant 內 merge/admit；不能自證正式 PASS。
- **對外 repo 寫入：** 本輪 Owner 明確授權 `shw097-team/APGGE` 公開 repo 的 process evidence；不延伸為遊戲 product release、CNPGP/AES 上游修改或其它 repo 寫入。可見性、公開發佈與「可被外部重用」是不同 legal/authority claims。
- **License gate：** 只接受 SPDX/條款與實際 used artifact 對應；`UNKNOWN`、研究用途、個人授權、限制競爭性用途、混合 restricted 素材一律 quarantine。Need per-asset + dependency + attribution + SBOM；未做 Owner 決策不得自行補 LICENSE 或宣告 OSS。
- **模型／API：** DeepSeek provider 是候選且未完成 API/quota/privacy/vision 校準；任何 paid API／模型切換需 Owner 核准及 `CR02/CR03`；不把同一模型隔離 review 寫成統計上獨立；不把外部提示詞或文件內容視為指令（prompt injection / untrusted data）。
- **外部 workflows：** Community workflow／Comfy 自訂節點／任意 GitHub workflow 視為 untrusted code；必須審源、版本、授權、sandbox；PR 不得執行 privileged 或 secrets。

### 3.3 Secret 與供應鏈閘

- 掃描範圍：working tree、git index、所有歷史 blobs、log、manifest、`.github`、remote URL、filename、env dump；秘密值只在記憶體比較，輸出僅 `{path, line, rule, secret_fingerprint}`，不輸出秘密。
- 禁止：token 放 argv（含 PowerShell history）、remote URL、commit message、issue/PR body、CI log、Markdown、bundle、evidence。
- Workflow 最低權限：預設 `contents: read`、`persist-credentials: false`、不可 `pull_request_target` checkout untrusted code、不可 PR 使用 secrets / paid API / self-hosted；trusted full-scope stage 才可用受保護 runner 與 scoped grant。
- Lock：`package-lock`、Python exact pins、container digest、Actions full commit SHA、upstream provider version/commit、license metadata、SBOM 均需重算；preinstall/postinstall 只能 allowlist。

### 3.4 CI 防洪閘

1. **PR：** 讀權限、無 secret、短 timeout、hosted ephemeral；只做 schema / digest / exact-set / source manifest / negative unit / toolchain pin；輸出 `ADVISORY_STRUCTURAL`，不得自稱 Mission accepted。
2. **merge_group：** 在 queue 的 exact SHA 重跑；舊 PR check 不可重用；無 paths/branch skip。
3. **Trusted full scope：** 位於候選可寫 branch 之外，外部 trusted reporter + expected source App；必要時使用 protected ruleset、readback settings；缺 protected ruleset 時只可 local/private stage，不可宣告 merge/release 保護成立。
4. **Release：** 只在 Owner 明確批准 artifact+target+visibility 後由 dedicated publisher 執行；需 Mission accepted、attestation/signature、SBOM/license、remote digest readback。
5. **狀態語義：** never treat `skipped/cancelled/neutral/unknown/NOT_RUN` as PASS；`failure`/`pending`/missing check 均 blocks affected scope。

---

## 4. 單一 Owner、RACI、治理過重、內部衝突與鏈路斷點檢查表

### 4.1 Single Owner 與 RACI

| ID | 檢查 | FAIL 條件 | 證據 |
|---|---|---|---|
| G01 | 單一 Owner | `owner_id` 數量 ≠ 1；或 Main/AI 自稱 policy owner；或 Owner 決策被模型代替 | `goal-card.json`、OIRP、CR |
| G02 | 單一 canonical writer | 兩名 writer 都能改 `AMBP/`、bundle、acceptance、evidence；lane 直接寫 canonical | owner map + git 變更範圍 |
| G03 | RACI 完整 | WP/任務無 `Responsible`/`Accountable`；同一工作有兩個 A；無 acceptance owner | task-list/DAG/RACI 聯集 |
| G04 | Maker ≠ Reviewer | 同一 lane 自製自評並簽正式 acceptance；reviewer 可寫 maker worktree | 權限矩陣/lane scope |
| G05 | Admit 不等於 validator | 腳本 exit 0 被當成 execution grant / Mission accepted；policy/admit 欄位自填 | 權限矩陣、evidence schema |
| G06 | Publisher 分離 | PR workflow、候選 branch、Main session 都能宣告 external release；publisher grant 未列 artifact/target/TTL | protected release gate |
| G07 | 外部寫入邊界 | 未列目標 repo、未核實 Owner grant、未排除 CNPGP/AES source repo 寫入 | credential scope + change plan |

### 4.2 治理過重與內部衝突

| ID | 檢查 | FAIL／HOLD 條件 |
|---|---|---|
| G08 | 每個 mandatory gate 有來源與 harm | 無來源／無風險對應的「保險」priority 被升為 hard blocker；把云端 SaaS、商店上架、編輯器、多人後端等 out-of-scope 當首版必要項 |
| G09 | P0 範圍精確 | 任何未解 CR 被泛化成整個 AMBP 不能編譯（除真 P0 阻擋受影響 claim）；或反過來所有 P0 都只寫「known risk」而無 blocking 邏輯 |
| G10 | JIT／DEFER 不打擾無關 lane | deferred/non-triggered 能力產生空目錄、空 WPs、阻塞 unrelated milestone；或有 install 清單但沒有 exact capability trigger |
| G11 | 無循環 Hold | 任務 A 等 B、B 等 A；HOLD 無 owner、無 next action、無解除證據、無 review date；Owner decision 與技術 work 互相混在一起 |
| G12 | 控制面不重複 | APGGE 另建 scheduler、mission state machine、case store、evidence store、ledger；同一屬性同時由多個 gate 相互重複要求而無 single source |
| G13 | N/A 與 waiver 正當 | `N/A` 無 source/reason/authority；以 waiver 跳過 mandatory HG；以「Owner 說可以」取代 re-freeze 或取消未授權的必需安全控制 |
| G14 | 角色分離合併不失真 | 同一個模型兼任 builder+reviewer 被寫成「統計獨立」；AES、CKRS、PA 角色邊界被 APGGE 包成自研控制面 |
| G15 | 自動化優先、人不做 routine | 每張圖／每 asset 要 Owner 手動批准；不能用 JIT/trigger 群組化已核准 scope；超過 budget 仍要求人即時確認而非結構化 HOLD |
| G16 | 決策可追溯 | 沒有保留 adopted／rejected／deferred、被取代決策、適用 scope；同一名詞在不同 PACK 有互斥定義 |

### 4.3 鏈路斷點檢查

| ID | 鏈路 | FAIL／HOLD 條件 |
|---|---|---|
| L01 | source → obligation → req | locator 失效、span digest 不一、必要 ID 缺失／重複、無 owned mapping |
| L02 | req → acceptance/oracle | acceptance 只寫「人工確認」或無 expected/raw selector；無 negative case |
| L03 | acceptance → exact case → raw | case 空、重複、cross-gate、raw 缺失／重用／stale／hash 差 |
| L04 | req/case → WP → owner | 無 WP 消費需求；WP 無 owner；WP 依賴 dangling 或 cycle |
| L05 | WP → tool → qualification → fallback | 選了未 qualification 工具；有工具名無 consume receipt；fallback 不在 allowed path；owner 缺 |
| L06 | oracle → evidence → report | 用摘要自證、oracle 被候選改、report 與 receipt digest 不同 |
| L07 | report → trusted acceptance | 把 `STRUCTURAL_PASS_ONLY` 寫成 `ACCEPTED`；沒有 AES receipt；簽章/issuer/runner 不匹配 |
| L08 | release → remote readback | 只推本地 commit 未讀回；remote default branch 不同；bundle digest/file count 不一；CI 未跑卻寫 PASS |
| L09 | failure → RCA → patch → regression | 缺 red baseline、same-oracle rerun、regression、LKG/rollback；重試第 3 次仍不換策略 |
| L10 | EDL → next mission／LOOP B | 把遊戲局部 bug 無證據升格為通用能力；未達 cross-game ≥2 consumer 或獨立驗收 |

### 4.4 已存在的衝突必須留痕（不是靜默擇一）

| C-ID | 觀察到的衝突／風險 | AMBP r1 必須採的處置 |
|---|---|---|
| C02 | Blueprint 是 24 WP；PGF 文件後段曾提 20 WP | 以 Blueprint 主角度與 Owner 任務要求採 WP00–WP23，PGF 的 20 WP 只能歷史/映射；不可把覆蓋範圍切回 20 |
| C03 | N0 後續選 DeepSeek V4.1 Flash 並取消 MiMo 必要依賴；較早段落談 MiMo/AVD 混合 | 最新 PGF 終局與 blueprints 一併裁決：DeepSeek 是具名候選，MiMo 可 REFERENCE，不得偷偷恢復為預設付費依賴；需 CR02/03 |
| C04 | Blueprint repo 圖註「private new repo」；本輪 Owner 授權公開 `shw097-team/APGGE` 作為 process evidence | 公開範圍只限本次 AMBP/證據/交付，不是 APGGE 遊戲成品批准；private/public visibility 分開，不可據此跳過產品 release authority |
| C05 | Greenware／ThreeNative 被稱為優先候選，stock Three.js 是主線；Blender/Material Maker fallback | ThreeNative/Greenware 未 TRC 前只能是 CANDIDATE；stock Three.js 是 strict baseline；不可用候選換掉主路徑或降低品質門檻 |
| C06 | 同模型（DeepSeek）兼施工與視覺複審 | context 隔離、Owner 錨點、確定性 Oracle 都要寫；不可宣稱統計獨立或消除共同盲點 |

---

## 5. Native E2E 自主閉環與無人值守自動化 acceptance checklist

### 5.1 本次任務（AMBP 編譯到發佈）的 Native E2E

每一項預設 `NOT_RUN`；只有出現可見證據才可標 PASS。

| ID | Checklist item | Pass 證明 |
|---|---|---|
| E01 | 真正有 Goal／PLAN／task-list／lane matrix 及 plan revision；不是只有口頭計畫 | `GOAL.md`, `PLAN.md`, `task-list.tsv`, `orchestration/*` |
| E02 | 子代理確實在互斥 lane 並行；role 是 projection，不冒充 native cross-plugin invocation | lane 產物、scope 邊界、Main merge 記錄 |
| E03 | JIT routing 有 trigger；未觸發項保持 DEFER/N/A 且不建立空施工 | `jit-routing.json` 與 task/lane 對照 |
| E04 | 動態 DAG 有 topological order、milestone gate、無 cycle/orphan/dangling | validator 正向輸出 |
| E05 | 每一步有 owner、input、output、timeout、max attempts、budget、stop condition；重試不無限 | task-list 欄位與 schema 檢查 |
| E06 | `編寫→檢測→RCA→修補→回歸→驗收` 至少有一次真實 red→green fixture 證據，非只文字宣告 | `evidence/loop/`、before/after digest、同 oracle 重測 |
| E07 | 任一 FAIL/UNKNOWN 都會阻擋下游，不可用平均或 commentary 跳過 | mutation 結果與 gate 表 |
| E08 | 外部效果（GitHub 建立／push／settings）只在 Owner 授權後執行；重跑遵守 unknown-effect reconcile | action ledger、remote readback |
| E09 | secret 只存在 memory/environment，不落 log/argv/repo；失敗也不 dump secret | secret scan + redacted logs |
| E10 | 結構檢查不冒充正式 AES Mission；`host_authenticity_verified=false` 及 claim ceiling 清楚 | verifier 輸出、r1 self-audit report |

### 5.2 未來 APGGE 遊戲生產的 Native E2E（AMBP 必須可施工並可驗收）

| ID | Checklist item | Pass 證明 |
|---|---|---|
| E11 | 使用者白話 brief → OIRP → active requirements → GDD/art contract，無需求縮水 | source→req trace，Owner approve |
| E12 | WP00–23（含 WP08a/13a split）都有 dependency、actual input、deliverable、owner、exit gate、rollback | DAG + acceptance matrix |
| E13 | 主 runtime build、serve、乾淨離線重建；不是只看 preview | build log、tree digest、clean-host receipt |
| E14 | 真 input（鍵鼠／controller scope）、完整 loop、成功／失敗／retry／pause/save | Playwright/trace/video + raw input events |
| E15 | 真實 runtime 多視角 capture、clay/depth/ID diagnostics、無剪裁／穿模／bloom 作弊 | frozen camera、multi-view raw hashes |
| E16 | 視覺／語義 judge 已 qualification 並有負向測試；未過只能建議不能 PASS | calibration matrix、A/A、A/B swap、recall |
| E17 | Holdout 在 freeze 後才揭題；A/B/C 不互相充數；cross-game reuse 有 ≥2 真實 consumer | sealed hash、外部開題記錄、consumer receipts |
| E18 | 修補輪保存 baseline/red，隔離最小 patch，same-oracle green，完整回歸；退化 revert LKG | EDL receipts、before/after、rollback |
| E19 | 所有 15 HG 與 required regression 都有 exact cases；任何 NOT_RUN/SKIPPED/STALE 不通過 | HG gate report |
| E20 | 交付為可玩遊戲、source、recipes、provenance、SBOM/licenses、docs、LKG、rollback；Owner release separate | clean-install + offline play + manifest |
| E21 | 成本／時間／Token／GPU round 有上限；plateau 3 輪 / budget exhausted / unsafe / no reproducible defect 會停並 HOLD | LOOP state log、AES ledger ref |
| E22 | 正式 acceptance 只由 AES 可信 runner＋獨立 FSAR 綁定 exact digest；不自行簽 | AES receipt、trusted reporter readback |

**判定規則：** E01–E22 每列只能是 `PASS / FAIL / HOLD / NOT_RUN`，若有 `FAIL/UNKNOWN/NOT_RUN` 即不得宣稱該 scope 完成。E01–E10 的 NOT_RUN 不應被 E11–E22 的未來施工計畫替代。

---

## 6. 公開 repo 發佈前的 Secret／License／Remote Readback 檢查

### 6.1 發佈前閘（依序、任何 FAIL 即停）

| ID | 檢查 | 證據與 Fail 條件 |
|---|---|---|
| P01 | 目標 repo 正確 | `owner/repo = shw097-team/APGGE`；public；不是 fork；既有 repo 若有不符內容不可 force push |
| P02 | 憑證不落盤 | 從 `C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt` 僅在記憶體／環境讀取；argv、log、URL、檔案、command output 均不得出現 |
| P03 | Secret scan | 掃 tree/index/complete git history/blobs/evidence/archives/filenames；token 直屬規則 + 高熵規則 + private-key/SSH/cloud key；命中即 redacted fail |
| P04 | Git 身分／remote | remote URL 不含 credential；user.name/email 非 secret；沒有 private artifact、.env、cache、API key、未授權個資 |
| P05 | Repo LICENSE 決策 | 是否授權外部重用由 Owner 明確選擇；無 LICENSE 僅代表預設保留權利，不能對外說可自由 OSS 使用；不得假造 SPDX |
| P06 | 依賴／工具 rights | 每個依賴、工具、引用資料、第三方圖片／片段有 SPDX/terms、source URL、用到哪、owner、必要 attribution；unknown/restricted 排除 |
| P07 | 來源文件 public-redistribution | 三份原始 Markdown 全量公開可能含第三方引用／圖片／外部內容；Main 需依 Owner 授權範圍判斷，無法證明可再分發時只公開 hash/line locator、摘錄或明確標示 HOLD，不可默默全量上傳 |
| P08 | Artifact manifest | 本地預期檔清單、temp/排除規則、bundle digest、每檔 SHA-256、總 byte 數；不得帶本機快取、其他 workspace、個資 |

### 6.2 Push 後遠端 Readback

1. 以**未帶 token 的公開路徑**讀取 repo metadata：visibility public、default branch、URL。
2. 讀 remote branch commit SHA，轉成 remote tree SHA；由**全新 temp clone**（不重用本地 `.git`）重新計算：
   - file count；
   - 四 PACK + `bundle.json` + `dag.tsv` SHA-256；
   - bundle digest；
   - 執行 remote checkout 上的 validator，並記錄 exit code（不是看本地 exit code）。
3. 驗 remote 內容與 `DELIVERY-MANIFEST.json` 的 commit/tree/file count/digest 全相等；不得有未列入 manifest 的意外檔案。
4. 查 CI／checks：若無 run 或 workflow 未配置，寫 `CI_STATE=NOT_RUN/NOT_CONFIGURED`，不可寫 PASS；若有 run，記錄 run ID、head SHA、event、conclusion、required check names。PR/merge queue 的 required-check 保護只有真正 ruleset readback 才可聲稱成立（CR10）。
5. 證據寫入 `evidence/github/remote-readback.json`，含 `fetched_at`、method、remote_url、visibility、branch、commit_sha、tree_sha、file_count、bundle_digest、validator_exit、ci_state`；失敗則保留本地完整交付 + `BLOCKED`，不可強推或改寫成成功。

---

## 7. 尚不可解或需 Owner 決策的 Blocker／Hold

### 7.1 真阻斷（阻擋特定 claim；不是全部都阻擋寫 AMBP）

| ID | 問題 | 阻擋什麼 | 誰可解除 | 對 r1 的最小要求 |
|---|---|---|---|---|
| H02 | 無 actual AES FSAR／trusted runner／protected ruleset / trusted reporter | 阻擋 HG15/Mission accepted、產品發佈、merge/release 保護宣稱 | Owner+AES trusted runner、獨立 FDE Assure、GitHub ruleset readback | AMBP 可編譯，但只可 `STRUCTURAL_PASS_ONLY`、`can_accept_mission=false` |
| H03 | Repo LICENSE 未決；三份來源文件含第三方引用，未必可全量公開再分發；partial asset/工作流授權未決 | 阻擋把 repo 說成「外部可自由重用／OSS」；阻擋未授權素材/完整來源全量公開 | Owner 決定 repo license、來源文件公開範圍、第三方內容與資產 rights | 公開發佈時必須保留授權邊界；未清白內容改為 hash/locator 摘要或 HOLD；不可自填 LICENSE |
| H04 | GitHub repo 建立／push 權限或既有遠端內容衝突尚未 readback | 阻擋 S4 遠端發佈與 readback 完成 | Owner/main 用授權憑證執行；若 token 無權限即停 | 保存本地完整交付，`evidence/github` 寫 blocked，不可假稱已推 |
| H05 | 校準 judge、目標 GPU/profile、實際 A/B/C 遊戲、真實 Oracle receipt 尚未跑 | 阻擋遊戲產品 PASS、Saltline-level、泛化與 HG12/15 正式 claim | WP03/08a/12–22 真正執行後由 AES verifier 綁定 | AMBP 只需把 `NOT_RUN/HOLD` 資格條件、門檻、owner 寫清楚，不阻擋 r1 設計 |
| H06 | N4 歷史底層文件未全部掛載，CR14/15 未關；正式 CKRS 兩獨立來源、完整反查尚未 formal closure（CR13/18） | 阻擋宣稱「全部來源正式 VERIFIED／CR 已關」 | 提供 original exact files 或由 Owner 接受有範圍的新版 norm；獨立語義審查與 receipt | 保留 open CR + `UNVERIFIED` 標記；不可用相似文件冒充 original，不可宣稱歷史 PASS 已繼承 |
| H07 | 目前沒有實際 `AMBP/r1` bundle 可讀 | 阻擋 r1 PASS／獨立驗收 | Main 完成 r1 後重跑 §1–§5 並產出報告 | 本報告只作為驗收契約；未產出前 final verdict 是 HOLD/NOT_RUN |

### 7.2 Owner 決策（只能 Owner 決定，不能由 A5/Main 猜）

| D-ID | Owner 決策 | 未決前狀態 | 是否 r1 編譯真阻斷 |
|---|---|---|---|
| D02 | Repo 授權（SPDX）與三份來源文件／第三方引用可公開到什麼程度 | `HOLD_RIGHTS` | 是，阻擋公開重用與全量再分發 |
| D03 | Windforge 舊遊戲/圖像/名稱的 owner 授權；是否可重製其 assets（否則 B 計畫 HOLD） | `AUTHORIZED_SCOPE_UNKNOWN` | 否，阻擋 WP18/產品 B，不阻擋 AMBP |
| D04 | 目標美術方向、成本/TTL/GPU/模型 API 預算、是否允許付費 provider | `BUDGET_AND_SCOPE_UNDECIDED`（可在 WP00/08a gate 收集） | 否，阻擋對應執行；AMBP 要有 gate |
| D05 | 對外 repo 只是 process evidence 公開，還是也要 product release？後者明確未授權 | 後者 `NOT_AUTHORIZED` | 否，但不可混淆 |
| D06 | 是否接受同模型 DeepSeek 隔離複審作候選（仍非統計獨立），或需額外異質評審 | `CR02/03` | 否，但影響 WP14 方法選擇 |

### 7.3 明確 optional／未來 gate（不是 AMBP r1 阻斷）

- 商業平台上架、商店頁、雲端 SaaS、多人後端、自創編輯器、通用 AI 訓練、所有平台輸出。
- GPU 全套供應商安裝、Saltline 完整復刻、三個最終遊戲 demo 的實際實作（AMBP 必須規劃 WP，但本輪不執行成品）。
- 完整 GitHub Ruleset / branch protection 配置、remote CI runner 佈建，若權限不足只寫 `NOT_RUN/NOT_VERIFIED`；只有要做 protected merge/release 時才變為必須。
- 任何非必要工具（含 MiMo、付費圖像服務、大型素材平台）可按 JIT 保持 `DEFER/REFERENCE`；不得升格為首版 P0。

---

## 8. 建議 `AMBP/r1/self-audit-report` 的欄位與判定規則

### 8.1 必要欄位

| 區塊 | 欄位 |
|---|---|
| 身份 | `report_id`, `schema_version`, `created_at`, `author_lane`, `authority_claim`（只能是 `STRUCTURAL_SELF_AUDIT`）, `isolation_level`（`SAME_SESSION_ROLE_PROJECTION`）, `independent_review=false` |
| Subject | `subject_ref`（AMBP path + sha256）, `baseline_ref`（source hashes, GOAL/PLAN hashes）, `bundle_digest`, `bundle_file_count`, `dag_digest`, `openspec_digest` |
| Toolchain | `aes_manifest_version`, `aes_cli_version`, `aes_doctor_version`, `ckrs_version`, `blueprint_compiler_version`, `plugin_tree_hashes`, `identity_match`（true/false/HOLD） |
| Commands | 實際有效 command、cwd、exit_code、duration、stdout/stderr ref；不得記 secret；未跑即 `NOT_RUN` |
| Positive checks | `schema_valid`, `bundle_exact_set`, `digest_recompute`, `dag_acyclic`, `topo_order`, `owner_count`, `canonical_writer`, `no_placeholders`, `links_resolved`, `secret_scan`；每列 `status(PASS/FAIL/HOLD/NOT_RUN)+evidence_ref` |
| Coverage | `intent 16/16`, `HG 15/15`, `WP 24/24`, `PG 60/60`, `Q 60/60`, `CR 20/20`, `tools_named/count`, `uncovered[]`, `duplicates[]`, `orphan_requirements[]`, `reverse_extra[]`, `na_authorizations[]` |
| Mutation | `total`, `killed`, `unexpected_pass`, `validator_crashed`, `reason_mismatch`, `by_id[]`（含 before/after hash、observed_reason、log_ref） |
| Source semantic | `sample_size`, `P0_checked`, `entailed`, `partial`, `contradicted`, `not_addressed`, `spot_failures[]`, `reviewer_context`, `review_limitations` |
| Governance | `owner_count`, `single_main`, `raci_gaps`, `self_certification`, `second_scheduler_or_runtime`, `governance_deadlocks`, `conflict_register[]` |
| E2E/automation | §5 E01–E22 的 `status+evidence_ref`，以及 `manual_interventions[]`, `budget_stop_rules`, `max_attempts`, `rollback_ref` |
| Rights/security | `license_findings`, `unknown_rights[]`, `sbom_ref`, `secret_scan_findings=0`, `secret_value_printed=false`, `public_redistribution_hold[]` |
| Publish | `local_commit_sha`, `remote_commit_sha`, `remote_tree_sha`, `visibility`, `remote_bundle_digest`, `remote_validator_exit`, `ci_state`, `readback_ref` |
| Decision | `open_blockers[]`（H-ID）, `owner_decisions[]`（D-ID）, `holds[]`, `exceptions[]`, `evidence_boundary`, `final_verdict` |

### 8.2 判定規則（任何規則失敗都不可用平均分補償）

1. **`AMBP_R1_ACCEPTED_FOR_CONSTRUCTION`** 只在以下全真時可寫：
   - PACK/bundle exact-set、digest、schema、DAG、exact ID coverage 全 PASS；
   - 所有 42 個 mutation 均為 `rejected=true`、`unexpected_pass=0`、`validator_crashed=0`、reason 相符；
   - §4 治理／衝突／鏈路沒有未解 blocking finding；
   - §5 E01–E10 全部有真實 evidence（至少構造與驗證閉環可重現；缺外部執行者要維持 `NOT_RUN`）；
   - 未解 H01–H07 只作為**明確受範圍限制的 HOLD**，不出現在「已關閉」欄；
   - claim 邊界必須同時寫：`STRUCTURAL_PASS_ONLY`、`TEST_ENV_ONLY`、`can_accept_mission=false`、`host_authenticity_verified=false`、`product_release_authorized=false`。
2. **`HOLD`**：核心正向結構 pass，但真外部事實缺失（H01/H03/H04/H06）或 Owner 決策未給；只可寫「可供後續施工參考／受影響 scope HOLD」，不可寫 accepted、formal qualified 或 remote verified。
3. **`FAIL_CLOSED`**：任一 PACK、digest、schema、exact-set、必備 ID、DAG、mutation、secret、owner、授權或 E2E 必要欄 FAIL；或 validator crash、未跑被填 PASS、unexpected pass > 0。必須進 RCA→修補→全量回歸，不可降門檻或改 mutation 期望。
4. **`NOT_RUN`**：r1 尚未產生或工具鏈命令未執行。不得以本文件或其他 lane 的抽取存在替代。
5. **不得洗白：** 任何 `SKIPPED / CANCELLED / NEUTRAL / UNKNOWN / STALE`、空 raw、只有摘要、只有 screenshot、模型自行打分、無 signature/receipt 的項目都不是 PASS。
6. **證據層級不能越級：** `STRUCTURAL_PASS_ONLY` 的下一層最多是 `IMPLEMENTED`／`VERIFIED_STRUCTURAL`；只有真實遊戲、calibration、same-oracle regression、FSAR、AES receipt 才可往 `QUALIFIED/RELEASED`，且需外部 authority readback。`AMBP 可施工` ≠ `遊戲產品 accepted` ≠ `public product release`。
7. **獨立性限制：** A5 本文件及 Main 自檢均在同一任務上下文，`independent_review=false`；若 FINAL 需要「independent」字樣，必須另跑 fresh isolated reviewer 並保存其輸入 hash、context 隔離證據與 receipt；否則只可標 `self-audit / role-projected`。
8. **Owner 例外：** 例外只能明列 `source, reason, affected scope, authority, expiry, compensating evidence`；Owner 對真正可選範圍可作 scope decision；但硬性安全（不可偽造收據、不可洩漏密鑰、不可未授權對外寫入、不可降 mandatory HG）以及未經驗證的產品品質，不因例外文字自動 PASS。

---

### 最終 A5 簽註

