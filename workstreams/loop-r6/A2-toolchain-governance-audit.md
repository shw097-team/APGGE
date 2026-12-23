# R6 Lane A2 — 工具鏈／治理／CI／Rights／文件防降級審查

- Lane: `R6 / A2`（唯讀審查；唯一寫入本檔）
- Baseline: `HEAD = 5f90fdd`（`main`，v0.2.0 post-release closeout），除非另有註明；所有證據均為本機唯讀重算結果。
- 工作樹提醒：審查期間其他 R6 lane 正併行改檔（`git status` 顯示 `scripts/verify_claims.py`、`src/engine/audio.ts`、`src/engine/pg-*.ts`、`tests/unit/pg-runtime.test.ts`、`evidence/loop/r5/generator-parity.json` 等已修改，以及未追蹤 `evidence/loop/r6/`、`orchestration/loop-r6/`、`tests/unit/determinism.test.ts`）。R5 結論以 committed HEAD 為準；R6 併行污染只記於 §12。
- 本 lane 不修改 canonical、不讀取也不使用憑證檔。

## 0. 總判定

**判定：FAIL_CLOSED（不可把 R5 committed 狀態當成「全量落地且可正式驗收」）。**

`verify_ambp.py` 在 HEAD 樹上確實回 `STRUCTURAL_PASS_ONLY 1986/1986`，但該「綠」主要來自契約表自證 + 驗證器只檢查欄位非空/路徑字面。本 lane 找到 1 BLOCKER、6 HIGH、5 MEDIUM、2 LOW：

1. **HG10/HG15 仍寫原始「盲審／AES 正統 FSAR + Mission Gate」定義卻標 `PASS_LOCAL`**，同時 `optional-external.tsv` 把外部獨立評審、J5/宿主簽章降為 `OPTIONAL_NONBLOCKING`，但 repo 內沒有任何 FSAR/Mission Gate 收據、`raw/` 也不存在；`requirements.tsv:25`、`cases.tsv:25/73/154/189` 卻全是 `PASS_LOCAL`。
2. **207/207 個 acceptance case 的 `raw_requirement`（`raw/...`）在 repo 內全部不存在**；`verify_ambp.py:276-277` 只驗字串是否以 `raw` 開頭。
3. **REQ-APGGE-041 明文要求 secret scanning 必須覆蓋 history、.env、extensionless、negative fixtures**，但 `secret_scan.py:129` 自報 `history_scan_performed: False`，正式證據與 CI 都沒帶 `--deny-file`。
4. **TRC 帳本 ID 錯位**：`toolchain-coverage.tsv:40` 的 `QA-05` 是 FFmpeg（且標 `REFERENCE_ONLY_NOT_TRIGGERED`），但 `trc-ledger.tsv:17` 的 `QA-05` 變成 Chrome GPU capture；真被 probe/consume 的 FFmpeg（`toolchain-probes.json` `MEDIA-FFMPEG`）在 TRC 沒有列；Chrome 只有 `"path existence probe"`（`toolchain-probes.json:155`）。
5. **R5 的 AES/CKRS 收據是 R4 檔案原封複製**（SHA-256 完全相同）；`evidence/toolchain/aes-r12-loop-status.txt` 的 AES r12 loop audit 是 `FAIL_CLOSED`（FSOC anchor/subject digest mismatch），R5 沒揭露；Compiler 0.5.0/FDE 0.4.0 在 AES_Workspace 的 `plugin-dist` 只看到 0.4.0/0.2.0，且 APGGE 的 `pa-compiler-plugin.json` 同時寫 version 0.5.0 與 displayName `...-0.4.0`。
6. **CI 的 no-skip 聚合是真的**，但 committed manifest 只在生成步驟前驗一次；之後 `check_ambp_parity.py`、`package_apgge.py` 會重寫 tracked evidence/deliverables，結尾只是「產生新 manifest 再驗自己」，不抓工作樹偏離、不抓非決定性封裝。

### 發現總表

| ID | Severity | 主題 | 主要來源 |
|---|---|---|---|
| A2-01 | BLOCKER | optional-external 把必要 HG10/HG15 降格但仍宣稱 `PASS_LOCAL`（FSAR/Mission/盲審無收據） | `hard-gates.tsv:11,16`、`optional-external.tsv:2-7`、`requirements.tsv:25`、`cases.tsv:25,73,153-154,189`、`workflow-capabilities.tsv:12,14`、`evidence/loop/r5/closure/R3-F09.json` |
| A2-02 | HIGH | 207/207 `raw_requirement` 證據檔不存在；驗證器只驗字面前綴 | `AMBP/acceptance/cases.tsv`、`scripts/verify_ambp.py:259-277` |
| A2-03 | HIGH | Secret scan 未覆蓋 history、未跑正樣本 secret fixture、正式證據與 CI 未用 deny-file，但 REQ-041 標 `PASS_LOCAL` | `scripts/secret_scan.py:11-12,52-90,114-130`、`requirements.tsv:42`、`.github/workflows/validate.yml:33-39`、`evidence/loop/r5/secret-scan.json` |
| A2-04 | HIGH | TRC/覆蓋表 ID 錯位、FFmpeg 消費未入 TRC、Chrome probe 名不副實 | `toolchain-coverage.tsv:40`、`trc-ledger.tsv:9,14,17`、`toolchain-probes.json:45,90-121,132-160` |
| A2-05 | HIGH | AES r12/CKRS 0.6.0 綁定是 R4 複製品；AES loop audit `FAIL_CLOSED` 未揭露；Compiler 0.5.0/FDE 0.4.0 來源矛盾 | `evidence/loop/r5/aes-version.json`、`aes-doctor-ckrs06.json`、`evidence/toolchain/aes-r12-loop-status.txt`、`evidence/toolchain/pa-compiler-plugin.json`、`AES-PA-ASES/plugin-dist/.../plugin.json`、`AES-PA-ASES/src/pa_ases/__init__.py:12` |
| A2-06 | HIGH | 殘留 `HOLD` 與工具鏈狀態矛盾；WORK-01 仍 `REFERENCE_ONLY_NOT_TRIGGERED` 且文字寫 FSAR/Mission remain HOLD | `toolchain-coverage.tsv:51,61`、`README.md:7,107-117`、`AGENTS.md:13,34-37`、`HANDOFF.md:62-68` |
| A2-07 | MEDIUM | Rights exact-set 只做部分集合、SBOM 不與 lockfile 全量對帳、OSV/REUSE 名不副實、project version 停留 0.1.1 | `scripts/verify_rights.py:16-40`、`evidence/loop/r5/rights/osv.json:14-22`、`reuse.json:18-25`、`sbom.json:5-8`、`ASSET-MANIFEST.json:5` |
| A2-08 | MEDIUM | `validate_r4` 死碼；closure hash/digest 不驗；R5 orchestration/jit 不驗；`jit-routing.json` 2 個 INVOKED 路徑不存在 | `scripts/verify_ambp.py:616-807,970,1055-1064`、`orchestration/loop-r5/jit-routing.json:14-25` |
| A2-09 | MEDIUM | 文件 claim 漂移：SELF-CHECK secret-scan 495 vs 證據 544；HANDOFF「Compiler 5.0/FDE 4.0」；AGENTS npm 11.17.0 引用錯誤；claims lint 掃描面窄 | `AMBP/r5/SELF-CHECK-REPORT.md:28`、`HANDOFF.md:75`、`AGENTS.md:29,66`、`environment.json:8`、`scripts/verify_claims.py:31-55` |
| A2-10 | MEDIUM | CI 真驗 committed manifest（正面）但後續 step 改 tracked 檔且不再對帳；無 deny-file；遠端無 branch protection（外部） | `.github/workflows/validate.yml:9-10,22-37,52-56,71-82`、`scripts/check_ambp_parity.py:15,100`、`scripts/package_apgge.py:121-122,145` |
| A2-11 | LOW | `AMBP/sources.json` turns refs 目前可解析但無驗證；ATT-04/05 是孤兒附件；行號範圍不驗內容 | `AMBP/sources.json`、`scripts/verify_ambp.py:390-406`、`verify_claims.py:59-60`、`build_ambp_artifacts.py:668-682` |
| A2-12 | INFO | R6 併行工作樹污染（非 R5 缺陷）：目前 `verify_claims` FAIL、manifest verify FAIL；6 個 closure receipt 的 generator-parity evidence_sha256 已過期 | `git status`、`evidence/loop/r5/closure/R3-F16/18/20/22/26/28.json` |

