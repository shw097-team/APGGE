# Lane A3 — APGGE R5 驗收／Oracle／證據／Mutation 對抗審查

## 審查基線與範圍

- 審查基線：`HEAD=5f90fdd`（`main` / `origin/main`；`v0.2.0` tag 指向 `d983a8a`，其後僅 release-readback/closeout docs commit）。R5 實作 commit 為 `6715e14`。
- 權限邊界：全程只讀 `C:\Projects\Agent_Workspace\APGGE_Workspace`；唯一寫入本檔。未改 canonical、未執行會寫入原 repo 的產品 mutation 腳本；所有破壞性探針均在系統 temp 隔離副本執行。
- 方法：git ancestry/commit tree、HEAD blob canonical-LF SHA-256 重算、PNG 獨立解碼與 6×6 box-average 像素重算、靜態 source review、隔離副本 tamper probes。
- 併發註記：審查期間其他 lane 正在修改工作樹（例如 `scripts/test_product_mutations.py` 被加上 P08、`evidence/loop/r5/generator-parity.json` 被更新）。下列行號、85 項／7 項計數皆以 immutable `HEAD=5f90fdd` blob 為準，不把那些未提交 R6 變更算作 R5 baseline 缺陷。

## 結論摘要

**R5 的 `verify_ambp.py` 1986/1986 只能證明「自報 JSON 欄位互相一致」，不能證明 freeze-before-implementation、candidate 未自建 golden、raw 視覺證據存在或 Benchmark A/B/C 真正被執行。** 隔離副本中的五個 tamper probes 全部維持 `STRUCTURAL_PASS_ONLY 1986/1986`，其中 P1 讓 `build_visual_oracle.py` 以非 PNG 的假截圖與捏造 pixel metrics 產生 `48/48 PASS_LOCAL_STRUCTURAL` 並把假檔複製進 `golden-art/`。因此 R5 目前的 oracle/acceptance 證據鏈應判定為 **FAIL_CLOSED / 不得作為正式驗收依據**。

| ID | Severity | 主題 | 結論 |
|---|---|---|---|
| A3-01 | **BLOCKER** | Oracle freeze 時序 | Git 歷史不能證明 freeze-before-implementation；R5 freeze 與實作同屬 `6715e14`，父 commit 仍是 `NOT_FROZEN`。 |
| A3-02 | **BLOCKER** | Candidate 自建 golden／pixel proxy | `build_visual_oracle.py` 直接把 candidate 截圖複製成 golden；只驗 48 個 self-reported proxy checks，無 Reference/Target 圖像或語意 oracle。 |
| A3-03 | **BLOCKER** | Verifier 不重算 raw／可被 tamper bypass | 刪除全部 raw captures、以非 PNG 代替、捏造 pixel metrics、偽造 A/B JSON、清零 closure digest，`verify_ambp.py` 仍 1986/1986 PASS。 |
| A3-04 | **HIGH** | Benchmark A/B/C 自報欄位 | Verifier 只讀 summary/booleans；Benchmark C 明文 SPEC 與 custodian key 都在 repo，freeze/reveal 同秒同 commit，不是 unseen/sealed。 |
| A3-05 | **HIGH** | Evidence index／closure 循環自證 | Baseline canonical LF hash 本身一致（29/29、28/28），但 closure 硬編碼 PASS、共用 24 個 evidence、`input_digest` 多為輸出自身；index 缺契約欄位且命令指向不存在的 script；verifier 不讀 index、不驗 receipt hash。 |
| A3-06 | **MEDIUM-HIGH** | Mutation 覆蓋空洞 | 實際是 85 項非 86 項（缺 M41）；多數只是翻 verifier 直接讀取的 JSON boolean；product mutation 僅 7 項且只覆蓋少數 state guard，未覆蓋 raw/oracle/GPU/Benchmark/index/closure bypass。 |
| A3-07 | **MEDIUM** | 殘留 HOLD／REFERENCE／候選狀態 | R5 closure rows 本身全 CLOSED_LOCAL，但 current canonical tables 仍保留「Benchmark B remains HOLD」「formal FSAR/Mission remain HOLD」與 REFERENCE_ONLY_NOT_TRIGGERED，與 OPTIONAL_NONBLOCKING 邊界衝突。 |

---

## A3-01 — Oracle freeze 時序不能由 Git 證明（BLOCKER）

### 證據

1. `git log --follow -- evidence/oracle-freeze.json` 顯示只有 `6715e14` 改成 R5 freeze 內容（更早 `6b50c28` 是舊 NOT_FROZEN）；`docs/R5-ART-TARGET.md` 首次加入即為 `6715e14`。
2. `git show 772c77b:evidence/oracle-freeze.json`（`6715e14` 的父 commit）內容是：
   - `status: "NOT_FROZEN"`
   - `target_art: "NOT_FROZEN"`
   - `reason: "...do not fabricate a freeze."`
3. `6715e14` 同一 commit 同時新增／修改：
   - `docs/R5-ART-TARGET.md`
   - `evidence/oracle-freeze.json`（NOT_FROZEN → FROZEN）
   - `scripts/build_visual_oracle.py`、`scripts/run_r5_capture.mjs`
   - `src/engine/pg-runtime.ts`、`src/games/sealed/*` 等 candidate 實作
   - `evidence/loop/r5/gpu-profile.json`、`visual-oracle.json`、`golden-art/*`
