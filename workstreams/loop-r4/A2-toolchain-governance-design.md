# A2 — APGGE AMBP R4 工具鏈／治理／權利／CI／TRC／Compile Provenance 升級設計

> 範圍：`C:\Projects\Agent_Workspace\APGGE_Workspace` 唯讀調查後之設計交付；本檔是本次 Lane A2 唯一寫入檔。
> 時間基準：R4 LOOP 啟動時之本地工作區；第三方狀態以既有 R3 raw readback 與本地檔案為準。
> 證據等級：`FACT`＝本地檔案可直接重算／定位；`設計`＝R4 應落地之 contract/gate；`UNVERIFIED`＝尚未取得可重放 raw receipt。
> 邊界：未修改 canonical、未 commit/push、未讀取任何憑證；所有本地成果仍屬 `TEST_ENV_ONLY`／`STRUCTURAL_PASS_ONLY`，不得被解讀為 AES Mission Acceptance、HG07 正式 PASS 或產品 release 授權。

---

## 0. 執行結論

1. **R4 必須先把「工具鏈真相」做成單一可驗證模型，再談 provider qualification。** 目前 `toolchain-coverage.tsv` 是 60 列人工 overlay，但 `scripts/build_ambp_artifacts.py` 的 `TOOLS` 仍是 50 列且會把 14 列內容倒退；同時 CKRS profile 綁 0.7.0、產品 pin 是 0.6.0、文件卻宣稱 0.7.0 未綁。這三者不能同時是 canonical。
2. **`AMBP/r2/trc-ledger.json` 不是 TRC，只是 11 筆摘要。** R4 必須建立 per-tool、可追溯 receipt、可機器判定的 TRC ledger；沒有 `pin/probe/exit/consume/rollback/quarantine` 的列，只能停在 `NAMED/SELECTED/DEFERRED/QUARANTINED`，不得自稱 `QUALIFIED/CONSUMED/ACTIVE`。
3. **權利與供應鏈必須分層，不可把 exit 0 當 HG07 PASS。** Owner license pending、無 OSV、無 REUSE、自製 SBOM projection 的現況，正確狀態是 `HOLD`；本地結構檢查可回報 `LOCAL_STRUCTURAL_PASS_WITH_LICENSE_HOLD`，但 release mode 必須 fail-closed。
4. **CI workflow 存在不等於 protected。** R3 raw readback 已顯示 `protected=false`、rulesets=0、branch protection 404、release `immutable=false`；R4 必須把 readback、required check、expected source App、tag/release protection 做成獨立 evidence contract，並在文件中停止使用未證的 immutable 宣稱。
5. **治理必須有上限與分層。** 建議固定 `local / release / aes` 三種 gate profile；單一事實只留一份 canonical，其他是投影；歷史 loop append-only 並由 `current` pointer 指向 R4；不得建立第二 scheduler、daemon、mission state machine 或第四 runtime。
6. **R4 可升格為主用施工基線，但不得自動升格為正式驗收。** 只有通過 R4 structural/contracts/mutation/claim gates 後，才可標記 `PRIMARY_EXECUTABLE_CONSTRUCTION_BASELINE`；`can_accept_mission=false`、`host_authenticity_verified=false`、`formal_acceptance=FAIL_CLOSED` 必須保留到 authentic AES FSAR/Mission receipt。

---

## 1. 當前事實與根因收斂（唯讀重算）

| 事實 | 證據位置 | 對 R4 的強制含義 |
|---|---|---|
| `toolchain-coverage.tsv` 共 60 列；generator `TOOLS` 只有 50 列，缺 `EXTRA-01..10`，且 14 個共同列內容不同（含 `CTL-05` 回到 CKRS 0.7.0） | `AMBP/acceptance/toolchain-coverage.tsv`；`scripts/build_ambp_artifacts.py:285-337,500-502`；R3 rebuild parity | generator 必須是完整 canonical source 或由單一 overlay 推導；加入隔離 temp parity gate，禁止重建倒退 |
| `CTL-03` 混合 0.5.0 skill contract 與 `pa-ases 0.1.0` runtime；compile raw 無 runtime version/argv/exit，`discovery.json` refs 為空 | `toolchain-coverage.tsv` CTL-03；`evidence/toolchain/pa-ases-runtime-version.txt`；`AMBP/bundle/discovery.json` | skill contract 與 executable runtime 必須分開列；provenance 未補前不得寫成 0.5.0 executable |
| AES profile `plugin_bindings.ckrs=0.7.0`、mounted tree `5419…`；product pin 是 `0.6.0` / tree `6ec…`；default doctor `BINDING_MISMATCH`，只有 explicit `--ckrs-root 0.6.0` 得 `VERIFIED_READBACK` | `aes-joint.json`；`evidence/loop/r2/aes-doctor-ckrs.json`；R3-F19 | 0.6.0 是「顯式 override 已驗」而不是「profile 已綁」；0.7.0 是「profile 預設綁定衝突／隔離」，不是「未綁」 |
| `CTL-04` FDE 0.4.0 只有 plugin/profile 宣告，無 tree hash 或執行 receipt | `plugin-mount-manifest.json`；`AMBP/r2/TOOLCHAIN-DELTA.md` | 只能記錄為 skill-only / runtime unverified；不得虛構 FDE execution |
| TRC ledger 只有 11 筆摘要，涵蓋之外部 provider 被合併成單一 `NOT_CONSUMED`；無 argv/exit/raw/consume/rollback | `AMBP/r2/trc-ledger.json` | 改為 per-tool schema v2；每列必須 1:1 對應 coverage ID，否則 verifier fail |
| Owner license pending、無正式 LICENSE、SBOM 自承沒有 OSV/REUSE/法律審查；`verify_rights.py` 在 pending 仍 exit 0；`ASSET-MANIFEST.json` 未收錄 shipped `public/favicon.svg` 等檔案 | `LICENSE-PENDING.md`；`sbom.json`；`scripts/verify_rights.py`；`public/favicon.svg` | HG07 必須是 `HOLD`；release mode 必須失敗；必須有 lock↔SBOM↔asset↔notices 四向 exact-set |
| Secret scan 略過 `.env`、無副檔名、>5MB、不可讀檔；`--deny-file` 缺失會靜默跳過；不掃 git history、無 mutation | `scripts/secret_scan.py`；R3-F27 | 指定 deny-file 即 fail-closed；掃描覆蓋與 skipped 必須進 report；新增 history/多形態 fake-token mutation |
| CI 有 SHA-pinned actions、`merge_group`、aggregate，但預設會先重寫 `requirements-status.tsv`/`sbom.json` 再 verify，且只驗 `/tmp` 新 manifest；無規則集 readback | `.github/workflows/validate.yml`；`evidence/github/r3-remote-readback.json` | CI 必須驗 committed artifact，不得先覆寫再驗；ruleset/required check/expected App/release immutable 需獨立 readback，缺失即 HOLD |
| Manifest 以 worktree raw bytes 雜湊文字，CRLF/LF 造成 91 列漂移；未驗 `file_count`/`total_bytes` 與實際列表一致 | `scripts/build_manifest.py`；R3-F22；R3 readback | 改 `text_lf_v1` 正規化、tracked scope、committed verify、package exact-set；LF/CRLF checkout 必須同 digest |
| `verify_ambp.py` 只驗工具表形狀、必要名稱與 loop-r2 存在；不驗 binding 交叉一致性、TRC 內容、rights/secret/remote receipt | `scripts/verify_ambp.py:292-317,473-482,543-549` | 新增 `validate_r4()`，以 schema + cross-table invariants + 負向 mutation 驗證，不再只驗檔案存在 |
| AES loop FSOC audit 回 `FAIL_CLOSED`，但 current status 未把它與 Mission Gate HOLD 清楚分層 | `evidence/toolchain/aes-r12-loop-status.txt`；`workflow-execution-status.tsv` | R4 status 必須明確分 `binding_state` 與 `workflow_audit_state`；FSOC FAIL_CLOSED 不能被 0.11.0 版本識別掩蓋 |