---
## 1. A2-01（BLOCKER）HG10/HG15：必要 Hard Gate 被 optional-external 降格，但仍標 PASS_LOCAL

### 證據
- 原始定義仍要求真盲審與真 AES 驗收：
  - `AMBP/acceptance/hard-gates.tsv:11` HG10＝「locked target dimensions and Owner preference, blind paired review and calibrated threshold」。
  - `AMBP/acceptance/hard-gates.tsv:16` HG15＝「AES authentic full-scope FSAR/trusted runner registration and same-digest acceptance binding, owner authority and successful Mission Gate receipt」。
  - `AMBP/acceptance/r5-gate-reinforcement.tsv:11,16`：HG10「blind paired review required」；HG15「Authentic AES FSAR/Mission binding plus full final stage required; promotion is not acceptance」。
  - `AMBP/acceptance/workflow-capabilities.tsv:12,14`：WF-11 FSAR 需 Independent Reviewer 的 fresh receipt；WF-13 Mission Gate 明言「structural audit alone cannot accept」「authentic Mission receipt」。`owners-raci.tsv:6` 也要求 FSAR 不得自簽。
- 但狀態全 `PASS_LOCAL`：`hard-gates.tsv:2-16`（15/15）、`work-packages.tsv:26`（WP22）、`requirements.tsv:25`（REQ-APGGE-024）、`cases.tsv:25,73,154,189`（AC-REQ-024/AC-HG-15/AC-R3-F09/AC-R5-F09）、`r5-gate-reinforcement.tsv:16` 綁 HG15 含 `AC-R5-F09,AC-STAGE-FINAL`。
- `AMBP/acceptance/r5-obligations.tsv:10` `R3-F09`＝「Authentic AES FSAR/Mission/LKG acceptance absent」，`CLOSED_LOCAL`；closure `evidence/loop/r5/closure/R3-F09.json` 的 `evidence_refs` 只有 `oracle-freeze.json`、`visual-oracle.json`、`benchmark-c.json`──沒有 FSAR/Mission receipt、trusted runner、same-digest acceptance binding 或 LKG rollback 收據；title 仍寫 absent，verdict 卻 `PASS_LOCAL`（語義錯配）。
- Repo 無任何 FSAR/Mission Gate 收據：`git grep -n -I -E 'FSAR|Mission Gate|Mission receipt' -- evidence AMBP/acceptance AMBP/r5` 只中表格/邊界聲明與 `docs/IMPLEMENTATION-REPORT.md:80`「no AES FSAR/Mission Gate receipt」。
- `AMBP/acceptance/optional-external.tsv:2-3` 把 OPT-01 外部獨立評審/第三方稽核、OPT-02 J5/host signature/host attestation 列為 `OPTIONAL_NONBLOCKING`/`NOT_CLAIMED`。`OWNER-AUTHORIZATION-2026-12-23-AMBP-R5.md:9` 與 `sources.json` U-07 只授權把外部獨立評測、J5/宿主簽章、法律意見、ruleset 管理、上架、online OSV 列 optional；**沒有**改寫 HG10/HG15/REQ-024/WF-11/WF-13 的通過定義。
- 原始報告把這兩件事列 P0 阻斷：`source/AUDIO/APGGE × AES 全量施工審查與正式驗收報告.md:239,244`（HG10 NOT_VERIFIED、HG15 FAIL）、`:336,341`（P0 盲審、FSAR/Mission/LKG）、`:322`（Compiler 0.5.0 vs pa-ases 0.1.0、refs 空值）；`source/AUDIO/APGGE × AES 全域工程落地鑑定報告.md:426,431`（HG10 NOT_VERIFIED、HG15 FAIL）、`:425,494,499,520,525`（缺 FSAR/Trust Binding/Mission Gate、P0-5 盲審校準、P0-10 FSAR+Mission+LKG）。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
Select-String -Path AMBP\acceptance\hard-gates.tsv -Pattern 'HG10|HG15'
Get-Content AMBP\acceptance\optional-external.tsv
Get-Content evidence\loop\r5\closure\R3-F09.json
git grep -n -I -E 'FSAR|Mission Gate|Mission receipt' -- evidence AMBP/acceptance
```

### 最小修補（Main／Owner）
1. **先 Owner 裁決再一致性重寫**：若維持外部評測/J5 optional，必須同步改寫 `hard-gates.tsv` HG10/HG15、`requirements.tsv` REQ-024/REQ-050/REQ-057、`r5-gate-reinforcement.tsv`、`workflow-capabilities.tsv` WF-11/WF-13、`docs/R5-ART-TARGET.md`/`oracle-freeze.json` 的門檻為「本地可驗 local gate」並明確非正式 FSAR/Mission acceptance；否則 HG10/HG15 不得 `PASS_LOCAL`。
2. `R3-F09` closure 改綁真正存在的 `evidence/toolchain/aes-r12-*` 與 local LKG/rollback 測試，或改標題 local-scope 並保持 `can_accept_mission=false`；不得用 oracle-freeze/visual-oracle/benchmark-c 假綁 FSAR/Mission。
3. `verify_ambp.py` 加語義檢查：`optional-external.tsv` 有 `NOT_CLAIMED` 的 FSAR/J5/獨立評審時，capability 表不得同時把需要該外部項的 HG10/HG15 標 `PASS_LOCAL`；`verify_claims.py` 掃 hard-gates/r5-gate-reinforcement/workflow-capabilities 衝突詞。

### Owner／外部邊界
- Owner：可宣佈 optional（已有 OWNER-AUTHORIZATION），但必須同時授權改寫通過定義並保留 `formal_qualification=false`、`can_accept_mission=false`；Owner 授權不能直接證明外部項目 PASS。
- 外部（不可由 repo 假裝）：真正 AES FSAR/trusted runner/Mission Gate 收據、J5/host attestation、第三方盲審與校準，只能誠實標 NOT_CLAIMED/OPTIONAL 或由外部權威實際簽發。

---

## 2. A2-02（HIGH）207/207 個 `raw_requirement` 證據路徑不存在，驗證器只驗前綴

### 證據
- `AMBP/acceptance/cases.tsv:1-208` 207 列全部有 `raw_requirement`，如 `AC-REQ-001`→`raw/AC-REQ-001.json`、`AC-HG-10`→`raw/hg10/case.json`、`AC-HG-15`→`raw/hg15/case.json`、`AC-R5-F09`→`raw/r5/F09.json`、`AC-STAGE-FINAL`→`raw/stage/final.json`。
- `git ls-files` 無任何 `raw/` 檔，repo 根無 `raw/`；`build_ambp_artifacts.py:299-424` 只是產生字串，從未建檔。
- `scripts/verify_ambp.py:276-277` 只檢查 `raw_safe`（相對、無 `..`、第一段 `raw`），不檢查檔案存在/內容/schema/digest；`259-261` 只看去重與 state。
- 因此 207 exact cases PASS_LOCAL 在 repo 內沒有 exact raw 證據可審；`AGENTS.md:36` 宣稱 verifier-checked evidence 不成立。

### 重現命令
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
python -B -c "import csv,pathlib; rows=list(csv.DictReader(open('AMBP/acceptance/cases.tsv',encoding='utf-8',newline=''),delimiter='\t')); print(len(rows), sum(not pathlib.Path(r['raw_requirement']).exists() for r in rows))"
git ls-files | Select-String '^raw/'
```