4. 檔案內文只是自報：
   - `evidence/oracle-freeze.json:3-4`：`frozen_at: 2026-12-23T10:21:44Z`、`frozen_before_candidate_implementation: true`
   - `docs/R5-ART-TARGET.md:1-3`：標題自稱 `FROZEN PRE-IMPLEMENTATION`
   - `evidence/loop/r5/golden-art/index.json:2`：`captured_at: 2026-12-23T10:40:10Z`
   - `evidence/loop/r5/visual-oracle.json:257`：`evaluated_at: 2026-12-23T10:40:39Z`
   - commit `6715e14` author/commit date：`2026-12-23T19:02:33+08:00`（`11:02:33Z`）
5. Windows mtime 顯示 freeze/target 檔為 `10:21:44Z`、`breakwater/world.ts` 為 `10:30:10Z`，但這不是不可變 commit ancestry 證據，且所有內容在同一個 commit 一起落地；無法抵抗 canonical writer 事后改檔或改時鐘。

### 影響

- `REQ-APGGE-014`、`REQ-APGGE-050`、`HG10`、`AC-REQ-014`、`AC-REQ-050` 被標成 `PASS_LOCAL`（`AMBP/acceptance/cases.tsv:15,51`；`AMBP/acceptance/r5-gate-reinforcement.tsv:11`），但「Target/Oracle freeze occurs before candidate implementation」未成立。
- `build_visual_oracle.py:19` 只檢查 JSON boolean 與字串 `FROZEN_LOCAL_PRE_IMPLEMENTATION`，不查 git ancestry；`verify_ambp.py:881-887` 同樣只讀自報欄位。

### 最小修補

1. 在任何 R5 candidate 實作 commit 之前，用獨立前置 commit／tag 凍結 `docs/R5-ART-TARGET.md`、thresholds、Reference/Target 圖像與 golden 評分規格，並保存該 commit SHA；現有 `6715e14` 不可回溯充當這一步。
2. Freeze receipt 記錄 `target_commit_sha`、`target_blob_sha256`、`implementation_base_sha`；verifier 驗 `merge-base --is-ancestor target_commit_sha implementation_commit` 與 commit 時序，不再信 `frozen_before_candidate_implementation: true`。
3. 要抵抗 canonical writer 自改歷史，需外部受控 anchor（受保護 tag、CI 不可變 log、外部時間戳／託管 custodian）；本地 git 本身只能證明本地祖先順序。

---

## A3-02 — Candidate 自建自己的 golden，且只做 pixel proxy（BLOCKER）

### 證據

1. `scripts/build_visual_oracle.py:49-56`：
   - 只要 self-reported checks `passed`，就把 `ROOT / shot["path"]`（candidate 的 `evidence/loop/r5/captures/*.png`）用 `shutil.copy2` 複製到 `evidence/loop/r5/golden-art/`；
   - `gold_entries` 直接帶入 `shot.get("visual")`（candidate 自報值），不是重算值；
   - 最後 `:57-62` 寫出 `PASS_LOCAL_STRUCTURAL` 與 `golden_index`。
2. `scripts/run_r5_capture.mjs:25-47` 在 candidate 頁面內用 JS 由截圖算出 `distinct_colors_12bit/std_luma/edge_energy/...`，寫入 `gpu-profile.json` 的 `screenshots[].visual`；`build_visual_oracle.py` 不再解碼 PNG，只讀這個 JSON。
3. `evidence/loop/r5/gpu-profile.json:264-334` 的 5 張 shots 與 `evidence/loop/r5/golden-art/index.json:4-75` 的 5 張 golden **逐檔相同 SHA-256**。例：
   - `gpu-profile.json:280-283`（`02-breakwater.png`）= `d13f04a579c787a7aca5ccebd4275a6a855f005ed7d95b6d4be6d184617720e1`
   - `golden-art/index.json:20-23` 同為 `d13f04a579c787a7aca5ccebd4275a6a855f005ed7d95b6d4be6d184617720e1`
   - 其餘 4 張亦全部相同；golden 即 candidate capture 的副本。
4. `scripts/build_visual_oracle.py:16-47` 只檢 freeze JSON、GPU profile JSON、threshold constants；沒有載入 Reference Art／Target Art 圖像、沒有 golden-vs-candidate pixel comparison、沒有語意／blind judge、沒有 negative fixture。`docs/R5-ART-TARGET.md:11-19` 也只是 colors/luma/edge/performance proxy thresholds。
5. `evidence/loop/r5/visual-oracle.json:254-270` 以 `48/48 PASS_LOCAL_STRUCTURAL` 宣稱 oracle 通過；但 48 checks 全部可由 JSON 欄位導出，無語意品質證據。

### 影響

- 直接違反 `REQ-APGGE-014`／`REQ-APGGE-050` 的「Reference Art, Target Art and Golden Art are distinct；candidate cannot create or mutate its own Golden/quality baseline」（`AMBP/acceptance/cases.tsv:15,51`）及 `HG10` 的 `self-golden rejected`（`AMBP/acceptance/r5-gate-reinforcement.tsv:11`）。
- `evidence/oracle-freeze.json:5-10` 自稱 `SEPARATE_POST_ACCEPTANCE_CAPTURE`，但實際生成器在 candidate capture 後自動 copy 成 golden，狀態標籤不等於獨立性。

### 最小修補

