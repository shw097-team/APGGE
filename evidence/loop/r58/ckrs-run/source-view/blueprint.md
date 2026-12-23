# APGGE × AES_代理式程序化圖形遊戲引擎_藍圖

> **Agentic Procedural Graphics Game Engine × Agentic Engineering Stack**  
> 2026-12-22（Asia/Taipei）｜藍圖候選 v1.0.0 / 產品目標 v0.1.0 / AMBP 待真編譯  
> **最終裁決：FAIL-CLOSED（正式施工資格、Mission ACCEPTED、發布均未取得）**  
> **架構裁決：推薦採用 Greenfield + External-First + AES 唯一控制面 + Code-Native 圖形生產 + 真實多 Oracle + 雙 LOOP。** 可立即啟動 WP00 的唯讀盤點與授權內隔離試驗；不能將本藍圖當作已經安裝、編譯、運行或正式驗收的引擎。

## 0. Summary｜最高目標、證據契約與本輪交付

非遊戲專業 Owner 僅需以自然語言表達創意、玩法、視覺偏好及必要限制，Agent 便自主交付**完整可玩、具專業質感、可操控、具完整視聽回饋的原創 DEMO**；不要求 Owner 編寫 GDD、工具命令、Shader 或驗收腳本。APGGE 是「遊戲生產引擎」而非另寫渲染、物理、模型訓練、Agent 框架。Saltline 是技術品質參照，不是再製其內容、關卡、名稱、程式或素材的授權。[N0 §1.1–1.2, §6–13；U]

### 0.1 三種 verdict 不混淆

| 對象 | 本輪裁決 | 理由 |
|---|---|---|
| 架構 recommendation | GO：按 WP00–23 分階段落地 | 依歷史 RCA、最新 N0、R1/R2 和 SUPPORT 選型 |
| Evidence contract | FAIL-CLOSED | CKRS 版本差異、外部來源獨立性不足、真實宿主與工具資格未取得 |
| Production/release | NOT_RUN／FAIL-CLOSED | 未建立 APGGE repo、未裝候選工具、未編譯、未執行任何遊戲 E2E |
| 實際研究範圍 | 8 本地文本＋當前對話＋GitHub readback＋網路檢索 | 語義整合覆蓋主要決策與具名限制，不宣稱逐句全量審核已證明 |

**最小修改成本**＝不 Fork CNPGP、不修改 AES 控制面、不自造第三方通用能力；僅重建 APGGE 遊戲領域契約和必要 adapter、原創 recipes、遊戲模板與真實案例。不得用「候選數量、文件數量、通過數量」取代生產品質。所有本文件新增的技術路徑、閾值、CheckRun 名稱與配置均為 **PROPOSED-NORM**，待 Owner 當前授權與 AES Compiler 正式納入；引用不是批准證據。

### 0.2 證據狀態字典

- NORMATIVE：Owner 的明示目標、限制、當前有效 SSOT；附件中 Assistant 提案非 Owner 授權本身。SUPPORT：外部、歷史實測、研究、repo readback，不能改原意。
- FOUND：檔案或來源讀回；MISSING：要求的來源／證據不在授權範圍或無可用內容；UNVERIFIED：有提案、主張或局部資料但不足以裁決。
- 每個規則綁來源 ID＋原始章節/L 行或本文件明示新增設計來源。外部技術事實要兩個獨立來源（不是同組織兩頁、repo mirror、同作者 Reddit 貼文）。不足即留 UNVERIFIED、不得成正式規範；可用於排序探索。
- 執行狀態：NOT_RUN、PASS、FAIL、BLOCKED、NOT_TRIGGERED、SKIPPED_BY_POLICY；只有鎖定 exact-set 所需項目全部 PASS 且通過 trust binding 才可 ACCEPTED。非適用項需在 Oracle freeze 前批准並留下理由，缺項不是 N/A；歷史 PASS 不沿用到新 build。

## 1. Inputs Manifest｜文件脈絡與定位證明

下表 N0–N7 為本輪可讀檔案（完整 hash 與檔名另見附錄，行號以 LF 為準）；同一文檔包含使用者 Prompt（規範）、Assistant Response（提案或支援證據）及歷史網頁轉錄。不要把整份歷史檔案都視為現行 Normative。