### 最小修補（Main）
1. 由生成器/測試真正產出 `raw/<case>.json` 並納 repo/manifest，或把 `raw_requirement` 改指實際存在的 exact evidence path。
2. `verify_ambp.py` 每 case 增加 `(root/raw).is_file()`、JSON parse、必要欄位（observed/expected/producer/run_id/input_digest/artifact digest）與 state 綁定，找不到 fail-closed。
3. `test_mutations.py` 加 mutation：刪 raw、改 state、改 raw 內容，必須 fail closed。

### Owner／外部邊界
Main canonical；Owner 僅確認 raw evidence 是否允許以既有 evidence/loop/r5 彙整檔重投影（允許則同步改契約語義，不可留空洞路徑）。

---

## 3. A2-03（HIGH）Secret scanner：缺 history、缺 positive fixture、正式證據與 CI 未使用 deny-file

### 證據
- `AMBP/acceptance/requirements.tsv:42` REQ-APGGE-041 原文：`secret scanning must reject missing deny-file input, cover .env, extensionless, history and high-signal secret patterns, record coverage metadata and pass negative fixtures.` state=`PASS_LOCAL`。
- `scripts/secret_scan.py`：`:11,:95` 排除 `.git`，完全不掃 history；`:129` 自報 `history_scan_performed: False`。`:12,:102-104` >5MB skip（`.zip` deliverables 等 binary 不掃）；`:30-45` 只掃 text suffix/特定檔名/無 null 檔，binary 不在 coverage。`:52` `--deny-file` optional；`:56-90` 缺檔/太短 exit 2 `DENY_FILE_UNAVAILABLE`；`:114-115` 有 exact content 比對，但需 caller 給 deny-file。`:13-22` token rules 無 high-entropy（可爭議，但 history 是明列 MUST）。
- `evidence/loop/r5/secret-scan.json`：`verdict=CLEAN`、`scanned_text_files=544`、`coverage.deny_file_requested=false`、`deny_file_used=false`、`history_scan_performed=false`。
- 唯一 negative fixture `evidence/loop/r5/secret-scan-missing-deny.json`（缺檔 exit 2）；無 fake secret 於 .env/extensionless/history 的正樣本測試；`test_mutations.py` 無 secret mutation。
- CI `.github/workflows/validate.yml:33-37` 跑 secret_scan 無 `--deny-file`；`AGENTS.md:61`、`README.md:80`、`HANDOFF.md:54` 標準指令也沒帶。
- `R3-F27` closure（`evidence/loop/r5/closure/R3-F27.json`）以 `secret-scan.json` + `secret-scan-missing-deny.json` 關閉，等於用「沒掃 history」的證據關閉「補 history」的義務。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
python -B scripts\secret_scan.py --root .
Get-Content evidence\loop\r5\secret-scan.json
Get-Content evidence\loop\r5\secret-scan-missing-deny.json
Select-String -Path .github\workflows\validate.yml -Pattern 'secret_scan'
Select-String -Path scripts\secret_scan.py -Pattern 'history_scan_performed|deny-file|MAX_BYTES'
```

### 最小修補（Main）
1. `secret_scan.py` 增加 `--history`（或 default-on）：用 `git rev-list --objects --all`/`git log -p --all`/`git grep` 掃歷史 commit（含刪除檔案），coverage 記 `history_commits_scanned`/`history_findings`。
2. CI 與標準 gate 提供 deny-file（由 CI secret/env 寫臨時檔，禁進 repo/argv/log），加 `--deny-file <missing>` 與 `<fake>` negative fixture；加 .env/extensionless/history 三類 fake secret mutation，必須 HOLD。
3. 修正前 `REQ-APGGE-041` 與 `R3-F27` 不得維持 `PASS_LOCAL`/`CLOSED_LOCAL`（或 Owner 明確把 history 改 optional 並同步文字）。

### Owner／外部邊界
Main scanner/history/fixture；Owner 決定 history 是否仍 MUST。無需外部服務。

---
## 4. A2-04（HIGH）TRC 帳本與工具覆蓋表：ID 錯位、FFmpeg 消費消失、Chrome probe 名不副實

### 證據
- `AMBP/acceptance/toolchain-coverage.tsv:40`：`QA-05`＝FFmpeg，category `media-evidence`，disposition `ADOPT`，state `REFERENCE_ONLY_NOT_TRIGGERED`。
- `AMBP/acceptance/trc-ledger.tsv:17`：`QA-05`＝「Chrome hardware ANGLE/D3D11 GPU capture」，`consume_mode=LOCAL_EXTERNAL`，`claim_state=CONSUMED_LOCAL_TARGET_GPU`，`probe_command=run_r5_capture.mjs`，evidence=`evidence/loop/r5/gpu-profile.json`。同一 ID 指兩個工具。
- 真 FFmpeg 消費在 `evidence/loop/r5/toolchain-probes.json:90-121`（`MEDIA-FFMPEG`：`probe.argv` 真 `ffmpeg -version`、stdout_sha256、`consume.argv` 真執行、`consume_exit=0`、artifact `gameplay-captures-reel.mp4` sha256），但 TRC 無 FFmpeg row；README/AGENTS/CLOSEOUT 都把 FFmpeg 8.1 列已用（`README.md:64`、`AGENTS.md:29`）。→「已消費但覆蓋表說未觸發、TRC 查無工具」。
- Chrome：`toolchain-probes.json:152-160` `QA-CHROME` 無 `probe` 物件（無 argv/exit/stdout_sha256），`probe_command="path existence probe"`、`version="installed local Chrome"`；不是版本/能力 probe。`gpu-profile.json`/`e2e-swiftshader.txt` 有真報告，但 TRC row 沒 bind 版本 probe。
- 其他 probe 名實不符：`trc-ledger.tsv:9` WEB-02 TypeScript 7.1.2 `probe_command=tsc --noEmit`、evidence=`unit.txt`（Vitest 輸出，無 tsc 版本/exit；`build.txt` 只顯示 npm script `tsc --noEmit && vite build`）；`trc-ledger.tsv:14` AUDIO-01 evidence=`unit.txt;e2e-swiftshader.txt`（`unit.txt` 無 audio 測試；`e2e-swiftshader.txt` 只 summary；`tests/qa/e2e.mjs:175-188` 只驗 mute 按鈕 aria-pressed/toast，不是音訊輸出/同步）；`trc-ledger.tsv:2,3,4` CTL-02/03/05 `probe_exit` 都是字面 `"0"`；`verify_ambp.py:1007-1012` 只驗欄位非空、evidence 檔存在與指定 adapter claim_state，不重跑 probe、不驗 argv/stdout hash/版本。
- 反向：`toolchain-coverage.tsv` 41/63 列 `REFERENCE/REFERENCE_ONLY_NOT_TRIGGERED`，含 `WORK-01`（AES 全棧能力實際消費）與 `EXTRA-10`；`EXTRA-10` rollback 寫「Benchmark B remains HOLD」（`:61`），`WORK-01` evidence 寫「formal FSAR/Mission remain HOLD」（`:51`）——與 R5 宣稱 Benchmark B 完成、FSAR/Mission optional 矛盾（見 A2-06）。
- `toolchain-probes.json:45,121` 的 `version` 不是真版本字串（Blender=`"d branch: blender-v5.3-release"`、FFmpeg=`"0r --enable-libfreetype..."` 長串），是 stdout_tail 切片；`all_required_consumed=true` 的 required 清單 repo 未定義，無法審。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
Select-String -Path AMBP\acceptance\toolchain-coverage.tsv -Pattern '^QA-05\t|^WORK-01\t|^EXTRA-10\t'
Select-String -Path AMBP\acceptance\trc-ledger.tsv -Pattern '^QA-05\t|^WEB-02\t|^AUDIO-01\t'
python -B -c "import json;d=json.load(open('evidence/loop/r5/toolchain-probes.json',encoding='utf-8'));print([(e['id'],e.get('probe_command'),list(e.keys())) for e in d['entries']])"
```