1. 將 golden/fixture 的產生權移至獨立 verifier／reviewer（唯讀 candidate 輸出），candidate 產物與 golden writer 分離；candidate lane 不得有寫入 `golden-art/` 的權限。
2. `build_visual_oracle.py` 必須自行 decode 原始 PNG，重算 colors/luma/edge 等指標；再與事前凍結且提交 SHA 的 Reference/Target/golden rubric 比對，而非只和常數門檻比。
3. 加入 negative fixtures（空白圖、單色圖、亂碼、錯遊戲圖、截圖重用、candidate 替換 golden）與盲配對／人工或校準語意 judge；圖片級語意驗收需外部獨立審查，不能由本地 metadata 代替。
4. 分離 `visual-oracle` 的「proxy smoke」與正式「golden/semantic acceptance」兩種 claim；前者不得標成後者。

---

## A3-03 — `verify_ambp.py` 信自報 JSON、不重算 raw；多個 tamper bypass 全數放行（BLOCKER）

### 證據（靜態）

- `scripts/verify_ambp.py:809-816`：`_load_r5` 只 `json.loads`。
- `scripts/verify_ambp.py:823-930`：
  - PG/asset：部分有重算 GLB hash，但視覺／benchmark 區段主要讀欄位。
  - Benchmark A `:857-865`：只驗 `real_input_only/teleport_used/final_state/restart/key_events/waypoints/renderer/errors` 欄位；不驗 raw event trace、不 replay。
  - Benchmark B `:867-872`：只驗 `status/all_passed/exit_code/passed/total/checks length/tool_version` 與 project 檔存在；不驗 `stdout_sha256`、`stdout_tail`、tool binary。
  - Benchmark C `:874-879`：只驗 status/sealed/booleans/test counts/files 存在。
  - GPU profile `:888-898`：只讀 `webgl.renderer` 字串與 `frame.p50/p95/triangles/calls/ready_ms/assets.loaded/pg.consumed`；不驗 raw renderer attestation。
  - Visual oracle `:899-906`：只讀 `visual-oracle.json` 的 `verdict/passed/checks_passed/checks_total` 與 golden index 自己列的 file SHA；不重算 `visual-oracle` checks，不驗 raw captures 是否存在或是否為 PNG。
  - Closure receipts `:967-970`：只驗文字欄位、digest 格式與 ref 路徑存在（詳 A3-05）。
  - Receipt contract `:995-1000`：只驗 contract TSV 非空，不驗 actual receipt 是否符合 contract。
- `scripts/verify_ambp.py` 全文無 `evidence-index` 檢查（`Select-String -Pattern 'evidence-index'` 無命中）。

### 證據（隔離 temp 副本實測）

Baseline（隔離 copy，未 tamper）：`verify_ambp.py` → `exit 0`, `STRUCTURAL_PASS_ONLY`, `errors=0`, `1986/1986`。

| Probe | 隔離副本中的 tamper | 結果 |
|---|---|---|
| P1（visual oracle／golden） | 把全部 5 個 `evidence/loop/r5/captures/*.png` 覆寫成 bytes `NOT_A_PNG_CANDIDATE_CONTROLLED_BYTES`；把 `gpu-profile.json` 5 張 shot 的 `visual` 改成 `distinct_colors_12bit=999, std_luma=99, edge_energy=99`；更新 screenshot bytes/sha；在副本跑 `build_visual_oracle.py`，再跑 `verify_ambp.py` | `build_visual_oracle.py` → **exit 0 / PASS_LOCAL_STRUCTURAL / 48/48**；它把非 PNG 複製到 `golden-art/02-breakwater.png`（開頭 `b'NOT_A_PNG_CANDIDATE_'`）並重寫 index；`verify_ambp.py` → **exit 0 / STRUCTURAL_PASS_ONLY / 1986/1986** |
| P2（closure receipts） | 把 `R3-F01.json`、`R3-F05.json`、`R3-F28.json` 的 `evidence_sha256` 全改 `"0"*64`，`input_digest`/`output_digest` 全改 `"0"*64` | `verify_ambp.py` → **exit 0 / STRUCTURAL_PASS_ONLY / 1986/1986** |
| P3（raw captures 存在性） | 刪除 `evidence/loop/r5/captures/*.png` 全部 7 個檔案，保留 profile/oracle/golden | `verify_ambp.py` → **exit 0 / STRUCTURAL_PASS_ONLY / 1986/1986**，`remaining_captures=[]` |
| P4（Benchmark 自報） | `benchmark-a.json`：清空 `events`、把 `waypoints` 換成 10 個 `{}`、`key_events=100`；`benchmark-b.json`：把 10 個 checks 換成 `fake_0..9`、`stdout_sha256="0"*64`、`stdout_tail=""` | `verify_ambp.py` → **exit 0 / STRUCTURAL_PASS_ONLY / 1986/1986** |

### 影響

- `HG14` 的 `receipts bind exact SHA/run/input; stale/forged rejected`（`AMBP/acceptance/r5-gate-reinforcement.tsv:15`）在 raw/visual/golden/closure/benchmark 層皆不成立。
- R5 自檢宣稱的 `verify_ambp.py 1,986/1,986 checks, errors 0` 只能代表 JSON schema/欄位一致，不能代表證據真實。

### 最小修補