| ID／文件 | 角色 | 定位證明與用途 | 狀態 |
|---|---|---|---|
| U 本篇對話與最新指令 | NORMATIVE | 新世代 APGGE × AES；自然語言→完整 DEMO；外界優先；CKRS；原意、兩 repo 比對、雙獨立來源、無證據閉鎖、單一 MD | Found（可見對話） |
| N0 APGGE × AES_討論.md | NORMATIVE intent / SUPPORT proposal | L9–32,1478–1498,2948–2970,4118–4135,4789–4808,5788–5801 Prompt；L5848–7768 最新全域方案；L6196–6212 衝突裁決 | Found |
| N1 CNPGP_藍圖.md | historical NORMATIVE / SUPPORT | §3 RCA、§4.2 L106–130 reuse；§5.1 L134–、契約與要求、PDQS 原規劃；保留意圖/義務，不承接歷史引擎 | Found |
| N2 CNPGP_討論.md | historical NORMATIVE / SUPPORT | L895–2060 程序化；L2106–3280 hybrid；L3461–4615 自演進；L4706–6055 完整生產；L6161–7635 AES/CAC/provider/JIT | Found |
| N3 CNPGP 藍圖外部工具整合_討論.md | historical NORMATIVE / SUPPORT | L776–1190 工具延遲 RCA；L1291–1931 逐工具；L1768–1791 R/A/B、L1864–1894 專屬驗收；L2358–2575 施工不等准入 | Found |
| N4 CNPGP x AES_全域升級藍圖.md | historical NORMATIVE / SUPPORT | L71–92 RCA；L133–156 唯一權威；L302 起事件、權限降級；L1121–1521 工具逐列；L1522 起 60 Q＋15 HG | Found |
| N5 AES × CNPGP_E2E＋DOGFOOD+雙LOOP_討論.md | historical NORMATIVE / SUPPORT | L98–854 首次 E2E；L1047–1098 雙循環；L1220–1557 修補交易；L1698–1873 實測與風險 | Found |
| N6 AES × CNPGP_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md | historical NORMATIVE / SUPPORT | L77 原意追溯；L173–255 RACI/CAC；L321–400 LOOP A/B；L627–715 handoff/CR | Found |
| N7 CNPGP_PGF & AVD_重構升級_討論-1.md | historical NORMATIVE / SUPPORT | L300–438 semantic mismatch；L442–503 Golden；L1008–1128 視覺/負測；L5936–5958 hybrid；L8576–8594 validated recipes；L9517–9679 PG 五層/60 map；L9810–10174 模型/三驗收/雙 LOOP | Found |
| R1 [CNPGP README](https://github.com/shw097-team/CNPGP/blob/main/README.md) | SUPPORT repo readback | blob 2cf101cc99ac6fff209b545638f86ced24bfe3a1，版本/已知殘留/證據上限 | Found |
| R2 [AES README](https://github.com/shw097-team/AES/blob/main/README.md) | SUPPORT repo readback | blob b791f1301b2e667f161d0ada1a4873eff728831b，r12/Mission Gate / trust | Found |
| R3 [Greenware README](https://github.com/instruktlabs/greenware) | SUPPORT | 直接 repo readback，CLI、bundle、importers | Found |
| 外部原始遊戲 build/完整可授權 source、Owner 校準標註、APGGE 實際 build、GPU、license、host receipt、正式 CR closure | SUPPORT | 尚無本輪授權且可核驗的相關 artifact | Missing |
| 《APGGE × AES 全域工程整合與執行方案》 | N0 內嵌最新提案 | L5848–7768，非另一個獨立上傳檔 | Found |

## 2. Authority Stack & RCA｜根因、衝突及反證

### 2.1 優先序

1. Owner/U、權利/安全、明確 scope/預算/發布授權；不得由引用或模型猜測補足。
2. 最新確定的 APGGE 意圖，以 N0 最終段為工程主參照。較早 Assistant 提案與 Owner 原意衝突，保守保留 Owner 原意並 CR，不能用「最新回答」蓋過 Owner。
3. N7 最新 PGF/AVD、N6 E2E 執行稿、N4 全域藍圖之可移植規則；N1–N5 補足史料、失敗、驗收、候選，舊引擎架構降為遷移來源。AES 真實 schema/CLI、trusted runner 是執行契約；不是本文件自設名字。
4. SUPPORT 對事實成立與選型有影響，不能覆寫 Owner 的畫面要求、原創/授權、安全、停止與發布門禁。
5. 新提案一律 versioned change，經 Owner 授權和 AES 編譯，不可藉生成文件自我批准。

### 2.2 RCA 根因樹（已觀察 vs 假說）

| 症狀 | 根因/因果鏈 | 證據與裁決 | 解決與驗收 |
|---|---|---|---|
| 玩家畫面被視為低品質，但 85.20/15 HG PASS | Oracle Semantic Mismatch：用 file existence、顏色數、結構收據替代造型/構圖/美術 | N7 L300–438 舊直接 code excerpt；R1 README 分數並承認證據上限；新 build 未重現 | HG08/09 強制盲辨識、真畫面；負測「彩色方塊」拒絕；WP13–16 |
| Golden 自循環 | 從候選產物自行錄 baseline，再以同圖驗收 | N7 L442–503，N0 L1234–1283；R1 golden 目錄 | Reference/Target/Golden 分離、簽署 freeze、禁止自己更新 golden |
| 模型/材質過度簡化 | 基礎 primitive 拼裝、固定粗糙度與簡 rig 無造型語法與多層美術 | N7 L300–438, L7168 起（歷史分析）；不是所有 primitive 無效 | 形體/接縫/比例、分件、PBR channel、LOD/rig、實際場景 composition；WP05–07 |
| 工具已列入卻未真正取用 | 清單代替資格狀態、延遲檢索、沒有 probe→consume→evidence→rollback | N3 L864–975、L1082–1148；R1 267/12/0/0，63.64% license | TRC 狀態化、每個 critical provider 實際用於 build；WP03 |
| 規範、證據及執行脫節 | U-T raw 不存在；歷史 case 複製、模版 mapping | R1 R-A1/R-A2/R-A3：33 U-T、9/56 DAG、52/83 oracle 差異、64/83 historical | exact-case/req/task map、每 run raw，舊 CASE 明標历史不充新證 |
| provider schema/狀態互相打架 | SBB 與 registry 分別寫、缺 crosswalk、license | R1 R-B1/B2/B3；N3 L2358–2510 | AES TRC 唯一資格，APGGE 只映射；所有 used dependency 授權 100% |
| 100 receipts 看似完整卻模板化 | 聲稱 lifecycle 不等實際效果 | R1 R-C1/R-D1/D2；N6 B/E | 每項實際 argv、stdout、exit、artifact digest、raw 截圖及消費 |
| 反覆修補導致失焦、架構僵化 | 用舊引擎做新任務，把工具/Skill 數量當成里程碑 | N0 L3007–3074, L4507–4540, L4994–5021, L6196–6250 | 獨立 repo；M1 先做專業可遊玩場景；一個 runtime/能力主 provider |
| 自動化品質自我膨脹 | maker 與 judge 共 context、VLM bias、總分稀釋缺陷 | N0 L2020–2265, L2569–2698；W5/W6 | 冻結 oracle/holdout，盲測校準；真遊戲、獨立 reviewer |
| agent takeover／resume 無法保證 | checkpoint 不含 lease/effect、UNKNOWN 重送 | N6 L361–400、後續 transaction；R2 trust | 同 Goal、fresh grant、atomic CAS、effect reconciliation；negative N11–N16 |
| AES 版本／權威漂移 | CNPGP pin 與 AES r12 偏差，mount≠pin；結構 audit 不等任務接受 | R1/R2；N0 L6899–6991 | WP00 逐一讀回 tree、schema、兼容性；無 binding 就阻斷 |
| 單遊戲成功≠泛化 | 特化題材/場景/評估，holdout 泄漏 | N7 L9979–10174, N0 L7128–7296 | A/B/C 三套作品，freeze 過後由獨立方揭題 |

未在本輪重跑舊 CNPGP 失敗；上述因果來自舊直接證據及現行 README，待 WP05/WP15 原始碼與負向重現後可升格為實證。不存在「看到相似案例即確認 RCA」的捷徑。

### 2.3 Comparison｜歷史衝突逐項決策

| 決策 | 採用 | 拒絕/降級 | 來源 |
|---|---|---|---|
| product | 新 APGGE repo、遊戲領域薄層 | CNPGP fork/強制 runtime 依賴 | U/N0 L4840–5021 |
| runtime | Stock Three.js + TS/Vite/WebGL2；Godot legacy profile | 新 C++ renderer、無條件全平台 | N0 L5256–5322, W1/W8 |
| 生成 | Greenware 優先驗證，Blender/Geometry Nodes 和 Material Maker 成熟備援 | primitive factory 作唯一供應、自己造 geometry kernel | N0 L5934–6010, N7 L9517–9679 |
| assets | strict 可重建配方；可另設 Hybrid 經授權 | 強制全 runtime 或雲端圖像、訓練模型 | N0 L6511–6537, N7 L5936 |
| model | Codex 宿主 + AES；DeepSeek V4.1 Flash 供視覺監督，施工模型由實際 provider pin 決定 | Codex=特定 LLM 的錯誤等式；同模型重叫=獨立真理 | N0 L6196–6212 vs N7 L9812–9863；CR02 |
| quality | 六 Oracle＋15 HG；舊 PDQS 60 Q 保留需求候選/回歸 | 以 85.20 直接通關；不相關題材 pixel matching | N0 L7060–7127；N4 附錄 C |
| control | AES Goal/Plan/EDL/RCC/FSOC/FSAR/Mission Gate | 另建 scheduler、task store、canonical writer、全局 hooks | N6 §4；R2 |
| tools | 依需求選一主路，TRC 逐項 qualification | 全裝 267 tools、熱門度當品質 | N3 §7、N0 §2.5 |
| validation | A 原創技術對標、B 原創既有遊戲美術修復、C sealed unseen | 複製 Saltline 受保護內容、用已知 Frost Lantern 作新 holdout | N0 §13/N7 §12 |
| delivery | 私有可玩包＋完整源/配方/evidence；公開分離 | 自動 push/tag/release、歷史 tags 改寫 | N6 §11–12、R1 |

### 2.4 Repo 實況差異與抽取白名單

R1：CNPGP 0.2.2 / r7 / Compiler 0.4.0 / FDE 0.2.0 / AES 0.9.0+r10 / CKRS 0.6.0。README 報告 75 QA calls、PDQS 85.20、15 HG、40 gameplay、90 pytest、23 GPCR；TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME/STRUCTURAL，host authenticity false、formal qualification false、作品 proprietary-pending。R2：AES 0.11.0 / r12 / Compiler 0.5.0 / FDE 0.4.0 / mounted CKRS 0.7.0 vs pin 0.6.0；R2 報告 8/8 qualified-consumed 自身工具、但不代表 APGGE 的准入或宿主真偽。AES 的 loop audit 是 STRUCTURAL_PASS_ONLY、can_accept_mission=false；只有 orchestrator.verify_accept(MISSION) 綁定受信 runner 與同 digest acceptance 才能終態。

抽取決策：保留 N1/N2 的 intent mapping、遊戲中立/專案隔離；N3 的 capability/provider 歷史、R/A/B 選型；N4 的負測及 Q；N5/N6 的分類/transaction/原始證據；N7 的五層/60 能力、AVD、視覺錯判、原創驗收、配方和 provenance。CNPGP code 只抽取經授權、清楚依賴、license/compatibility 可驗、在 APGGE 真實消費的最小片段。Windforge 原有玩法/存檔與測試用原版本快照；legacy screenshots、primitive generator、簡 Shader 作 regression negatives/anti-pattern，不能作新 Golden。保留舊 tag/archive immutable。不得搬運 CNPGP 267 清單、舊 task IDs、雙 scheduler、legacy gate results 或 proprietary assets 到新 repo，除非逐項批准。來源 R1/R2、N0 L4424–4540, L5348–5406。

## 3. 2026 SUPPORT evidence｜外部交叉核證

檢索日 2026-12-22；優先 2026-11-01 之後，成熟底座官方文件允許早於此日（不冒稱近期新發布）。檢索 GitHub、arXiv、官方指南、博客、Reddit；歷史 N0 的教學/影片連結是候選索引，未逐片觀看，故影片內容不作新實測。外部搜索受限於索引與平台取回文本；下列 independent 指來源組織不同且支持同一「窄主張」，不是互相佐證未測產品能力。CKRS 正式證據軸另列限制。

| ID | 來源(A/B)與定位 | 交叉比對／限制 | 工程落點 |
|---|---|---|---|
| W1 | [Meow Solo Saltline 技術文 FAQ](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets)（11 月）；[ThreeNative Saltline game facts](https://threenative.com/games/saltline/) | A 作者自述 Three.js r180/WebGL2、runtime generated、bake/cache；B 不同站列為 Three.js 遊戲但不能獨立核證所有資產來源；完整技術/品質主張 UNVERIFIED | 新作品使用相同類型的圖形方法，非複製遊戲；WP04/17 |
| W2 | [3D GameDev Arena 2026-11-18 abstract](https://arxiv.org/abs/2611.24073)；[GameDevBench ICML 2026 paper](https://proceedings.mlr.press/v306/chi26a.html) | 兩獨立研究支持視覺、玩法、功能都需要檢測，後者報告 visual feedback 有助表現；不是 APGGE 實績 | real playtest、分項 oracle |
| W3 | [GameAtlas 2026-11-26](https://arxiv.org/abs/2611.36351)；[GameEvoBench 2026-12-17](https://arxiv.org/abs/2612.28293) | 兩研究支持可執行條件/規格版本、視覺與行為配對；後者明示 360 多輪案例 | Active spec digest、exact-case、變更後保留舊有效條件及移除要求的負測 |
| W4 | [Playfulness as Feedback 2026-11-24](https://arxiv.org/abs/2611.33457)；W2 GameDevBench | 支持回饋導向 iterative playtest；Play2Evolve 含生成媒體，不能據此判 strict code-native 必得同結果，code release 承諾不等已裝 | LOOP A/EDL，拒絕自行訓練 |
| W5 | [Seen but Overruled 2026-12-02](https://arxiv.org/abs/2612.03224)；[One Worse Image Flips the Winner 2026-11-27](https://arxiv.org/abs/2611.38264) | 不同研究針對視覺 judge 忽略錯誤與候選集合敏感性；不限文字評分 | pairwise、swap/A-A、盲測、隔離 context；不同作者仍需正式 provenance |
| W6 | [Playwright visual comparison](https://playwright.dev/docs/test-snapshots)（官方現行）；[NVlabs FLIP](https://github.com/NVlabs/flip) | 同圖條件比較和 perceptual error 互補；不同專案均非主觀美術評分器 | 真 GPU/同 env capture、影像回歸，不比較不同遊戲畫素 |
| W7 | [Greenware 0.1.5 公告 12-21](https://instruktlabs.com/press/greenware-0-1-5/)（搜尋摘要；直接 open 不可取）；[R3 README](https://github.com/instruktlabs/greenware)；[Kiln](https://github.com/instruktlabs/kiln) | 同開發者，不計兩獨立來源；官方聲稱 Python+CLI+MCP+GLB/measure/check；獨立成熟度 UNVERIFIED | P0 優先候選，隔離 pinned smoke；不自研 SDK；Blender fallback |
| W8 | [ThreeNative get started](https://threenative.com/docs/getting-started/)；[repo](https://github.com/ThreeNativeHQ/threenative-engine)；[11-30 blog](https://threenative.com/blog/make-a-3d-game-with-ai/)；[Reddit 11-30](https://www.reddit.com/r/threejs/comments/1y9gz0g/threenative_free_mit_vibecode_3d_games_on_threejs/) | 官方預設 WebGPU、無 WebGL2；35/37 templates 版本漂移；Reddit 開發者貼文約 125 votes 是熱度不是獨立品質測量。與 W1 的 WebGL2 參照不應混稱同 renderer | 取模板/Agent toolbox 作 donor；不讓 renderer 自動替換 |
| W9 | [Three.js docs](https://threejs.org/docs/) / [GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html)；[Khronos glTF validator](https://github.com/KhronosGroup/glTF-Validator) | 兩獨立組織支持 glTF loader/驗證組合；格式正常不代表語義或碰撞正確 | WP05 GLB validate、runtime render |
| W10 | [Rapier JS Guide](https://rapier.rs/docs/user_guides/javascript/getting_started_js/)；W8 ThreeNative repo | 支持 WASM/JS physics 的引擎整合概念，正式步驟/版本/性能需 probe | fixed timestep/seed，不宣稱跨硬體 bitwise |
| W11 | [DeepSeek API first call](https://api-docs.deepseek.com/)；[Responses API](https://api-docs.deepseek.com/guides/responses_api/)；[Codex integration](https://api-docs.deepseek.com/quick_start/agent_integrations/codex/)；[UK AISI Inspect model providers](https://inspect.aisi.org.uk/providers) | 官方 alias deepseek-flash 目前映射 V4.1-Flash-1214，Responses 支援；Inspect 獨立來源確認 alias/retired models 與 thinking/forced tool 限制。不是 AES host attestation 或 APGGE judge 校準 | CR02/03；實際 model ID、tool、vision probe、獨立 reviewer |
| W12 | [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use)；[OpenSSF Scorecard](https://github.com/ossf/scorecard) | least privilege、pinned dependency、Dangerous Workflow/Branch Protection；Scorecard 是訊號，非 security certification | CI SHA pin、secrets 隔離、no pull_request_target checkout |
| W13 | [GitHub required checks troubleshooting](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)；[status checks](https://docs.github.com/en/pull-requests/reference/status-checks)；[OpenSSF Scorecard](https://github.com/ossf/scorecard) | GitHub skipped job 可視為 success，queue 需要 merge_group，bind latest SHA；OpenSSF 支持 branch protection 但不獨立證實 GitHub 細節，語意以官方為準且正式 repo readback 未得 | aggregate always gate、exact-set、required source App |
| W14 | [SLSA v1.2 artifact verify](https://slsa.dev/spec/v1.2/verifying-artifacts)；[GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use) | 簽名/provenance/builder identity 與 trusted build 相符；不宣稱 SLSA level；v1.1 頁已 retired | artifact digest/issuer/subject/expectations、release gate |
| W15 | [Khronos KTX guide](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/subpages/KTXArtistGuide_glTF-Transform.md)；[meshoptimizer CI source](https://github.com/zeux/meshoptimizer/blob/master/.github/workflows/build.yml) | 可利用成熟 glTF optimize/validator；不代表壓縮無品質損失 | validate before/after，FLIP/runtime regression |

補充歷史候選：[3AGameFactory-GameBench](https://arxiv.org/abs/2612.01413)、[Wharton Pre-Obsoleted](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/)、[Three.js Journey](https://threejs-journey.com/)、[Book of Shaders](https://thebookofshaders.com/)、[GPU Gems](https://developer.nvidia.com/gpugems/gpugems/contributors)、[LearnOpenGL](https://learnopengl.com/)、[Scratchapixel](https://www.scratchapixel.com/)、[Blender manual](https://docs.blender.org/manual/en/latest/)、[Shadertoy](https://www.shadertoy.com/)，均見 N0 §2.1/2.6；本輪未重新逐項核證／觀看，標 UNVERIFIED（候選 learning source，不是規範）。近兩月兩項近期工具的產品聲明與關注度有資料，但沒有可獨立比較下載量、留存、issue resolution、benchmark 和實作成本的完整樣本；禁止宣稱「全社群最熱門／無須試錯」。工程以 qualification 取代摸索。

## 4. Integrated Solution｜全域架構與施工合約

### 4.1 Recommendation｜產品架構

```mermaid
flowchart TD
  O[Owner natural-language game intent] --> A[AES Native Codex Goal and OIRP]
  A --> C[PA-ASES Compiler / AMBP exact cases and frozen oracles]
  C --> R[CKRS Research / SBB-LI / TRC acquisition]
  C --> E[FDE Execute / lease-managed worktree]
  R --> E
  E --> D[APGGE Game Design / Technical Art / Gameplay]
  D --> P[Procedural Graphics / Asset Pipeline]
  P --> T[Stock Three.js / authorized Godot profile]
  T --> Q[Game QA: raw journey + captures + six Oracles]
  Q -->|game local| D
  Q -->|reusable blocker| B[AES EDL / FDE RCA candidate]
  B --> X[isolated Red-Green / review / LKG / same Goal resume]
  X --> E
  Q --> F[FDE Assure / FSAR / trusted Mission Gate]
  F --> L[FDE Deliver: private playable package]
  L --> U[Owner separate public release grant]
```

四條資料面：A 意圖/GDD→OIRP/Compiler/AMBP；B 技術需求→CKRS/SBB-LI/TRC；C AES grant/lease→Execute→外部 tool 施作；D runtime evidence→Assure/FSAR→Mission Gate→Deliver。只引用 AES 原生 schema/CLI／DB，若沒有正式接口就 CR，不創造假 API。AES 管通用 engineering authority，APGGE 管 game semantics、配方、domain adapters、raw evidence。Runtime 不依賴 LLM/API/WAN/生產 Agent（多人/網路另列 scope）。AES native Goal/Plan/Subagent/worktree/resume、OIRP、AIKD、OpenSpec、mise、REA、zizmor、Compiler、SBB-LI/TRC/JIT、FDE execute/RCA/assure/deliver、RCC/FSOC/Oracle Lock/EDL/FSAR/LKG/Mission Gate 逐項列入適用性 ledger；禁止假 receipt、人工 JSON 冒充原生。每次 JIT 記錄 invoked/not_triggered/blocked/skipped_by_policy + reason、raw、version 和 scope。來源 N0 §10 L6897–6991、N6 §4、R2。

### 4.2 九 Skills：一入口＋八專業（不等於九個常駐 Agent）

| Skill | I/O、能力及真實完成證據 | 退出/阻斷 |
|---|---|---|
| apgge | Owner brief→AES Goal/route/domain refs；讀版本/授權 | host/schema 不合、CR |
| game-design | brief→核心 loop/GDD、關卡圖、rules/progression、FTUE、失敗/重試/存檔需求、goldens 需求；OIRP exact IDs | 核心原意衝突停止 |
| procedural-graphics | Art contract/PG need→recipe+seed+GLB/material maps，使用外部算法而非重新造 kernel | geometry/visual/provenance 不合 |
| technical-art | 參考與偏好→style sheet / camera/lighting/color/scene composition／缺陷 patch 建議 | 目標/評審未凍結、重大缺陷 |
| gameplay-programming | GDD/whitebox→實際 rules、input、physics、animation、agent NPC、save／完整可玩 | core loop fail |
| audio-ui-game-feel | events→UI、feedback、audio、accessible controls、pause、quality preset | audio/controls 不可達 |
| asset-pipeline | provider lock/recipe→原生 author bundle+runtime GLB/sidecar+license+runtime proof | rights/seed/cache/loader fail |
| game-qa | frozen contract+artifact→journey trace、capture、raw results、defect records | evidence missing/duplicate/stale |
| autonomous-refinement | defect→EDL 受管候選、repro、red-green、regression、reusable recipe | budget/no progress/rollback/HOLD |

每個 Skill 寫薄入口（目的、適用/非適用、input/output contract、工具能力 ID、依賴/權限、停止、負測），不得另建 orchestration state；第三方原生 Skills/MCP 透過 AES 原生發現與授權，不複製文檔/call schemas。R2 modes 以實際 activation 判斷，N6 M0/M1/M2/M3/M4 歷史模式不得當成新 API。

### 4.3 External-first toolchain／成熟輪子與 qualification

下表為候選採用順序，而非已安裝或品質 PASS。P0=需求路徑優先資格；P1=觸發；P2=延後。R/A/B 指 REUSE/ADAPT/BUILD_DELTA；只有自有遊戲 domain glue 為 BUILD_DELTA，底層均先 R/A。未能雙來源驗證個別工具的成熟度、license、版本或近月活躍度時統一 UNVERIFIED，CR04–05。來源 N0 L6070–6158、W1/W6–W15；N7 L9683–9770；全歷史清單見附錄。

| 領域 | 一條主路 | 替代/按需求觸發 | 用途 / Qualification |
|---|---|---|---|
| Runtime/build | Three.js+TypeScript+Vite（R P0） | ThreeNative donor（A P0）；Godot 原有遊戲（R P1） | import/minimal scene, render, native controls, cold/hot rebuild; 不並行裝兩 renderer |
| procedural geometry | Greenware 0.1.5（候選 P0） | Blender Geometry Nodes/Rig（R P0）；Kiln（donor P1）、threejs-generator（P1）、GeoMeshy（P2） | pin wheel/tree/lock、compare contact sheets、seed change、bake/import、runtime consumption |
| Boolean / spatial | Manifold（P1）/three-mesh-bvh（P1） | three-bvh-csg（browser-only CSG） | nonmanifold/degenerate checks、collision/raycast、perf |
| PBR | Material Maker（P0） | Blender nodes；Procedural Texture Lab/drusniel（P1） | reusable .ptex/node source、color space、maps、render sample 同圖 |
| shader/noise | Three.js PBR/PMREM/Sky/EffectComposer；LYGIA（P0） | FastNoiseLite CPU、webgl-noise GPU 擇責任不重複；TSL/WebGPU P1 | shader compile/LOD/wear/material distinction、GPU timing |
| asset formats | glTF2/GLB + validator；glTF Transform / meshopt | KTX2/Basis、gltfpack，依 profile | validate before-after、license/animation/texture/perf 不退化 |
| physics/gameplay | Rapier fixed step、AnimationMixer | Yuka → NPC、recast-navigation-js → 需要 navmesh 才用 | collision/control/nav/state/replay；W10 |
| feedback/audio/UI | native DOM/canvas + Web Audio/ZzFX | Tone.js / GSAP（rights+features） | event-linked sound、pause/mute/volume/reduced motion、UI read |
| observation | Playwright/Vitest/fast-check | Godot GUT 原遊戲回歸 | journey actual input、negative & boundary、trace/raw |
| imagery/performance | FLIP/OpenCV/FFmpeg/Spector.js/CDP | LPIPS/SSIM 輔助、DINOv2/OpenCLIP (P2) | same scene compare، frame p50/p95/p99、memory/load |
| review | DeepSeek Flash via approved host | independent human/external reviewer 依風險（非 Owner 全程操作） | 240-case calibration、A/B order controls、blind |
| optimization | manual bounded parameter sweep initially | Optuna 或 pymoo（P1，單一主路） | multi-objective constrained Pareto、holdout freeze；避免無目的 tuning |
| assets libraries | Greenware examples / code snippets with verified rights | Poly Haven、ambientCG、Kenney、Quaternius、OpenGameArt、Fab/Unity licensed packs only Hybrid | 按 asset/source/license/attribution/bundle terms；不以站點名稱推定 license |
| engineering | AES r12 toolchain / OpenSpec / mise / REA / zizmor、CKRS、PA | OpenSSF Scorecard、SBOM SLSA provenance as needed | 不重建 8 既有工具；供應鏈/attestation、不可當產品 accept |

Provider 生命週期：Named→Research candidate（CKRS/SBB-LI）→Selected（fit-gap、alternative、pin、license、environment、cost）→Qualified（TRC 真 probe、negative/rollback）→Active（實際 mission consumption/accept evidence）；失敗 Quarantined/Revoked/Deferred→明確 reactivation condition，不任意跳級，正式 enum 用 AES schema。每項建記錄 provider、capability、origin/license/hash/ref/argv/version/expect、exit/raw/trust、consumption artifact、rollback、cost/scope；adapter 僅補齊 APGGE domain tag。若現成工具滿足 80%（只作排序，不作 qualification），填 R/A/B 比較，BUILD_DELTA 必須證成未滿足必要需求、可復用商業/開源替代均不合的具體證據與隔離維護成本。任何網頁、README、MCP output 屬不可信輸入；不自動執行其安裝指令或提供 token。來源 N3 L1048–1190、N6 CAC11、R1 R-B1–3、W12。

### 4.4 程序化圖形五層（PG map 詳附錄 A）

1. L1 Provider/format：成熟庫/CLI/DCC/runtime/adapter，AES TRC。
2. L2 Generative algorithm：parametric modeling/sweep/bevel/CSG/SDF/UV/LOD、noise、mask、散布、spline、rig、PBR/lighting，用現成算法。
3. L3 Recipe：source/seed/parameter ranges/deterministic build、物理尺度、PBR map/rig、預算、accept cases；一個參數變化不得破壞 functional/style invariants。
4. L4 Asset family：根據同配方產生形態、尺寸、材質、磨損的不同合法變體；模組化接點、碰撞、LOD、命名一致。只在多視角＋runtime 真值通過後納 reusable。
5. L5 Scene composition：world/terrain/lighting/shadow/fog/water/props/storytelling、player sightline/readability、環境互動、鏡頭/音效連動；多時間/距離/位置驗收，單 asset 美觀不等場景。

Strict Code-Native：所有主體圖形由可執行、可追溯、授權合格的程序化來源生成；build-time baked GLB／load-time／runtime 三時機自由選：複雜靜態→build、種子變體→load+cache、視點/天氣/VFX→runtime。禁止 fake code-native：wrapper loading 不透明下載模型/貼圖不屬 strict；生成配方的測試圖可獨立授權作評審 reference。Hybrid profile 允許 Owner 授權外部 game-ready asset／貼圖/生成式素材作縮時支援，分別標來源，不以此通過 HG06 strict。來源 N0 §6、N7 §11/PG 五層。

首場原創 layout 製作策略：先義務驅動 whitebox＋走位與互動、決定構圖/比例/光色，再用工業設施可拆解配方（管線/風扇/儀表/護欄/門/泵/平台等一般物件）、surface masks/metal-rough/normal、獨立 label/decal、低中高品質模式、interaction event；不複製 Saltline 的地圖/角色/武器/畫面。visual budget 初始候選 1920×1080 60fps、p95 frame-time ≤ 16.67ms 只在指定硬體及 profile 核准後啟用，另記 p50/p99、冷熱載入、memory/latency/GC。不是跨 GPU 的硬保證。使用 instancing/batching、meshopt、LOD、texture atlas、seed cache；先量測熱路徑再優化。N0 L6492–6537, L7596–7615。

### 4.5 配方／圖形工作台與原生工具命令（待資格）

```bash
# 僅在 WP00/03 approved isolated env；wheel hash 已驗證才安裝。
python -m pip install --require-hashes -r locks/greenware.requirements.txt
greenware discover --capabilities
greenware init --path workshop --harness codex
greenware examples --copy example:trailstop/bench --out programs
greenware build --program programs/trailstop/bench.gw.py --out out
greenware measure --bundle out/bench --contacts
greenware check --bundle out/bench
greenware export --bundle out/bench --out delivery/bench --runtime
greenware matrix --bundle delivery/bench --engines three
```

R3/N0 §7 CLI 候選：以 pinned 0.1.5 --help/manifest 讀回驗證實際參數與輸出目錄；matrix 所需 browser/WebGPU/three extra 單獨准入。上列示例是官方範例 smoke，不是新遊戲；不得無授權提交外部範例成品。幾何/palette/material/LOD/rig/collision/origin/UV/normals/scale/triangle budgets 必檢；export 用原生 full bundle、GLB＋sidecar，再 validate→Three GLTFLoader→in-game interaction/render/collision proof；headless preview 不等實際 runtime 消費。Greenware fail 就 Blender Geometry Nodes＋Python headless bake；保持相同 recipe acceptance，不改目標。所有輸出 preserve author source（native bundles 帶完整生成資訊），runtime copy 只含必要 bytes。只建 APGGE delta，包括 category/style intent/game asset slot/PG IDs/acceptance refs，不複製原生 asset database。

```yaml
# contracts/domain/recipe.example.yaml — PROPOSED, not Greenware/AES native
schema_version: 1
recipe_id: industrial.pump.v1
provider_ref: trc:greenware
provider_lock_ref: locks/providers.lock.json
source_entrypoint: recipes/geometry/pump.gw.py
source_sha256: null                 # MISSING: never fill with dummy
license_ref: null                  # blocks use until verified
generation:
  phase: build-time
  seed: 71041
parameters:
  width_m: {min: 0.8, max: 2.4}
  height_m: {min: 1.0, max: 3.0}
output: {geometry: GLB, materials: metallic-roughness, collision: required, lod: required}
capabilities: [PG01, PG02, PG09, PG16, PG52, PG56]
acceptance:
  structural: [ASSET-GEOMETRY-01]
  visual: [ASSET-VISUAL-01]
  runtime: [GAME-ASSET-01]
evidence: {status: NOT_RUN, references: []}
```

cache key=SHA256(canonical recipe source tree + parameter set + seed + provider lock + output profile + dependency digest); same seed reproducible normalized output manifest（time metadata separately）；不同 seed 驗證分布/mesh/layout bounds；cache hit 仍檢查 artifact digest 和 required case；build atomic temporary directory→immutable bundle。導入前 distinct visual refs（clay / material / scene），標明每幀 object ID, recipe, source code symbol/region, material IDs, camera, scene/build/env。這讓 AVD 缺陷可定位到真正產物而非無目標重寫。[N0 L2361–2453, L6613–6668]

### 4.6 Art Direction／視覺評審與品質改善

Art Contract 由 Game Design + Technical Art 依 Owner 輸入轉換，必要欄位：主題/體感、藝術方向、禁止項、色彩/光/形/材質語法、角色比例、world scale、UI legibility、target hardware、reference rights/digest、critical scene/journey/camera、positive & negative examples、每項優先級、approval provenance。非專業 Owner 不必填技術參數：Agent 提出少量可分辨視覺選項，從既有需求推導低風險預設；重大 style/rights/scope 變更才開 CR，不能自行降低原意。

Reference = 外界已授權典範（質感/技術，非直接 pixel matching），Target = 已核准需求+原創畫面目標（固定），Golden = 過獨立驗收後實際 Build（不是候選自己截）。Frozen pack 存 source rights、image hash、camera/seed/env/scene/input trace、case IDs；不可在 patch 中改，改需求需 CR/new revision，前版本回歸。判斷高品質採多觀點、真 gameplay video、clay、depth/normal/object-id、screen/near/far/motion/shadow 視圖，raw 可復現；色彩數量或 screenshots count 不等品質。W2/W3/W5/W6；N0 L1827–1910, L2020–2265, L6671–6824；N7 L1027–1128。

```json
{
  "schema_version":1,
  "defect_id":"V-EXAMPLE-001",
  "status":"NOT_RUN",
  "case_id":"HG09.scene-a",
  "build_digest":null,
  "oracle_digest":null,
  "capture_ref":null,
  "camera_id":"scene-a-entry",
  "region_normalized":[0.3,0.3,0.6,0.7],
  "object_ids":["pump-01"],
  "recipe_id":"industrial.pump.v1",
  "source_ref":"recipes/geometry/pump.gw.py",
  "severity":"candidate",
  "observed":null,
  "expected":"approved style and plausible mechanical connections",
  "repro_ref":null,
  "fix_proposal":null,
  "after_ref":null
}
```

模型：Codex 是宿主/工具控制，不能把它當作固定模型。依 W11 官方 alias/Responses，施工與 AVD 可使用 DeepSeek Flash（使用者此前要求 same model roles；N0 最新提案主張 Codex 施工＋DeepSeek 審查，並不代表已決定 Codex 內部模型）。WP00 鎖 actual model ID、host/adapter protocol、multimodal input/tool calls/structured output/token/cost，而非偷偷換模型。A 場景 maker 只能讀既有 Art Contract 及 defects，B visual judge 獨立新 context、看 raw 圖/視頻與 rubric 不看 maker 自評，C FDE reviewer 與 gate 不由 B 自簽；同模型多個 context 非獨立來源，也不是人類品質的替代。模型 output 必帶 image digest、region、缺陷定位、criteria ID、confidence、uncertainty/abstain；不提供原始圖或 parse fail → MISSING/FAIL-CLOSED。API key 只在受信環境 secret store；不進遊戲或 PR；實際模型識別和資料傳輸權利核准後才呼叫。

校準集 240（6×40：geometry/material/lighting/composition/motion/preference）候選：標註 positive、severe/ordinary defect、A/B 隨機、AB/BA swap、A/A tie、人類/Owner 已表達標註，按 scene/asset family 分 train/calibration/held-out，不在校準中調參到 holdout。記 raw judgments/confusion matrix/sample denominators、不平衡 severe recall、置信區間與每領域錯誤率。候選 gates：defect accuracy ≥90%、severe recall ≥95%、AB swap ≥90%、AA tie ≥90%、preference agreement ≥85%、repeat ≥85%、schema 100%。任何 required denominator=0 直接 fail；同時記每類 recall，總平均不抵銷 severe 漏判。這些是 N0 §8.6 未驗證門檻，需 Owner/AES freeze，不能宣稱模型本來即達標。校準失敗或 uncertain → 模型只提建議，獨立 reviewer/已授權人類標註判決；沒有則 HOLD 視覺 gate。JIT review：首次 style、首資產、major patch、masked/changed region、代表旅程、final 全覆蓋，普通邏輯修改不每幀呼叫模型。預算用 token/秒/次數 ledger，只對 change scope 失敗項擴張，最終 full journey 不省略。

### 4.7 完整生產 12 階段（LOOP A）

| Stage | 輸出與起止（來源 N0 §9、N6 §6） |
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

NPC（需求觸發）：可辨識行為、patrol/interact/chase/avoid/fail-recover、navmesh、不穿模/越界、deterministic rule/seed。2D/2.5D/3D 選 profile 而非單一題材；不同題材需要不同特定 case。核心 gameplay 包含 meaningful choices/feedback/progression/beginning and ending、失敗後恢復；不是好看不可玩圖集。實際遊戲操控測試包含 mouse/key/pointerlock、focus/blur、resize、pause/resume、sound toggle、重啟與存讀檔（適用）；不得直接改遊戲內部 state 假裝玩家完成 journey。

### 4.8 AES 協作與 CAC 語義轉接（不建立第二套 CAC runtime）

沿 N6 §4.2 的 12 classes 映射現行 AES：C01 identity→version/tree/license/host、C02 activation→actual Goal/profile、C03 authority→Main 唯一 writer CAS、C04 discovery→mandatory/optional inventory、C05 blueprint→真四 pack/compiler；C06 execute→grant/lease/effect/round；C07 research→CKRS raw/RCA；C08 assurance→independent exact cases；C09 evidence→same-run manifest/digests；C10 evolution→proposal/candidate/holdout/rollback；C11 provider→TRC pin/qualify/consume；C12 delivery→FDE candidate/owner release。C06A blocker、C09A durable checkpoint、C10A RCA/candidate、C10B admission、C10C resume、C10D rollback 僅是 domain mapping；以現有 AES 正式機制完成，不複製 schema/engine。R2 audit structural-only，以下命令可在正式已裝環境執行預檢：

```bash
python -B -m aes version
python -B -m aes loop status
python -B -m aes loop audit --out evidence/preflight/aes-loop-audit.json
```

版本候選 AES 0.11.0/r12、PA Compiler 0.5.0、FDE 0.4.0；README product pin CKRS 0.6.0 tree 6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1 vs mounted 0.7.0 tree 5419ce27e6eb5779fcafdb7d91f585e83d0dc8855af962ffb55fb73e483d7e46；本輪 CLI 確認後者，禁止寫兩者相容。AES README 報 mise/Node 24.24.0/Python 3.11.9/Git 2.53.0/pytest 9.1.1/OpenSpec 2.4.1/REA7.2.0/zizmor1.33.1；均須真 host readback，不能用文件版本充 installed pin。環境 cache AES 0.10.0 的存在不等正式 0.11.0。WP00 唯讀 readback，確認實際 manifest, trust policies, compatibility tests，之後只有 Owner-authorized update path；保留原始 release。不可直接 import or call 任何未驗證 AES internal API。

## 5. 双 LOOP、事件、權限與 Fail-Closed 降級

### 5.1 LOOP A/B 運行與 RCA 交易（N5/N6, N0 §11, N7 §14）

A：同遊戲的目標→生成→playtest/captures→缺陷→修補→same-oracle Red→Green→保持其它維度→達標。B：真正可複用引擎能力缺陷/多遊戲證據→AES EDL candidate→獨立驗收→mission-local admission→跨遊戲消費→global recommendation（Owner scope）。不能以 local bug 憑空升格引擎；不許在同 run 修改 AES 控制核心或 oracle。所有迴圈由 AES 調度、統一 budget、closure，並非另一 scheduler。迭代每次最小 patch，保留 baseline，hard gate 無退化、改善分項用 paired same context、接受前全部 required regression，未改善 revert。候選預設 plateau=連續 3 次無可量測目標改善；每輪最多一次 scoped new strategy，達 budget/unsafe/no reproducible defect→停止，具體門檻於 contract freeze，非無限重試。可對 texture/noise/lighting 等數值用 Optuna/pymoo 做 bounded Pareto，hard constraints 不換取平均 KD，holdout 不參與調參。來源 N0 L2321–2698, L6992–7057。

| Trigger class | 類別 | 事件路由 / Degrade |
|---|---|---|
| B0 | game-local defect | 同遊戲 worktree/lease LOOP A；可重現→patch→同 oracle regression |
| B1 | intent/GDD/scope conflict | 停 affected、CR、approved revision+recompile；不改原意 |
| B2 | reusable skill/workflow defect | E01–12 LOOP B |
| B3 | generator/adapter/QA defect | E01–12；oracle change separate CR/re-freeze 不自降 |
| B4 | provider/env failure | freeze evidence、qualified fallback + same oracle；無 fallback HOLD |
| B5 | AES/PA/CKRS boundary failure | 停 affected; 獨立 AES change，APGGE 不修改 AES |
| B6 | rights/security/cost/authority/hard quality | HOLD/BLOCKED；保留 LKG；可授權、安全且不改 target 的替代路徑 |

| E-step | 前置→行動→證據 | Fail-closed |
|---|---|---|
| E01 | raw fail, task/rev → classified blocker; dedup signature | 無 repro provenance 即 UNVERIFIED |
| E02 | quiesce affected transitive dependencies；revoke/settle leases & UNKNOWN reconcile；checkpoint | still running/unknown effects 不續跑 |
| E03 | CKRS read pinned logs/source/alternatives | 類似案例非 RCA |
| E04 | isolated worktree same input/seed/env/oracle → baseline red | 不可重現，不宣稱根因 |
| E05 | hypotheses/control one variable; same oracle discrimination | 無排他支持，HOLD investigation |
| E06 | FDE/Compiler change + AES plan revision、exact-case refs/scope/rollback | permission/rev mismatch stop |
| E07 | isolated minimal patch, protected oracle/holdout | self modify gate/active denied |
| E08 | independent old red,new green，同 fixture/oracle | not-run/stale/skip fail |
| E09 | impacted + all required regression, save/schema/provider compatibility | failure → rollback |
| E10 | frozen heldout/cross-game qualified candidate | contaminated/unseen unavailable no global admission |
| E11 | candidate digest + LKG + independent evidence + scoped approval TTL | invalid/stale/forged denied |
| E12 | atomic switch → fresh session/grant → canary → same Goal resume → rerun blocker | failed canary/mismatch rollback/HOLD |

Checkpoint 是 AES 原生 ledger 的不可變引用，不是 APGGE 任務資料庫：goal key, plan rev/CAS, task exact-set, workspace HEAD/tree+authorized dirty diff/untracked manifest, provider/recipe lock, save schema, seed/cache, oracle digest, evidence root, round/cost, grant/lease receipts, effect id/attempt/unknown count, old active pointer, repro. Durable PREPARED(old/new/digest/checkpoint/effect), fsync/same-FS atomic switch CAS, COMMITTED/rollback, restart (not hot replace). Worker crash before/after atomic move，對帳 pointer/ledger/external effects 再確定 resume；未知 write 不重送。Windows 或不同 FS 只能用已驗等價交易，不聲稱原子。failure signature canonical hash(oracle_id, subsystem, invariant, minimized input, failure_class)，timest/line no identity; main adjudicates collisions. N6 L361–400 及後續。

### 5.2 Event / permission matrix

| Event | 執行者與權限 | 強制 gate / 結果 |
|---|---|---|
| New brief / revision | Owner grant, Main writes canonical OIRP/AMBP/Plan | source snapshot/rights/CR/Oracle lock |
| Provider discovery/version update | CKRS readonly; isolated adapter worker install after authorized pin | TRC qualify + rollback; deny global install/secret exfil |
| Execute game task | AES lease scoped path / one worker | raw receipt exact task/commit/digest; no active engine/Oracle edits |
| visual QA | read-only snapshot, reviewer no maker worktree write | images / calibration / context isolation |
| candidate patch | only isolated worktree, scoped lease | E01–12; no oracle/golden/holdout mutation |
| branch PR | read-only token, ephemeral hosted CI, no paid API or secrets, no self-hosted untrusted code | cheap regression & exact structural gate, never Mission ACCEPTED |
| merge_group | same required checks on queue SHA | no stale earlier PR check |
| protected candidate full QA | trusted runner plus exact grant; secrets only trusted stage; package/renderer sandbox | exact HG set, independent FSAR and AES binding |
| workflow_dispatch | trusted actor scope/build config, no free-form commands | re-run exact digest, no bypass |
| release/tag | Owner explicit artifact+target+visibility, protected environment, dedicated publisher write | AES Mission accepted + signature/attestation + digest readback |
| cancel/timeout | AES stops, reconcile active effects, copy checkpoint | missing evidence FAIL, LKG only |
| dependency security event | quarantine/readonly RCA, signed update candidate | same Oracle & regression; affected release HOLD |

RACI: Owner controls intent/rights/budget/public release; Main only canonical writer/merge/admit within grant and never self-certifies; producers write approved files/recipe; tool researcher read-only; verifier independent immutable context/read-only artifact; FDE Deliver writes approved candidate only; publishing scope separate. No private API credentials in user-visible evidence. Public PR never touches shared GPU/holdout/secret. Required check report responsibility defined §8, ruleset expected App and no bypass; trusted checks must live outside candidate's writable branch; Github hosted PR result only advisory for formal gate. W12–W14, N6 §4.

### 5.3 Degrade Matrix（不降品質門檻）

| 缺口 | 可用降級 | 禁止／必停 |
|---|---|---|
| CKRS pin/compat not bound | 本次研究以實際 0.7 CLI＋native retrieval，標 LIMITED；WP00 read-only | 冒稱 0.6.0 完整/正式合規 |
| AES host/API/identity unavailable | export read-only plan + isolated diagnostic smoke | 不冒稱 AES governed strict、不得 accept/release |
| Greenware/driver unsupported | qualified Blender bake+GLB import, same oracle | fake measure/import; direct fallback 未准入 |
| ThreeNative renderer incompatible | keep stock WebGL2, donor only; qualify selective adapters | 自動替換 renderer/降 shader/改畫質要求 |
| GPU evidence missing | software smoke labeled non-performance, schedule target GPU | HG12 fail; screenshot not substitute |
| DeepSeek/API outage or uncalibrated | deterministic checks + independent reviewer where approved | no VLM accepted by default; visual gate remains blocked |
| license/ownership unknown | quarantine asset/provider, lawful code-native substitute | publish/ingest unclear rights denied |
| budget exhausted/cost unauthorized | maintain LKG, HOLD + known remaining cases | uncontrolled retry/new paid API |
| artifact mismatch/unknown effects | freeze, reconcile, rollback | no retry blindly |
| holdout unavailable/leaked | seal fresh original brief after freeze | no generalization pass |
| PR skip/fork/queue no check | report failure/pending aggregator, rerun exact SHA | no neutral/skipped interpreted PASS |
| missing external 2nd support/old docs | candidate only; isolated probe + secondary evidence planned | no formal verification/no-source-no-norm |

## 6. Implementation & Test｜可執行交付計畫

### 6.1 Repository layout / authority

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

禁止大量空目錄架構先行、禁止 new core scheduler；按 WP 實際消費逐項建立。AMBP、checkpoints、canonical ledgers 由 AES 寫；APGGE contract 只描述 domain evidence 並引用正式 keys。原始來源 pin、secret、review labels/holdout 分離；歷史 evidence、LKG immutable，更新只新 revision。來源 N0 §14–16, N6 §4。

### 6.2 24 Work Packages（先驗 art/oracle，再大規模生成）

| WP｜依賴 | 施工/生成物 | Gate / 失敗出口 |
|---|---|---|
| 00｜U | actual AES/CKRS/PA/host/model version/tree, repo scope/grant, rights/budget | identity + capability probe；CR01–03 |
| 01｜00 | greenfield private repo / AGENTS / permission boundary | no CNPGP runtime dep、no release auth borrowed |
| 02｜01 | OIRP/intent map, AMBP true compiler, exact-case contract | no missing critical req; compiled digest |
| 03｜00,02 | CKRS/SBB-LI/TRC candidate/lock/provider probe | main/fallback actual qualification/rights |
| 08a｜02 | Game Design initial GDD/art target/scene/camera, minimal oracle freeze（前移） | M1 目標不空、approved scope |
| 04｜03,08a | Stock Three/TS/Vite starter+actual controls | build/serve GPU render/keyboard & pointer |
| 13a｜04 | minimal fixed capture and gameplay trace（前移） | build/seed/env/camera digest |
| 05｜03,08a | Greenware smoke+author/GLB+runtime accepted assets | validation/variants/measure/rights/consumed |
| 06｜03,08a | Material Maker shader/material family in scene | PBR maps differentiate/UV/texture rights |
| 07｜04,05,06,13a | artistic professional scene playable pilot | M1 actual screen+style/defect gate; not full mission |
| 08｜07,08a | GDD/Art Contract finalize active scope and exact cases | user intent preserve; changes CR/recompile |
| 09｜08 | whitebox full loop / level graph, state/save | actual end/failure/retry |
| 10｜05,09 | character/rig/animation/interaction, physics | temporal/collision/layout |
| 11｜09,10 | UI/audio/game feel, complete slice | real playable slice, feedback and controls |
| 12｜11 | Playwright seeded journey+negative input | real logs/trace/full journey |
| 13｜12,13a | multi-view/clay/depth/ID/diagnostic captures | source provenance, stable camera raw |
| 14｜13 | independent reviewer calibration & negative examples | approved threshold; missing judge blocks visual |
| 15｜12,13,14 | all 15 HG domain Oracle / adversarial test | exact-case frozen set, reject false-pass |
| 16｜15 | EDL repro / scoped candidate / rollback / resume | red-green same oracle incl non-regression |
| 17｜11,16 | Breakwater original full demo | strict graphical reference + playability |
| 18｜05,16 | Windforge authorized original game art remake | preserve gameplay on Godot, reject legacy visual baseline |
| 19｜17,18 | transferable package loop B and independently verified recipes | at least two actual consumers; delta receipts |
| 20｜19 | external holdout sealed after freeze; unseen original game | full same HG, no leakage/retune |
| 21｜17–20 | all regression/license/security/clean build/target GPU | exact-set real cases all PASS |
| 22｜21 | AES immutable FSAR, trust binding/Mission Gate | structural != formal; all CR blockers closed |
| 23｜22 | private plugin/source/build/docs/manifest/LKG | clean install+play+rollback; public publish separate |

WP08a/13a are dependency splits not new parallel authority（修正 N0 先有專業場景再訂 art/QA 的循環依賴）。M0=00–03/08a，M1=04–07/13a，M2=08–11，M3=12–16，M4=17–20，M5=21–23。Only independent authorized lanes parallel（assets/gameplay/QA），Main single canonical writer. Milestone stop-loss M1 fails→investigate, no M2–M5 blanket build; actual duration/budget from approved scope and measured throughput, not guaranteed 7/15 days. N0 §15, N6 §4/7, W3.

### 6.3 三款產品級 benchmark / DOGFOOD

| A/B/C | Scope / 真正驗收 |
|---|---|
| A Breakwater Protocol（候選原創） | 10–20 分鐘 first-person industrial exploration / equipment tasks / challenges，港區設備室但原創空間、故事、視覺、互動；Strict Code-Native；30 種資產家族/16 材質/40 labels 為候選規模不是品質證據。固定場景、近遠景、雨霧光照及實際操作；不複製 Saltline |
| B Windforge Expedition Remake | 原 CNPGP 授權範圍內的原創玩法、探索/採集、工坊/升級、Boss、撤返、save/retry；Godot 保留，重製角色/敵人/場景/NPR/PBR/FX/UI，兩 style profiles 真正可辨，功能 baseline case 及同場景 old/new art review。rights 未授權則不取 assets；HOLD B，不用 A 代替 |
| C Sealed Unseen Original | 獨立管理人凍結 package/recipes/provider/threshold/test harness 后才揭題（例不同視角策略/探索，具新規則/畫面），新 owner brief 到完整 demo，不調整 heldout evaluator；失敗保留 raw，若修復 framework 需新的 sealed test。原 Frost Lantern 歷史題不當新 unseen |

A/B/C 共用 quality contract，但 benchmark 特化的 scope/mandatory cases 由 frozen GDD 定義。Cross-game reuse 實際消費≥2（候選），以圖形 recipe/adapter 在不同場景實際 artifact refs 證明；單一成功圖或複製成品不算泛化。N0 §13, N7 L9979–10174。

### 6.4 六種 Oracle、六品質領域與 15 Hard Gates

共通規則：target build/tree、oracle/active req/asset lock/runner env digest、一致 replay/input、exact expected case registered before run；每 case raw stdout/exit + screenshot/video/stat or trace + observed/expected + producer/run ID；fresh 独立 verifier 證據。時間/driver差異記錄，pixel threshold 只同場景/攝影機/renderer/host profile，跨場景用 rubric/semantic。每個 hard gate NOT_RUN/MISSING/FAIL/SKIPPED/STALE 皆無法通過。加權品質分（候選 visual30/gameplay25/controls15/AV10/stability10/completeness10）只診斷，無補償；舊 PDQS 60 Q 作可追來源的回歸庫（附錄 B），不直接沿用 85/75/80。Six oracle: structural (glTF/recipe/measure), functional (Vitest/Playwright), semantic (blind labels), visual (art direction, actual review), temporal (trace/video/audio), performance (runtime metrics). Capability/repro/rights/provenance 是跨 oracle obligations，不需第七自建框架。來源 N0 L7060–7127、N7、N4 附錄C。

| HG | exact acceptance & raw | 必拒 |
|---|---|---|
| 01 Intent | OIRP atoms→active requirements→case/task exact coverage；no omitted required feature | unmapped, contradiction, removed feature still active |
| 02 Launch | clean host boot, actual input, no fatal console, menu | screenshot-only/build-only, missing artifact |
| 03 Gameplay | full core loop success + failure/retry, state transitions asserted via observed action | direct state injection/scenario skip |
| 04 Controls | actual focus/key/mouse/controller as scoped, pause/resume and UI target | button decorative/input dead, cursor trapped |
| 05 Runtime assets | required IDs all loaded/visible/interactable, GLB source mapping, collision/LOD | preview good but runtime absent/hidden |
| 06 Code-native | clean rebuild from complete recipe/seed/tool locks/no hidden imported main geometry/texture; verify normalized outputs and provenance | untraceable blob, external nonstrict counted strict |
| 07 Rights | every used dep/asset has verified permission/attribution/distribution terms; SBOM & asset manifest exact-set | unknown/mixed restricted assets |
| 08 Placeholder | semantic positive/negative recognition by locked judge & independent review, required asset/scene coverage | many colors/simple blocks, empty collection vacuous |
| 09 Severe visual | fixed view + full journey/multi-view/video, no unresolved severity blocker | clipping/blank/lighting artifacts, stale screenshot |
| 10 Art direction | locked target dimensions and Owner preference, blind paired review and calibrated threshold | self-generated golden, low similarity to unrelated reference misused |
| 11 Audio/Motion | animation/action/feedback/visible state sync, control/mute, event log/video/audio | static nice but clipping/unsynced |
| 12 Performance | actual target hardware profile agreed bounds; p50/p95/p99, cold/hot load, memory, no crash | software capture as GPU, target undefined |
| 13 Regression | required old active behaviors incl saved schema & added/removed requirements correct, exact suites | missing case, modified oracle, replay stale |
| 14 Integrity | immutable build/oracle/active requirements/source/run/runner/evidence manifest digest; no equivocation | cross-run, duplicated/missing raw, forged receipt |
| 15 Formal accept | AES authentic full-scope FSAR/trusted runner registration and same-digest acceptance binding, owner authority and successful Mission Gate receipt | structural audit, reviewer self-sign, unattested host |

### 6.5 Minimal regression Test Tracking List（每筆 all NOT_RUN）

| T | fixture / expected fail or pass | HG / owner |
|---|---|---|
| T01 | missing intent + withdrawn mechanic still present → FAIL | 01 QA/FDE |
| T02 | clean launch + real input / unavailable build → fail | 02/04 QA |
| T03 | real journey success/fail/retry/save-load; input mutation fails | 03/04/13 QA |
| T04 | asset missing from actual scene although preview good | 05 QA |
| T05 | valid GLB but incorrect dimensions/normals/rig | 05/08 technical art |
| T06 | same seed clean rebuild; change seed expected variation; hidden import fails | 06 asset pipeline |
| T07 | unknown rights & manifest tamper | 07 FDE |
| T08 | colorful primitive placeholder / empty artifact set | 08/09 QA |
| T09 | camera swapped to hide defect, HDR/color mismatch, image hash stale | 09/10/14 QA |
| T10 | nice still frame but animation clipping, HUD occlusion, missing audio events | 04/11 QA |
| T11 | scene slow GPU / wrong profile / software fallback | 12 QA |
| T12 | A/A tie, swapped A/B, duplicate, missing image, schema invalid | 09/10 QA |
| T13 | self-updated Golden, lowered oracle after patch, leaked holdout | 10/13/14 reviewer |
| T14 | stale grant/task/rev/lease, double effect/unknown effect/cancel | 14/15 AES/FDE |
| T15 | baseline wrong oracle, unrelated patch, empty exact set, duplicate ref | 13/14 FDE |
| T16 | actual red→green; candidate regress another feature; rollback/crash before/after commit | 13/14 FDE RCA |
| T17 | external tool selected-not-qualified or missing consumption; schema mismatch | 05/06/07 TRC |
| T18 | PR skipped job, missing result, merge_group stale SHA, duplicate check | 14 CI |
| T19 | forged signature, wrong signer/issuer/subject, local structural audit only | 14/15 FDE |
| T20 | direct model/API missing image or wrong model; quota exhaustion | 09/10/15 QA |
| T21 | holdout on ref already known / tuning contamination | 13/15 FSAR |
| T22 | clean delivery offline, license notices and rollback, immutable old tags | 02/06/07/15 Deliver |
| T23 | wrong tree pin/claimed installed version, API absent | 14/15 WP00 |
| T24 | same requirement across A/B/C, actual two consumers, no project special case | 01/05/13 FSAR |

Add N4 60 Q rows and N6 E/NL cases as mapped exact cases (appendix B historical). This list is minimum; the real Compiler exact-set includes each mandatory requirement and generated test, not hardcoded 24 count.

## 7. Code Blocks｜可套用候選實作與信任界線

以下提供**實際可編譯/執行的局部 fail-closed validator、config、workflow scaffold**；新 repo 尚不存在，沒有任何跨 AES 的虛構 CLI。若缺真實 lock/case receipts/runtime artifacts，腳本預期 fail，非「一鍵完成 APGGE」。這些模板由 WP02/WP15/WP21 適配 AES 正式 schema 後導入。獨立 reviewer 在候選 branch 之外保存 expected contract 與 verifier version。W12–W14、N0 §10/12、N6 §4/7。

### 7.1 AGENTS.md（薄型產品入口）

```markdown
# APGGE Engineering Rules
- Produce a complete original playable demo from the Owner's brief.
- Treat AES as the sole engineering control plane. Discover actual grants,
  leases, versioned schemas and mission authority; never forge receipts.
- Prefer existing qualified tools / recipes. Research before coding a new wheel.
- Keep original assets reproducible from source/seed/pins; hybrid is separately labeled.
- Freeze active requirements, target, oracles, required case set and holdout
  before candidate implementation. No acceptance by self-report.
- Separate maker and reviewer contexts; use real playtests and GPU captures.
- For defects preserve red evidence, isolate patch, run same oracle, reject
  regression, reconcile effects, and resume same Goal through AES.
- Missing evidence, rights or authorization is BLOCKED. Stop at budget limits.
- Deliver clean-build playable artifact and full reproducible provenance.
- Never publish or change external repos without artifact-specific Owner grant.
```

### 7.2 Config / exact-set contract 示例

```json
{
  "schema_version": 1,
  "profile": "web-three-strict",
  "state": "PROPOSED_NOT_RUN",
  "authority": "AES",
  "required_gates": ["HG01","HG02","HG03","HG04","HG05","HG06","HG07","HG08","HG09","HG10","HG11","HG12","HG13","HG14","HG15"],
  "thresholds": {
    "hardware_profile": null,
    "visual_calibration_ref": null,
    "budget_ref": null,
    "owner_art_contract_ref": null
  },
  "release": {"authorized":false,"trusted_acceptance_ref":null}
}
```

真正 gate lock 是由独立 owner-approved compiled contract 投影產生，例 shape: `{"build_sha256":"64 hex","oracle_sha256":"64 hex","commit":"40 hex","required_cases":["HG01.intent",...],"cases_to_gates":{"HG01.intent":"HG01",...}}`，不允許 null／示意值；不能由 candidate 提供。results shape: `{"build_sha256":...,"oracle_sha256":...,"commit":...,"cases":[{"id":"HG01.intent","status":"PASS","raw":"raw/intent.json","sha256":"64 hex","exit_code":0},...]}`。raw path 相對 evidence root；每個 case unique，實際 semantic assertions 由原生 tests + FDE reviewer 確認；結構檢查不判斷圖片是否好看、不自行簽章/accept。

### 7.3 scripts/verify_evidence.py（只驗結構完整性）

```python
import argparse
import hashlib
import json
import re
from pathlib import Path

GATES = {f"HG{i:02d}" for i in range(1, 16)}

def need(condition, message):
    if not condition:
        raise ValueError(message)

def no_duplicates(pairs):
    obj = {}
    for k, v in pairs:
        need(k not in obj, f"duplicate JSON key: {k}")
        obj[k] = v
    return obj

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=no_duplicates)

def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
            h.update(chunk)
    return h.hexdigest()

def hexstr(value, n):
    return isinstance(value, str) and re.fullmatch(f"[0-9a-f]{{{n}}}", value) is not None

def verify(lock, result, root, commit):
    root = root.resolve(strict=True)
    for key, n in (("commit", 40), ("build_sha256", 64), ("oracle_sha256", 64)):
        need(hexstr(lock[key], n) and result[key] == lock[key], f"{key} mismatch")
    need(lock["commit"] == commit, "stale commit")
    expected = lock["required_cases"]
    mapping = lock["cases_to_gates"]
    need(isinstance(expected, list) and bool(expected)
         and all(isinstance(c, str) and c.strip() for c in expected),
         "empty/invalid case set")
    need(len(expected) == len(set(expected)), "duplicate required case")
    need(set(mapping) == set(expected) and set(mapping.values()) == GATES,
         "required gate coverage mismatch")
    rows = result["cases"]
    need(isinstance(rows, list), "invalid cases")
    ids = [row["id"] for row in rows]
    need(len(ids) == len(set(ids)) and set(ids) == set(expected), "case exact-set mismatch")
    used = set()
    for row in rows:
        need(row["status"] == "PASS" and type(row["exit_code"]) is int
             and row["exit_code"] == 0, f"non-pass: {row['id']}")
        rel = Path(row["raw"])
        need(not rel.is_absolute() and ".." not in rel.parts and bool(rel.parts),
             "unsafe path")
        path = root / rel
        for parent in (path, *path.parents):
            if parent == root:
                break
            need(not parent.is_symlink(), "symlink denied")
        path = path.resolve(strict=True)
        need(root in path.parents and path.is_file()
             and path.stat().st_size > 0, "missing/unsafe/empty raw")
        need(path not in used, "raw receipt reused")
        used.add(path)
        need(hexstr(row["sha256"], 64) and sha(path) == row["sha256"], "raw digest mismatch")
    return {"state": "STRUCTURAL_PASS_ONLY", "can_accept_mission": False,
            "cases": len(rows), "commit": commit}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--lock", required=True)
    p.add_argument("--results", required=True)
    p.add_argument("--root", required=True, type=Path)
    p.add_argument("--commit", required=True)
    a = p.parse_args()
    try:
        print(json.dumps(verify(load(a.lock), load(a.results), a.root, a.commit)))
    except Exception as e:
        print(json.dumps({"state":"FAIL_CLOSED","reason":str(e),
                          "can_accept_mission":False}))
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

Limitations: 上述 verifier 未驗 raw 語義、內容是否為真正執行、artifact bytes 與 oracle 本體、簽章、issuer、host trust、TOCTOU/並行寫入及 hardlink，需在 immutable read-only snapshot、trusted external runner 校核 exact artifact hash/attestation、AES actual API。HG15 的實際 receipt 只能來自 AES，不能用本腳本反向產生；故即使 script 0 也不發布。

### 7.4 .github/workflows/pr-verify.yml（最小低權限 CI；候選）

只在 WP03 pin/授權 checkout SHA、Node/Python/mise/runtime project 建立後安裝；這裡採已知 v4 checkout SHA 作待核准候選，不能稱已重新核實來源/安全性。PR 由 ephemeral GitHub-hosted runner 執行，不允許 secrets/model/privileged runner；下列 setup 以 repo 假定 root package.json/lock & scripts（安裝前由 WP04 建置）。沒有 lock/command → fail。構建時不要將 untrusted PR 的 scripts 帶到 privileged release。

```yaml
name: APGGE PR verification
on:
  pull_request:
  merge_group:
  workflow_dispatch:
permissions:
  contents: read
concurrency:
  group: apgge-pr-${{ github.ref }}
  cancel-in-progress: true
jobs:
  verify:
    name: APGGE PR regression
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683
        with:
          persist-credentials: false
      - name: Read toolchain
        run: |
          node --version
          python3 --version
          test -f package-lock.json
          test -f package.json
          node scripts/check-toolchain.mjs
      - name: Build and test
        run: |
          npm ci --ignore-scripts
          npm run build
          npm run test:unit
          npm run test:negative
  aggregate:
    name: APGGE PR gate
    if: ${{ always() }}
    needs: [verify]
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: No skip or neutral
        env:
          VERIFY_RESULT: ${{ needs.verify.result }}
        run: |
          test "$VERIFY_RESULT" = success
```

此 aggregate 只有 PR 工程回歸意義；若整個 workflow 被取消/跳過，required check 可能不如預期阻擋（GitHub 官方指出 skipped job 被視為 Success）。解法是 ruleset 綁定受保護的獨立 workflow/expected source App、無 paths/branches skip、merge queue 的 merge_group，PR 不能改驗收 authority、跨 repo trusted acceptance reporter 發布 exact SHA 的 Final check；觀測 repo readback 並以 T18 測試 skipped/missing/stale/manual bypass。未能取得 protected ruleset 和 trusted reporter 即 CR10，禁止 merge/release 正式通關。不得為跑 PR secrets 使用 pull_request_target + checkout PR code。Node version 不夠用時應以 AES mise approved pins/immutable runner image provision；不在 workflow 直接 curl | sh；有 native dependency install scripts 時先审 repo+lock/allowlist、只准許所需 scripts，不能用 --ignore-scripts 後假稱 runtime 已測。W12/W13。

```javascript
// scripts/check-toolchain.mjs — exact pin readback; candidate config from AES
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
const lock = JSON.parse(fs.readFileSync('locks/host-toolchain.json','utf8'));
if (typeof lock.node !== 'string' || process.version !== 'v'+lock.node)
  throw Error('Node pin mismatch');
const py = execFileSync('python3',['--version'],{encoding:'utf8'}).trim();
if (typeof lock.python !== 'string' || py !== 'Python '+lock.python)
  throw Error('Python pin mismatch');
```

### 7.5 優先施工 sequence / actual command boundaries

1. Readonly repo/version/pins/auth and create evidence; actual GitHub repo creation authorized only after WP00. Git init/local scaffold on approved workspace; no existing repo changes. PA Compiler use discovered approved entrypoint (not invented): stop when contract unavailable.
2. Install lock-approved dependencies in isolated env; validate runtime build via `npm ci --ignore-scripts`, approved package lifecycle where required, `npm run build`, `npm run test:unit`, `npm run test:journey`; package scripts defined in WP04/12 by actual tooling, not assume names currently exist. `npx --no-install playwright test` after pinned install/browser provisioning is candidate test invocation (not execute package from network); GPU qualification separate.
3. Run case lock negative tests plus real game, save non-empty raw results then `python scripts/verify_evidence.py --lock /trusted/contract.json --results evidence/results.json --root evidence --commit "$(git rev-parse HEAD)"` in trusted controlled snapshot. Structural proof not enough.
4. Trusted FDE Assure/FSAR reads exact immutable artifact, full-scope evidence, actual independent review and model qualification. Formal trust binding via actual AES supported CLI/SDK discovered WP00 beyond this template. Verify same digest externally: signer/issuer/subject/runner/source & approved case lock; missing binding → nonzero/block via trusted reporter.
5. Deliver private package, source, SBOM notices, README startup/controls, art and GDD, recipes+seed, artifact manifest/SHA-256, exact raw evidence, independent reviewer, test/known issues status, LKG and rollback. Clean install and offline game test. Public release separate protected approval, no source modifications or publishing in current research turn.
6. R2 README AES audit receipt may precede step 4 but cannot replace it; never synthesize an AES Mission receipt from this script. User does not have to manually choose toolchains, but rights/cost/publication decisions remain theirs.

## 7.6 Risk Register & CR_OPEN（未經證據不得關閉）

| CR | priority / condition | required closure evidence / owner role | degrade |
|---|---|---|---|
| CR01 | P0 AES r12/PA/FDE/CKRS pin/host mismatch；0.6.0 requested but actual 0.7.0 | WP00 正式 release/tree/host/schema readback，compatibility exact cases，Owner 核准 pin change 或原版授權安裝 | research/local only, no formal Mission |
| CR02 | P0 Codex host 与施工 model selection ambiguity（same-model vs recent plan） | intent/OIRP reconcile、actual approved provider + model exact ID / protocol; no unauthorized swap | maker can plan, model-dependent execution blocked |
| CR03 | P0 DeepSeek vision/tool/structured output/quota/privacy not run | actual API/host capture/consent, calibration paired tests, independent validation | suggestions only or qualified alternative, visual HOLD |
| CR04 | P0 toolchain provider installation / compatibility not tested incl Greenware WebGPU, ThreeNative WebGPU, Blender/MM pins | source version/hash, two independent evidence when available, actual smoke/rebuild/import/negative/rollback TRC | stock + qualified fallback only; unqualified never Active |
| CR05 | P0 rights CNPGP proprietary pending, third-party data/recipes/licenses/redistribution unknown | per used asset/provider verified rights, SBOM/attribution, Owner scope Windforge and original game | quarantine; lawful replacement or hold affected case |
| CR06 | P0 target art Reference/Target/Golden frozen pack and benchmark rights/independent human preference missing | locked user art contract and representative target, actual licensed refs, reviewer approval | M1 experiment, no Saltline-level attainment |
| CR07 | P0 no APGGE real repo, compiler bundle, execution cases or gameplay | authorized repo bootstrap, exact requirement map + actual build & journey raw | planning only |
| CR08 | P0 target hardware/gpu/frame/controls budgets undefined | owner-aligned profile + real runner/driver/trace/frame latency/load captured | low-risk software smoke not HG12 |
| CR09 | P0 no calibrated judge, oracle negative tests/replay, independent review | actual 240-sample set or approved alternative, severe recall etc, fail-negative receipts | no visual quality PASS |
| CR10 | P0 protected ruleset/reporter App/merge_queue & CI action pins unverified | owner-approved actual ruleset readback, trusted workflow/source, pinned SHA verification, skip/missing/merge queue negative tests | no protected merge/release claim |
| CR11 | P0 no real AES EDL/FSAR/Mission trust binding or LKG/rollback | trusted runner registration, immutable candidate same digest, independent exact-case FSAR, real ACCEPTED receipt, negative rollback test | structural pass only |
| CR12 | P0 three E2E demos and sealed holdout not run | 3 actual original playable demos, preserved B gameplay, freeze-before-reveal, cross-consumption | no product release or generic capability claim |
| CR13 | P0 formal two-independent source + direct transport/semantic challenges incomplete | CKRS evidence axes source-independence/semantic/real challenge, direct allowlist authorization; each material claim with 2 independent references | supportive candidate only; no formal VERIFIED |
| CR14 | P1 missing legacy underlying files named in N4 (e.g. 《CNPGP_升級_討論.md》《AES-CKRS_升級藍圖.md》《AES-PA-ASES_升級藍圖.md》《AES_全域藍圖.md》) not mounted this turn | authorized exact originals or eliminate dependency with current approved normative sources; cannot read unrelated Library | N4 historical citations not direct evidence |
| CR15 | P0 historical R1 R-A1/R-A2/R-A3/R-B1/B2/B3/R-C1/R-D1/D2 unresolved as APGGE risks | fresh mapped current exact cases; independent runtime/rights; no copying historical PASS | legacy negative fixtures/read-only |
| CR16 | P1 community popularity/recency/independent benchmark partial; many historical candidates not verified | dated upstream release/issue and independent real usage + benchmark for selected tools only | no “consensus best” claims |
| CR17 | P0 budget/grant/security/third-party model transfer and public release not authorized | actual named artifact scope/cost ceilings/TTL/permissions and Owner release decision | private read-only / no paid action or external write |
| CR18 | P0 comprehensive semantic source coverage & exact-case checklist not proven by lexical audit | independent reverse audit per Owner atom / decision, exact source anchors + recency conflicts + missing resolution | report usable as construction proposal, not closed spec |
| CR19 | P1 package naming/legal/trademark and actual public license unverified | approved APGGE repo/name/packaging/license decision | internal codename only |
| CR20 | P0 artifact code examples not integrated with true AES runtime | WP02/15/21 pin/adapt, run full oracle, independent review against actual CI runner | synthetic/structural only |

P0 所有適用者阻斷正式受影響 scope。Risk Register 非另一套 task store：以 AES CR/Plan refs、owner responsibility, severity, evidence, next action, decision rev 留痕；任何 closure 都需要獨立驗證，不能因文件中列了解決方案自動關閉。CR14/16/19 不防礙唯讀研究，對涉及其主張/權利的 release 仍需處置。結論：**FAIL-CLOSED**；允許正式授權內的 WP00 規格與證據收集。沒有任何 CR 已關閉。

## 8. Machine-readable blocks（可擷取、無偽造 receipts）

以下 machine_summary/change plan/checkrun contract 是 blueprint metadata，所有未實行欄位均 NOT_RUN/UNVERIFIED。required checks 名稱是新 proposal，不是 GitHub 已配置；必須與真正 reporter/ruleset name/id 同步讀回，不能先標 status success。所有 stage 檢查責任來源 N0 §10–16、N6 §4–7、W12–14。

### 8.1 machine_summary.json

```json
{
  "schema_version": 1,
  "blueprint": "APGGE × AES",
  "blueprint_version": "1.0.0-proposed",
  "target_product": "0.1.0",
  "date": "2026-12-22",
  "authority": "AES_ONLY",
  "architecture_recommendation": "GREENFIELD_EXTERNAL_FIRST_STOCK_THREE_WEBGL2",
  "decision": "FAIL-CLOSED",
  "construction": "WP00_READ_ONLY_ALLOWED_WITHIN_SCOPE",
  "release_authorized": false,
  "actual_mission_state": "NOT_RUN",
  "recommendation": {
    "runtime": "three.js stock + TypeScript/Vite",
    "assets": "Greenware 0.1.5 candidate; Blender fallback",
    "materials": "Material Maker candidate",
    "model": "Codex host + DeepSeek V4.1 Flash candidate; bind actual model",
    "legacy": "selective CNPGP knowledge / authorized Windforge Godot only",
    "quality": "six oracles + 15 non-compensatory gates + three games + separate maker/reviewer",
    "loops": "AES EDL governed A/B"
  },
  "required_gates": [
    "HG01",
    "HG02",
    "HG03",
    "HG04",
    "HG05",
    "HG06",
    "HG07",
    "HG08",
    "HG09",
    "HG10",
    "HG11",
    "HG12",
    "HG13",
    "HG14",
    "HG15"
  ],
  "gate_results": {
    "HG01": "NOT_RUN",
    "HG02": "NOT_RUN",
    "HG03": "NOT_RUN",
    "HG04": "NOT_RUN",
    "HG05": "NOT_RUN",
    "HG06": "NOT_RUN",
    "HG07": "NOT_RUN",
    "HG08": "NOT_RUN",
    "HG09": "NOT_RUN",
    "HG10": "NOT_RUN",
    "HG11": "NOT_RUN",
    "HG12": "NOT_RUN",
    "HG13": "NOT_RUN",
    "HG14": "NOT_RUN",
    "HG15": "NOT_RUN"
  },
  "required_check_names": [
    "APGGE PR gate",
    "APGGE Trusted Full Scope",
    "APGGE Mission Binding",
    "APGGE Release Policy"
  ],
  "cr_open": [
    "CR01",
    "CR02",
    "CR03",
    "CR04",
    "CR05",
    "CR06",
    "CR07",
    "CR08",
    "CR09",
    "CR10",
    "CR11",
    "CR12",
    "CR13",
    "CR14",
    "CR15",
    "CR16",
    "CR17",
    "CR18",
    "CR19",
    "CR20"
  ],
  "evidence_scope": "RESEARCH_ONLY",
  "formal_qualification": false,
  "trusted_runner_binding": null,
  "compiled_ambp_digest": null,
  "source": "U; N0 chapters 1–21; N6 sections 4–7; R1/R2; W1–15"
}
```

### 8.2 change_plan.tsv

```tsv
path	change_type	wp	reason	source	risk	state
README.md	ADD	WP01	product scope / non-goals	N0 §1/4	LOW	NOT_RUN
AGENTS.md	ADD	WP01	sole AES authority / reuse rules	N0 §16	MED	NOT_RUN
.codex-plugin/plugin.json	ADD	WP01	real host manifest schema only	N0 §14	HIGH	NOT_RUN
AMBP/	GENERATE_BY_AES	WP02	true compiled exact-case bundle	N0 §10; R2	HIGH	NOT_RUN
skills/apgge/SKILL.md	ADD	WP02	entry no scheduler	N0 §5	MED	NOT_RUN
skills/game-design/SKILL.md	ADD	WP02	intent/GDD	N0 §5	MED	NOT_RUN
skills/procedural-graphics/SKILL.md	ADD	WP02	recipes	N0 §5	MED	NOT_RUN
skills/technical-art/SKILL.md	ADD	WP02	art contract	N0 §5	MED	NOT_RUN
skills/gameplay-programming/SKILL.md	ADD	WP02	playable runtime	N0 §5	MED	NOT_RUN
skills/audio-ui-game-feel/SKILL.md	ADD	WP02	feedback	N0 §5	MED	NOT_RUN
skills/asset-pipeline/SKILL.md	ADD	WP02	author→runtime	N0 §5	MED	NOT_RUN
skills/game-qa/SKILL.md	ADD	WP02	raw QA	N0 §5	MED	NOT_RUN
skills/autonomous-refinement/SKILL.md	ADD	WP02	EDL bridge	N0 §5	MED	NOT_RUN
contracts/domain/	ADD	WP02	domain schema map, no parallel AES schema	N0 §7/8/10	HIGH	NOT_RUN
integrations/aes/	ADAPT	WP00/02	actual supported interface only	R2; N6 §4	HIGH	NOT_RUN
locks/	ADD	WP03	actual provider/host pins/rights	N3 §7; R2	HIGH	NOT_RUN
integrations/greenware/	ADAPT	WP05	native bundle/CLI	N0 §7; W7	HIGH	NOT_RUN
integrations/blender/	REUSE_ADAPT	WP05	qualified fallback	N0 §2; N7	MED	NOT_RUN
integrations/material-maker/	REUSE_ADAPT	WP06	PBR bake	N0 §2	MED	NOT_RUN
game-templates/web-three/	REUSE_ADAPT	WP04	stock runtime, starter license	N0 §8; W1/W8	HIGH	NOT_RUN
game-templates/legacy-godot/	REUSE_ADAPT	WP18	Windforge preserve gameplay	N0 §13	HIGH	NOT_RUN
package.json + package-lock.json	ADD_PIN	WP04	frozen build/test scripts	N0 §15	HIGH	NOT_RUN
recipes/	ADD_REUSE	WP05/06	validated original recipes	N0 §6/7	MED	NOT_RUN
asset-library/	ADD_REFS	WP05/19	native bundle refs/rights	N0 §7	HIGH	NOT_RUN
benchmarks/reference/	ADD_LOCKED_REFS	WP08a	authorized reference	N0 §8	HIGH	NOT_RUN
benchmarks/target/	ADD_LOCKED	WP08a	owner art direction	N0 §8	HIGH	NOT_RUN
benchmarks/calibration/	ADD_LOCKED	WP14	human/positive negatives	N0 §8.6	HIGH	NOT_RUN
benchmarks/negative/	ADD	WP15	semantic fail negatives	N0 §12.4	HIGH	NOT_RUN
tests/unit/ + tests/property/	ADD	WP09/12	actual functional tests	N0 §9/12	MED	NOT_RUN
tests/journey/ + tests/visual/	ADD	WP12/13	real input / screenshots	N0 §12	HIGH	NOT_RUN
tests/negative/ + tests/integration/	ADD	WP15/16	exact-case red-green	N6 §7	HIGH	NOT_RUN
scripts/verify_evidence.py	ADD	WP15	local structural exact-set guard	N0 §12; §7.3	HIGH	NOT_RUN
scripts/check-toolchain.mjs	ADD	WP04	node/python actual pins	R2 §1; §7.4	MED	NOT_RUN
.github/workflows/pr-verify.yml	ADD	WP21	low privilege aggregate job	W12/W13; §7.4	HIGH	NOT_RUN
protected trusted reporter/ruleset	OWNER_CONFIG	WP21/22	separate actual authority	W13; R2	HIGH	NOT_RUN
games/breakwater-protocol/	ADD	WP17	original strict benchmark	N0 §13	HIGH	NOT_RUN
games/windforge-remake/	AUTHORIZED_ADAPT	WP18	legacy art remake	N0 §13; R1	HIGH	NOT_RUN
external sealed holdout	EXTERNAL_LOCK	WP20	unseen brief after freeze	N0 §13	HIGH	NOT_RUN
evidence/	GENERATE	WP00–23	real receipts immutable	N6 §4/7	HIGH	NOT_RUN
docs/	ADD	WP23	install and rollback	N0 §19	MED	NOT_RUN
LICENSE	OWNER_DECISION	WP00/23	asset/dependency distribution	R1; N0 §18	HIGH	NOT_RUN
dist/	GENERATE	WP23	private source/plugin/build manifest	N0 §19	HIGH	NOT_RUN
CNPGP repository	NO_WRITE	all	selective read-only extraction	U; N0 §3	HIGH	NOT_RUN
AES repository	NO_WRITE	all	existing control plane only	U; R2	HIGH	NOT_RUN
```

### 8.3 checkrun_contract.tsv

```tsv
required_check	event	producer	expected	degrade	state
APGGE PR gate	PR/merge_group	GitHub hosted aggregate / protected required workflow	exact same SHA real build+unit+negative; verify success; no skip	pending or failure; no protected merge	NOT_RUN
APGGE Trusted Full Scope	protected candidate/merge queue as policy	independent FDE Assure + trusted reporter (external to candidate)	HG01–HG14 exact semantic case evidence, signatures, environment, current commit	failure; no trust/skip means blocked	NOT_RUN
APGGE Mission Binding	protected candidate	AES trusted runner + Main canonical acceptance (reporter readback)	true AES FSAR + same-digest acceptance_binding and Mission accepted	FAIL-CLOSED; structural only not acceptable	NOT_RUN
APGGE Release Policy	protected release	owner-authorized publisher / trusted reporter	Mission accepted + full artifact/digest/signature rights owner release scope existence	failure; no public release	NOT_RUN
```


**注意：** 前三個依 repository ruleset/queue policy 綁 expected app 且 exact SHA。Release Policy 只於 release protection required；PR 權限不應使付費或 release gate 常駐於 fork。若 Full Scope/Mission 必須做 merge 保護而在 merge_group 尚未有合法 input，則 merge 保持 blocked；不得 fake skip pass。初期 private branch 施工不等 protected release。讀回實際 settings 後再確定保護與報告事件，CR10 未結。

## 附錄 A｜程序化圖形能力地圖 60 項（源 N0 §6.2）

每列是需求覆蓋 ID/候選工具，非 60 個新套件或已通過的功能；按遊戲 GDD 標 required 或獨立批准 not-applicable，綁實際 recipe/runtime evidence + HG；各行均 NOT_RUN。來源 N0 L6400–6490。

| ID | 能力 | 候選 | 原始定位 | State |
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

## 附錄 B｜歷史 60 Q / 15 HG：非新產品 PASS 的驗收原子轉移

N4 附錄 C 的原子逐列引用；舊等級不沿用。所有舊 Q 作 requirement candidate（RCC/FSOC exact case map）；適用時對應 HG 群組，原舊 HG 由 §6.4 新 HG 取代，不混用 ID。以下每個條目只保留品質義務及定位，實際 tester、build、oracle/threshold 必須重新編譯。

| Legacy case | 義務 | APGGE route | 新狀態 / 原定位 |
|---|---|---|---|
| Q01.1 | 遊戲符合已確立的核心構想及設計支柱 | HG01/03 | NOT_RUN / N4 L1531 |
| Q01.2 | 具備可明確辨識的核心遊戲特色 | HG01/03 | NOT_RUN / N4 L1532 |
| Q01.3 | 玩家能透過實際遊玩理解遊戲的主要價值 | HG01/03 | NOT_RUN / N4 L1533 |
| Q01.4 | 所有主要玩法共同支持核心體驗 | HG01/03 | NOT_RUN / N4 L1534 |
| Q01.5 | 不依靠尚未實作的正式版功能才能成立 | HG01/03 | NOT_RUN / N4 L1535 |
| Q02.1 | 遊戲啟動後具有一致且完成的視覺呈現 | HG02/04 | NOT_RUN / N4 L1541 |
| Q02.2 | 玩家能清楚理解如何開始遊戲 | HG02/04 | NOT_RUN / N4 L1542 |
| Q02.3 | 重要操作及初始目標具有適當引導 | HG02/04 | NOT_RUN / N4 L1543 |
| Q02.4 | 玩家能在合理時間內接觸核心玩法 | HG02/04 | NOT_RUN / N4 L1544 |
| Q02.5 | 不存在不必要的等待、冗長說明或初始操作障礙 | HG02/04 | NOT_RUN / N4 L1545 |
| Q03.1 | 核心玩法循環完整且可重複執行 | HG03 | NOT_RUN / N4 L1551 |
| Q03.2 | 玩家行為具有清楚且有意義的結果 | HG03 | NOT_RUN / N4 L1552 |
| Q03.3 | 存在符合遊戲類型的挑戰、探索、解題或決策 | HG03 | NOT_RUN / N4 L1553 |
| Q03.4 | 遊戲系統具有合理互補性 | HG03 | NOT_RUN / N4 L1554 |
| Q03.5 | 核心特色在DEMO中獲得充分展示 | HG03 | NOT_RUN / N4 L1555 |
| Q04.1 | 操作反應符合遊戲類型及設計目標 | HG04/11 | NOT_RUN / N4 L1561 |
| Q04.2 | 玩家角色、攝影機及輸入行為一致 | HG04/11 | NOT_RUN / N4 L1562 |
| Q04.3 | 重要行為具有清楚的視覺或音訊回饋 | HG04/11 | NOT_RUN / N4 L1563 |
| Q04.4 | 動畫、碰撞及遊戲事件時間一致 | HG04/11 | NOT_RUN / N4 L1564 |
| Q04.5 | 不存在嚴重影響操作體驗的僵硬、卡頓或誤觸問題 | HG04/11 | NOT_RUN / N4 L1565 |
| Q05.1 | DEMO具有完整的開始、發展及結束 | HG03/05 | NOT_RUN / N4 L1571 |
| Q05.2 | 內容量足以展示遊戲核心特色 | HG03/05 | NOT_RUN / N4 L1572 |
| Q05.3 | 遭遇、事件及挑戰具有合理變化 | HG03/05 | NOT_RUN / N4 L1573 |
| Q05.4 | 不以重複內容或空白時間刻意延長遊玩時間 | HG03/05 | NOT_RUN / N4 L1574 |
| Q05.5 | 結束時具有適當的完成感及後續期待 | HG03/05 | NOT_RUN / N4 L1575 |
| Q06.1 | 具有明確且一致的Art Direction | HG08–10 | NOT_RUN / N4 L1581 |
| Q06.2 | 角色、環境、道具及UI形成統一風格 | HG08–10 | NOT_RUN / N4 L1582 |
| Q06.3 | 場景構圖、色彩、光影及輪廓具有合理層次 | HG08–10 | NOT_RUN / N4 L1583 |
| Q06.4 | 無重大占位素材、破圖、穿模或材質異常 | HG08–10 | NOT_RUN / N4 L1584 |
| Q06.5 | 重要遊戲資訊具有清楚的視覺辨識度 | HG08–10 | NOT_RUN / N4 L1585 |
| Q07.1 | 必要遊戲動作具有適當動畫或視覺表達 | HG11 | NOT_RUN / N4 L1591 |
| Q07.2 | 重要事件具有符合設計的音效 | HG11 | NOT_RUN / N4 L1592 |
| Q07.3 | 音樂、環境音及音效具有一致方向 | HG11 | NOT_RUN / N4 L1593 |
| Q07.4 | VFX能強化回饋而不妨礙操作辨識 | HG11 | NOT_RUN / N4 L1594 |
| Q07.5 | 音量、動畫及特效不存在重大不協調 | HG11 | NOT_RUN / N4 L1595 |
| Q08.1 | 主選單、暫停、設定及退出流程完整 | HG04/10 | NOT_RUN / N4 L1601 |
| Q08.2 | HUD及遊戲資訊具有清楚優先級 | HG04/10 | NOT_RUN / N4 L1602 |
| Q08.3 | 文字、圖示及介面在目標解析度下可辨識 | HG04/10 | NOT_RUN / N4 L1603 |
| Q08.4 | 已承諾的輸入方式及操作設定正常 | HG04/10 | NOT_RUN / N4 L1604 |
| Q08.5 | 具備符合遊戲需求的音量、顯示及必要輔助設定 | HG04/10 | NOT_RUN / N4 L1605 |
| Q09.1 | 玩家能理解重要成功及失敗原因 | HG03/13 | NOT_RUN / N4 L1611 |
| Q09.2 | 挑戰難度符合目標玩家及遊戲定位 | HG03/13 | NOT_RUN / N4 L1612 |
| Q09.3 | 主要資源、能力及獎勵具有合理關係 | HG03/13 | NOT_RUN / N4 L1613 |
| Q09.4 | 不存在破壞核心玩法的重大數值失衡 | HG03/13 | NOT_RUN / N4 L1614 |
| Q09.5 | 失敗後具有合理恢復、重試或重新開始機制 | HG03/13 | NOT_RUN / N4 L1615 |
| Q10.1 | 乾淨環境可正常安裝、啟動及退出 | HG02/12/13 | NOT_RUN / N4 L1621 |
| Q10.2 | 所有必要遊玩路徑可完整執行 | HG02/12/13 | NOT_RUN / N4 L1622 |
| Q10.3 | 無已知阻斷發布的崩潰、軟鎖及資料損壞 | HG02/12/13 | NOT_RUN / N4 L1623 |
| Q10.4 | 效能符合已宣告的目標硬體預算 | HG02/12/13 | NOT_RUN / N4 L1624 |
| Q10.5 | 支援平台、解析度及輸入方式與產品聲明一致 | HG02/12/13 | NOT_RUN / N4 L1625 |
| Q11.1 | DEMO與正式遊戲的App關聯及發布配置正確 | HG07/15 | NOT_RUN / N4 L1631 |
| Q11.2 | 商店文案只承諾實際提供的試玩內容 | HG07/15 | NOT_RUN / N4 L1632 |
| Q11.3 | 截圖及影片來自真實DEMO體驗 | HG07/15 | NOT_RUN / N4 L1633 |
| Q11.4 | DEMO內容、限制及支援功能清楚標示 | HG07/15 | NOT_RUN / N4 L1634 |
| Q11.5 | 資產授權、內容調查及AI內容相關揭露符合適用規範 | HG07/15 | NOT_RUN / N4 L1635 |
| Q12.1 | 整款DEMO具有一致的產品識別 | HG09/10/14 | NOT_RUN / N4 L1641 |
| Q12.2 | 核心玩法及視聽體驗具有明確記憶點 | HG09/10/14 | NOT_RUN / N4 L1642 |
| Q12.3 | DEMO足以代表預定正式遊戲品質方向 | HG09/10/14 | NOT_RUN / N4 L1643 |
| Q12.4 | 相對同類型專業獨立遊戲，無明顯未完成感 | HG09/10/14 | NOT_RUN / N4 L1644 |
| Q12.5 | 遊戲具有可理解的後續內容及體驗期待 | HG09/10/14 | NOT_RUN / N4 L1645 |

### Historical hard gate ID caution

- N4 L1651:  HG01 — 目標平台乾淨環境可正常啟動 — N1 L10135/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1652:  HG02 — 真實玩家輸入可完成全部必要試玩流程 — N1 L10136/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1653:  HG03 — 不存在已知阻斷遊玩的崩潰 — N1 L10137/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1654:  HG04 — 不存在已知必要流程軟鎖 — N1 L10138/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1655:  HG05 — 不存在重大存檔及資料損壞問題 — N1 L10139/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1656:  HG06 — 核心遊戲特色已實際提供 — N1 L10140/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1657:  HG07 — DEMO具有完整開始及結束 — N1 L10141/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1658:  HG08 — 不存在重大占位素材及未完成核心功能 — N1 L10142/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1659:  HG09 — 操作及遊戲資訊不存在重大辨識障礙 — N1 L10143/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1660:  HG10 — 效能符合已宣告的最低硬體預算 — N1 L10144/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1661:  HG11 — 資產及第三方內容具備合法使用權 — N1 L10145/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1662:  HG12 — Steam相關聲明與實際Build一致 — N1 L10146/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1663:  HG13 — 必要語言及輸入支援正常 — N1 L10147/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1664:  HG14 — 發布Build與驗收Build具有相同版本證據 — N1 L10148/NOT_RUN （歷史義務；新 HG 重新判定）
- N4 L1665:  HG15 — 不存在偽造、缺失或過期的必要驗收證據 — N1 L10149/NOT_RUN （歷史義務；新 HG 重新判定）

## 附錄 C｜舊外部工具逐列處置（歷史索引，不自造新輪子）

歷史 N4 §附錄B 原有優先級已被 N0/§4.3 取代。以下逐列保留候選索引；不把舊版「SELECT」當資格。除 §4.3 已列的主路與條件式項目外，全部預設 DEFER/REFERENCE：有 exact unmet capability 才走 CKRS/SBB-LI/TRC，與同工具別名 dedup，不安裝；舊 paid/生成/素材策略限 Hybrid 且授權；同一領域先最小可用的主路。

| 工具（歷史名字） | 歷史用途 / 舊資訊 | APGGE 處置 | 原始定位 |
|---|---|---|---|
| Native Codex | Agent自主施工、Plan、Subagent / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1130 |
| AES | 工程控制及治理 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1131 |
| AES-CKRS | 深度研究、知識及技術調查 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1132 |
| AES-PA-ASES | AMBP、SBB、FDE、RCA、CEE / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1133 |
| Python | CNPGP核心及自動化工具 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1134 |
| Git | 版本、差量及回滾 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1135 |
| Git Worktree | 隔離施工及修補 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1136 |
| JSON Schema | 生產契約及Recipe驗證 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1137 |
| Pydantic | Python結構化資料驗證 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1138 |
| Node.js／npm | Skills CLI及Web工具 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1139 |
| MCP | 外部專業工具接合協議 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1140 |
| GitHub CLI | Repo、PR及Release操作 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1141 |
| Git LFS | 大型模型、音訊及貼圖 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1142 |
| [github.com](https://github.com/htdt/godogen?utm_source=chatgpt.com) | 引擎及資產專業Skills / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1148 |
| [github.com](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com) | 跨引擎資產、動畫、音訊、玩法 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1149 |
| [github.com](https://github.com/TheMarco/godot-game-skills?utm_source=chatgpt.com) | 程序化世界、存檔、效能及驗收 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1150 |
| [github.com](https://github.com/setcodes/gamedev-skills?utm_source=chatgpt.com) | 遊戲設計、Godot、Blender / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1151 |
| [gail.wharton.upenn.edu](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/?utm_source=chatgpt.com) | 六階段生產及遊玩迭代 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1152 |
| [github.com](https://github.com/monstermic/godot-ai-game-workflow?utm_source=chatgpt.com) | 遊戲規格、工作項目及證據 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1153 |
| Three.js Game Skills | WebGL遊戲製作知識 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1154 |
| OpenAI three-webgl-game | Web遊戲開發Skills / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1155 |
| CloudAI-X Skills | 遊戲專業Skills / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1156 |
| wolffe Three.js Skills | Three.js專業知識 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1157 |
| guizang-game-skill | 遊戲製作方法 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1158 |
| Automated GDD | 遊戲設計文件生成 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1159 |
| BMAD | 需求及軟體生產方法 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1160 |
| Tencent Game Creation Agents | 遊戲Agent研究 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1161 |
| Codex Game Studios | AI遊戲生產流程 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1162 |
| [github.com](https://github.com/godotengine/godot?utm_source=chatgpt.com) | 主要2D／3D遊戲引擎 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1168 |
| GDScript | 遊戲邏輯及資料驅動系統 / P0 | DEFER/REFERENCE；需要時 SBB | N4 L1169 |
| Godot CLI | 自動匯入、執行、建置及匯出 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1170 |
| Godot Export Templates | 桌面及其他平台輸出 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1171 |
| HTML／CSS／Canvas2D | 舊版輕量2D遊戲 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1172 |
| [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | Web 3D渲染 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1173 |
| TypeScript | Web遊戲開發 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1174 |
| Vite | Web開發及建置 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1175 |
| WebGL2 | Web渲染底座 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1176 |
| WebGPU | 新一代Web GPU能力 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1177 |
| [github.com](https://github.com/phaserjs/phaser?utm_source=chatgpt.com) | 完整2D Web遊戲框架 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1178 |
| [github.com](https://github.com/pixijs/pixijs?utm_source=chatgpt.com) | 高效2D渲染 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1179 |
| Babylon.js | Web 3D引擎 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1180 |
| Bevy | Rust ECS遊戲引擎 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1181 |
| ThreeNative | Three.js原生執行研究 / P3 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1182 |
| ThreeDog.js | Agent-oriented Web遊戲框架 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1183 |
| Unity／Unreal Engine | 大型遊戲生產生態 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1184 |
| [blender.org](https://www.blender.org/?utm_source=chatgpt.com) | 建模、材質、動畫及資產生產 / P0 | DEFER/REFERENCE；需要時 SBB | N4 L1190 |
| Blender Python API | Code-Native自動建模 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1191 |
| Geometry Nodes | 程序化模型及環境 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1192 |
| Blender CLI | Headless資產生產 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1193 |
| glTF／GLB | 3D資產交換格式 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1194 |
| glTF Validator | 3D格式驗證 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1195 |
| GeoMeshy | Models-as-Code幾何生成 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1196 |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 幾何布林及拓撲 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1197 |
| [github.com](https://github.com/mikedh/trimesh?utm_source=chatgpt.com) | Mesh分析及處理 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1198 |
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | 地形及程序化噪聲 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1199 |
| three-bvh-csg | Web 3D布林 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1200 |
| three-mesh-bvh | Web Mesh空間查詢 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1201 |
| glTF Transform | GLB處理及最佳化 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1202 |
| meshoptimizer | Mesh最佳化及壓縮 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1203 |
| KTX2／Basis Universal | GPU貼圖壓縮 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1204 |
| Mirage Engine | 程序化場景及世界研究 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1205 |
| PICG／PCG-AI | 程序化資產Graph / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1206 |
| AssetMaking | Code-Native資產製作研究 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1207 |
| Draum | 程式化3D資產及Shader / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1208 |
| SpriteKiln | 程序化3D轉像素Sprite / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1209 |
| Godot Shader Language | 手繪式材質及NPR渲染 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1215 |
| Blender UV工具 | UV展開及投影 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1216 |
| Blender Texture Baking | 手繪貼圖及光影烘焙 / P1 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1217 |
| Camera Projection | 固定視角2D投影至3D幾何 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1218 |
| Godot StandardMaterial3D | 基礎材質及快速白模 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1219 |
| [github.com](https://github.com/python-pillow/Pillow?utm_source=chatgpt.com) | 貼圖處理、色盤及Atlas / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1220 |
| CairoSVG | SVG轉點陣及資產輸出 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1221 |
| [github.com](https://github.com/opencv/opencv?utm_source=chatgpt.com) | 視覺分析及圖像處理 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1222 |
| Krita | 手繪圖像及貼圖編修 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1223 |
| GIMP | 圖像編輯及處理 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1224 |
| [github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com) | 程序化材質 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1225 |
| Godot Shaders資源庫 | 現有Shader搜尋及複用 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1226 |
| Three.js ShaderMaterial／GLSL | Web NPR及特效 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1227 |
| ComfyUI | 選配圖像及貼圖生成 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1228 |
| Blender Armature | 角色骨架及蒙皮 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1234 |
| Blender IK／FK | 動作及骨架控制 / P1 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1235 |
| Godot Skeleton3D | 遊戲骨架Runtime / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1236 |
| Godot AnimationPlayer | 動作及事件控制 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1237 |
| Godot AnimationTree | 動作混合及狀態 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1238 |
| Godot Skeleton2D | 2D骨架動畫 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1239 |
| GameFactory-3A Motion | 自動骨架、動作及Retarget / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1240 |
| Quaternius動畫資源 | 合法角色及動作資源 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1241 |
| Mixamo | 角色骨架及動作服務 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1242 |
| Three.js AnimationMixer | Web動畫Runtime / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1243 |
| Three.js SkinnedMesh | Web骨架及蒙皮 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1244 |
| Godot CharacterBody | 角色控制 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1250 |
| Godot Physics／Jolt | 碰撞及物理模擬 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1251 |
| Godot NavigationServer | NavMesh及導航 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1252 |
| Godot AStar | 尋路 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1253 |
| Godot Resource | 資料驅動玩法 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1254 |
| Godot InputMap | 鍵鼠及控制器 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1255 |
| Godot FileAccess | 存檔及資料存取 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1256 |
| [github.com](https://github.com/limbonaut/limboai?utm_source=chatgpt.com) | Behavior Tree、HSM、Blackboard / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1257 |
| Game AI Kit | GOAP、MCTS、Utility AI等 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1258 |
| Godot Gameplay Systems | 技能及Ability架構 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1259 |
| [github.com](https://github.com/peter-kish/gloot?utm_source=chatgpt.com) | 背包及物品系統 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1260 |
| [github.com](https://github.com/dialogic-godot/dialogic?utm_source=chatgpt.com) | 對話及劇情 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1261 |
| Dialogue & Quest System | 任務及對話 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1262 |
| [github.com](https://github.com/inkle/ink?utm_source=chatgpt.com) | 分支劇情腳本 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1263 |
| Godot MultiplayerAPI／ENet | 多人連線 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1264 |
| [github.com](https://github.com/heroiclabs/nakama?utm_source=chatgpt.com) | 多人遊戲後端 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1265 |
| [github.com](https://github.com/dimforge/rapier?utm_source=chatgpt.com) | Web物理 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1266 |
| Recast Navigation JS | Web NavMesh / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1267 |
| [github.com](https://github.com/Mugen87/yuka?utm_source=chatgpt.com) | Web遊戲AI / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1268 |
| XState | Web狀態機 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1269 |
| bitECS | Web ECS / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1270 |
| OpenSpiel | 策略博弈及AI研究 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1271 |
| Wave Function Collapse | 程序化關卡 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1272 |
| Godot GridMap | 模組化3D關卡 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1278 |
| Godot TileMapLayer | 2D關卡 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1279 |
| Blender程序化場景 | 3D關卡及環境生成 / P1 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1280 |
| [github.com](https://github.com/mapeditor/tiled?utm_source=chatgpt.com) | 2D地圖資料 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1281 |
| [github.com](https://github.com/deepnight/ldtk?utm_source=chatgpt.com) | 2D關卡編輯 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1282 |
| MDA Framework | 玩法、動態及玩家體驗設計 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1283 |
| Game Design Patterns | 成熟遊戲設計模式 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1284 |
| Machinations | 遊戲經濟及資源流模擬 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1285 |
| NumPy | 數值及平衡模擬 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1286 |
| SciPy | 最佳化及統計分析 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1287 |
| pandas | 遊戲數值及遊玩資料分析 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1288 |
| JSON／CSV | 資料驅動內容 / P0 | DEFER/REFERENCE；需要時 SBB | N4 L1289 |
| Godot Resource | 遊戲內容及數值 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1290 |
| Godot Control／Theme | UI、HUD、選單 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1296 |
| Godot GPUParticles3D | 3D粒子及特效 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1297 |
| Godot CPUParticles | 低成本粒子 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1298 |
| Godot Tween | UI及遊戲回饋 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1299 |
| Godot AudioStream／AudioBus | 音效及混音 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1300 |
| GameFactory-3A VFX | 可編輯跨引擎特效 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1301 |
| GameFactory-3A Audio | 音效、語音及環境音 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1302 |
| jsfxr／sfxr | 程序化遊戲音效 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1303 |
| ZzFX | 輕量程序化音效 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1304 |
| Tone.js | 程序化音樂及音訊 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1305 |
| Web Audio API | 瀏覽器音訊 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1306 |
| three.quarks | Web 3D粒子特效 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1307 |
| FFmpeg | 音訊、影片及格式處理 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1308 |
| Audacity | 音訊編修 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1309 |
| LMMS | 音樂製作 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1310 |
| ElevenLabs | 語音、音效及音樂服務 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1311 |
| [kenney.nl](https://kenney.nl/assets?utm_source=chatgpt.com) | 2D／3D、UI、Icon、音效 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1317 |
| [quaternius.com](https://quaternius.com/?utm_source=chatgpt.com) | 3D角色、場景及動畫 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1318 |
| [kaylousberg.itch.io](https://kaylousberg.itch.io/?utm_source=chatgpt.com) | 風格化3D模型 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1319 |
| [polyhaven.com](https://polyhaven.com/?utm_source=chatgpt.com) | 材質、HDRI及模型 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1320 |
| [ambientcg.com](https://ambientcg.com/?utm_source=chatgpt.com) | 材質及貼圖 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1321 |
| [game-icons.net](https://game-icons.net/?utm_source=chatgpt.com) | 遊戲Icon / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1322 |
| [freesound.org](https://freesound.org/?utm_source=chatgpt.com) | 音效及環境音 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1323 |
| [opengameart.org](https://opengameart.org/?utm_source=chatgpt.com) | 多類型遊戲資產 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1324 |
| Google Fonts | 字型 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1325 |
| Godot Asset Library／Store | 遊戲系統、工具及Shader / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1326 |
| itch.io Game Assets | 商業及免費遊戲資產 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1327 |
| GitHub | 開源遊戲、模組及範例 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1328 |
| 原生Agent圖像理解能力 | 美術及遊戲畫面驗收 / P0 | DEFER/REFERENCE；需要時 SBB | N4 L1334 |
| OpenAI圖像生成能力 | 概念圖、貼圖、Sprite / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1335 |
| Gemini圖像生成能力 | 圖像及貼圖 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1336 |
| ComfyUI | 本機生成工作流 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1337 |
| Meshy | 3D模型生成 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1338 |
| Tripo | 3D模型及角色資產 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1339 |
| Replicate | 外部模型服務 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1340 |
| ElevenLabs | 語音、音效及音樂 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1341 |
| godogen\_assets | 本機GPU資產生成 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1342 |
| GameFactory-3A模型Providers | 多模態資產生成 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1343 |
| Godot CLI | 啟動、Headless、建置 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1349 |
| [github.com](https://github.com/Godot4-Addons/godot-agent-kit?utm_source=chatgpt.com) | 引擎操作、資產搜尋、輸入、截圖及QA / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1350 |
| [github.com](https://github.com/satelliteoflove/godot-mcp?utm_source=chatgpt.com) | 遊戲輸入、狀態及確定性操作 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1351 |
| Godot AI MCP | 編輯器及Runtime操作 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1352 |
| Orca | Godot Agent操作及變更審查 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1353 |
| Ziva | AI遊玩及商業化工具 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1354 |
| WASD Engine | 多工具AI遊戲生產 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1355 |
| [github.com](https://github.com/microsoft/playwright?utm_source=chatgpt.com) | 瀏覽器E2E遊玩 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1356 |
| Playwright CLI／Skills | Agent操作瀏覽器 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1357 |
| Chromium／Edge | 真實瀏覽器Runtime / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1358 |
| Chrome DevTools Protocol | 瀏覽器狀態及效能 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1359 |
| Playwright Trace Viewer | 遊玩及操作證據 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1360 |
| FFmpeg | 遊玩影片及證據處理 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1361 |
| Godot Movie Maker | 引擎影片輸出 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1362 |
| [github.com](https://github.com/bitwes/Gut?utm_source=chatgpt.com) | Godot單元及整合測試 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1368 |
| [github.com](https://github.com/MikeSchulze/gdUnit4?utm_source=chatgpt.com) | Godot測試替代方案 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1369 |
| pytest | CNPGP Python核心測試 / P0 | DEFER/REFERENCE；需要時 SBB | N4 L1370 |
| Python unittest | 輕量原生測試 / P0 | DEFER/REFERENCE；需要時 SBB | N4 L1371 |
| Hypothesis | Python屬性測試 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1372 |
| Vitest | Web遊戲測試 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1373 |
| fast-check | Web屬性及隨機測試 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1374 |
| Playwright Test | Web端到端驗收 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1375 |
| Godot Profiler | CPU、GPU及Runtime效能 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1376 |
| [renderdoc.org](https://renderdoc.org/?utm_source=chatgpt.com) | GPU及渲染診斷 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1377 |
| Tracy | 深度效能分析 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1378 |
| Spector.js | WebGL渲染分析 / P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1379 |
| OpenCV | 圖像比較及視覺檢查 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1380 |
| glTF Validator | 3D資產格式驗證 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1381 |
| Trimesh | 幾何品質檢查 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1382 |
| GameDevBench | Agent遊戲開發能力評估 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1383 |
| GameFactory-GameBench | 全週期遊戲製作評估 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1384 |
| GameRecreationBench | 完整玩法重建及覆蓋評估 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1385 |
| AES-CKRS | 知識、研究及技術調查 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1391 |
| AES RCA Specialist | 根因分析及修補路由 / P0 | DEFER/REFERENCE；需要時 SBB | N4 L1392 |
| AES CEE | 成本及效果比較 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1393 |
| OpenTelemetry | 通用執行跡證 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1394 |
| OpenTelemetry GenAI | Agent觀測語義 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1395 |
| Weaver | Telemetry Schema / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1396 |
| Langfuse | Agent追蹤及分析 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1397 |
| Phoenix | LLM觀測及評估 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1398 |
| GEPA | Prompt／Skill局部最佳化 / P3 | DEFER/REFERENCE；需要時 SBB | N4 L1399 |
| Git Worktree | 候選修補隔離 / P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1400 |
| GitHub Actions | CI/CD及回歸 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1406 |
| OSV-Scanner | 依賴漏洞檢查 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1407 |
| SPDX | 授權及SBOM標準 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1408 |
| REUSE Tool | 授權資訊檢查 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1409 |
| CycloneDX | SBOM格式 / P1 | DEFER/REFERENCE；需要時 SBB | N4 L1410 |
| Syft | SBOM產生 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1411 |
| Renovate | 依賴更新 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1412 |
| Dependabot | 依賴更新替代方案 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1413 |
| OpenSSF Scorecard | OSS供應鏈風險 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1414 |
| SLSA | 建置及供應鏈完整性 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1415 |
| actionlint | GitHub Actions檢查 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1416 |
| zizmor | GitHub Actions安全分析 / P2 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1417 |
| Godot Export | 遊戲建置及輸出 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1418 |
| SteamPipe | Steam遊戲發布 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1419 |
| itch.io Butler | itch.io發布 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1420 |
| Weblate | 在地化工作流 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1421 |
| Godot TranslationServer | 遊戲在地化 / P1 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1422 |
| OBS Studio | 遊玩及宣傳影片 / P2 | DEFER/REFERENCE；需要時 SBB | N4 L1423 |
| FFmpeg | 宣傳及交付影片 / P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1424 |
| Three.js Game Skills | L63、L212 / L2：選擇性重用 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1434 |
| OpenAI three-webgl-game | L212 / L2：選擇性重用 | DEFER/REFERENCE；需要時 SBB | N4 L1435 |
| CloudAI-X Skills | L212 / L2：選擇性重用 | DEFER/REFERENCE；需要時 SBB | N4 L1436 |
| GameFactory-3A | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1437 |
| Tencent Game Creation Agents | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1438 |
| Codex Game Studios | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1439 |
| wolffe Three.js Skills | L218 / L1：候選 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1440 |
| ThreeNative | L218 / L1：候選 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1441 |
| Automated GDD | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1442 |
| BMAD | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1443 |
| Godogen | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1444 |
| guizang-game-skill | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1445 |
| Three.js | L205、L210 / L2：預設 Web Runtime | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1446 |
| GeoMeshy | L64、L213 / L2：P1 按需 | DEFER/REFERENCE；需要時 SBB | N4 L1447 |
| Blender Python | L213、L224 / L2：P1 按需 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1448 |
| Mirage Engine | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1449 |
| AssetMaking | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1450 |
| PICG | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1451 |
| Threedog.js | L218 / L1：候選 | DEFER/REFERENCE；需要時 SBB | N4 L1452 |
| three-bvh-csg | L213 / L2：P1 按需 | DEFER/REFERENCE；需要時 SBB | N4 L1453 |
| Manifold | L213 / L2：P1 按需 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1454 |
| FastNoiseLite | L213 / L2：P1 按需 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1455 |
| three-mesh-bvh | L213 / L2：P1 按需 | DEFER/REFERENCE；需要時 SBB | N4 L1456 |
| glTF Transform | L213 / L2：P1 按需 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1457 |
| meshoptimizer | L213 / L2：P1 按需 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1458 |
| ShaderMaterial | L215 / L2：P1 按需 | DEFER/REFERENCE；需要時 SBB | N4 L1459 |
| Node.js | L210 / L2：P0 Reference | DEFER/REFERENCE；需要時 SBB | N4 L1460 |
| TypeScript | L205、L210 / L2：P0 Reference | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1461 |
| Vite | L205、L210 / L2：P0 Reference | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1462 |
| Three.js WebGL2 | L205、L224 / L2：預設 Web Runtime | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1463 |
| Rapier | L214 / L2：P1 按類型 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1464 |
| Recast Navigation JS | L214 / L2：P1 按類型 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1465 |
| Yuka | L214 / L2：P1 按類型 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1466 |
| XState | L214 / L2：P1 按類型 | DEFER/REFERENCE；需要時 SBB | N4 L1467 |
| OpenSpiel | L214 / L2：P1 按類型 | DEFER/REFERENCE；需要時 SBB | N4 L1468 |
| Godot | L205 / L2：候選 Runtime | 按 §4.3 候選；TRC_NOT_RUN | N4 L1469 |
| Phaser | L205 / L2：候選 Runtime | DEFER/REFERENCE；需要時 SBB | N4 L1470 |
| Pixi | L205 / L2：候選 Runtime | DEFER/REFERENCE；需要時 SBB | N4 L1471 |
| bitECS | 未找到明確收錄 / MISSING | DEFER/REFERENCE；需要時 SBB | N4 L1472 |
| Web Audio | L210 / L2：P0 Reference | DEFER/REFERENCE；需要時 SBB | N4 L1473 |
| ZzFX | L215 / L2：P1 按需 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1474 |
| Tone.js | L215 / L2：P1 按需 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1475 |
| three.quarks | L215 / L2：P1 按需 | DEFER/REFERENCE；需要時 SBB | N4 L1476 |
| ShaderMaterial | L215 / L2：P1 按需 | DEFER/REFERENCE；需要時 SBB | N4 L1477 |
| ElevenLabs | L219 / L2：預設關閉 | DEFER/REFERENCE；需要時 SBB | N4 L1478 |
| Playwright Test | L211 / L2：P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1479 |
| Playwright CLI | L65、L211 / L2：P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1480 |
| Playwright Skills | L65、L211 / L2：P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1481 |
| Chromium | L211 / L2：P0 | DEFER/REFERENCE；需要時 SBB | N4 L1482 |
| Vitest | L211 / L2：P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1483 |
| fast-check | L211 / L2：P0 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1484 |
| JSON Schema | L211 / L2：P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1485 |
| Chrome DevTools Protocol | L216 / L2：P1／P2 | DEFER/REFERENCE；需要時 SBB | N4 L1486 |
| Spector.js | L216 / L2：P1／P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1487 |
| FFmpeg | L216 / L2：P1／P2 | 按 §4.3 候選；TRC_NOT_RUN | N4 L1488 |
| OpenTelemetry GenAI | L216 / L2：P1／P2 | DEFER/REFERENCE；需要時 SBB | N4 L1489 |
| Weaver | L216 / L2：P1／P2 | DEFER/REFERENCE；需要時 SBB | N4 L1490 |
| AES | L103-120、L209 / L3：核心協作契約候選 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1491 |
| CKRS | L106、L209 / L3：研究協作契約候選 | DEFER/REFERENCE；需要時 SBB | N4 L1492 |
| PA Blueprint Compiler | L107 / L3：AMBP 接合候選 | DEFER/REFERENCE；需要時 SBB | N4 L1493 |
| PA FDE | L108 / L3：施工及驗收接合候選 | DEFER/REFERENCE；需要時 SBB | N4 L1494 |
| Git | L209 / L2：P0 | 按 §4.3 主/條件路徑；TRC_NOT_RUN | N4 L1495 |
| Python 3.11+ | L209 / L2：P0 | DEFER/REFERENCE；需要時 SBB | N4 L1496 |
| Renovate | L217 / L2：按需 | DEFER/REFERENCE；需要時 SBB | N4 L1497 |
| Dependabot | L217 / L2：按需 | DEFER/REFERENCE；需要時 SBB | N4 L1498 |
| OSV | L217 / L2：按需 | DEFER/REFERENCE；需要時 SBB | N4 L1499 |
| CycloneDX | L217 / L2：按需 | DEFER/REFERENCE；需要時 SBB | N4 L1500 |
| SLSA | L217 / L2：按需 | DEFER/REFERENCE；需要時 SBB | N4 L1501 |
| OpenSSF Scorecard | L217 / L2：按需 | DEFER/REFERENCE；需要時 SBB | N4 L1502 |
| GEPA | L217 / L2：隔離局部最佳化 | DEFER/REFERENCE；需要時 SBB | N4 L1503 |
| Langfuse | 未找到明確收錄 / MISSING | DEFER/REFERENCE；需要時 SBB | N4 L1504 |
| Phoenix | 未找到明確收錄 / MISSING | DEFER/REFERENCE；需要時 SBB | N4 L1505 |
| 共用 CKRS | QMD、pdfplumber、pypdfium2、python-docx、openpyxl、python-pptx、Pillow、HTTPX / 經 AES-CKRS 調用，缺 QMD binary 則 lexical fallback 不冒稱 hybrid | DEFER/REFERENCE；需要時 SBB | N4 L1512 |
| CKRS optional | Docling、MarkItDown、Firecrawl、Context7、PaperQA2、Hyperresearch、RLM、last30days、ARIS、GraphRAG/RAPTOR/CRAG / 檢索功能缺口由 CKRS SBB/authorize；ARIS 方法可讀但無 runtime；拒重裝 | DEFER/REFERENCE；需要時 SBB | N4 L1513 |
| Engineering shared | OpenSpec、OIRP、AIKD、AMBP、CEE、SBB、RCA/FDE Execute/Assure/Deliver / 依 AES 正式狀態，CNPGP 領域 mapping only | DEFER/REFERENCE；需要時 SBB | N4 L1514 |
| 美術審查 | scikit-image、OpenCV、Pillow、Trimesh、glTF Validator、OpenCLIP、DINOv2、LPIPS、Qwen-Image-Bench/Q-Judger / P1 technical validator，P2 視覺輔助；未知 license/模型不預裝；不作美感 final oracle | DEFER/REFERENCE；需要時 SBB | N4 L1515 |
| 手繪技術 | 固定 Camera Projection、UV bake、NPR、Godot StandardMaterial、ShaderLanguage、GLSL / 引擎原生，不是需獨立安裝套件 | DEFER/REFERENCE；需要時 SBB | N4 L1516 |
| Steam | SteamPipe/itch.io Butler / 發布權限、帳號/外部 effect 與 game delivery 分別；先建 private package | DEFER/REFERENCE；需要時 SBB | N4 L1517 |
| 對照近期平台 | Godot AI MCP、Orca、Ziva、Godot agent studio / 單一 bridge，次選 only after need；Ziva 商業服務 default off | DEFER/REFERENCE；需要時 SBB | N4 L1518 |
| 獨立安全 | SLSA 新 actions、GitHub artifact attestations、actionlint、zizmor / 共用 AES CI，不新採淘汰工具。真 pin/provenance/readback先做 | DEFER/REFERENCE；需要時 SBB | N4 L1519 |


## 附錄 D｜全來源定位、決策範圍及 Coverage Ledger

原始文件 bytes 與 hash 供後續 exact-file 核對（絕對暫存目錄不作 portable locator）。全部 8 文本機械掃描；逐節索引只證明定位與查閱，不等逐句語義審計。N4 內引用但不在本輪 corpus 的其他文檔見 CR14。原始圖片外鏈不等實際畫面內容，未逐一下載或視覺檢查。

| ID | Mounted file | physical lines | SHA256 |
|---|---|---:|---|
| N0 | APGGE × AES_討論.md | 7771 | `ba9408359825954690cc0a637a79bce734cb09ece60138634a3b543e3299bd71` |
| N1 | 03-CNPGP_-.md | 1229 | `2aca7e7e0d0d8afeb7d23bc61e4f217f0883905c64c0cd7561f190c247729ca0` |
| N2 | 02-CNPGP_-.md | 7681 | `42394dd946917f61d8bc3610444f743c9b5b8c7899a0a8f2a6f733ed5a5389c4` |
| N3 | 05-CNPGP-_-.md | 2592 | `c0fa98f7403a6aa01629cf548e3e5b657a1de90c81af5a70eb8ef67cd055a28c` |
| N4 | 06-CNPGP-x-AES_-.md | 2296 | `d89dc70643898de5837fd3d785fcdf3bf482bff61b09e40244504bb36195f837` |
| N5 | 01-AES-CNPGP_E2E-DOGFOOD-LOOP_-.md | 1910 | `315efff62bdaf2e81d0ae0ab9334ba7ea2a7857f2326c87fdcd0935e78913fb9` |
| N6 | 04-AES-CNPGP_E2E-DOGFOOD-LOOP-.md | 715 | `c7d18dc027989b517c1ca4de90771d677e139b79712f28f2742e148c2654c23d` |
| N7 | 07-CNPGP_PGF-AVD_-_-1.md | 10433 | `f726ee473565b0de230094754bf2047472dc1fb5030faf7cfe789d4e38ea802d` |

### Locators（CKRS strict audit / 原始名稱及實體檔案）
- N0 《APGGE × AES_討論.md》: 1-7771；全文 inventory。詳細語義定位見 §1/2/4/5/6 與上述逐行附錄。
- N1 《03-CNPGP_-.md》: 1-1229；全文 inventory。詳細語義定位見 §1/2/4/5/6 與上述逐行附錄。
- N2 《02-CNPGP_-.md》: 1-7681；全文 inventory。詳細語義定位見 §1/2/4/5/6 與上述逐行附錄。
- N3 《05-CNPGP-_-.md》: 1-2592；全文 inventory。詳細語義定位見 §1/2/4/5/6 與上述逐行附錄。
- N4 《06-CNPGP-x-AES_-.md》: 1-2296；全文 inventory。詳細語義定位見 §1/2/4/5/6 與上述逐行附錄。
- N5 《01-AES-CNPGP_E2E-DOGFOOD-LOOP_-.md》: 1-1910；全文 inventory。詳細語義定位見 §1/2/4/5/6 與上述逐行附錄。
- N6 《04-AES-CNPGP_E2E-DOGFOOD-LOOP-.md》: 1-715；全文 inventory。詳細語義定位見 §1/2/4/5/6 與上述逐行附錄。
- N7 《07-CNPGP_PGF-AVD_-_-1.md》: 1-10433；全文 inventory。詳細語義定位見 §1/2/4/5/6 與上述逐行附錄。


### 決策／義務跨附件追溯矩陣

| ID | Owner requirement / hazard | primary refs | APGGE control / realization |
|---|---|---|---|
| I01 | nonexpert natural-language, complete original demo | U; N0 §1 & §9; N1 product; N2 §1 | OIRP→GDD→actual game→private handoff WP02/09/23 |
| I02 | no wheel reinvention, recent external research | U; N0 §2; N3 L776–1190; N4 App B | CKRS fit-gap + TRC/NAMED→QUALIFIED WP03 |
| I03 | Saltline-level direct professional code graphics | U; N7 L6690–7977; N0 §6 | PG map, original scene, A |
| I04 | objective evaluation and autonomous improvement | U; N7 L300–1128 & L8800–8826; N0 §8/11/12 | locked target, calibration, six oracle, EDL |
| I05 | independent new system/no history drag | U; N0 L4840–5021, §14 | greenfield repo and migration whitelist |
| I06 | preserve AES max reuse & cooperation | N2 L6161–7635; N4 §5; N5 L1047–1098; N6 §4; N0 §10 | actual native authority, four interfaces, no duplicate writer |
| I07 | full graphics including hybrid timing and original provenance | N7 L5936, L9517–9679; N0 §6–7 | L1–5 + reproducible bundles, strict/hybrid separate |
| I08 | low friction model collaboration | N7 L9812–9863; N0 §8 & historical model conflict | Codex host + flash, CR02 no guess |
| I09 | actual playability/function/UI/audio, non-fake QA | N2 L4706–6055; N4 App C; N0 §9/12 | tests 01–24, HG, Q mapping |
| I10 | game-independent reuse + cross runtime | N2 L3725–4089; N7 L9979–10174; N0 §13 | A/B/C, validated reusable recipe |
| I11 | measured correction and controlled evolution | N5 L1220–1557; N6 L361–400; N0 §11 | B0–6 E01–12, CAS checkpoint/rollback |
| I12 | trustworthy mission delivery/release and evidence | N6 §11/12; R2; U | exact set, FSAR/Mission binding, owner release |
| I13 | performance, no runtime network/agent | N6 §4; N0 §17 | profile budget, offline demo, HG12 |
| I14 | current-state repo check and source conflict | U; N0 §3; R1/R2 | CR01/14/15 exact source mapping |
| I15 | supply chain / workflow / permission | U; N4 §5.7; N6 §4; W12–14 | least privilege, protected checks, no secret untrusted |
| I16 | two independent evidence / fail closed | U; CKRS | W matrix qualification limits; CR13/18 |

### Historical review index （top-level report/Prompt/Response anchors）

此索引將各附件的頂層報告、原始 Prompt 和章節起訖映射到 blueprint 審查範圍，確保大型歷史語料可再逆向稽核；對未逐句核證的內容不標 resolution PASS。標為「歷史候選」表示需逐項 TRC/CR，並非沒有被列入。


**N0**

- L1–8：Saltline技術研究評估
- L9–31：Prompt:
- L32–52：Response:
- L53–106：《Saltline》程序化圖形技術深度研究與 CNPGP 工程整合方案
- L107–118：US\$550
- L119–791：4.45 億
- L792–799：v0.2.2
- L800–1433：v0.11.0
- L1434–1477：十八、最終綜合鑑定
- L1478–1497：Prompt:
- L1498–1529：Response:
- L1530–1628：CNPGP × AES｜Saltline 級程序化圖形客觀驗收與自主品質進化 LOOP 研究報告
- L1629–2947：\+10.9 pp
- L2948–2969：Prompt:
- L2970–2997：Response:
- L2998–3442：CNPGP 無歷史包袱深度重構：Saltline 級程序化圖形生產 × AI 自主視覺驗收工程研究報告
- L3443–3575：七、AI Agent 自主視覺驗收：直接導入外界現成技術
- L3576–3695：九、最大化縮短 AI 自主迭代改善時間
- L3696–3816：十一、新 CNPGP 完整架構：薄整合層，而非大型自研引擎
- L3817–3886：十三、完整工程施工方案：從外部工具直接走向遊戲成品
- L3887–3910：第 15 日
- L3911–3974：十六、與本篇全部上傳資料的交叉比對
- L3975–4022：十八、最終驗收方案
- L4023–4103：二十、最終工程鑑定與裁決
- L4104–4117：二十二、最終建議方案
- L4118–4134：Prompt:
- L4135–4197：Response:
- L4198–4540：CNPGP × PGF／AVD 深度重構鑑定報告
- L4541–4708：八、完整落地方案：將 PGF／AVD 真正變成可用能力
- L4709–4730：九、客觀反證：哪些原文件內容不應直接導入？
- L4731–4788：十、最終高信心度裁決
- L4789–4807：Prompt:
- L4808–4839：Response:
- L4840–4993：新世代 AI 程序化圖形遊戲引擎：獨立建構、專業命名與 AES 全棧整合研究報告
- L4994–5021：四、獨立新建、Fork 或原地重構：架構選型鑑定
- L5022–5116：五、新引擎的專業命名與術語標準化
- L5117–5197：六、新 APGGE × AES 全棧架構
- L5198–5255：七、APGGE 全新遊戲領域能力架構
- L5256–5347：八、全新的主技術選型
- L5348–5405：九、原 CNPGP 應如何抽取？
- L5406–5448：十、非遊戲專業使用者的完整產品體驗
- L5449–5493：十一、自主品質改善：雙 LOOP 與 AES EDL 的整合
- L5494–5520：十二、完整遊戲品質驗收
- L5521–5598：十三、建議的全新 Repository 結構
- L5599–5670：十四、完整工程施工方案
- L5671–5697：十五、最重要的非目標：避免 APGGE 再次累積架構負擔
- L5698–5737：十六、最終客觀裁決
- L5738–5741：十八、最終推薦的新產品定位
- L5742–5787：APGGE × AES
- L5788–5800：Prompt:
- L5801–5847：Response:
- L5848–5857：APGGE × AES 全域工程整合與執行方案
- L5858–5891：第一篇｜產品定位與最高工程目標
- L5892–6158：第二篇｜外部最新研究、成熟技術與工程選型
- L6159–6250：第三篇｜全部歷史資料的整合與架構裁決
- L6251–6328：第四篇｜APGGE × AES 正式產品架構
- L6329–6379：第五篇｜八大遊戲專業能力與 Skills 完整規格
- L6380–6537：第六篇｜程序化圖形直接生產技術
- L6538–6668：第七篇｜程序化資產生產與 Greenware 整合
- L6669–6824：第八篇｜AI 美術指導與獨立視覺監督
- L6825–6896：第九篇｜完整遊戲生產與使用者體驗
- L6897–6991：第十篇｜AES 全棧最大化整合規格
- L6992–7057：第十一篇｜自主品質改善與雙 LOOP 工程
- L7058–7127：第十二篇｜專業遊戲品質驗收體系
- L7128–7296：第十三篇｜三層 E2E＋DOGFOOD 正式驗收作品
- L7297–7396：第十四篇｜Repository 與產品封裝
- L7397–7464：第十五篇｜完整可執行工程 Work Packages
- L7465–7497：第十六篇｜首輪施工命令與 Agent 執行契約
- L7498–7549：APGGE Engineering Rules
- L7550–7615：第十七篇｜成本、效能與低磨合策略
- L7616–7644：第十八篇｜風險、阻斷與正式治理
- L7645–7678：第十九篇｜最終交付驗收契約
- L7679–7727：第二十篇｜最終研究裁決與證據邊界
- L7728–7731：第二十一篇｜APGGE × AES 最終整合藍圖
- L7732–7771：APGGE × AES

**N1**

- L1–1229：CNPGP 藍圖｜通用 AI-Native 遊戲生產引擎

**N2**

- L1–8：AAF 混合式程序化生產
- L9–31：Prompt:
- L32–89：Response:
- L90–148：《口牙爭霸》AI-Native Game Production
- L149–407：v0.5.0
- L408–413：Preconditions
- L414–420：Production
- L421–427：Evidence
- L428–434：Stop conditions
- L435–854：Acceptance
- L855–875：Prompt:
- L876–892：Response:
- L893–961：《口牙爭霸》AI-Native Game Production
- L962–965：1.4 MB
- L966–1023：約 8 小時
- L1024–1267：Code-Native Procedural Game Production
- L1268–2062：28.26 MB
- L2063–2079：Prompt:
- L2080–2103：Response:
- L2104–2200：CNPGP 契約整合型 AI Agent 遊戲引擎
- L2201–2204：\+10.9 pp
- L2205–3392：\+26.5%
- L3393–3402：《口牙爭霸》
- L3403–3427：Prompt:
- L3428–3451：Response:
- L3452–3550：CNPGP Engine 持續自我演進與 DOGFOOD 工程體系研究報告
- L3551–3554：超過 10 pp
- L3555–4598：接近 40%
- L4599–4637：CNPGP Engine
- L4638–4656：Prompt:
- L4657–4695：Response:
- L4696–5063：CNPGP-AMBP：從用戶設計原意到可發布級遊戲的 Native E2E 自主生產體系研究報告
- L5064–5224：六、如何真正完整承接用戶設計原意？
- L5225–5341：八、如何編制真正完整的 CNPGP-AMBP？
- L5342–5475：十、JIT Orchestration＋HARNESS＋LOOP＋動態 DAG 如何整合？
- L5476–5589：十二、如何確保首版是可發布 DEMO，而非低品質驗證版？
- L5590–5682：十四、《口牙爭霸》CNPGP-AMBP 首版完整施工示例
- L5683–5702：16.7 ms
- L5703–5720：100 MB
- L5721–5817：十六、最佳 Skills-Plugin、Stack、Profile 整合規劃
- L5818–5862：十七、DOGFOOD 如何進一步改善 AMBP 編制能力？
- L5863–5907：十八、建議建立 CNPGP-AMBP 專屬 Benchmark
- L5908–5968：十九、最佳工程落地順序
- L5969–6020：二十一、客觀可落地性與價值鑑定
- L6021–6030：二十三、最終 CNPGP Engine 完整架構
- L6031–6034：GDD → CNPGP-AMBP
- L6035–6036：AES Native Control Plane
- L6037–6054：CNPGP Engine
- L6055–6087：二十四、最終結論
- L6088–6108：Prompt:
- L6109–6160：Response:
- L6161–6446：CNPGP × AES 專屬協作契約、全功能工具鏈整合與 AI-Native 遊戲生產架構研究報告
- L6447–6457：五、如何讓每次使用 CNPGP，Agent 都自動使用 AES？
- L6458–6601：CNPGP Activation Contract
- L6602–6720：七、如何最大化善用 AES 全功能套件？
- L6721–6793：九、PA-ASES × CNPGP：從藍圖到正式遊戲交付
- L6794–6866：十、SBB、AIKD、OIRP 如何成為 CNPGP 的演進能力？
- L6867–6932：十一、如何形成真正的 AES × CNPGP DOGFOOD 演進閉環？
- L6933–7020：十二、CNPGP 需要額外安裝哪些外部 AI 遊戲製作工具鏈？
- L7021–7099：十四、P1：CNPGP Code-Native 程序化資產工具鏈
- L7100–7130：十五、P1：遊戲玩法、物理及自主 AI 工具鏈
- L7131–7149：十六、P1：程序化音訊、VFX 及 Observatory 工具
- L7150–7166：十七、P2：外部專業遊戲生產框架的選擇性重用
- L7167–7212：十八、最佳外部工具整合方式：Capability-Based Provider Architecture
- L7213–7294：十九、CNPGP-AES 協作契約正式候選內容
- L7295–7356：二十、CNPGP Skills-Plugin 最佳結構
- L7357–7427：二十一、實際使用 CNPGP 時，Agent 應如何自主運作？
- L7428–7451：二十二、與《口牙爭霸》五份文件的交叉比對
- L7452–7498：二十三、最佳安裝與整合優先順序
- L7499–7523：二十四、客觀可落地性與價值評估
- L7524–7609：二十五、最終推薦技術架構
- L7610–7634：二十六、本回合研究限制及必要揭露
- L7635–7681：二十七、最終結論

**N3**

- L1–8：CNPGP_藍圖
- L9–25：Prompt:
- L26–61：Response:
- L62–729：CNPGP 外部遊戲製作工具鏈整合研究與工程鑑定報告
- L730–743：Prompt:
- L744–775：Response:
- L776–1229：CNPGP 外部工具選型延遲與研究規劃缺失 RCA 報告
- L1230–1246：Prompt:
- L1247–1284：Response:
- L1285–1344：CNPGP 藍圖外部工具整合完整性鑑定報告
- L1345–1557：二、前述外部工具逐項交叉比對
- L1558–1638：三、藍圖到底有沒有建立外部工具整合機制？
- L1639–1663：四、八個核心 Skills 是否已經整合外部工具？
- L1664–1704：五、Stack、Profile、HARNESS、JIT 整合完整性
- L1705–1733：六、前一回合提出的補強方案，有多少已經存在？
- L1734–1899：七、真正需要補強的七項工程義務
- L1900–1930：八、是否需要大幅修改《CNPGP\_藍圖.md》？
- L1931–1954：九、客觀鑑定與最終裁決
- L1955–1971：十、本次 CKRS 研究狀態及限制
- L1972–1987：十一、最終建議
- L1988–2004：Prompt:
- L2005–2592：Response:

**N4**

- L1–211：CNPGP × AES 全域升級藍圖
- L212–369：candidate projection, not existing AES API
- L370–377：scripts/probe-integration.sh — Linux/macOS candidate, isolated repo
- L378–381：existing repository readback: old candidate test, not formal
- L382–388：real existing preflight formal must fail closed until all preconditions met
- L389–398：scripts/build-godot-candidate.sh — only after qualified provider & AES grant
- L399–403：optional generation through separately qualified recipe and glTF validation
- L404–404：Actual target hardware gameplay, install, logs, screenshots, audio and independent
- L405–410：verification are separate gates; this script cannot claim PASS for those.
- L411–411：scripts/cnpgp_domain_guard.py — candidate standalone standard-library guard.
- L412–540：Structural check only. Authority validation remains AES/PA and protected verifier.
- L541–2296：.github/workflows/cnpgp-candidate-check.yml

**N5**

- L1–8：CNPGP實測方案
- L9–35：Prompt:
- L36–97：Response:
- L98–107：AES × CNPGP 首次 E2E＋DOGFOOD 完整研究、架構鑑定與工程實測方案
- L108–779：CNPGP 適合成為 AES 首次完整 E2E＋DOGFOOD 的主測工程
- L780–813：採用 CNPGP 作為 AES 首次跨領域完整 E2E＋DOGFOOD 主測專案
- L814–830：Prompt:
- L831–854：Response:
- L855–1876：CNPGP × AES 雙層閉環工程：遊戲生產、阻斷介入、RCA、自迭代與持續交付方案
- L1877–1910：AES-Governed Nested DOGFOOD LOOP

**N6**

- L1–275：AES × CNPGP_E2E＋DOGFOOD＋雙LOOP｜完整工程執行方案
- L276–715：AES_RELEASE_DIR is an owner-approved existing checkout, not a guessed path.

**N7**

- L1–8：(OK)CNPGP × AES 全域升級藍圖
- L9–23：Prompt:
- L24–90：Response:
- L91–532：CNPGP v0.2.1 美術與視覺生產重大失敗：深度 RCA、技術研究與升級規劃
- L533–667：八、2026 年 11 月 1 日以後的最新外部技術研究
- L668–700：九、最值得 CNPGP 導入的外部方案：Dream Loop
- L701–782：十、CNPGP 應採用的全新美術生產技術路線
- L783–886：十一、最新外部工具與方案整合鑑定
- L887–909：十二、硬體與工具選型：不應盲目安裝所有生成模型
- L910–919：十三、CNPGP 完整美術生產閉環規劃
- L920–957：十四、最重要的新增工件：Visual Target Contract
- L958–1026：十五、Visual Semantics：解決「完全看不出是什麼東西」
- L1027–1070：十六、AD-VQA v2：真正的自主美術品質審查
- L1071–1108：十七、PDQS 與 Hard Gates 必須如何修補？
- L1109–1133：十八、必須建立美術品質負向案例庫
- L1134–1165：十九、CNPGP × AES v0.10.0 的整合方向
- L1166–1210：二十、這次事件是否屬於真正的 LOOP B DOGFOOD？
- L1211–1305：二十一、Windforge Expedition 應如何重新製作美術？
- L1306–1324：二十二、現有八個 CNPGP Skills 如何升級？
- L1325–1354：二十三、完整工程修補優先順序
- L1355–1375：二十四、哪些方向不應採用？
- L1376–1429：二十五、最終建議工具鏈配置
- L1430–1462：二十六、CKRS 研究證據與限制揭露
- L1463–1520：二十七、最終鑑定與高信心度裁決
- L1521–1537：Prompt:
- L1538–1573：Response:
- L1574–1596：CNPGP AI 美術生產升級：Reuse-First 高效率工程研究與選型報告
- L1597–1665：一、重新核查 CNPGP、AES 與原始藍圖
- L1666–1717：二、重新定義最高效率的 AI 美術生產方式
- L1718–1813：三、2026 年 11 月 1 日以後的最新研究：哪些成果最值得直接套用？
- L1814–1865：四、最優先方案：直接使用完整 Game-ready 美術套件
- L1866–1946：五、成熟美術素材庫：CNPGP 應建立的首選來源
- L1947–2114：六、直接套用現有 AI 美術工廠，而非自行建造完整 Pipeline
- L2115–2155：七、直接使用已訓練模型與現成 ComfyUI Workflow
- L2156–2180：八、直接使用成熟的 Godot 美術套件
- L2181–2213：九、真正值得直接重用的：成熟美術生產方法
- L2214–2243：十、CNPGP 應採用 Asset Kit-first，而非 Individual Asset-first
- L2244–2317：十一、AI 美術改造的最短技術路線
- L2318–2348：十二、不同資產的最高效率生產方式
- L2349–2382：十三、免費開源與付費成熟方案的效率比較
- L2383–2432：十四、CNPGP 美術資產庫應如何實作才不會再次造輪子？
- L2433–2450：十五、完整 AI 美術 Reuse-First 決策閉環
- L2451–2482：十六、如何避免 Search Before Build 反而浪費大量時間？
- L2483–2551：十七、Windforge Expedition 最快美術修復方案
- L2552–2590：十八、重新規劃 DuneCrawl＋Hades 雙核心美術
- L2591–2613：十九、三種工程方案的效率鑑定
- L2614–2699：二十、可互動的美術生產時間估算
- L2700–2741：二十一、CNPGP × AES 如何實際落地？
- L2742–2791：二十二、建議的最終工具鏈
- L2792–2844：二十三、完整工具選型優先級總表
- L2845–2898：二十四、最短工程落地計畫
- L2899–2929：二十五、CKRS 研究覆蓋與證據限制
- L2930–2956：二十六、最終鑑定與裁決
- L2957–2973：Prompt:
- L2974–3009：Response:
- L3010–3200：CNPGP × AES × Codex × ChatGPT：瀏覽器原生 AI 美術生產方案研究報告
- L3201–3244：五、主人的構想真正解決了什麼問題？
- L3245–3264：六、不能只生成概念圖：GPT 應同時承擔七種美術生產責任
- L3265–3293：七、專業遊戲美術應採用的圖片生產規格
- L3294–3346：八、以 DuneCrawl 類型美術為例：最短生產方式
- L3347–3379：九、GPT 生成圖片能否直接作為正式遊戲資產？
- L3380–3410：十、與前回合 AI 美術工具鏈重新交叉比對
- L3411–3475：十一、重新核查 CNPGP v0.2.1 與 AES v0.10.0
- L3476–3508：十二、與原始專案藍圖交叉比對
- L3509–3589：十三、最值得導入的工程方法：Visual Contract × Dream Loop
- L3590–3625：十四、如何避免 GPT 生成不具工程可行性的漂亮圖片？
- L3626–3654：十五、以 GPT 直接改造現有美術，比重新生成更有效率
- L3655–3676：十六、AI RTS 遊戲的實際應用
- L3677–3728：十七、最小必要工程升級方案
- L3729–3749：十八、建議的工程落地順序
- L3750–3808：十九、綜合工程評估
- L3809–3839：二十、CKRS 研究證據及限制
- L3840–3897：二十一、最終鑑定與高信心度裁決
- L3898–3918：Prompt:
- L3919–3958：Response:
- L3959–4028：CNPGP × AES 美術視覺總監督 LANE：架構選型、模型分工與成本最佳化研究報告
- L4029–4034：\$0.0036
- L4035–4140：50% 費率
- L4141–4266：四、2026 年 11 月以後的最新研究：外部已經出現與主人構想高度一致的方法
- L4267–4343：五、重新核查 CNPGP 與 AES：目前已經有足夠的架構基礎
- L4344–4372：六、與《CNPGP × AES 全域升級藍圖》原始設計交叉比對
- L4373–4482：七、外部現成可用輪子：不需要自己重新設計美術算法庫
- L4483–4562：八、最佳架構：AVD-LANE 美術視覺總監督
- L4563–4585：九、AVD-LANE 的十二項核心責任
- L4586–4635：十、真正重要的雙向轉譯層
- L4636–4663：十一、以 Windforge Expedition 實際失敗畫面進行對照
- L4664–4761：十二、建立可重用的美術基礎能力，而不是只保存成功圖片
- L4762–4788：十三、最有效率的美術生產閉環
- L4789–4824：十四、何時才需要啟動 MiMo-Pro 美術總監？
- L4825–4941：十五、最佳模型分工：四層成本與品質路由
- L4942–5003：十六、如何避免美術總監自己產出、自己驗收？
- L5004–5045：十七、AD-VQA 美術品質 Oracle 必須同步升級
- L5046–5074：十八、如何進行真正的美術模型資格化？
- L5075–5120：十九、最小工程改造方案
- L5121–5144：二十、建議實作階段及優先級
- L5145–5174：二十一、綜合價值及可落地性鑑定
- L5175–5207：二十二、CKRS 研究執行狀態與證據限制
- L5208–5247：二十三、最終裁決
- L5248–5266：Prompt:
- L5267–5314：Response:
- L5315–5337：CNPGP v0.2.2 全域落地鑑定暨 AI 美術視覺升級研究報告
- L5338–5604：全域落地完成
- L5605–5678：六、與全域升級藍圖的完整能力域交叉比對
- L5679–5767：七、2026 年 11 月以後最新 AI 美術視覺研究
- L5768–5819：八、新發現：ref2game-godot 是高度符合用戶原意的現成方案
- L5820–5879：九、整合前回合全部 AI 美術方案後的工具選型
- L5880–5935：十、下一版最佳架構：CNPGP Visual Production Upgrade
- L5936–5958：十一、最重要的架構修正：重新定義 Code-Native
- L5959–6006：十二、GPT 網頁圖片生成整合方案
- L6007–6051：十三、AVD-LANE：美術視覺總監督正式責任規劃
- L6052–6089：十四、建立真正的 Visual-to-Code／Code-to-Visual 轉譯能力
- L6090–6153：十五、Verified Visual Capability：美術基礎能力沉澱
- L6154–6240：十六、成本最佳化：MiMo × DeepSeek × GPT 的分工
- L6241–6297：十七、PDQS 與 AD-VQA 必須同步修補
- L6298–6318：十八、八個美術審查點與 JIT 觸發
- L6319–6346：十九、AES 全棧能力如何真正參與美術生產
- L6347–6413：二十、完整工程施工方案
- L6414–6475：二十一、最重要的實際施工樣本：Windforge Visual Rescue
- L6476–6510：二十二、下一版必須具備的驗收條件
- L6511–6530：二十三、應採用的工程完成狀態
- L6531–6576：二十四、研究證據及執行限制
- L6577–6630：二十五、最終鑑定與建議
- L6631–6649：Prompt:
- L6650–6689：Response:
- L6690–6747：《Saltline》全程式碼美術技術研究暨 CNPGP 架構方向重新鑑定
- L6748–6751：約 8 小時
- L6752–6755：US\$550
- L6756–6759：4.45 億
- L6760–6783：約 1.4 MB
- L6784–6856：三、最重要的新發現：Saltline 已經有人進行技術逆向工程
- L6857–7031：四、Saltline 真正使用的不是單一技術，而是完整的程序化圖形學技術組合
- L7032–7094：五、重新檢查原始用戶意圖：我們確實曾經把技術優先順序放錯
- L7095–7185：六、CNPGP 與 Saltline 的實際程式碼交叉比對
- L7186–7241：七、真正應該研究的技術領域及方法論
- L7242–7357：八、最值得 CNPGP 導入的成熟開源工具及函數庫
- L7358–7399：九、2026 年 11 月以後的社群成果：Saltline 並非無法延伸的單一案例
- L7400–7436：十、應該選擇 Godot 還是 Three.js？
- L7437–7490：十一、CNPGP 正確的程序化美術生產架構
- L7491–7518：十二、前回合的 AVD-LANE、GPT Images、MiMo 應如何處置？
- L7519–7592：十三、應建立的程序化圖形能力庫
- L7593–7636：十四、最重要的重用策略：算法、材質、物件及場景四級重用
- L7637–7718：十五、Saltline 技術逆向工程的完整可行方案
- L7719–7781：十六、如何將 Saltline 技術轉移到 DuneCrawl 類美術？
- L7782–7834：十七、CNPGP × AES 最小工程升級方案
- L7835–7882：十八、工程驗收應如何設計，才不會再次出現 Windforge 問題？
- L7883–7914：十九、為何不應立即重新製作整款 Windforge？
- L7915–7976：二十、研究證據、限制及裁決信心度
- L7977–8016：二十一、最終裁決
- L8017–8038：Prompt:
- L8039–8078：Response:
- L8079–8219：CNPGP × Saltline：低成本模型協同、程序化圖形技術與獨立美術監督架構再鑑定
- L8220–8223：\+14.0 分
- L8224–8241：\+5.4 分
- L8242–8301：三、三款模型的能力差距與正確定位
- L8302–8375：四、重新對 CNPGP v0.2.2 與 AES v0.10.0 進行實作鑑定
- L8376–8455：五、最佳技術架構：雙能力基礎 × 異質模型協同
- L8456–8531：六、AVD-LANE 不應只是美術審核員
- L8532–8597：七、Saltline 技術基礎應如何與 AVD 結合？
- L8598–8639：八、最有效的低成本模型路由策略
- L8640–8768：九、成本效益鑑定
- L8769–8795：十、外部成熟輪子的重用方案
- L8796–8847：十一、CNPGP 原有雙 LOOP 應如何強化？
- L8848–8886：十二、最重要的工程設計：美術能力的固定基線與動態改善
- L8887–8930：十三、模型協同的關鍵工程契約
- L8931–8951：十四、AVD 應如何控制反覆修補成本？
- L8952–9019：十五、CNPGP 下一版完整工程規劃
- L9020–9067：十六、如何證明低成本模型協同真正補償了旗艦模型差距？
- L9068–9095：十七、應保留、重構、擴充及拒絕的架構
- L9096–9121：十八、研究限制與證據誠實性
- L9122–9171：十九、最終綜合裁決
- L9172–9191：Prompt:
- L9192–9234：Response:
- L9235–9437：CNPGP 程序化圖形技術＋美術監督重構升級方案
- L9438–9516：四、重新鑑定 CNPGP v0.2.2 的真實缺陷
- L9517–9574：五、正式重構方向：Procedural Graphics Foundation（PGF）
- L9575–9682：六、完整程序化圖形技術能力矩陣
- L9683–9743：七、外部成熟技術與工具鏈選型
- L9744–9809：八、CNPGP 真正需要自行建立的是什麼？
- L9810–9866：九、美術監督 AVD-LANE：統一採用 DeepSeek V4.1 Flash
- L9867–9954：十、深度複用 AES 全棧的完整工程架構
- L9955–9978：十一、八個既有 Skills 的重構方案
- L9979–10064：十二、是否應以 Saltline 複刻版作為本輪驗收標準？
- L10065–10129：十三、Saltline 複刻的正式驗收方式
- L10130–10177：十四、真正的雙 LOOP 強化方案
- L10178–10212：十五、完整工程施工工作包
- L10213–10222：十六、施工里程碑及階段驗收
- L10223–10256：十七、模型及成本控制的最佳化方案
- L10257–10283：十八、應修改的現有 Repo 工程位置
- L10284–10316：十九、原始專案設計原意的完整繼承方向
- L10317–10336：二十、工程風險及避免再次走偏的設計
- L10337–10371：二十一、研究完成度與證據限制
- L10372–10433：二十二、最終綜合鑑定


## 附錄 E｜Research evidence axes / limitations / 裁決

CKRS 目前實裝 CLI **0.7.0**（tree 5419ce27e6eb5779fcafdb7d91f585e83d0dc8855af962ffb55fb73e483d7e46），由實際 `version` 讀回，並執行 authorized scope brief、JIT init（先前錯 scope 的初次 brief 已修正後在 fresh run init）、C02 exact lexical summary 查 7 詞（Saltline 417、Oracle 334、LOOP B 63、External-First 19、CR_OPEN 12、AES 1317、DeepSeek 199），8 files full mechanical inventory＋targeted deep reading；search findings total 是 lexical matches，不等獨立證據。使用宿主 Web Search 和 GitHub connector；CKRS 文件規定平台取回資料屬 supplementary operator-fed，不直接升格 formal U1 source。未取得 CKRS 0.6.0，故 **沒有聲稱按 0.6.0 完整運行**。未驗滿 formal evidence-verify 的 2 independent provenance/semantic alignment/challenge，不聲稱 VERIFIED。R1/R2/R3 readback 是當前 README blob，不是本輪全 repo 原始碼審計/運行；N7 程式證據來自歷史轉錄。所有 critical 假設維持 CR_OPEN。此文件提供完整工程設計與機器可讀施工起點，不表示所有外部輪子已合格、所有歷史細項已被正式 semantic closure、所有程式已測、或產品已具 Saltline 級品質。影片、blog 外鏈未逐一瀏覽；社群熱門度證據窄且可能變動。四軸：Provenance=PARTIAL，Independence=PARTIAL，Semantic alignment=PARTIAL_MANUAL (formal NOT_PERFORMED)，Challenge=PARTIAL_MANUAL/FORMAL_NOT_PERFORMED。若需 formal CKRS source intake、direct verified U1、complete reverse audit，以 CR13/18 受控續跑。

**最終工程冷啟動：WP00 actual identity and grant → WP01/02 greenfield and real compilation → WP03 proven external-first → M1 professional scene → actual playable slice → calibrated quality and EDL → A/B/C → independent AES mission acceptance → authorized private delivery.** 禁止把本文的候選 path 或 gate name 冒稱真 API、正式規範或已落地產品。

### 附錄 F｜本輪可重放的局部檢查

- 機械定位（project_sources audit root）：
  - file:01-AES-CNPGP_E2E-DOGFOOD-LOOP_-.md:1-1910
  - file:02-CNPGP_-.md:1-7681
  - file:03-CNPGP_-.md:1-1229
  - file:04-AES-CNPGP_E2E-DOGFOOD-LOOP-.md:1-715
  - file:05-CNPGP-_-.md:1-2592
  - file:06-CNPGP-x-AES_-.md:1-2296
  - file:07-CNPGP_PGF-AVD_-_-1.md:1-10433
- N0 含空白檔名由本地 hash/line 核對，見附錄 D；7 個 project source 的 CKRS machine locator 另行驗證。
- 抽出 3 段 JSON 成功解析；Python verifier AST 成功，合成 fixture 1 正向僅 STRUCTURAL_PASS_ONLY，8 負向（缺 case、重複、SKIPPED、stale commit、hash 錯、path escape、非零 exit、raw reuse）均被拒絕；沒有真實 AES/遊戲測試。
- CKRS strict report-audit：已以真正 project_sources corpus 重新稽核，5/5 requested dimensions、7/7 project sources、7 explicit file locators 已驗證，無 errors/warnings（前一次以混入產物的根路徑、缺 machine file locators 失敗；已修正）。N0 另由附件定位/完整 hash。這是機械覆蓋，不是語義完備或正式工程 PASS。O4 保持 BLOCKED，O5–O8 不冒稱正式完成。