---

## 2. 工具列精確更新方向

### 2.1 `AMBP/acceptance/toolchain-coverage.tsv` 建議 schema

保留現有 12 欄以維持向下相容，新增下列欄位；舊腳本未讀新欄時仍可運作，但 R4 verifier 必須要求新欄非空：

| 欄位 | 用途 |
|---|---|
| `layer` | `host-native / control-plane / skill-contract / executable-runtime / library / service / cache-variant / standard / workflow` |
| `selected_version` | 任務選定版本；未知寫 `UNVERIFIED`，不得留空 |
| `observed_version` | 本地實測版本；未掛載寫 `NOT_PRESENT` |
| `binding_ref` | 對應 `AMBP/r4/toolchain-bindings.tsv` 的 `binding_id`；無綁定寫 `N/A` |
| `evidence_level` | `LOCAL_READBACK / LOCAL_TEST_ENV / EXTERNAL_API / UNVERIFIED` |
| `trc_ref` | 對應 `AMBP/r4/trc-ledger.json` 的 `tool_id`；每列必須有 |
| `quarantine_ref` | 有隔離時指向 `AMBP/r4/quarantine.json` 的 id；否則 `N/A` |
| `claim_ceiling` | 該列可支持的最高宣稱，例如 `LOCAL_ONLY / TEST_ENV_ONLY / EXTERNAL_VERIFIED / FORMAL_ONLY` |

### 2.2 CTL 列精確處置

| ID | 建議 `name`／`layer` | 建議 `disposition`／`state` | 必要證據與限制 | rollback / anti-degrade |
|---|---|---|---|---|
| `CTL-01` | Native Codex Goal/Plan/subagent/worktree/resume；`host-native` | `ADOPT`／`ACTIVE_MOUNTED` | host tools observed + `orchestration/loop-r4/*` receipts；不可冒稱 host attestation | native resume；不得自建 scheduler |
| `CTL-02` | AES 0.11.0 / AMBP 2026.12.22-r12；`control-plane` | `ADOPT`／`ACTIVE_LOCAL_CONTROL_PLANE_FSOC_HOLD` | `aes-r12-version.json`、profile、doctor、`aes-r12-loop-status.txt`；FSOC FAIL_CLOSED 另列於 workflow status | pin r12 source baseline；不得建立第二 runtime |
| `CTL-03` | PA-ASES Blueprint Compiler 0.5.0 skill contract；`skill-contract` | `ADOPT`／`SKILL_CONTRACT_ONLY_EXECUTABLE_UNVERIFIED` | 0.5.0 `plugin.json`／manifest／skill contract；明確記載「0.5.0 executable not found」 | 保留 prior bundle digest；不得手改 digest、不得冒稱 0.5.0 executable |
| `CTL-04` | PA-ASES FDE Stack 0.4.0 skill contract；`skill-contract` | `ADOPT`／`MOUNTED_SKILL_ONLY_TREE_AND_RUNTIME_UNVERIFIED` | plugin 0.4.0 + profile；缺 FDE tree hash／execution receipt，evidence 寫 `UNVERIFIED` | rollback grant/lease；不得把 FDE 角色變成 scheduler |
| `CTL-05` | AES-CKRS 0.6.0 (product pin; explicit `--ckrs-root` override)；`research` | `ADOPT`／`EXPLICIT_BINDING_VERIFIED_PROFILE_DRIFT` | `ckrs-version` tree `6ec…`；explicit doctor `VERIFIED_READBACK`；同時註明 default profile 綁 0.7.0、default doctor mismatch | fallback operator-fed 要標示；不得寫成「已 default bound」或「0.7.0 未綁」 |
| `CTL-06` | OpenSpec 2.4.1；`workflow` | `ADOPT`／`QUALIFIED_IN_AES_R12_NOT_REPROBED_LOCAL` | AES r12 declaration；本地無獨立版本 raw 時標 `NOT_REPROBED` | 保留 git revert／prior digest；不得另立第二行為規格 |
| `CTL-07` | Python 3.11.9；`language` | `ADOPT`／`ACTIVE_PROBED` | `evidence/toolchain/environment.json` + scripts exit receipt | 鎖 venv；不得未鎖依賴執行生產 |
| `CTL-08` | Git 2.53.0；`vcs` | `ADOPT`／`ACTIVE_PROBED` | environment + commit SHA readback | revert/LKG；不得改寫歷史 tag/release |
| `CTL-09` | Node.js 24.19.0 (observed; AES r12 pin 24.24.0 drift)；`runtime` | `ADOPT`／`OBSERVED_DRIFT_FROM_AES_R12_PIN` | environment.json + CI pin；Owner/AES 必須選定對齊或記錄偏離 | mise/approved pin；不得把 observed 當 qualified |
| `CTL-10` | GitHub CLI；`workflow` | `DEFER`／`NOT_AVAILABLE` | REST fallback 已用；token 絕不落 log | REST fallback；不得因缺 CLI 繞過 secret policy |
| `CTL-11` | GitHub Actions；`ci` | `ADOPT`／`PINNED_WORKFLOW_PROTECTION_HOLD` | workflow YAML + R4 remote readback；readback 未達 required check/ruleset 時為 HOLD | 關閉 release；local regression；不得把 skipped/neutral/cancelled 當 PASS |
| `CTL-12` | AES-CKRS 0.7.0 (profile default binding conflict / quarantine)；`cache-variant` | `QUARANTINE`／`PROFILE_BOUND_NOT_SELECTED_QUARANTINED` | profile `plugin_bindings.ckrs=0.7.0` + mounted tree `5419…`；default doctor `BINDING_MISMATCH`；mission 未選定 | restore profile/pin 至 0.6.0 或 Owner/AES 核准 0.7.0；不得無決策切 pin；隔離重複掛載 |
| `CTL-13` | pa-ases compiler runtime 0.1.0 (observed)；`executable-runtime` | `CONDITIONAL`／`OBSERVED_RUNTIME_PROVENANCE_INCOMPLETE` | `pa-ases 0.1.0` 版本文字 + compile raw；補 argv／exit／runtime version／tree digest 前不得升 `QUALIFIED` | 保留 prior bundle digest；不得把 0.1.0 當 0.5.0 executable |