1. Verifier 與 candidate producer 分離：verifier 以 byte stream 開啟 raw PNG、解析 PNG chunk/decompress 後重算 pixel metrics，不接受 JSON 內的 `visual` 作為 oracle 證據；並驗 capture 檔存在、可解碼、SHA 與 manifest 綁定。
2. 刪除「由 self-report 欄位直接產生 PASS」路徑；每個 gate 檢查必須有 raw input digest（截圖、鍵盤事件 trace、stdout/stderr raw file、GPU capture 原始輸出）與 verifier 自己算出的 digest 對應。
3. `build_visual_oracle.py` 不得在 candidate repo 中自動產生 golden；candidate 不得能改 golden index。Golden 生成與 check 應由另一個受控執行者完成，且以事前 frozen target 為基準。
4. 將 P1–P4 加入 destructive mutation suite；任何一格 tamper 都必須令 verifier FAIL_CLOSED。

---

## A3-04 — Benchmark A/B/C 都把自報欄位當證據；Benchmark C 並非 unseen/sealed（HIGH）

### 證據

#### Benchmark A（Breakwater）
- `scripts/run_r5_journey.mjs:12-18` 初始 report 就寫 `real_input_only: true`, `teleport_used: false`, `direct_state_mutation: false`, `keyboard_only_navigation: true`；`scripts/run_r5_journey.mjs:134` 直接寫 JSON。
- `scripts/verify_ambp.py:857-865` 只看 summary fields、key_events/waypoints 數量與 final/restart status；不檢查 `events` trace 真實性、不重播、不驗 raw keyboard event digest。P4 已證明偽造空 events/空 waypoint 仍 PASS。
- `scripts/run_r5_journey.mjs:25-26` 的 position/state 來自 candidate 暴露的 `window.__APGGE__` debug API；script 雖用 Playwright keyboard，但 JSON 本身不帶不可偽造 runner 證據。

#### Benchmark B（Godot Windforge）
- `scripts/verify_ambp.py:867-872` 只驗 `status=all_passed/exit_code=0/passed=total=10/checks length=10/tool_version 包含 4.8` 與 project 檔存在。
- `evidence/loop/r5/benchmark-b.json:174-194` 有 `stdout_sha256` / `stdout_tail`、`tool`、`argv`；baseline 我們重算 `stdout_tail` 的 SHA 確實等於 `stdout_sha256`（`753dc3a71938f316...`；`stderr_tail` 亦等於 `e3b0...`），但 **verifier 完全不驗這些 hash**。P4 把 hash 改 0、checks 改成 fake 仍 PASS，所以這只是檔案內部一致，不是獨立執行證據。

#### Benchmark C（Tideglass Foundry）
- `scripts/build_sealed_holdout.py:19-39` 在 repo script 內把完整 plaintext `SPEC`（含 `game_id: Tideglass Foundry`, seed, grid, rules, palette）硬編碼；`:18,54` 把 `BENCH / "custodian" / "key.txt"` 寫入並追蹤在 repo。`git ls-files benchmarks/sealed-holdout` 包含 `benchmarks/sealed-holdout/custodian/key.txt`（key 由 commit `d983a8a` 加入）。Candidate 可在同一 repo 讀到 SPEC 與 key。
- `freeze.json:6-8`、`reveal-receipt.json:7` 的 `frozen_at` 與 `revealed_at` 同為 `2026-12-23T10:23:09Z`；且 `freeze.json`、`payload.enc`、`reveal-receipt.json`、`revealed-spec.json`、`src/games/sealed/state.ts` 都由 `6715e14` 一起加入（`git show --name-status 6715e14 -- benchmarks/sealed-holdout src/games/sealed`）。沒有 freeze 先於候選實作的可驗證間隔。
- `scripts/build_benchmark_c_evidence.py:22` 無條件寫 `"sealed": True`；`:27` 無條件寫 `"leakage_detected": False`, `"post_reveal_retuning": False`, `"substituted_in_repo_prototype": False`；`:18` 的時間檢查是 `<=`，同秒也通過。這些欄位未從檢查計算出來。
- `scripts/verify_ambp.py:874-879` 只驗上述 summary booleans/tests/files existence；不檢查 `key.txt`、plaintext SPEC 是否在 repo、不檢查 freeze/reveal commit ancestry、不驗 leakage。
- `evidence/loop/r5/benchmark-c.json:67-100` 列出 `commitments_verified=true`, `freeze_before_reveal=true`, `leakage_detected=false`, `post_reveal_retuning=false`, `substituted_in_repo_prototype=false`, `sealed=true`；`custodian_mode` 雖誠實標 `LOCAL_SIMULATED_CUSTODIAN...`（`:68`），但 `REQ-APGGE-049` 要求 sealed unseen original package、zero repository leakage/tuning，本地的「simulated」仍不符合該 claim。

### 影響

- `REQ-APGGE-047/048/049`、`HG02/HG03/HG14` 的 Benchmark acceptance 只建立在一方自報 JSON；P4 已證明 A/B 可被偽造而不觸發 verifier。
- Benchmark C 的「sealed/unseen」在 candidate 可讀 SPEC/key 的前提下是語意不成立，不只是外部獨立 custody 尚未做。

### 最小修補

1. A：保存 raw per-key event trace（含時間、key、before/after 狀態、frame hash）並由獨立 verifier 重播／驗證；記錄 Playwright runner 版本與執行環境 digest，避免只讀最終 JSON 的 boolean。
2. B：另存 raw stdout/stderr 檔，由 verifier 重新計算 SHA、核對 `checks` 明細與 tool binary hash，最好重新執行 headless test；僅保留 `stdout_sha256` 欄位但不驗等於沒綁定。
3. C：把 custodian key 與 plaintext SPEC 移出 candidate repo／候選可讀範圍；由獨立 custodian 在 candidate 實作 commit 前先凍結并提交 encrypted payload/commitment；candidate 只拿 `payload.enc`，reveal 後才取得 spec；builder 以實際掃描計算 leakage/post_reveal flags，不得硬編碼 False/True；需要真正 unseen 驗收時必須外部獨立 custody/evaluator。