### 最小修補（Main）
1. `QA-05` 保留給 FFmpeg，coverage 改 `CONSUMED_LOCAL` + evidence `toolchain-probes.json#MEDIA-FFMPEG`；Chrome GPU capture 另建 ID（如 `QA-09`，或併入 QA-02/QA-04 並改 ID），TRC 同步。
2. Chrome probe 補真 argv（`chrome.exe --version` 或 UA/GPU 讀回）+ exit/stdout hash；Blender/FFmpeg version 改真正解析第一行版本。
3. `verify_ambp.py:1006-1012` cross-check：TRC tool_id 必在 coverage；version 與 coverage name 一致；宣稱 `CONSUMED_LOCAL` 的 row 必有 probe argv/exit/digest；WEB-02/AUDIO-01 evidence 要含對應 probe/測試輸出。
4. `toolchain-coverage.tsv` 對 41 列加 `applicable` 或改精確狀態；至少 WORK-01 改 R5 實際狀態並清掉兩個 HOLD 文字。

### Owner／外部邊界
Main 表/驗證器；本機重新 probe 可完成；Chrome GPU capture 若視為外部硬體 profile，Owner 需確認 local/external。

---

## 5. A2-05（HIGH）AES 0.11.0/r12 + CKRS 0.6.0 實際綁定：R4 複製品、AES loop FAIL 未揭露、Compiler/FDE 版本矛盾

### 已確認為真（正面）
- `AES_Workspace\AES\plugin-dist\aes\plugin.json`：`version=0.11.0`；`.codex-plugin/plugin.json` 同；`AES\core\toolchains\r12-toolchain.json`：`version=0.11.0, ambp_revision=2026.12.22-r12, errors=[]`；AES bundle digest `532f425b870fd474fb3af29e3d22c66d1c5b4f029209f5f7bd2b59555366dc9c` 與 `evidence/loop/r5/aes-doctor-ckrs06.json` 的 `ambp_bundle.bundle_digest` 相符。
- `AES-CKRS\VERSION.json`：`plugin_version=0.6.0`；`AES-CKRS\plugin-dist\ckrs\plugin.json`：`version=0.6.0`；`AES-CKRS\releases\ckrs-0.6.0-package-manifest.json`：`plugin_tree_sha256=6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`，與 `aes-doctor-ckrs06.json` expected/observed tree 一致；`evidence/toolchain/ckrs-version.json` 0.7.0 tree `5419ce...` 與 `ckrs-drift-0.7.0.json` drift tree 一致。→ CKRS 0.6.0 選定/0.7.0 隔離 hash 綁定是真的。
- 可執行 compiler：`AES-PA-ASES\src\pa_ases\__init__.py:12 __version__="0.1.0"`、`pyproject.toml:7 version="0.1.0"`、`evidence/toolchain/pa-ases-runtime-version.txt`=`pa-ases 0.1.0`。→ pa-ases 0.1.0 executable 與文件一致，未冒充 0.5.0 executable。