**是否新增 `CTL-12` 等：建議新增 `CTL-12`（CKRS 0.7.0 隔離）與 `CTL-13`（pa-ases 0.1.0 runtime）。** 理由：`CTL-05` 必須只代表被選定且 explicit 驗證的 0.6.0；`CTL-03` 必須只代表 0.5.0 skill contract；若不拆列，任何狀態字串都會同時掩蓋兩個不同 realization layer 與兩個版本衝突，無法做 machine-check。

### 2.3 其他必同步列

- `WEB-01..04`、`AUDIO-01`、`QA-01/02`、`WORK-01`：保留 R2 已揭露的實際消費狀態（Three.js/TS/Vite/Vitest/playwright-core/Web Audio），不要讓 `build_ambp_artifacts.py` 把它們倒回 `CANDIDATE_NEEDS_TRC`。
- `STD-04`：名稱改為「SPDX/CycloneDX SBOM formats + Syft（未執行；local projection）」並在 state 明確標 `LOCAL_CUSTOM_SBOM_NO_OSV_REUSE_LEGAL`。若 R4 要完整具名，建議另增 `STD-07 OSV-Scanner`、`STD-08 REUSE Tool`、`STD-09 Owner license/legal decision`；三者皆為 `NOT_RUN/HOLD`，不得因合併列而看起來只是一個已存在工具。
- `EXTRA-01..10`：不得被重建腳本刪除；仍維持 reference/candidate/quarantine 狀態，不得升格為 consumed。
- 所有列 `trc_ref` 必須存在於 `AMBP/r4/trc-ledger.json`；所有 `disposition=ADOPT` 且 `state` 含 `CONSUMED/ACTIVE/QUALIFIED` 者，必須有對應 receipt，不得只靠文字。

### 2.4 Binding truth table（新增 `AMBP/r4/toolchain-bindings.tsv`）

固定欄位：

`binding_id	component	layer	selected_version	profile_binding	mounted_versions	mounted_tree_sha256	expected_tree_sha256	override_used	default_doctor	explicit_doctor	parity_state	owner_decision	evidence_refs`

R4 必要列（初始值，之後由新 receipt 更新）：

| binding_id | component | selected_version | profile_binding | mounted_versions | mounted/expected tree | override | default/explicit doctor | parity_state | owner_decision |
|---|---|---|---|---|---|---|---|---|---|
| `BND-AES` | AES | `0.11.0` / AMBP `2026.12.22-r12` | `aes-joint` | `0.11.0` | N/A（profile 版本一致） | false | 版本/profile local match；loop FSOC 另列 `FAIL_CLOSED` | `IDENTITY_MATCH_LOCAL` | `AES_OWNER_SELECTED` |
| `BND-CKRS-06` | AES-CKRS | `0.6.0` | `0.7.0` | `0.6.0,0.7.0` | `6ec…` / `5419…`；expected `6ec…` | true (`--ckrs-root`) | `BINDING_MISMATCH` / `VERIFIED_READBACK` | `DRIFT_CONFIRMED` | `OPEN` |
| `BND-CKRS-07` | AES-CKRS cache variant | `NOT_SELECTED` | `0.7.0` | `0.7.0` | `5419…` / N/A | false | `BINDING_MISMATCH` / `NOT_RUN` | `QUARANTINED_PROFILE_CONFLICT` | `REQUIRED` |
| `BND-COMPILER` | Blueprint Compiler | `0.5.0 skill` | `0.5.0` | `skill 0.5.0` | 無 0.5.0 runtime tree | N/A | N/A | `LAYER_DRIFT_CONFIRMED` | `OPEN` |
| `BND-COMPILER-RT` | pa-ases runtime | `UNVERIFIED`（observed 0.1.0） | N/A | `0.1.0`（observed） | 尚無 tree digest | N/A | N/A | `RUNTIME_PROVENANCE_INCOMPLETE` | `OPEN` |
| `BND-FDE` | FDE Stack | `0.4.0` | `0.4.0` | `skill 0.4.0` | 尚無 FDE tree digest | N/A | N/A | `UNVERIFIED_TREE` | `OPEN` |

Gate：`parity_state` 只能是 `IDENTITY_MATCH_LOCAL`、`DRIFT_CONFIRMED`、`QUARANTINED_PROFILE_CONFLICT`、`LAYER_DRIFT_CONFIRMED`、`UNVERIFIED_TREE`、`RUNTIME_PROVENANCE_INCOMPLETE` 或經 Owner 決策後的 `RECONCILED`。任何 `DRIFT_CONFIRMED` 不得在同列 `owner_decision=OPEN` 時被其他文件描述為「已綁定／未綁定／已對齊」。

---

## 3. TRC ledger 最小可執行 schema 與 evidence

### 3.1 檔案與原則

- R4 主檔：`AMBP/r4/trc-ledger.json`（`schema_version: 2`）；`AMBP/r2/trc-ledger.json` 保留為歷史摘要並在檔頭標 `HISTORICAL`，不得再被當 current TRC。
- 覆蓋原則：`toolchain-coverage.tsv` 的每個 `id` 恰好對應一個 TRC `tool_id`；不得把多個 provider 合併成單一 record。
- 狀態機：`NAMED → SELECTED → PROBED → QUALIFIED → CONSUMED → ACTIVE`；旁支 `DEFERRED / QUARANTINED / REJECTED / NOT_AVAILABLE`。未取得證據時只能停在前段或 `HOLD`。

### 3.2 最小 JSON 結構

```json
{
  "schema_version": 2,
  "mission_id": "APGGE-AMBP-R4",
  "claim_ceiling": "TEST_ENV_ONLY",
  "source_commit": "UNCOMMITTED_WORKTREE",
  "coverage_ref": "AMBP/acceptance/toolchain-coverage.tsv",
  "tools": [
    {
      "tool_id": "CTL-05",
      "name": "AES-CKRS 0.6.0",
      "layer": "research",
      "state": "PROBED",
      "claim_ceiling": "LOCAL_ONLY",
      "selection": {
        "decision_ref": "AMBP/r4/toolchain-bindings.tsv#BND-CKRS-06",
        "scope": "explicit --ckrs-root 0.6.0"
      },
      "pin": {
        "kind": "version+tree_sha256",
        "version": "0.6.0",
        "value": "6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1",
        "source_ref": "evidence/loop/r2/ckrs-version.json"
      },
      "probe": {
        "kind": "command",
        "argv_redacted": ["aes", "doctor", "--ckrs-root", "<0.6.0-root>"],
        "cwd": "APGGE_Workspace",
        "exit_code": 0,
        "started_at": "2026-12-23T00:00:00+08:00",
        "finished_at": "2026-12-23T00:00:01+08:00",
        "receipt_ref": "evidence/loop/r4/receipts/<id>.json",
        "stdout_sha256": "<sha256>",
        "stderr_sha256": "<sha256>"
      },
      "consume": {
        "status": "NOT_CONSUMED_AS_BOUND_DEFAULT",
        "scope": "LOCAL_ONLY",
        "artifact_refs": [],
        "consumer_refs": [],
        "exact_cases": []
      },
      "rollback": {
        "strategy": "限定 explicit root；不使用 profile 預設 0.7.0",
        "tested": false,
        "receipt_ref": null,
        "restore_digest": null
      },
      "quarantine": {
        "status": "NONE",
        "reason": "",
        "blocked_refs": [],
        "exit_condition": "Owner/AES 綁定決策並完成重驗",
        "decision_ref": null
      },
      "evidence": [
        {
          "path": "evidence/loop/r2/aes-doctor-ckrs.json",
          "sha256": "<sha256>",
          "kind": "doctor_readback"
        }
      ]
    }
  ]
}
```