---

## A3-05 — Evidence index／closure receipts 循環自證與契約落差（HIGH）

### 先確認：hash 本身不是 stale 問題

- 以 **HEAD blob canonical LF** 重算：`AMBP/r5/evidence-index.tsv` 29/29 的 `sha256`/`bytes` 全部吻合；28/28 closure receipt 的 `evidence_sha256` 全部吻合。
- 直接對 Windows CRLF 工作樹 bytes 做 raw hash 會得到 25/29 假陽性（`core.autocrlf=true` LF→CRLF）；那不是 R5 缺陷。審查期間僅 `generator-parity.json` 因其他 lane 修改造成 1/29 worktree canonical mismatch，也不是 baseline stale。
- 5 張 capture/golden SHA 彼此吻合；我們以 Python 標準庫獨立解碼 PNG、6×6 box-average 至 240×150 後重算：`02-breakwater` colors≈393（報 400）、std≈62.84（報 62.92）、edge≈1067.9（報 1096.19）；`04-holdout` colors≈299（報 292）、std≈37.07（報 37.10）、edge≈780.43（報 782.08）。數值大致可信，但這是「現有檔案像素」的旁證，不補足 provenance／獨立 oracle。

### 循環自證與契約缺陷

1. `scripts/build_r5_closure.py:18-47` 用硬編碼 `REFS` 將 28 個 obligation 映射到少數既有 JSON；`:61-71` 只要 referenced files 存在，就無條件寫 `status="CLOSED_LOCAL"`, `verdict="PASS_LOCAL"`，不讀它們的實際測項結果，也不執行 per-obligation verifier。
2. `:64-65`：
   - `input_digest = sha256(canon(row))`（只是 obligation TSV 該列自身的 hash）
   - `output_digest = sha256(canon(file_hashes))`（只是 referenced file hash map 的 hash）
   兩者都不是一次 run 的輸入證據與實際 oracle 輸出；沒有證明 receipt 對應哪個 run。
3. 28 個 closure receipts 共只引用 24 個唯一 evidence；`benchmark-a.json`、`ci-integrity.json`、`generator-parity.json` 各被引用 6 次，`visual-oracle.json` 5 次，`compiler-provenance.json` 4 次（`build_r5_closure.py:18-47`）。不是每個 obligation 的獨立 per-case 證據；`R3-F16/F18/F20/F22/F26/F28` 共用 `generator-parity.json` 的同一份 receipt。
4. `scripts/verify_ambp.py:967-970` 只檢查 closure fields 非空、input/output digest 是 64 hex、refs 存在且以 `evidence/loop/r5/` 開頭；**不檢查 `evidence_sha256`、不重算 input/output digest、不執行 closure.command**。P2 把 3 份 receipt 的 evidence hashes/digests 全清零，仍 1986/1986 PASS。
5. `AMBP/acceptance/receipt-contract.tsv:7` 定義 `R5_EVIDENCE` 必要欄位：`evidence_id,case_id,revision,producer,run_id,command,started_at,finished_at,input_digest,output_digest,sha256,status,claim_boundary`。實際 `AMBP/r5/evidence-index.tsv:1` 表頭為 `evidence_id,case_id,requirement_ids,kind,path,sha256,bytes,status,producer,run_id,command,input_digest,output_digest,repo_revision,observed_summary`，缺 `revision,started_at,finished_at,claim_boundary`；`verify_ambp.py:995-1000` 只檢查 contract TSV 非空，不把該 contract 套到 index/receipts。
6. Evidence index 的命令不可重現／不存在：
   - `AMBP/r5/evidence-index.tsv:2` 命令 `python -B scripts/build_r5_evidence.py`，但 repo 無 `scripts/build_r5_evidence.py`
   - `:10` 命令 `python -B scripts/build_r5_governance.py`，但 repo 無此 script
   - `:22` 命令只寫 `python -B freeze script`（無實際腳本或 argv）
   - 全 repo scripts 無任何程式產生 `AMBP/r5/evidence-index.tsv`（`Select-String evidence-index.tsv|R5-EV-` 無命中）
7. `input_digest` 語意不實：4 列（`:5,9,24,25`）`input_digest == output_digest`；5 列 release API rows（`:26-30`）`input_digest` 為空；其餘多為同一輸出檔的 raw CRLF hash（例如 `:2` 的 input 是 PG 檔 CRLF raw hash、output 是 canonical LF hash）。這些是同一 artifact 的兩種序列化 hash，不是 distinct upstream input digest；4 列（`:11,13,14,18`）才是其他值但無輸入檔可追溯。

### 影響

- 28 個 `R3-Fxx` `CLOSED_LOCAL` 與 `PASS_LOCAL` 不是由 referenced evidence 的語意或 verifier 結果導出，而是靜態 mapping 的產物；`HG14`／`REQ-APGGE-037/054` 的 exact SHA/run/input、missing/stale/forged/shared summary rejection 不成立。
- `evidence-index.tsv` 是 hand-authored／無 reproducible builder 的 artifact，與其 requirement 的「每筆 command + input_digest + run」不一致。