### 缺陷與證據
1. **R5 AES/CKRS 證據原封複製 R4**：`evidence/loop/r5/aes-version.json` SHA256 `9db45ae1...` 與 `r4/aes-version.json` 完全相同；`r5/aes-doctor-ckrs06.json` SHA256 `cd3d03c2...` 與 `r4/aes-doctor-ckrs06.json` 完全相同。兩檔無 `captured_at`/command/argv/cwd/run_id；TRC CTL-02/CTL-05（`trc-ledger.tsv:2,4`）宣稱 probe_command 但 R5 無新執行收據；`r5/ckrs-drift-0.7.0.json` 也是手寫彙整（無 raw stdout/exit）。
2. **AES r12 loop audit FAIL_CLOSED 未揭露**：`evidence/toolchain/aes-r12-loop-status.txt`：`ok=false, status=FAIL_CLOSED, kind=AES_LOOP_AUDIT_RECEIPT, checks={dop:true,rcc:true,trc:true,jit:true,edl:true,fsoc:false}, errors=[FSOC:ANCHOR:ANCHOR_CANDIDATE_MISMATCH, FSOC:ANCHOR:ANCHOR_RAW_SET_MISMATCH, FSOC:SUBJECT_TREE_DIGEST_MISMATCH]`。`git grep -n -I -E 'aes-r12-loop-status|FAIL_CLOSED|ANCHOR_CANDIDATE|FSOC' -- evidence/loop/r5 orchestration/loop-r5 AMBP/r5 docs README.md AGENTS.md` 無命中；`orchestration/loop-r5/RESULTS.md` 卻稱 AES 0.11.0/r12 doctor readback 與 AES 全棧 LOOP。可爭辯 loop audit 非必要，但必須明示 FAIL 與原因。
3. **Compiler 0.5.0/FDE 0.4.0 自相矛盾**：`evidence/toolchain/pa-compiler-plugin.json` `"version":"0.5.0"` 但 `extensions.openai.interface.displayName="PA-ASES Blueprint Compiler-0.4.0"`；`AES_Workspace\AES-PA-ASES\plugin-dist\pa-ases-blueprint-compiler\plugin.json:4` `"version":"0.4.0"`，`pa-ases-fde-stack\plugin.json` `"version":"0.2.0"`；AES_Workspace 非 evidence 樹 grep 不到 0.5.0 plugin manifest；`packages\blueprint-compiler\manifest.json` 只有 package_digest 無 version。→ 在授權 workspace 內，「Compiler 0.5.0 skill contract / FDE 0.4.0 skill contract」只能由 APGGE 自己一份 JSON 宣稱，且 displayName 與 AES plugin-dist 都是 0.4.0/0.2.0，無 0.5.0 樹 hash/skill 檔 hash。`README.md:64` 把整 list 證據指向 `evidence/loop/r5/toolchain-probes.json`，但該檔只有 Blender/Godot/FFmpeg/OSV/Chrome 五個 entries，無 AES/CKRS/Compiler/FDE。
4. **文件錯字**：`HANDOFF.md:75`「Compiler 5.0 skill contract … FDE 4.0 skill contract」vs `AGENTS.md:27-28` 0.5.0/0.4.0；`verify_claims.py` 不抓。
5. `toolchain-coverage.tsv:3-6` 的 CTL-02/03/04/05 qualification_evidence 仍指 `evidence/loop/r4/*`；CTL-04 FDE state `SPEC_AUTHORITATIVE`、evidence 只寫「plugin manifest/skill contract only; no tree hash or execution receipt」，與 README/AGENTS 宣称的 FDE 0.4.0 contract 無法互驗。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
Get-FileHash evidence\loop\r4\aes-version.json,evidence\loop\r5\aes-version.json,evidence\loop\r4\aes-doctor-ckrs06.json,evidence\loop\r5\aes-doctor-ckrs06.json -Algorithm SHA256
Get-Content evidence\toolchain\aes-r12-loop-status.txt
Get-Content evidence\toolchain\pa-compiler-plugin.json
Get-Content C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\plugin-dist\pa-ases-blueprint-compiler\plugin.json | Select-String '"version"'
```

### 最小修補（Main）
1. R5 重跑 AES version/doctor（explicit `--ckrs-root 0.6.0`）與 CKRS 0.6.0/0.7.0 version probe，寫新收據含 `captured_at`、argv、cwd、exit、stdout/stderr sha256；`aes-r12-loop-status.txt` FAIL 要麼重跑到 PASS，要麼在 r5 收據與 RESULTS/SELF-CHECK 明列未通過 local check。
2. 修 `pa-compiler-plugin.json` displayName/version，並提供可重算 0.5.0 skill tree hash（或 downgrade 文件為實際 0.4.0/0.2.0 對齊 AES plugin-dist）；新 evidence 要 actual probe AES/CKRS/Compiler/FDE，不能只指沒有這些 entry 的 probes 檔。
3. 修 `HANDOFF.md:75`；`verify_claims.py` 加版本一致性檢查。

### Owner／外部邊界
Owner/AES 權威：CKRS 0.6.0 vs 0.7.0 default profile pin 對齊（R3-F19；`toolchain-coverage.tsv:6` anti_degrade 自己寫「WP00/AES authority 正式 Mission 前須解 drift」）。外部：真 AES Mission/FSAR 收據。Main：重跑 probes、修表、文件。

---

## 6. A2-06（HIGH）殘留 `HOLD`／狀態矛盾（工具鏈表），「無 HOLD」宣稱不成立

### 證據
- `AMBP/acceptance/toolchain-coverage.tsv:51`（WORK-01）evidence 仍寫 `orchestration/loop-r2/* + AMBP/r2/*; formal FSAR/Mission remain HOLD`；state=`REFERENCE_ONLY_NOT_TRIGGERED`、disposition=`REFERENCE`。workflow 名稱含 OpenSpec+OIRP+...+FSAR+LKG+Mission Gate，role「AES 全棧能力實際消費」。
- `toolchain-coverage.tsv:61`（EXTRA-10 Godot GUT）rollback 寫 `no Godot profile; Benchmark B remains HOLD`。
- `README.md:7,62-64,107-117`、`AGENTS.md:13,34-35`、`HANDOFF.md:62-68`、`CLOSEOUT.md:54-60` 宣稱 no core gap、no HOLD、Benchmark B implemented、AES full-stack consumed；`orchestration/loop-r5/RESULTS.md` 列「no core candidate/PLANNED/unimplemented/HOLD」。
- `verify_claims.py:31-33` 的 `FORBIDDEN_STATES` 只查 toolchain-coverage 的 `state`/`disposition` 欄，不掃 evidence/rollback/anti_degrade 文字；`verify_ambp.py:340-347` 只看 state/disposition 與非空。→ current R5 canonical 表有兩個字面 `HOLD` 殘留（Benchmark B、FSAR/Mission），WORK-01「AES 全棧實際消費」卻 REFERENCE，與 `AGENTS.md:37`「Named/Selected 不是 Consumed」矛盾。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
Select-String -Path AMBP\acceptance\toolchain-coverage.tsv -Pattern 'HOLD|REFERENCE_ONLY_NOT_TRIGGERED'
python -B scripts\verify_claims.py
```

### 最小修補（Main）
1. 改寫 `toolchain-coverage.tsv:51,61` HOLD 文字為 R5 真實狀態（Benchmark B `CONSUMED_LOCAL`；FSAR/Mission 依 A2-01 裁決改 local scope 狀態，不再叫 HOLD 也不叫 PASS）。
2. `WORK-01` 拆成可驗列綁 R5 收據，不讓「AES 全棧能力實際消費」在 coverage 是 REFERENCE。
3. `verify_claims.py` 擴大掃描 toolchain-coverage 全欄、hard-gates、workflow-capabilities、AMBP/MASTER-BLUEPRINT、AMBP/r5/*.md、docs/*.md 的 forbidden states/claims，加 HOLD 殘留 mutation。

### Owner／外部邊界
Main canonical 表修正；FSAR/Mission 對應 A2-01 Owner 裁決。

---
## 7. A2-07（MEDIUM）Rights：exact-set 只做部分、SBOM 不與 lockfile 全量對帳、OSV/REUSE 名不副實、版本過期

### 證據
- `scripts/verify_rights.py:24-32` 「Exact asset set」只列 `assets/generated/*.glb` 並比對 `ASSET-MANIFEST.json.generated_glb_assets`：目前 disk 13 / public 13 / manifest 13、無 extra、無重複、sha256 一致（**此子集是真的 exact**）。
- 同腳本缺口：
  - `:16-18` 只看 package.json 直接 deps 是否在 SBOM `packages[].name`，不把 `package-lock.json` 全量 set 與 SBOM 對帳（實測兩邊 95 names 集合相同＝腳本漏檢非現況出錯）；`:20` 只看 SBOM 自報 `unknown_license_packages` 空，不驗每 package license 非空（實測 95/95 有：MIT 55 / Apache-2.0 26 / MPL-2.0 12 / ISC 1 / BSD-3-Clause 1）。
  - `:19` 只驗 `sbom.project.license == MIT`，不驗 project.version：`sbom.json:5-8` 仍 `0.1.1`，package.json 已 `0.2.0`；`ASSET-MANIFEST.json:5` project=`"APGGE 0.1.1 R5"` 同樣過期。
  - `:33-40` 對 rights evidence 只驗 `status=PASS_LOCAL` 與 `unresolved` 假值，不驗 kind/evidence_refs/embedded hash；另驗 provenance 的 asset_manifest_sha256、sbom_sha256、bundle_info_sha256、bundle_digest 與 sbom evidence license/sbom sha 目前都相符（目前好，漂移不會被抓）。
- OSV/REUSE 名不副實：`evidence/loop/r5/rights/osv.json:14-22` online_lookup.observed=`dial tcp: lookup api.osv.dev: no such host`、attempted=true，但頂層 `status=PASS_LOCAL`、`kind=APGGE_R5_RIGHTS_OSV`；`verify_ambp.py:919-922` check 名 `r5.rights.osv.status`，`verify_rights.py:42` 把 osv 列 rights_evidence。`reuse.json:18-25` reuse_cli_probe.status=`OPTIONAL_TOOL_WRAPPER_UNAVAILABLE_LOCAL`（Windows reuse.exe wrapper failed to import reuse module），頂層 `status=PASS_LOCAL`、kind `APGGE_R5_RIGHTS_REUSE`。
  - claim_boundary 有寫 local audit/not external certification，REQ-APGGE-052（`requirements.tsv:53`）允許 local OSV/REUSE-equivalent audit，故**以 local equivalent 關閉 REQ-052 契約內可接受**；但檔名/kind/check 名仍直接叫 OSV/REUSE，而 R3-F07 原義務文字是 OSV/REUSE unresolved，HG07 條文只要求 license/attribution/SBOM exact-set；需 rename 或明確標「local equivalent，不是 OSV-Scanner/REUSE CLI PASS」。README 只提 OSV 可選，未提 REUSE 實際狀態。
- `evidence/loop/r5/environment.json:8` npm 是 `error:[WinError 2] 系統找不到指定的檔案。`，不是 11.17.0（見 A2-09）。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
python -B scripts\verify_rights.py
python -B -c "import json; p=json.load(open('package-lock.json',encoding='utf-8'))['packages']; s={x['name'] for x in json.load(open('sbom.json',encoding='utf-8'))['packages']}; print(len(p), len(s))"
Get-Content evidence\loop\r5\rights\osv.json
Get-Content evidence\loop\r5\rights\reuse.json
```

### 最小修補（Main）
1. `verify_rights.py`：package-lock packages 集合 == sbom names；每 package license 非空且非未知；`sbom.project.version == package.json.version`；ASSET-MANIFEST project 版本同步；驗 rights evidence embedded hash 與 kind。
2. `osv.json`/`reuse.json` 的 kind/check 名改 `..._LOCAL_OSV_EQUIVALENT` / `..._LOCAL_REUSE_EQUIVALENT`，並在 verify_ambp、verify_rights、README/AGENTS 明寫「OSV/REUSE CLI 未 PASS、online lookup 未執行」；或改名 `local-osv-equivalent.json`/`local-reuse-equivalent.json` 保留外部狀態。
3. 修 sbom.json project version 與 ASSET-MANIFEST project string 到 0.2.0（或 generator 從 package.json 讀）。

### Owner／外部邊界
Owner 決定 local equivalent 是否接受（REQ-052 已寫可）；真 OSV online、REUSE 官方工具/認證、法律意見屬外部 optional，repo 不可證明。

---

## 8. A2-08（MEDIUM）驗證器缺口：死碼、closure hash 不驗、R5 orchestration/jit 不驗、INVOKED 路徑不存在

### 證據
- `scripts/verify_ambp.py:616-807` 定義 `validate_r4()`（含 compiler_truth/ckrs_binding_truth/fde_truth 等），但 `verify()`（`:1055-1064`）只呼叫 validate_bundle/acceptance/governance/sources/docs_and_contracts/loop_r2/r5，**從不呼叫 validate_r4**。→ R4 toolchain identity checks 是死碼；R5 沒有等價的 CTL-03/CTL-05 truth check（validate_r5 只驗 19 個 TRC id 與欄位非空）。
- Closure receipts：`verify_ambp.py:966-970` 只驗欄位、`_is_sha256(input_digest/output_digest)`、evidence_refs 檔存在，不重算 `evidence_sha256`/`input_digest`/`output_digest`。我重算 HEAD 相容（唯一 6 個差異是工作樹被 R6 改的 generator-parity.json，見 §12），但任一 evidence 被改現行 verifier 仍綠。
- `verify_ambp.py` 完全不驗 orchestration/loop-r3/r4/r5 或 jit-routing（grep 只在 validate_loop_r2 檢查 loop-r2 與 validate_governance 檢查 root goal-card/lane-matrix）。`orchestration/loop-r5/jit-routing.json` 有 2 個 `status: INVOKED` 但 evidence 路徑不存在：
  - `:14-18` ckrs-explicit-0.6.0 → `evidence/loop/r5/ckrs/` **不存在**
  - `:21-25` blueprint-compiler-r5 → `evidence/loop/r5/compile-rt5.txt` **不存在**（實際 `evidence/loop/r5/compile-raw.txt`，拼字錯）
  （其餘 7 個 INVOKED 指向 evidence/loop/r5/、workstreams/loop-r5/、gpu-profile.json 存在；2 個 NOT_TRIGGERED 的 `OPTIONAL_NONBLOCKING` 非路徑。）
- `verify_ambp.py` 對 hard-gates/work-packages/stage-convergence/requirements 的 `PASS_LOCAL` 只檢查欄位非空/值域（`:300-307,226-241,971-983`），不綁 case/evidence 檔；workflow-capabilities 只要求 16 關鍵字出現（`:349-353`），不驗 FSAR/Mission 是否真執行。
- `ci-integrity.json` 的 `workflow_sha256=3847e35e...` 經 canonical LF-normalize 與 validate.yml 相符（正確），但 `verify_ambp.py:923-925` 只驗 status/unresolved，不驗 workflow_sha256/local_checks 內容。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
Select-String -Path scripts\verify_ambp.py -Pattern 'def validate_|validate_r4\('
python -B -c "import json,pathlib;d=json.load(open('orchestration/loop-r5/jit-routing.json',encoding='utf-8'));print([(c['id'],c['status'],c['evidence'],pathlib.Path(c['evidence']).exists()) for c in d['capabilities']])"
```

### 最小修補（Main）
1. 接回 validate_r4 或刪死碼並把 compiler/ckrs/fde truth 的 R5 版本補進 validate_r5。
2. verify_ambp 對 closure 重算 canonical evidence_sha256/input_digest/output_digest；對 rights/ci/provenance evidence 驗 embedded sha256；對 trc-ledger 驗 probe 欄位格式與 evidence hash。
3. 新增 validate_r5_orchestration：檢 loop-r5 GOAL-CARD/PLAN/task-list/DAG/jit-routing/harness-contract 存在、DAG acyclic、每個 INVOKED evidence 路徑存在；修 jit-routing.json:18,25。
4. hard-gates/work-packages/requirements/stage 的 PASS_LOCAL 至少要求可解析 evidence 欄位指向存在 case/raw 或 evidence 檔。

### Owner／外部邊界
Main verifier/canonical；不需外部。

---

## 9. A2-09（MEDIUM）文件 claim 漂移與 claims lint 掃描面過窄

### 證據
- `AMBP/r5/SELF-CHECK-REPORT.md:28` 寫「secret scan CLEAN (**495 files**, 0 findings) + missing deny-file negative fixture exit 2」；`evidence/loop/r5/secret-scan.json` 是 `scanned_text_files: 544`（今日唯讀重跑 573，因 R6 未追蹤檔變多）。committed 證據不一致（495 vs 544）。
- `HANDOFF.md:75`：「Compiler **5.0** skill contract + local `pa-ases 0.1.0` runtime; FDE **4.0** skill contract」；`AGENTS.md:27-28` 與 README:64 是 0.5.0/0.4.0；verify_claims 不抓。
- `AGENTS.md:29`：「npm 11.17.0 ... Captured in evidence/loop/r5/environment.json, toolchain-probes.json, gpu-profile.json」：`r5/environment.json:8` 是 `"npm": "error:[WinError 2] ..."`；toolchain-probes 無 npm entry；`evidence/toolchain/environment.json:7` 才有 npm 11.17.0（較早 R4 檔）。`README.md:64` 把 AES/CKRS/Compiler/FDE 全指 toolchain-probes.json，但該檔無這些 entries（見 A2-05）。
- `README.md:95` 說 toolchain-probes 有 Chrome consumption receipts 與 OSV optional；Chrome 只有 path-existence probe（A2-04），OSV probe `--version` 成功但 consume 是 DNS 失敗（`EXTERNAL_NETWORK_DNS_UNAVAILABLE`），字面誠實但 Chrome「consumption receipt」不成立。
- `scripts/verify_claims.py`（HEAD 5f90fdd，工作樹被 R6 改過見 §12）：`:31-33` FORBIDDEN_STATES 只看 toolchain-coverage 的 state/disposition（漏 evidence/rollback/anti_degrade 文字的 HOLD）；`:42` 只掃 README/AGENTS/HANDOFF/CLOSEOUT/src/main-menu.ts/public/PLAYABLE-README.txt 六檔，不掃 AMBP/MASTER-BLUEPRINT.md、AMBP/r5/SELF-CHECK-REPORT.md、ACCEPTANCE-REPORT.md、RELEASE-v*.md、docs/*.md、orchestration/loop-r5/RESULTS.md；`:47-50` 只比 7 條固定 phrase、`:49` 只查 HG07 PASS 字串；`:59-60` 對 sources.json 只驗 revision，不驗 refs/attachments（A2-11）。
- 正面：README/AGENTS/CLOSEOUT/HANDOFF 的 claim boundary、1986/1986（實測）、85/85、7/7、38 tests、48/48 與目前證據大致一致；舊 verify-claims.json 四檔 PASS_LOCAL（baseline script）。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
Select-String -Path AMBP\r5\SELF-CHECK-REPORT.md -Pattern 'secret scan'
Get-Content evidence\loop\r5\secret-scan.json | Select-String 'scanned_text_files'
Select-String -Path HANDOFF.md,AGENTS.md,README.md -Pattern 'Compiler 5\.0|Compiler 0\.5\.0|npm 11\.17\.0|FDE 4\.0'
Get-Content evidence\loop\r5\environment.json
```

### 最小修補（Main）
1. 重生 SELF-CHECK secret-scan 檔數（從 secret-scan.json 讀）、修 handoff typo、修 environment.json npm 收集或改 AGENTS 引用 evidence/toolchain/environment.json 並註明非 R5。
2. 若 promotion.self_check_digest 綁 SELF-CHECK，更新內容後同步重生 OWNER-AUTHORITY-PROMOTION.json（verify_ambp 會比對）。
3. 擴大 verify_claims 掃描面與 forbidden phrase/state 覆蓋（全 AMBP/*.md、docs/*.md、orchestration/loop-r5）；加版本一致性檢查。

### Owner／外部邊界
Main 文件/lint；Owner approval 若更動 promotion digest。

---
## 10. A2-10（MEDIUM）CI 是否真驗 committed manifest／no-skip：no-skip 真、committed-manifest 只驗「生成前」

### 正面（確認）
- `.github/workflows/validate.yml:25-26`：第一步在任何 generated step 之前執行 `python3 -B scripts/build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify`。`build_manifest.py:85-89` 的 --verify 只讀 manifest+inventory 並回 rc（不寫檔），`verify()` 比對 missing/unlisted/drift、manifest_digest、file_count、total_bytes（`:56-74`）→ 確實在驗 committed tree 對 manifest。
- `permissions: contents: read`（`:9-10`）、checkout `persist-credentials:false`（`:22-24`）、checkout/setup-node/upload-artifact 都 40-hex SHA pin（`:22,29,59`）。
- `aggregate` job `if: ${{ always() }}`、`needs:[verify]`、env VERIFY_RESULT 並 `test "$VERIFY_RESULT" = "success"`（`:71-82`）→ skipped/cancelled/neutral/failure 都不能過，no-skip 是真的。`on` 有 push/pull_request/merge_group/workflow_dispatch（`:3-7`），無 path filter。

### 缺口
1. **生成步驟改 tracked 檔後不再對 committed manifest 對帳**：
   - `validate.yml:28` 跑 `check_ambp_parity.py`，腳本 `:15,100` 把結果直接寫 tracked `evidence/loop/r5/generator-parity.json`（工作樹已見 R6 改成 M；CI clean checkout 也會改寫）。
   - `validate.yml:54` 跑 `package_apgge.py`，腳本 `:12` OUT=deliverables、`:121-122` 重寫 tracked `deliverables/SHA256SUMS.txt`、`:145` 寫 tracked `evidence/release/v0.2.0/package-receipt.json`。
   - 之後 `validate.yml:55-56` 只是 `build_manifest --out /tmp/delivery-manifest-r5.json` 再 `--verify` 同一份新 manifest → **自己驗自己**（必然相等）；沒有 `git diff --exit-code`、沒有比對 `/tmp` manifest digest 與 committed DELIVERY-MANIFEST.json digest、也沒重驗 committed manifest。→ CI 可通過但工作樹事後偏離 committed manifest（或封裝非決定性）不被抓。
2. **secret scan 沒 deny-file**（`validate.yml:37`，見 A2-03），CI 不可能 exercise exact-credential detection。
3. **Python 未鎖**：無 `actions/setup-python`，靠 ubuntu-latest 預設 python3，與文件宣稱 Python 3.11.9 的 reproducibility 邊界不一致。LOW。
4. `verify_ambp` 輸出只寫 /tmp（`:39-45`）；upload-artifact `if: always()` 收 /tmp 與 evidence/（`:57-70`）；不做 committed-evidence 稽核（verify_ambp 讀 repo evidence 內容自洽，非驗 commit 新鮮度）。aggregate 只查 verify job（合理，upload 非 gate）。
5. 遠端 branch protection/ruleset 仍 `protected=false`（`CLOSEOUT.md:72`、`evidence/release/v0.2.0/readback.json`），Owner 列 OPTIONAL_NONBLOCKING（OWNER-AUTHORIZATION R5:9）；沒有 branch protection 前 CI 是 advisory 非 merge gate，屬 Owner/外部邊界。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
Get-Content .github\workflows\validate.yml
Select-String -Path scripts\check_ambp_parity.py -Pattern 'OUT =|OUT.write_text'
Select-String -Path scripts\package_apgge.py -Pattern 'OUT =|sums_path|write_text'
```

### 最小修補（Main）
1. CI 開頭記錄 committed DELIVERY-MANIFEST.json 的 manifest_digest（或 `git rev-parse HEAD:DELIVERY-MANIFEST.json`）；最後 package/parity 後重新 `build_manifest --out /tmp/final.json`，斷言 `/tmp/final.json` manifest_digest == committed manifest_digest（或把會改 tracked 的輸出導 temp；至少最後 `git diff --exit-code` 抓 tracked 被改）。
2. `check_ambp_parity.py` OUT 與 `package_apgge.py` tracked outputs 在 CI 以 --out/env 導 /tmp，或 runner 最後還原/比對工作樹。
3. CI secret scan 以秘密環境變數（非 repo 檔）寫臨時 deny-file 並帶 --deny-file、跑 history scan；加 setup-python 鎖 3.11.9。
4. branch protection 屬 Owner/GitHub admin；如保留 optional，README/AGENTS 不應暗示 CI 是受保護 merge gate。

### Owner／外部邊界
Owner/GitHub admin：ruleset/branch protection/required check（外部，repo commit 不能修）；Main：workflow/腳本輸出隔離、manifest digest 比對、CI Python/deny-file。

---

## 11. A2-11（LOW）`AMBP/sources.json` refs 與 discovery refs：目前可解析但無驗證、兩份 AUDIO 附件是孤兒

### 證據
- `AMBP/sources.json` 有 14 turns（U-01..U-07, R-01..R-03, C-01, J-01, D-01, D-02）、共 17 refs（3 個帶行號範圍）。逐一驗：
  - 17/17 路徑存在；R-01 藍圖 `:8-100`（1849 行）、R-02 討論 `:5788-6212`（7771 行）、R-03 CNPGP `:300-503`（10433 行）、C-01 MASTER-BLUEPRINT `:1-120`（383 行）皆在界內。
  - 但沒有腳本驗這些 refs：verify_ambp 不讀 sources.json；verify_claims:59-60 只驗 revision；validate_sources（verify_ambp:390-406）只驗 evidence/source/source-inventory.json 的 3 個來源檔 sha/bytes/lines，不驗 turns refs、不驗行號範圍、不驗內容支撐。
  - sources.json attachments 有 5 個（ATT-01..05，sha/bytes 實測相符），但 ATT-04（`source/AUDIO/APGGE × AES 全域工程落地鑑定報告.md`）與 ATT-05（`...全量施工審查與正式驗收報告.md`）不出現在任何 turn refs；U-05 文字提兩份報告但 refs 只列 docs/R3-RCA.../AMBP/r3/FINDINGS.tsv/REMEDIATION-PLAN.tsv。U-07（R5）refs 只指自家 GOAL-CARD/Owner 授權，未指報告或 RCA。
  - U-07 refs 是自生成檔（self-referential source），不是原始報告/使用者原話；orchestration/loop-r5/GOAL-CARD.json 的 authority_stack 只是敘述。
  - `AMBP/bundle/discovery.json` items refs 與 turns refs 相同（14 items）；verify_ambp:762-770（R4 dead 區）與 :1041-1048（R5）只檢查 refs 是非空字串 list，不解析路徑存在/行號/附件，也不檢查 orphan attachment。
- U-01..U-06 refs 多為 AMBP/r4/*、orchestration/loop-r4/*、docs/R3-RCA-* 等衍生文件（非原始 Owner 訊息），R-01..R-03 才是真外部來源行號；provenance 品質問題（LOW）。

### 重現命令（唯讀）
```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
python -B -c "import json,re,pathlib;d=json.load(open('AMBP/sources.json',encoding='utf-8'));print('missing',[(t['id'],r) for t in d['turns'] for r in t.get('refs',[]) if not pathlib.Path(re.sub(r':\d+-\d+$','',r)).exists()]);print('orphans',[a['path'] for a in d['attachments'] if not any(a['path'] in r for t in d['turns'] for r in t.get('refs',[]))])"
```

### 最小修補（Main）
1. U-05 refs 加入兩份 AUDIO 報告（path 或 :line）；檢視 U-07 是否也 ref 報告；把 self-referential refs 與原始來源分開標（primary_refs/derived_refs）。
2. validate_sources 改讀 AMBP/sources.json：所有 turns refs 路徑存在、`:a-b` 行號在界內且 a<=b、attachments sha/bytes 相符且無 orphan；discovery.json items refs 對同一集合驗證；test_mutations 加 dangling ref/range 反向測試。
3. U-01..U-06 若無原始逐字稿，turn 欄位標 derived_from，不讓 r4 衍生物冒充 primary evidence。

### Owner／外部邊界
Main 表/資料；Owner 如要補原始對話逐字稿屬 Owner 提供。

---

## 12. A2-12（INFO，R6 併行狀態提醒，不是 R5 缺陷）

- 審查時 `git status --short --branch`（R6 lanes 進行中）：
  - `M evidence/implementation/qa-report.json`、8 張 `evidence/implementation/screenshots/*.png`
  - `M evidence/loop/r5/generator-parity.json`、`M scripts/test_product_mutations.py`、`M scripts/verify_claims.py`
  - `M src/engine/{audio,pg-kit,pg-runtime}.ts`、`M tests/unit/pg-runtime.test.ts`
  - `?? evidence/loop/r6/`、`?? orchestration/loop-r6/`、`?? tests/unit/determinism.test.ts`
- 影響：
  - 目前工作樹 verify_claims.py 回 `FAIL_CLOSED`：`NONDETERMINISTIC_RUNTIME:src/engine/audio.ts`（R6 lane 改 audio.ts 且 modify 的 verify_claims 擴到 engine）；是 R6 WIP，不是 R5 HEAD 缺陷（HEAD 版只掃 src/games）。
  - 目前 build_manifest --verify 回 `ok:false`，errors 主為未追蹤 `evidence/loop/r6/baseline/*` 與 `orchestration/loop-r6/*`（UNLISTED），manifest 仍是 HEAD 655 files；R6 收尾前必須重建 manifest 並把 r6 產物納管或排除策略講清楚。
  - `evidence/loop/r5/generator-parity.json` 已被 R6 改動，故 6 個 closure receipts（R3-F16/F18/F20/F22/F26/F28.json）的 `evidence_sha256`（committed `e63a98380e...`）與工作樹目前 sha（`693dceb0be...`）不一致；R5 HEAD 本身重算 62/62 canonical hash 都一致無此問題。R6 若保留 generator-parity 改動，必須重生 closure/verify 或把 closure 驗證 fail-closed。

重現命令（唯讀）：`git status --short --branch`；`python -B scripts\verify_claims.py`；`python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify`。
邊界：Main 與 R6 lanes 併行整合；本 lane 不改。

---
## 13. 建議修補優先序（JIT 收斂）

1. **P0（先裁決，不然所有 PASS_LOCAL 都是假陽性）**：A2-01 HG10/HG15 + optional-external 定義對齊；A2-02 raw/ 207 缺檔。
2. **P0（security/governance truth）**：A2-03 secret scan history + deny-file + positive fixture；A2-05 AES/CKRS fresh probe + AES loop FAIL 揭露 + Compiler/FDE 版本收斂；A2-04 TRC QA-05 修復與 FFmpeg 入帳。
3. **P1（驗證器 fail-closed）**：A2-08（closure hash 重算、orchestration/jit 驗證、hard-gate 證據綁定）；A2-06 殘留 HOLD 清除 + claims lint 擴大；A2-07 rights 全量對帳與 OSV/REUSE rename。
4. **P1（CI 真 gate）**：A2-10 後段 manifest digest 比對/工作樹 diff gate、secret scan deny-file、setup-python。
5. **P2（文件與來源）**：A2-09 文件數字/typo、A2-11 sources refs 驗證與 attachment 補齊。
6. **收尾**：R6 併行改動固定後重生 R5 closure hashes（若 r5 證據變動）、重建 DELIVERY-MANIFEST、重跑 verify_ambp（目前 1986/1986 不代表語義缺口不存在）、再交 Owner 做 release/optional 邊界裁決。

## 14. 本 lane 已驗證為真（避免誤報）

- AES 0.11.0 / AMBP 2026.12.22-r12 存在與版本：`AES_Workspace/AES/plugin-dist/aes/plugin.json`、`AES/core/toolchains/r12-toolchain.json`（ambp_revision 2026.12.22-r12、errors=[]）；doctor 的 ambp_bundle digest `532f425b...` 與 AES bundle 相符。
- CKRS 0.6.0 tree hash `6ec12a...` 與 AES-CKRS release manifest、`aes-doctor-ckrs06.json` 相符；0.7.0 drift tree `5419ce...` 與 `ckrs-version.json` 相符（選定/隔離正確，只是 R5 證據為 R4 複製）。
- pa-ases executable 真為 0.1.0（`src/pa_ases/__init__.py:12`、`pyproject.toml:7`、`evidence/toolchain/pa-ases-runtime-version.txt`）；未冒充 0.5.0 executable。
- `verify_rights.py` 目前實測 PASS；13 GLB disk/public/manifest exact-set 與 sha 相符、manifest 無重複、public 無 extra；SBOM 95 packages 與 lockfile 95 names 一致且 license 全非空；rights/provenance.json 內所有 sha256/digest 與實際檔相符；sbom evidence 的 license/sbom sha 相符。
- closure receipts HEAD 版本 62/62 `evidence_sha256`（canonical LF）、28/28 `input_digest/output_digest` 重算相符；promotion.self_check_digest 與 canonical sha SELF-CHECK 相符。
- ci-integrity.json workflow_sha256（canonical LF）與 validate.yml 相符；workflow action SHA pin/permissions/persist-credentials/aggregate no-skip 設計為真；`validate.yml:26` committed manifest verify 是真 verify。
- 文件主體邊界宣告（TEST_ENV_ONLY/STRUCTURAL_PASS_ONLY、formal_qualification=false、host_authenticity_verified=false、can_accept_mission=false、optional 不宣稱 PASS）在 README/AGENTS/HANDOFF/CLOSEOUT/ACCEPTANCE-REPORT 大致一致；verify_ambp HEAD 實測 1986/1986、verify_rights PASS_LOCAL_STRUCTURAL_NOT_LEGAL_CERT。
- AMBP/sources.json 5 attachments sha/bytes 全對；17 turn refs 路徑存在、行號範圍在界內（只是無 verifier、ATT-04/05 孤兒）。

## 15. 本 lane 不做的事

- 不改 canonical AMBP/scripts/evidence/docs/manifest/git。
- 不重簽 Owner／AES 收據，不把 optional 外部項目偽造為 PASS。
- 不讀取/輸出 `C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt` 憑證內容，不執行 push。