### 3.3 狀態對最小必要 evidence

| state | 必須有 | 禁止 |
|---|---|---|
| `NAMED` | coverage row；owner、trigger、rollback、anti-degrade | 不得有 `PASS/QUALIFIED/CONSUMED` 文案 |
| `SELECTED` | `selection.decision_ref`；衝突／隔離狀態 | 不得自動升 `INSTALLED` 或 `QUALIFIED` |
| `PROBED` | `pin` + `probe` + raw stdout/stderr hash + `exit_code` + 時間/runner | 無 raw 不得寫 `PROBED` |
| `QUALIFIED` | `PROBED` + formal qualification scope + independent review 或 AES receipt | local smoke 不得自己簽 `QUALIFIED`（只能是 `qualification_scope=LOCAL_TEST_ENV`） |
| `CONSUMED` | `PROBED` + `consume.artifact_refs` + `consume.consumer_refs` + `exact_cases` + rollback 策略 | 只有套件安裝、無 runtime consumer，不得寫 `CONSUMED` |
| `ACTIVE` | `CONSUMED` + active scope + tested rollback receipt | 控制面 active 不得用來掩蓋本機其他 provider 未消費 |
| `DEFERRED` | `defer_reason` + `trigger` | 不得在文件中被描述為已選定／已安裝 |
| `QUARANTINED` | `quarantine.reason` + `blocked_refs` + `exit_condition` + owner | 不得進入 release/consumption scope |
| `REJECTED` | probe/negative evidence + reason | 不得被當 fallback silently |
| `NOT_AVAILABLE` | 嘗試證據或環境 readback + reason | 不得因缺少 CLI 而繞過 secret/rights policy |

### 3.4 具體 gate

1. **1:1 coverage↔ledger：** `set(coverage.id) == set(ledger.tools[].tool_id)`；重複或遺漏即 FAIL。
2. **pin/probe/exit 完整性：** `state ∈ {PROBED, QUALIFIED, CONSUMED, ACTIVE}` 時，`pin.value`、`probe.exit_code`、`probe.receipt_ref` 必須存在；`exit_code != 0` 不得是 success（除非狀態為 `REJECTED` 且記錄負向結果）。
3. **raw receipt 可重算：** `probe.receipt_ref` 指向 envelope，驗 `sha256`、commit/worktree、exit code、stdout/stderr hash；缺檔或 digest mismatch 即 HOLD。
4. **consume 真實性：** `CONSUMED/ACTIVE` 必須有至少一個 `consumer_refs[].path`（遊戲/runtime 代碼或實際流程）及 artifact digest；`QUALIFIED` 不得只靠 `Selected` 或安裝存在。
5. **rollback 分級：** `rollback.strategy` 所有 `SELECTED` 以上必填；`QUALIFIED/ACTIVE` 要求 `rolledback` 或 `tested=true` receipt；`CONSUMED` 至少要求策略非空，若 `tested=false` 必須降 claim ceiling 為 `LOCAL_ONLY`。
6. **quarantine 不可消費：** `QUARANTINED` 不得出現 `CONSUMED`、不得在 release package 或 `claims` 中列為可用 provider。
7. **秘密衛生：** `argv_redacted` 不可含 token；raw 輸出必須經 secret scan；receipt 本身不得含 Authorization header 或憑證值。

---

## 4. Rights／OSV／REUSE／HG07 contract 與 gates

### 4.1 新狀態檔：`AMBP/r4/rights-status.json`

固定欄位：`schema_version`、`hard_gate=HG07`、`overall_status`、`can_claim_hg07_pass`、`generated_at`、`source_commit`、`subgates[]`、`claim_ceiling`。`subgates[]` 每列：`id / status / evidence[] / gap / owner`；status 只允許 `PASS / PASS_LOCAL / PARTIAL / NOT_RUN / HOLD / FAIL / NOT_APPLICABLE_APPROVED`。

必要 subgates：

| id | 正式 PASS 的條件 | 當前正確狀態 |
|---|---|---|
| `RIGHTS-OWNER-LICENSE` | 正式 `LICENSE`、SPDX identifier、Owner 決策 receipt（不得 `UNKNOWN`） | `HOLD`（`LICENSE-PENDING.md`） |
| `RIGHTS-DEPENDENCY-EXACT-SET` | `package-lock.json` 的 name/version/resolved/integrity/dev 與 `sbom.json` 1:1；`package.json` direct deps 全部匹配 | `PASS_LOCAL`（仍需 lock digest 與完整性檢查） |
| `RIGHTS-SBOM-FORMAT` | SPDX 或 CycloneDX 2020-12 合法 JSON + validator 輸出 | `PASS_LOCAL` 僅限自製 projection；正式為 `HOLD` |
| `RIGHTS-OSV` | OSV-Scanner 或核准 API 輸出，含 lockfile digest、DB snapshot/time、exit、無未核准 vulnerability | `NOT_RUN`／`HOLD` |
| `RIGHTS-REUSE` | `reuse lint` 或核准等價掃描，含完整 source/license header 與 raw report | `NOT_RUN`／`HOLD` |
| `RIGHTS-ASSET-EXACT-SET` | 實際 shipped asset inventory（至少 `public/**`、`dist/**` 非程式資產、實際 import 的 media/GLB/audio）與 `ASSET-MANIFEST.json` 1:1；`favicon.svg` 等不得漏列；每項有 origin/license/attribution/redistribution scope | `HOLD`（目前 manifest 未列 shipped `public/favicon.svg` 等） |
| `RIGHTS-ATTRIBUTION` | `THIRD_PARTY_NOTICES.md` 由 SBOM/asset manifest 推導，版本、license、attribution 同步 | `PARTIAL`／`HOLD` |
| `RIGHTS-LEGAL-REVIEW` | Owner/外部法律審查 receipt；如 Owner 明文 scope 不需要，必須有 `NOT_APPLICABLE_APPROVED` + 決策 | `HOLD`（除非 Owner 明確裁決） |

### 4.2 `verify_rights.py` 兩模式與 gate