### 最小修補

1. 建立可重現的 checked-in `build_r5_evidence.py`（或真正指定的 builder），由 raw outputs deterministic 生成 index；不得引用不存在 script／模糊 command。
2. Evidence index 按 `receipt-contract.tsv:7` 補齊 `revision,started_at,finished_at,claim_boundary`，並讓 verifier schema-validate 每一列與實際 file canonical digest/bytes。
3. `input_digest` 改成真正的上游輸入（source/config/command/input manifest digest），與 `output_digest` 分開；禁止用同一 output 的 raw/canonical hash 充數。
4. Closure builder 必須執行每個 obligation 對應 verifier 或讀取其個別 run receipt（含 exit code、raw output digest、case-specific tests），不得硬編碼 PASS；verifier 要檢查 receipt 的 evidence hash/digest/command run id 並於任何 mismatch 時 FAIL_CLOSED。
5. 在 destructive mutations 中加入：改 index hash/bytes/command/input_digest、改 closure `evidence_sha256`、改 `output_digest`、刪除 referenced file、共用 evidence 替代 unique case 等，全部應被拒。

---

## A3-06 — Mutation 86/7 的實際數量和空洞（MEDIUM-HIGH）

### 實測／靜態證據

1. 以 HEAD 的 `scripts/test_mutations.py` import `mutations()`：**85 項**，IDs `M01..M40, M42..M86`，**缺 M41**；`evidence/loop/r5/destructive-gap-tests.json` 的 `total_mutations` 也確實是 85、`85/85 rejected`（與 `AGENTS.md` / SELF-CHECK 的 85 一致；與本次任務文字所稱「86 項」不一致，需更正指標或補上 M41，不要同時宣稱 86）。
2. 以 HEAD 的 `scripts/test_product_mutations.py`：**7 項** P01–P07；`evidence/loop/r5/product-mutations.json` 是 7/7。pipeline 本身有真實執行：`test_mutations.py:534-581` 先做 isolated positive baseline，再對每個 mutation 用 temp copy + 要求 exit != 0、verdict FAIL_CLOSED、expected reason substring；`test_product_mutations.py:116-162` 也是 temp project + vitest；不是完全假跑。但覆蓋範圍偏窄。
3. 結構 mutation 多為直接翻 verifier 會讀的 JSON boolean：
   - `test_mutations.py:395-410`：M74 改 `benchmark-a.teleport_used`，M75 改 `benchmark-c.sealed`，M76 改 GPU renderer 字串，M77 改 `visual-oracle.passed`，M78 改 freeze status，M82 改 closure verdict。
   - 這些 mutation 不碰 raw capture bytes、不產生 invalid PNG、不改 pixel metrics、不 forge `stdout_sha256`、不改 evidence-index、不改 closure `evidence_sha256`、不刪 raw captures，也不驗 git freeze ancestry。
4. Product mutation 7 項的 targets 僅：
   - `src/games/breakwater/state.ts`（P01/P04）
   - `src/games/windforge/state.ts`（P02）
   - `src/engine/recipes.ts`（P03）
   - `src/games/holdout/state.ts`（P05）
   - `src/engine/pg-runtime.ts`（P06）
   - `src/games/sealed/state.ts`（P07）
   沒有涵蓋 GLB asset loader（`src/engine/assets.ts`）、渲染世界/WebGL capture、HUD/UI、音訊（baseline HEAD 尚未有 P08；併發 lane 正新增 P08）、benchmark harness、sealed custody/freeze 流程；都是 unit test，沒有 browser／GPU／E2E 層。
5. 對照 A3-03 的 P1–P4：四種真實 tamper 全部逃過 85/85 的 structural suite；所以「85/85 rejected」不能作為完整 destructive gap closure。

### 最小修補

1. 將 P1–P4 及 `evidence-index`／closure hash／benchmark raw stdout／invalid PNG／golden 重用等加入 `test_mutations.py`，並確保 mutation 是改 raw artifact／可執行流程，不只是改 verifier 已讀的欄位。
2. Structural mutation count 明確固定為 86 或 85，不留跳號 M41；在 evidence 寫入實際 `len(mutations())` 與 ID exact set，防止數字漂移。
3. Product mutations 擴至 rendering/asset load/audio/UI persistence/B/M/C harness 與 freezes；加入 E2E / browser-level 與 GPU profile tamper 測試。
4. 對每個 mutation 驗「突變目標檔案真的變了且 positive control 仍過」，避免只比對 error string 或編譯錯誤造成的假 reject。

---

## A3-07 — R5 殘留候選／未實作／HOLD 狀態檢查（MEDIUM）

### 結論分層

- **R5-specific closure/current truth 檔本身**：`evidence/loop/r5/closure/*` 28/28 都是 `CLOSED_LOCAL` / `PASS_LOCAL`；`AMBP/r5/SELF-CHECK-REPORT.md`、`AMBP/r5/ACCEPTANCE-REPORT.md` 宣告 57 requirements / 207 cases / 28 closure 全 PASS_LOCAL；`AMBP/acceptance/optional-external.tsv:2-7` 六項為 `OPTIONAL_NONBLOCKING` + `NOT_CLAIMED`，未見 active R5 closure 的 NOT_RUN／PLANNED／HOLD/CANDIDATE。
- **但 current canonical tables 仍有殘留／衝突**：
  1. `AMBP/acceptance/toolchain-coverage.tsv:51` WORK-01 寫 `formal FSAR/Mission remain HOLD`、`degrade to explicit HOLD only`；與 `optional-external.tsv:3` 的 `OPT-02 J5/host signature OPTIONAL_NONBLOCKING/NOT_CLAIMED` 及 AGENTS「never HOLD」邊界衝突。
  2. `AMBP/acceptance/toolchain-coverage.tsv:61` EXTRA-10 寫 `no Godot profile; Benchmark B remains HOLD`；但 R5 self-check／`benchmark-b.json` 宣稱 Benchmark B 已 PASS_LOCAL／10 checks，且 GAME-01 row 為 `CONSUMED_LOCAL`。同一 current canonical 表內互相矛盾。
  3. `toolchain-coverage.tsv:43,44,48,61` 仍有 `REFERENCE_ONLY_NOT_TRIGGERED`、`候選` 狀態；`AMBP/MASTER-BLUEPRINT.md:52,97,164,169` 保留 Greenware/DeepSeek 候選、deferred 用語；`:344-358` 仍有 `HOLD/BLOCKED` 邊界段（部分屬 R4 歷史敘述，`:303+` 標示 R4，但仍在 current canonical master）。
  4. `AMBP/acceptance/legacy-q-routing.tsv` 多列仍為 `NOT_RUN`（歷史 routing 表）；若作為 archived historical projection 保留，必須在 current truth 與 verifier 中明確排除，不可與 R5 PASS_LOCAL tables 混用。

### 最小修補

1. 將 reference-only／legacy historical rows 移到 `AMBP/r4/` 或標註 `ARCHIVED_NON_NORMATIVE`，不要留在 current `AMBP/acceptance/toolchain-coverage.tsv` 造成 HOLD/REFERENCE 衝突。
2. 將 toolchain-coverage WORK-01 的 FSAR/Mission 邊界改成 `OPTIONAL_NONBLOCKING` / `NOT_CLAIMED`（或明確區分 formal local controller vs optional external），移除 EXTRA-10 的 `Benchmark B remains HOLD`。
3. 在 current R5 tables 加 exact-set verifier：禁止 active rows 出現 `CANDIDATE|HOLD|NOT_RUN|PLANNED|DEFERRED|PARTIAL|REFERENCE_ONLY_NOT_TRIGGERED`（allowlist 僅限歷史 archive 或不參與 current truth 的欄位），並讀回修正 R5 self-check／acceptance report。

---

## 重現命令

以下命令皆唯讀或只在 `$env:TEMP` 隔離副本執行，不會改 canonical。假設 repo 路徑為 `C:\Projects\Agent_Workspace\APGGE_Workspace`。

### 1. Freeze ancestry 與同 commit 證據

```powershell
$r='C:\Projects\Agent_Workspace\APGGE_Workspace'
git -C $r show 772c77b:evidence/oracle-freeze.json
git -C $r log --format='%h %aI %s' -- evidence/oracle-freeze.json docs/R5-ART-TARGET.md
git -C $r show --name-status --format='%h %aI %s' 6715e14 -- docs/R5-ART-TARGET.md evidence/oracle-freeze.json scripts/build_visual_oracle.py src/games/sealed benchmarks/sealed-holdout evidence/loop/r5/golden-art
```

### 2. Verifier 不讀 evidence-index、不驗 closure hash、只看欄位

```powershell
$r='C:\Projects\Agent_Workspace\APGGE_Workspace'
Select-String -LiteralPath "$r\scripts\verify_ambp.py" -Pattern 'evidence-index'
Select-String -LiteralPath "$r\scripts\verify_ambp.py" -Pattern 'evidence_sha256'
$lines=Get-Content -LiteralPath "$r\scripts\verify_ambp.py"
$lines[966..970]; $lines[994..1000]
```

### 3. HEAD canonical-LF hash 與 mutation 數量檢查

```powershell
@'
from pathlib import Path
import subprocess, hashlib, json, importlib.util
root=Path(r'C:\Projects\Agent_Workspace\APGGE_Workspace')
def canon(b):
    if b'\x00' in b[:4096]: return b
    try: b.decode('utf-8'); return b.replace(b'\r\n',b'\n')
    except UnicodeDecodeError: return b
def blob(rel):
    return subprocess.run(['git','-C',str(root),'cat-file','blob','HEAD:'+rel],capture_output=True).stdout
lines=subprocess.run(['git','-C',str(root),'show','HEAD:AMBP/r5/evidence-index.tsv'],capture_output=True).stdout.decode().splitlines()
h=lines[0].split('\t'); bad=[]
for i,row in enumerate(lines[1:],2):
    d=dict(zip(h,row.split('\t'))); x=canon(blob(d['path'])); hh=hashlib.sha256(x).hexdigest()
    if hh!=d['sha256'] or len(x)!=int(d['bytes']): bad.append((i,d['evidence_id']))
print('HEAD index canonical mismatches:',bad,'of',len(lines)-1)
spec=importlib.util.spec_from_file_location('tm',root/'scripts/test_mutations.py'); tm=importlib.util.module_from_spec(spec); spec.loader.exec_module(tm)
print('structural mutations:',len(tm.mutations()),'missing M41:', 'M41' not in [x[0] for x in tm.mutations()])
'@ | python -B -
```

### 4. 最小隔離 tamper probe（不寫原 repo）