- `--mode local`（預設，CI structural）：只檢查本地 exact-set 與 consistency；若有 pending/HOLD，回傳 0 僅代表「本地檢查完成」，輸出必須是 `LOCAL_STRUCTURAL_PASS_WITH_LICENSE_HOLD`，且 `can_claim_hg07_pass=false`。CI 的 job 名稱/註解不得寫成 HG07 PASS。
- `--mode release`：只要 `RIGHTS-OWNER-LICENSE` 非 `PASS`、OSV 非 `PASS`、REUSE 非 `PASS`、asset exact-set 非 `PASS`、notices 非 `PASS`，或任何 `UNKNOWN/QUARANTINE`，必須非零退出並回 `HG07_HOLD`。這是 release workflow 的唯一 rights gate。
- `verify_ambp.py` 交叉 gate：若 `license_status=OWNER_LICENSE_PENDING` 或 `rights-status.overall_status != PASS`，則任何文件／HUD／UI／claim 若出現 `HG07 PASS`、`HG07: PASS`、`formal rights accepted` 即 FAIL；若 `rights-status.json` 不存在，R4 structural verifier 不得把 HG07 視為 PASS。
- Exact-set 實作方向：`generate_sbom.py` 加入 `source_digests`（`package.json`、`package-lock.json`）並拒絕 duplicate package；`verify_rights.py` 解析 lock 套件集合與 SBOM、比對 `integrity/resolved/version`；`ASSET-MANIFEST.json` 改 v2（保留舊欄相容欄位），由 shipped inventory 生成而非手動空陣列；`package_apgge.py` 產出 asset list 與 package receipt 互驗。
- Quarantine：任何 `UNKNOWN` license、缺 attribution、未知第三方素材、OSV 未處理高危或 pending license，寫入 `AMBP/r4/quarantine.json`（`id, scope, reason, blocked_refs, exit_condition, owner`）；在 quarantine 解除前 `overall_status=HOLD`，release gate 必失敗。

---

## 5. Secret scan fail-closed contract

### 5.1 CLI 行為

- 新增 `--mode worktree|history|all`、`--policy <path>`、`--deny-file <path>`、`--out <path>`。`--deny-file` 一旦提供，檔案不存在／不可讀／空檔／無效即 exit 2，output verdict=`DENY_FILE_UNAVAILABLE`；不得 silent skip，也不得輸出檔案內容。內容只讀入記憶體比對。
- 掃描 universe：repo 內所有 tracked + 未忽略的工作樹檔案，以及 `--history` 下的所有可達 git blob；排除目錄必須來自 checked-in policy（預設 `.git/node_modules/.vite/dist` 僅在明確 policy 中），不得靠 suffix 白名單漏掉 `.env`、`.env.*`、extensionless、dotfiles、`*.pem`、`*.key`。所有未掃描檔案列入 `skipped[]`；`--mode release` 下任何未經 policy 核准的 skip 即 FAIL。
- 大型檔與二進位：改串流／分塊掃描；若確有 binary skip，要列出 `path/reason/bytes`，release 模式不允許未核准 skip；不可讀檔、symlink、dangling target 皆列入 HOLD，不得 `except OSError: continue`。
- Patterns：至少保留現有 GitHub fine/classic PAT、AWS access key、private key、Slack token，新增 JWT-like、常見 `api_key|token|secret|password` assignment 高熵偵測、PEM/憑證區塊、常見雲端 token prefix；規則有 `rules_version`。避免把一般文字當秘密，所有 finding 只記 `path/rule/line_number` 與可選 masked line hash，不記 secret 原文。

### 5.2 Report 與 history

Report 固定欄位：

`schema_version, tool_version, rules_version, mode, root, policy_digest, deny_file_used, files_scanned, bytes_scanned, commits_scanned, blobs_scanned, findings[], skipped[], verdict, claim_ceiling`

`verdict ∈ {CLEAN, HOLD_SECRET_FINDING, HOLD_SCAN_ERROR, DENY_FILE_UNAVAILABLE}`；只有 `findings=[]` 且無未核准 `skipped` 才可 `CLEAN`。history 模式輸出 `git rev-list` 範圍摘要（可存 commit 計數與 tip SHA），不得只掃目前工作樹而宣稱 history clean。

### 5.3 Gate

- CI / local gate：`--mode all`（若 shallow clone 無 history，CI 必須 `fetch-depth: 0` 或明確記 `HISTORY_NOT_SCANNED=HOLD`）；不得只靠 suffix 白名單。
- `verify_ambp.py`：檢查最新 secret-scan receipt schema、`verdict=CLEAN`、無未核准 skip、stdout/stderr 可重算；舊的無 metadata `CLEAN` 不得用來關閉 R4-F27/R3-F27。
- Mutation：fake token 放 `.ts`、`.env`、extensionless、>5MB chunk 邊界、git history commit；缺少 deny-file 必須非零；秘密值不得出現在 report/log；mutation 必須全部被抓到。

---

## 6. CI／ruleset／branch protection／release immutable contract

### 6.1 現況與不可假設

- 目前 `.github/workflows/validate.yml` 有 `permissions: contents: read`、SHA-pinned actions、`merge_group`、no-skip aggregate；但 workflow 內先執行 `build_r2_status.py` 與 `generate_sbom.py` 覆寫 tracked files，再 verify，會掩蓋 committed drift；最後只驗 `/tmp/delivery-manifest-ci.json`，不是 committed manifest。
- R3 raw readback：`branch_protected=false`、`rulesets count=0`、branch protection API 404、release `immutable=false`。在 R4 新 readback 前，所有 protected/immutable 宣稱皆為未證。
- GitHub rulesets/branch protection/release immutability 需要 repo administration 或相應權限；預設 `GITHUB_TOKEN` 未必能讀 rulesets。**可行方案**：以 Owner 授權的 readback script（本機或受保護 manual workflow，使用適當 read-only token）產生 raw JSON；PR CI 只驗已提交、未過期、與當前 SHA 綁定的 readback receipt，不把 untrusted PR 的 API 呼叫當證明。

### 6.2 Readback schema（`evidence/github/r4/remote-governance-readback.json`）

欄位：

`schema_version, captured_at, repository, request_commit, default_branch, main_sha, local_head_sha, main_matches_local, branch{protected,sha}, rulesets[{id,name,target,enforcement,conditions,bypass_actors,rules,required_status_checks[]}], branch_protection_api_status, required_checks[{context,integration_id,app_slug}], tags[{name,sha,protected}], releases[{id,tag_name,target_commitish,immutable,draft,prerelease,assets[{name,size,digest}]}], workflow_runs[{id,event,head_sha,status,conclusion,run_attempt,html_url}], check_runs[{name,head_sha,status,conclusion,app_slug,app_id}], verdict, holds[]`

每筆 API 回應附 `request_url`（去敏感 query）、`http_status`、`response_sha256`、raw body 路徑；絕不存 Authorization header。Receipt envelope 綁 `captured_at`、`request_commit`、`tool_version`。

### 6.3 Formal gate（`--require-protection`）

1. `main` 上有 active repository ruleset（target `branch`），其 `conditions.ref_name.include` 覆蓋 `~DEFAULT_BRANCH` 或 `refs/heads/main`。
2. ruleset 至少包含：
   - required status checks，context 精確包含 `.github/workflows/validate.yml` 的兩個 job check 名稱：`APGGE AMBP structural verification` 與 `APGGE AMBP gate`（若 workflow 改名，readback 與 gate 必須同步更新，否則 fail）；
   - `deletion` blocked；
   - `non_fast_forward` blocked；
   - `bypass_actors` 為空；若 Owner 以單人維運理由保留 bypass，readback 必須明示 actor 並在文件寫明，且不得宣稱「no bypass protected」。
3. 當前 `main_sha` 的 required check runs：`status=completed` 且 `conclusion=success`，且 `app_slug=github-actions`／預期 integration id 一致；`queued/in_progress/skipped/neutral/cancelled/stale` 一律 HOLD。
4. release：`immutable=true`、tag 指向核准 commit、tag ruleset 禁止 update/delete、release assets 與本地 package digest 一致；若 `immutable=false`，正式 immutable release gate HOLD，文件必須改寫為「tag 慣例不移動；非技術不可變」。
5. `branch_protection_api_status=404` 本身不必然 FAIL（若 ruleset 已生效），但 `rulesets=[]` 或 `protected=false` 且無 ruleset 覆蓋時必 FAIL。

### 6.4 Workflow 具體修補方向

- **先驗後生成：** `build_r2_status.py` / `generate_sbom.py` 增加 `--check` 或 `--out` 至 temp，CI 比對 committed files；禁止在 verify 前覆寫 tracked files。Clean rebuild 只放獨立 job/copy。
- **驗 committed manifest：** `python -B scripts/build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify --scope tracked --hash-policy text_lf_v1`；另加 `--check` 與 temp 比較，不過才失敗。
- **CI 環境 pin：** 以 `ubuntu-24.04` 取代 drifting `ubuntu-latest`；`actions/setup-python` 指定 `3.11.9`；Node 必須依 AES r12 要求 pin `24.24.0` 或由 Owner 核准 `24.19.0` 偏離並記錄在 binding table；actions 保留完整 SHA。
- **Secret/Rights 分層：** local CI 跑 `secret_scan.py --mode all`（需歷史時 fetch-depth: 0）與 `verify_rights.py --mode local`；release workflow 才跑 `--mode release`，且使用 protected environment + manual approval；不把 local exit 0 當 HG07 PASS。
- **Release workflow：** 獨立 `workflow_dispatch`/受保護 environment；最小權限 `contents: write` 只給 release job；release 前檢查 rights release、manifest/package exact-set、fresh remote readback、AES receipt；缺任何一項即失敗，不建立 release。
- **無 skip/neutral 規則：** 保留 aggregate `always()` 檢查 `needs.verify.result == 'success'`；檢查 `check_runs` 時拒 `skipped/neutral/cancelled/stale`，不得只看 workflow 綠燈。

---

## 7. Manifest LF normalization contract

### 7.1 Hash policy

- `schema_version=2`，`hash_policy="text_lf_v1"`；檔案清單依 POSIX relative path 排序，拒絕 absolute、`..`、symlink、重名（含 case-fold 衝突）。
- 文字檔判定：`.md,.txt,.json,.tsv,.py,.ts,.tsx,.js,.mjs,.cjs,.yml,.yaml,.html,.css,.svg,.xml,.toml,.ps1,.sh` 及 `LICENSE,README,AGENTS,Dockerfile,.gitignore,.gitattributes`；其餘為 binary（例如 `.png/ftl/zip`）。
- 文字檔：先做 byte-level `\r\n → \n`、`\r → \n` 正規化，再算 SHA-256；`bytes` 使用正規化後長度。二進位檔用 raw bytes。上層不得再做 Unicode normalization 或 locale 轉換。
- Manifest 頂層：`schema_version, hash_policy, root_label, file_count, total_bytes, files:[{path,kind:"text|binary",bytes,sha256}], manifest_digest`；`manifest_digest` 為排除自身的 canonical JSON SHA-256。Manifest 不含時間戳、絕對路徑、本機 runner 資訊（那些放 receipt envelope）。

### 7.2 Scope 與 CI

- `--scope tracked`（預設，committed manifest）以 `git ls-files -z` 列所有受版本控制檔案，排除 `DELIVERY-MANIFEST.json`；`--scope worktree` 供 release staging/package 使用，需列 untracked policy 或不含未核准檔。
- `verify()` 必須檢查：`file_count`/`total_bytes` 與列表一致、無重複 path、無 missing/unlisted、digest 正確、policy 正確；不能只比對 hash 欄位。
- `.gitattributes` 建議：`* text=auto eol=lf`，binary 類型明確 `binary`；CI 在 fresh checkout 驗 committed manifest；mutation 必須包含「LF clone 與 CRLF worktree 得到同 digest」。

---

## 8. Receipt envelope contract

### 8.1 必要欄位（`AMBP/contracts/receipt.schema.json`）

```json
{
  "schema_version": 1,
  "receipt_id": "r4-<script>-<short>",
  "producer": {
    "kind": "script|cli|api|browser",
    "name": "scripts/verify_rights.py",
    "version": "0.1.1",
    "argv_redacted": ["python", "-B", "scripts/verify_rights.py", "--mode", "local"]
  },
  "subject": {
    "kind": "commit|worktree|candidate",
    "repo": "shw097-team/APGGE",
    "commit_sha": "<40-hex or null>",
    "worktree_digest": "<digest or null>",
    "candidate_digest": "<digest or null>",
    "input_digests": [{"path": "package-lock.json", "sha256": "<hex>"}]
  },
  "runner": {
    "env_class": "LOCAL_DEVELOPER|LOCAL_TEST_ENV|GITHUB_ACTIONS|AES_TRUSTED_RUNNER",
    "host_id_hash": "<sha256 of host identifier or null>",
    "run_id": "<CI run id or null>",
    "run_attempt": 1,
    "tool_versions": {"python": "3.11.9", "node": "24.19.0"}
  },
  "command": {
    "cwd": "C:/Projects/Agent_Workspace/APGGE_Workspace",
    "exit_code": 0,
    "timeout": false,
    "started_at": "ISO-8601",
    "finished_at": "ISO-8601",
    "duration_ms": 123
  },
  "raw": [
    {"path": "evidence/loop/r4/<raw>.json", "sha256": "<hex>", "bytes": 1234, "content_type": "application/json"}
  ],
  "result": {
    "verdict": "STRUCTURAL_PASS_ONLY",
    "ok": true,
    "reason_codes": [],
    "claim_ceiling": "TEST_ENV_ONLY"
  },
  "authority": {
    "can_accept_mission": false,
    "host_authenticity_verified": false,
    "release_authorized": false
  },
  "redaction": {
    "secrets_removed": true,
    "argv_redacted": true,
    "note": "no token/credential in argv, stdout, stderr or receipt"
  },
  "receipt_digest": "<sha256 of canonical JSON without receipt_digest>"
}
```

### 8.2 Gate

- 所有 R4 關鍵輸出（doctor、compile、build、unit、E2E、verify、mutations、rights、secret、manifest、package、remote readback）都必須有 envelope；無 envelope 的 raw 文字只能當輔助證據，不能關閉 gate。
- `subject.commit_sha` 對當前 candidate 必須等於 `git rev-parse HEAD`；`worktree` envelope 不得支持 formal release；`runner.env_class != AES_TRUSTED_RUNNER` 時 `authority.can_accept_mission` 必須 false。
- `raw[].path` 存在且 sha 重算一致；`command.exit_code` 與 verdict 不得矛盾（例如 exit 1 卻 `ok=true`）；`receipt_digest` 重算一致。
- 任何提交到 repo 的 receipt 都要先過 secret scan；`argv_redacted` 不得包含 `--token` 值、Authorization、credential path 內容。

---

## 9. 單一 Owner／Main、無第二 scheduler、治理過重限制

### 9.1 權限與寫入邊界