```powershell
@'
from pathlib import Path
import tempfile, shutil, subprocess, sys, json, hashlib
SRC=Path(r'C:\Projects\Agent_Workspace\APGGE_Workspace')
IGN={'.git','node_modules','dist','deliverables','screenshots','__pycache__','.vite'}
def cp(dst): shutil.copytree(SRC,dst,ignore=lambda d,n:[x for x in n if x in IGN])
def verify(root,td):
    out=Path(td)/'verify.json'
    p=subprocess.run([sys.executable,'-B',str(root/'scripts/verify_ambp.py'),'--root',str(root),'--out',str(out)],capture_output=True,text=True)
    d=json.loads(out.read_text()) if out.is_file() else {}
    return p.returncode,d.get('verdict'),len(d.get('errors',[])),d.get('checks_passed'),d.get('checks_total')
with tempfile.TemporaryDirectory(prefix='a3-probe-') as td:
    t=Path(td); base=t/'base'; cp(base)
    print('BASELINE',verify(base,td))
    p1=t/'p1'; cp(p1)
    gp=p1/'evidence/loop/r5/gpu-profile.json'; prof=json.loads(gp.read_text())
    for s in prof['screenshots']:
        f=p1/s['path']; f.write_bytes(b'NOT_A_PNG_CANDIDATE_CONTROLLED_BYTES')
        s['bytes']=f.stat().st_size; s['sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
        s['visual']={'distinct_colors_12bit':999,'mean_luma':100.0,'std_luma':99.0,'edge_energy':99.0,'saturation_mean':0.5,'bright_fraction':0.5}
    gp.write_text(json.dumps(prof,ensure_ascii=False,indent=2)+'\n')
    po=subprocess.run([sys.executable,'-B',str(p1/'scripts/build_visual_oracle.py')],cwd=str(p1),capture_output=True,text=True)
    print('P1_ORACLE',po.returncode,po.stdout.strip(), 'invalid_golden=',(p1/'evidence/loop/r5/golden-art/02-breakwater.png').read_bytes()[:10])
    print('P1_VERIFY',verify(p1,td))
    p2=t/'p2'; cp(p2)
    x=p2/'evidence/loop/r5/closure/R3-F01.json'; d=json.loads(x.read_text())
    d['evidence_sha256']={k:'0'*64 for k in d['evidence_refs']}; d['input_digest']='0'*64; d['output_digest']='0'*64
    x.write_text(json.dumps(d,indent=2)+'\n'); print('P2_CLOSURE_ZERO',verify(p2,td))
    p3=t/'p3'; cp(p3)
    for f in (p3/'evidence/loop/r5/captures').glob('*.png'): f.unlink()
    print('P3_CAPTURES_DELETED',verify(p3,td))
    p4=t/'p4'; cp(p4)
    ba=p4/'evidence/loop/r5/benchmark-a.json'; d=json.loads(ba.read_text()); d['events']=[]; d['waypoints']=[{} for _ in range(10)]; d['key_events']=100; ba.write_text(json.dumps(d,indent=2)+'\n')
    bb=p4/'evidence/loop/r5/benchmark-b.json'; d=json.loads(bb.read_text()); d['checks']=[{'name':f'fake_{i}','passed':True,'detail':{}} for i in range(10)]; d['stdout_sha256']='0'*64; d['stdout_tail']=''; bb.write_text(json.dumps(d,indent=2)+'\n')
    print('P4_BENCH_FORGED',verify(p4,td))
'@ | python -B -
```

---

## 需外部獨立驗收的邊界（不可由本地 structural PASS 取代）

以下即使完成 A3-01–A3-07 的本地修補，仍不能由本 repo 內 verifier 自行宣稱：

1. **Oracle freeze 對抗性獨立性**：本地 commit/ancestry 可證明良好流程，但真正的 freeze-before-implementation 防賴帳需要外部不可變 anchor、external custodian、受保護 tag/CI log 或 host signature。
2. **Golden/Art 審美與語意品質**：colors/luma/edge proxy 無法證明 art direction、可讀性、角色/場景語意、blind paired review 或人類驗收；這需要外部／blind qualified reviewer 或獨立 calibrated judge。
3. **Hardware GPU 與效能**：`webgl.renderer` 是 candidate page 的自報字串，非硬體 attestation；正式效能/GPU claim 需要外部受控 runner、host signature 或獨立量測。
4. **Benchmark C sealed/unseen custody**：repo 內 key/SPEC 的 local simulation 不能充當 unseen external holdout；真正 Benchmark C 需外部 custodian 先 freeze、candidate 無 key/明文、外部 evaluator 跑 hidden package。
5. **AES FSAR／Mission acceptance、J5/host signature、external independent evaluation、OSS legal opinion、GitHub ruleset administration、store publication、online OSV**：依 `AGENTS.md`／`AMBP/acceptance/optional-external.tsv` 屬 `OPTIONAL_NONBLOCKING`；本報告不把它們當 blocker，也不把它們宣稱為 PASS，永不應提升為 local `PASS_LOCAL`。

**本 Lane A3 最終判定**：以目前 `5f90fdd` baseline，R5 的 acceptance/oracle/evidence chain 為 **FAIL_CLOSED_FOR_FORMAL_ACCEPTANCE**；需先修補 A3-01～A3-06 的本地結構漏洞，並由外部獨立驗收方重做 freeze/custody/visual/benchmark 見證，才可重新考慮任何正式／高保證 claim。本地 receipt 仍只能標示 `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`，`formal_qualification=false`、`host_authenticity_verified=false`、`can_accept_mission=false`。