- **Owner 單一來源：** `owners-raci.tsv` 與 `goal-card.json` 的 `owner=user`；Owner 保留 license、scope change、外部 provider 授權、公開 release、預算/憑證與 AES 外部驗收；工具與腳本不可代替 Owner 決策。
- **Main 唯一 canonical writer：** `AMBP/**`、`orchestration/**`、`scripts/**`、`evidence/loop/r4/**`、`DELIVERY-MANIFEST.json` 只由 Main 合併。子代理 lane 只能寫 `workstreams/loop-r4/<lane>*.md`；R4 verifier 要以 `git diff --name-only` 對 lane write scope 做 prefix 檢查，跨 lane 寫入即 FAIL。
- **無第二 scheduler：** 不新增 daemon、cron、state DB、queue worker、mission state machine；`orchestration/` 只放可審查的 Goal/Plan/DAG/JIT/HARNESS 投影。Verifier 檢查：`authority=AES_ONLY`、僅一個 `MAIN` lane、`orchestration` 無可執行 `.py/.js/.ts` scheduler、`package.json` 無 orchestration daemon 依賴、無額外狀態資料庫。
- **Native E2E／無人值守：** 單一 command entrypoint（例如 `python -B scripts/run_r4_gates.py --profile local`）需無互動提示、固定 seed、system temp dir（不可建在 repo 內）、逾時、fail-closed、輸出 envelope；mutation temp 必須在系統 temp，並讓 legacy `copy_repo` ignore `.product-mut-*`；E2E 只算 local Chrome/SwiftShader smoke，不外推 target GPU。

### 9.2 治理過重限制（硬上限）

1. **一個事實、一個 canonical locator：** `toolchain-bindings.tsv` 管 binding；`trc-ledger.json` 管 TRC；`rights-status.json` 管 HG07；`remote-governance-readback.json` 管 CI 保護；其他文件只引用，不複製完整狀態。禁止同時手改 generator 與 generated TSV。
2. **每個新表必須被機器消費：** 新 TSV/JSON 至少被一個 verifier 讀取、至少有一個 negative mutation；否則不得新增，避免治理文件堆積。
3. **歷史與 current 分離：** `orchestration/current.json`（或 README current pointer）只指向 `loop-r4`；`loop-r2`/`loop-r3` 標 `HISTORICAL`，其舊 claim 不納入 current lint。任何「current」宣稱只讀 pointer 指向的檔案。
4. **三層 gate profile：**
   - `local`：契約/schema/置換、build/unit/E2E smoke、mutations、claims、secret、manifest（tracked）。不要求外部 provider/OSV/REUSE；缺外部證據固定輸出 `HOLD`，但不得阻止 local 施工。
   - `release`：再加上 rights `--mode release`、committed manifest/package exact-set、OSV/REUSE、ruleset/release readback、Owner release 授權。
   - `aes`：只接受 authentic AES trusted runner／FSAR／same-digest Mission receipt；本地腳本不可自簽。
5. **狀態與預算：** task-list 的 `DONE` 只表示本地工作完成，和 acceptance 狀態分欄；同一 root cause 最多 2 種策略，無新證據即停止；不得以重複跑相同 gate 或大量新增報表假裝進展。
6. **升格規則：** 只有 `verify_r4`（含 mutation）全綠、無 open contradiction 後，Main 才可寫 `AMBP/r4/STATUS.json`：`status=PRIMARY_EXECUTABLE_CONSTRUCTION_BASELINE`、`construction_authorized=true`、`formal_acceptance=FAIL_CLOSED`、`can_accept_mission=false`。這是「主用＋可執行施工」的升格，不是產品正式接受。

---

## 10. 建議 machine-readable tables / fields

| 檔案 | 類型 | 必要欄位／說明 | Verifier 讀取 |
|---|---|---|---|
| `AMBP/acceptance/toolchain-coverage.tsv` | 更新 | 原 12 欄 + `layer, selected_version, observed_version, binding_ref, evidence_level, trc_ref, quarantine_ref, claim_ceiling` | exact IDs、required names、EXTRA 保留、trc_ref 1:1 |
| `AMBP/r4/toolchain-bindings.tsv` | 新增 | `binding_id, component, layer, selected_version, profile_binding, mounted_versions, mounted_tree_sha256, expected_tree_sha256, override_used, default_doctor, explicit_doctor, parity_state, owner_decision, evidence_refs` | CKRS/AES/Compiler/FDE 交叉一致、不得把 drift 寫成 bound/unbound 單一真相 |
| `AMBP/r4/trc-ledger.json` | 新增/取代 | schema v2；`tools[]` 每列 `tool_id, layer, state, selection, pin, probe, consume, rollback, quarantine, evidence, claim_ceiling` | 狀態門檻、raw receipt、1:1 coverage、quarantine 禁止消費 |
| `AMBP/r4/rights-status.json` | 新增 | `hard_gate, overall_status, can_claim_hg07_pass, subgates[], claim_ceiling` | 無正式 PASS 不得 allow claim；release mode fail-closed |
| `AMBP/r4/workflow-execution-status.tsv` | 新增 | 沿用 `id, workflow, status, evidence, gap`；WF-03、05、08、13、18 以 R4 證據更新；`WF-08` 可標 `FAIL_CLOSED_LOCAL`，`WF-13` 保持 `HOLD` | 不把 local DONE 當 formal PASS；狀態集合枚舉 |
| `AMBP/r4/REMEDIATION-STATUS.tsv` | 新增 | `finding_id, state, evidence, owner, next_gate`；涵蓋 R3-F01..F28 | 全 finding 有 disposition，不得沉默丟失 |
| `AMBP/r4/quarantine.json` | 新增 | `id, scope, reason, blocked_refs, exit_condition, owner` | quarantine 與 release scope 互斥 |
| `AMBP/contracts/receipt.schema.json` | 新增 | 8.1 envelope JSON Schema 2020-12 | 所有 receipt 驗證 digest/commit/exit |
| `AMBP/contracts/trc-ledger.schema.json` | 新增 | 3.2 schema + per-state `allOf/if-then` | TRC gate |
| `AMBP/contracts/rights-status.schema.json` | 新增 | subgate 狀態枚舉、HG07 聚合 | rights gate |
| `AMBP/contracts/remote-governance-readback.schema.json` | 新增 | 6.2 readback 欄位 | CI/保護/immutable gate |
| `AMBP/acceptance/workflow-capabilities.tsv` | 更新 evidence/fail_closed | WF-03、05、08、13、18 指向 R4 tables；保留 18 workflow 全量 | 不擴張 scheduler；只更新證據與 fail-closed 規則 |
| `AMBP/r4/STATUS.json` | 新增 | `revision, status, construction_authorized, formal_acceptance, can_accept_mission, claim_ceiling, evidence` | 升格 gate；必須 `formal_acceptance=FAIL_CLOSED` |

---

## 11. Mutation／破壞性缺漏／回歸 Oracle 清單

以下 mutation 應放入 R4 結構突變 suite（隔離 temp copy；不得改 canonical），每一項必須讓 verifier 非零退出且 reason 對應：

1. **Coverage/gen parity：** 刪 `EXTRA-01`、刪 `CTL-12`、把 `CTL-05` 改回 `AES-CKRS 0.7.0`、改 `CTL-03` 成 `0.5.0 executable`、把 `state` 改 `SELECTED_QUALIFIED`；或讓 generator 輸出 50 列，temp parity 必須 FAIL。
2. **Binding drift：** 把 `BND-CKRS-06` 的 `profile_binding` 改 `0.6.0` 或 `override_used=false`，但 default doctor 仍 `BINDING_MISMATCH`；或在任何 current 文件寫「0.7.0 未綁」；必須 FAIL。
3. **TRC 結構：** 刪 ledger 一列、重複 `tool_id`、`PROBED` 移掉 `probe.exit_code`、`CONSUMED` 移掉 `consumer_refs`、`QUARANTINED` 改 `ACTIVE`、把 `DEFERRED` 改 `QUALIFIED`、raw receipt sha 改錯、argv 放 token；全部 FAIL。
4. **Rights/HG07：** license pending 時把 `overall_status` 改 `PASS` 或 `can_claim_hg07_pass=true`、SBOM 刪一 package、lock 加一 package、license 改 `UNKNOWN`、asset manifest 漏 `public/favicon.svg`、notices 版本不同步、release mode 下仍回 0；全部 FAIL/HOLD。
5. **Secret scan：** 在 `.ts`、`.env`、extensionless、>5MB 邊界、git history 注入 fake token；`--deny-file` 指不存在路徑；不可讀檔；policy 外 skip；report 洩漏 token 原文；全部 FAIL/HOLD，且 stdout/log 不得出現 secret。
6. **CI/protection：** readback `protected=false`、`rulesets=[]`、`branch_protection_api_status=404`、required check 僅 `skipped`/`neutral`/`cancelled`、app_slug 非 `github-actions`、stale commit SHA、release `immutable=false`；在 `--require-protection` 下全部 HOLD；文件若寫 protected/immutable 必須 FAIL。
7. **Manifest：** 將全部文字改 CRLF 後 verify（必須 PASS）；改一 byte、刪檔、新檔、重複 path、`manifest_digest` 錯、`file_count/total_bytes` 錯、`--scope tracked` 下漏 tracked 檔；全部 FAIL；LF/CRLF 必須同 digest。
8. **Receipt envelope：** 移除 `subject.commit_sha`、換舊 SHA、移除 `raw.sha256`、exit 1 卻 ok true、`env_class=LOCAL_TEST_ENV` 卻 `can_accept_mission=true`、`receipt_digest` 錯、argv 洩漏 token；全部 FAIL。
9. **Governance 過重／控制面：** 新增第二個 `MAIN` lane、lane 重疊 scope、`orchestration` 放 scheduler 腳本、新增 daemon 依賴、current pointer 仍指 loop-r3、歷史 r2 舊 claim 被當 current；全部 FAIL。
10. **Source reverse/coverage：** 刪 `REMEDIATION-STATUS.tsv` 一列、R3-F19/F22/F24/F27 無 disposition、`workflow-capabilities.tsv` 少一個 WF、`risk-register.tsv` 移除 CR01/CR10/CR11/CR17/CR18；全部 FAIL。任何 `HOLD` 若被改 `PASS` 而無 formal evidence 亦 FAIL。
11. **Package/manifest 整合：** source/evidence zip 漏 `DELIVERY-MANIFEST.json`、`AMBP/r4/trc-ledger.json`、`AMBP/r4/rights-status.json` 或 receipt schema；package receipt 與 manifest digest 不一致；全部 FAIL。

### 11.1 正向 regression Oracle

- 以系統 temp 複製 repo，故意把文字轉 CRLF，`build_manifest --verify --scope tracked` 仍 PASS。
- `python -B scripts/build_ambp_artifacts.py` 在 temp copy 執行後，工具表仍 60+ 列、含 `EXTRA-01..10`、CTL-05/CTL-12/CTL-13 狀態與 canonical 一致，`verify_ambp.py` PASS（且仍 `STRUCTURAL_PASS_ONLY`）。
- `python -B scripts/verify_rights.py --mode local` exit 0 時輸出必須是 `LOCAL_STRUCTURAL_PASS_WITH_LICENSE_HOLD` 且 `can_claim_hg07_pass=false`；`--mode release` 必須非零（除非所有正式 evidence 已補齊）。
- 以本機 Chrome/SwiftShader 跑 build/unit/E2E 得到新鮮 local receipt；`host_authenticity_verified=false`、`can_accept_mission=false`；不得因 assertion 全綠而把 HG08/HG09/HG10/HG12/HG15 改 PASS。

---

## 12. 實作順序（給 Main 的最小施工建議）

1. **先修真相，不先擴 provider：** 更新 `scripts/build_ambp_artifacts.py` 的 `TOOLS`/`HOSTS`（至少 60 列 + CTL-12/CTL-13 + EXTRA 保留），加入 temp parity；同步 `verify_ambp.py` 的 exact-set 與 cross-table 檢查。不要把舊 r2 歷史檔直接重寫；以 `AMBP/r4` overlay + current pointer 呈現。
2. **建立 R4 表與 schema：** `toolchain-bindings.tsv`、`trc-ledger.json`、`rights-status.json`、`quarantine.json`、`remediation-status.tsv`、receipt schema；更新 `toolchain-coverage.tsv` 新欄與 CTL 列；`workflow-execution-status.tsv` 明確標 FSOC/rights/CI/Mission HOLD。
3. **修 verifier 與 generators：** `verify_ambp.py` 新增 `validate_r4`（schema + binding/trc/rights claim lint）；`build_r2_status.py` 或 R4 status builder 由 status-inputs 推導；`build_manifest.py` 做 `text_lf_v1`、tracked scope、count/total 檢查；`verify_claims.py` 擴展 current files + runtime HUD 字串 + 「0.7.0 未綁/HG07 PASS/immutable/protected」矛盾掃描。
4. **修 rights/secret/CI：** `verify_rights.py` 加 release mode/exact-set；`secret_scan.py` fail-closed + metadata + history + mutation；workflow 先驗 committed files、不覆寫 tracked files、驗 committed manifest；remote readback script + schema（以 Owner 授權 readback 或受保護 manual workflow）。
5. **補 mutation 與新鮮證據：** 完成第 11 節 mutation；在 system temp 重跑 generator parity/CRLF manifest/secret fixtures/CI readback negative；以 envelope 收集證據；最後才寫 `AMBP/r4/STATUS.json` 升格為主用施工基線。
6. **保留的 HOLD：** Owner license、OSV、REUSE、asset exact-set（目前缺 `favicon.svg`）、protected/ruleset、release immutable、CKRS default binding、Compiler 0.5 executable/FDE tree、AES FSAR/Mission Gate。未取得正式證據前不得把它們改 PASS，也不得用 CI 綠燈或 local structural check 替代。

---

## 13. 本 Lane 的交付邊界

- 本檔只提出設計與 gate；未修改 `AMBP/acceptance/*`、`scripts/*`、`.github/*`、任何產品代碼或憑證。
- 所有未執行之新 gate 結果標 `UNVERIFIED / DESIGN_ONLY`；既有 R3 結果僅作事實依據。
- 給 Main 的核心優先序：**CTL-03/05/12/13 分層 + binding truth + TRC v2 + rights/secret/CI/manifest fail-closed + generator parity**；完成後才進入 provider qualification 與全量施工。
