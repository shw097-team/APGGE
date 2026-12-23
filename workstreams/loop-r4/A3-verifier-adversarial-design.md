# Lane A3 — APGGE AMBP R4 Verifier／Mutation／反向來源與證據綁定對抗設計

- **Lane**：A3（verifier、destructive mutation、反向來源、覆蓋、漂移與證據綁定 adversarial design）
- **範圍**：唯讀檢查 `scripts/verify_ambp.py`、`scripts/test_mutations.py`、`scripts/verify_claims.py`、`scripts/verify_rights.py`、`scripts/secret_scan.py`、`scripts/build_manifest.py`、現行 `AMBP/acceptance/*`、`AMBP/r3/*`、`docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md` 與 R3 lane 證據；本檔為唯一寫入。
- **觀察基線**：本地 `HEAD=bb28c016a64c05cda7e7f1a2a88cc5a266dec99e`；R1/R2/R3 為現行 canonical overlay，`AMBP/r4/` 尚不存在。
- **邊界**：本檔是 **DESIGN ONLY**，不是 R4 已實作或已驗證的證據；不修改 canonical、不執行 commit/push、不讀取憑證。所有本地判定上限仍為 `TEST_ENV_ONLY`／`STRUCTURAL_PASS_ONLY`；`can_accept_mission=false`、`host_authenticity_verified=false`。

---

## 0. 設計裁決與現況缺口

### 0.1 現行 verifier 的主要缺口（唯讀 FACT）

1. `scripts/verify_ambp.py` 目前只驗到 R2：bundle 6 成員、acceptance 表、governance、3 個 source、docs/contracts、loop-r2；它沒有 R3 的 28 個 findings／10 個 remediation task／15 個 HG closure rows，也沒有 R4 的 authorization、scope-stage、PG triage、TRC、compiler provenance 或 receipt binding。
2. `verify_ambp.py` 以欄位子集、列數下限或 `>=60`、`>=45` 為主，未能防止等值 replacement、順序變更、重複 ID、額外 orphan row、虛假 `EVIDENCE`、髒路徑或「表上有狀態但 raw case 無檔」。
3. 現行 35/15/60 是 R2 人工投影；`scripts/build_r2_status.py` 以硬編碼字典／模板產生，上游 122 cases、35 requirements、60 PG 全部仍為 `NOT_RUN`。R4 必須把它們與 raw case／receipt 綁定，且不得把人工投影升格為正式 PASS。
4. `scripts/test_mutations.py` 只有 49 個 legacy structural mutations（M01–M50，歷史上跳過 M41），沒有 R3/R4 destructive mutations；`test_product_mutations.py` 會把 `.product-mut-*` 建在 repo 內，與 `copy_repo()` 併跑時有 R3-F26 競態。
5. `verify_claims.py` 僅掃固定文件／固定片語；沒有掃 runtime HUD／UI 字串，也未檢查 R3/R4 新宣稱（例如「正式接受」「全部 PG 已消費」「B/C 完成」）。`verify_rights.py` 在 license pending 時仍 exit 0；它是 local structural lint，不可當 HG07 PASS。`secret_scan.py` 的 `--deny-file` 缺失會靜默忽略、suffix 白名單漏 `.env`／無副檔名、跳過 >5MB 與 git history。`build_manifest.py` 直接對工作樹 bytes 雜湊，無 LF 正規化、無 commit/run binding、CI 只驗新 manifest。
6. R4 必須新增的是一個**可審計、fail-closed、可重算、不可自證正式接受**的驗證層；不是再造 scheduler、daemon、task store 或第四 runtime。

### 0.2 五個不可違反的設計公理

1. **Fail-closed**：任何解析錯誤、缺檔、多檔、空值、非法 enum、未知 ID、重複 ID、破鏈、digest 不符、stale commit、未經批准 N/A 或無法驗證的外部宣稱，全部淘汰；不得以「部分通過」或加權分數補償。
2. **Exact-set／mapping closure**：固定 ID 宇宙必須 exact equality；不是子集，也不是 `>=`。每個列出的 ID 都要有歸屬；每個引用都要解析；沒有 orphan。
3. **證據鏈單向且無循環**：source digest → compiler provenance → bundle digest → scope contract → authorization → status inputs／raw receipts → delivery manifest digest → candidate commit → remote readback。不得把「最後一步」的 commit SHA 塞回同一個 manifest 造成自指循環（見 §5.4）。
4. **Stage 不是 scope shrink**：R4 允許 S0–S6 分階段施工；最終 obligational universe 永遠是完整集合。`DEFER`、`HOLD`、`BLOCKED_EXTERNAL` 只改時間／狀態，不改最終義務；只有經獨立批准且 digest 綁定的 `N/A` 例外可以關閉「不適用」。
5. **宣稱邊界固定**：R4 authorization 只授權「主用 + 可執行施工」與本地研究，不是 AES Mission Acceptance、不是 release 授權、不是 rights/HG07 通過。verifier 永遠回傳 `STRUCTURAL_PASS_ONLY`，並固定 `can_accept_mission=false`、`product_release_authorized=false`、`host_authenticity_verified=false`。

---

## 1. 新版 verifier 必須檢查的契約

### 1.1 通用 parser 與 fail-closed 前置

- TSV：要求**完整且順序固定的表頭**（不是 `DictReader` 後的子集檢查）；拒絕對角、缺欄、多欄、重複欄名、短列、長列、空列、重複 `id`、BOM 以外的不可見控制字元。
- JSON：要求 UTF-8、物件／陣列形狀、必要鍵、型別、允許 enum、沒有 unknown keys（除非 schema 明列 `extensions`）；每份 receipt／manifest 均有 `schema_version`。
- Path：必須為 repo 內相對 POSIX 路徑；拒絕絕對路徑、磁碟機、`..`、symlink、junction、指向 repo 外的路徑；存在性與 regular-file 檢查。
- Digest：所有 SHA-256 必須是小寫 64 位 hex；文字檔使用 `text_lf` 正規化（把 CRLF/CR 轉 LF 後 UTF-8 bytes）並記錄 `hash_policy`；二進位使用原始 bytes。所有 digest 必須由 verifier 重算，不接受表內自報。
- 時間：ISO-8601 且帶 timezone；`started_at <= finished_at`；不接受只有日期或無時區。
- Placeholder：沿用並擴充 `FORBIDDEN_MARKERS`（`TODO:`、`TBD:`、`FIXME:`、`lorem ipsum`、`[insert here]`、`{{TODO}}` 及 R4 未填欄位），canonical 與 R4 證據不得含未解佔位符。
- 狀態：使用封閉 enum；禁止裸 `PASS`、`FORMAL_PASS`、`MISSION_ACCEPTED`、`RELEASE_AUTHORIZED`。錯誤如有 `blocker/HOLD`，總結必須 `FAIL_CLOSED`。

### 1.2 Exact counts 與 ID sets（canonical 不可靜默改動）

#### A. 凍結的 R1/R2/R3 基線

| 檔案／集合 | 精確數量 | 精確 ID 宇宙 | 必須條件 |
|---|---:|---|---|
| `acceptance/intents.tsv` | 16 | `I01`…`I16` | unique；`intent`、`work_packages`、`hard_gates` 非空；引用皆存在 |
| `acceptance/requirements.tsv` | 35 | `REQ-APGGE-001`…`REQ-APGGE-035` | exact set；每個 requirement 欄位非空；intent/HG/WP/PG 引用合法 |
| `acceptance/hard-gates.tsv` | 15 | `HG01`…`HG15` | exact order set；`exact_acceptance_and_raw` 與 `must_reject` 非空 |
| `acceptance/work-packages.tsv` | 26 | `WP00`…`WP23` ∪ `{WP08a, WP13a}` | 24 個主 WP 加 2 個 split；不可把 split 刪除或合併 |
| `acceptance/pg-capabilities.tsv` | 60 | `PG01`…`PG60` | exact set；state baseline 全 `NOT_RUN`；每列 locator 可解析 |
| `acceptance/cases.tsv` | 122 | 見下 9 組精確集合 | unique；state baseline 全 `NOT_RUN`；每個 raw path 安全 |
| `acceptance/traceability-matrix.tsv` | 122 | 一對一 `case_id` | 與 cases 形成 1:1 bijection；req/gate/task 三元組一致 |
| `acceptance/toolchain-coverage.tsv` | 60 | `CTL-01..11` (11)、`WEB-01..06` (6)、`ASSET-01..10` (10)、`GAME-01..04` (4)、`AUDIO-01` (1)、`UI-01` (1)、`FX-01` (1)、`QA-01..07` (7)、`AI-01..02` (2)、`STD-01..06` (6)、`WORK-01` (1)、`EXTRA-01..10` (10) | exact set；id/name unique；owner、state、rollback、anti_degrade、qualification_evidence 均非空 |
| `acceptance/historical-tool-index.tsv` | 305 | `HIST-001`…`HIST-305` | exact set；name 與 disposition 非空 |
| `acceptance/legacy-q-routing.tsv` | 60 | 60 個 unique `legacy_id` | obligation 非空；`new_route` 必須解析到 `HG01..HG15` |
| `acceptance/workflow-capabilities.tsv` | 18 | `WF-01`…`WF-18` | 15 個必要能力詞彙仍齊全；owner/evidence/fail_closed 非空 |
| `acceptance/oracles.tsv` | 6 | `O1`…`O6` | exact set／順序；method/evidence 非空 |
| `acceptance/risk-register.tsv` | 20 | `CR01`…`CR20` | exact set；closure evidence 與 degrade 非空 |
| `acceptance/owners-raci.tsv` | 8 | `Owner`、`Main`、`Worker/Maker`、`Researcher`、`Reviewer/FSAR`、`AES Control Plane`、`FDE Deliver`、`Publisher` | exact role set；只有 `Owner=user`；`Main` 唯一 canonical writer；`Reviewer/FSAR` 不得寫 candidate／自簽 |
| `r3/FINDINGS.tsv` | 28 | `R3-F01`…`R3-F28` | exact set；severity/status/evidence/root_cause/remediation/wp/oracle 非空；狀態不得無証變 CLOSED |
| `r3/REMEDIATION-PLAN.tsv` | 10 | `R3-00`…`R3-09` | 涵蓋 7 個 Wave（`Wave 0`…`Wave 6`）；depends_on 合法、acyclic |
| `r3/HARD-GATES-CLOSURE.tsv` | 15 | `HG01`…`HG15` | 與 hard-gates exact 對應；blocking_findings 全解析到 `R3-F01..F28` |
| `r3/RESIDUAL-HOLDS.md` | 至少 15 個 hold | `H-R3-01`…`H-R3-15` | 不得把 hold 改成已結案而無新證據 |

`cases.tsv` 的 122 個精確分組：

- `AC-REQ-001`…`AC-REQ-035`：35
- `AC-HG-01`…`AC-HG-15`：15
- `AC-WP00`…`AC-WP23` ∪ `{AC-WP08a, AC-WP13a}`：26
- `AC-PG-GEOMETRY`、`AC-PG-MATERIAL`、`AC-PG-ENVIRONMENT`、`AC-PG-LIGHTING`、`AC-PG-ANIMATION`、`AC-PG-PRODUCTION`：6
- `AC-BENCH-A`、`AC-BENCH-B`、`AC-BENCH-C`：3
- `AC-T01`…`AC-T24`：24
- `AC-TOOL-01`…`AC-TOOL-05`：5
- `AC-GOV-01`…`AC-GOV-04`：4
- `AC-EDL-01`…`AC-EDL-04`：4

總數必須恰為 `35+15+26+6+3+24+5+4+4=122`；任何缺一、加一、重複、改名或分組漂移都 FAIL。

#### B. R4 additive overlay 的建議精確結構

R4 以 additive overlay 落地，不重寫 r1/r2/r3 凍結檔。下列為 verifier 必須支援的精確契約（名稱可由 Main 一次性選定，但一經採用不得並存別名）：

| 建議檔案 | 精確形狀 | 用途 |
|---|---|---|
| `AMBP/r4/AUTHORIZATION.json` | 1 個授權物件 | Owner 對 R4「主用＋可執行施工」授權；不授權 release／正式 Mission |
| `AMBP/r4/SCOPE-CONTRACT.json` | 7 stages `S0..S6`；final scope 精確集合見 §1.4 | stage 與 final-scope 唯一來源；`scope_shrink_allowed=false` |
| `AMBP/r4/STAGE-PLAN.tsv` | stage rows 7 個；task ID 集合以 SCOPE-CONTRACT 明列為 exact set | 每 task 有 owner、write_scope、depends_on、exit_evidence、blocker_ref |
| `AMBP/r4/R3-CLOSURE.tsv` | 28 | 一列一 `R3-F01..F28`；status、evidence_refs、digest、owner、stage |
| `AMBP/r4/PG-TRIAGE.tsv` | 60 | 一列一 `PG01..PG60`；required／approved N/A／HOLD 與 runtime evidence |
| `AMBP/r4/TRC-LEDGER.json` | 60 核心 coverage IDs 一對一 | 每個工具／技術／選型的 named/pinned/probed/consumed/rollback 狀態 |
| `AMBP/r4/TOOLCHAIN-BINDING.json` | 1 個 binding 物件 | 綁定實際 AES／CKRS／Compiler runtime 版本與 tree hash；不得用快取路徑當 identity |
| `AMBP/r4/STATUS-INPUTS.json` | 138 筆（35 REQ + 15 HG + 60 PG + 28 findings） | 每筆 status 的 raw receipt／evidence／run／commit 綁定輸入 |
| `AMBP/r4/STATUS.json` | 由上述 138 筆 deterministic 投影 | 不可手改；verifier 重算比對；不得加入正式 PASS |

### 1.3 Mapping closure 與覆蓋不變量

1. **Intent → Requirement → Case → Traceability → Evidence**：`I01..I16` 全部至少被一個 REQ 引用；REQ 全部至少有一個 `AC-REQ-*`、至少一個 HG、至少一個 WP；`traceability-matrix.tsv` 每個 `case_id` 恰一次且與 `cases.tsv` 集合相等；每列 `requirement_id` 在該 case 的 `requirement_ids` 內；`gate` 與 `task_id` 完全一致。
2. **REQ → PG**：`REQ-APGGE-012` 與 `REQ-APGGE-034` 的 `pg_ids` 必須精確覆蓋 `PG01..PG60`；所有 REQ 的 `pg_ids` 只可指向存在的 PG；全部 60 個 PG 至少出現在一個 requirement。
3. **Case → HG/WP/PG**：15 個 HG 全部有 case；26 個 WP 全部有 case；6 個 PG group case 的 `capability_ids` 必須精確等於：GEOMETRY `PG01..PG10`、MATERIAL `PG11..PG20`、ENVIRONMENT `PG21..PG30`、LIGHTING `PG31..PG40`、ANIMATION `PG41..PG50`、PRODUCTION `PG51..PG60`；任何一組少一或多一都 FAIL。
4. **Benchmark 防替代**：`AC-BENCH-A`、`AC-BENCH-B`、`AC-BENCH-C` 必須三案並存且狀態不可互相引用為替代；R3-F03/F04 所稱 Web Windforge ≠ B、Signal Vault ≠ C 必須在 R4 文件與 runtime 字串一致。
5. **R3 findings → closure**：28 個 `R3-F*` 每個至少映射到 1 個合法 WP、1 個 HG／oracle、1 個 R4 stage/task、1 個 evidence locator；`OPEN`／`HOLD`／`BLOCKED_EXTERNAL` 不得被計入 PASS；所有 `blocking_findings` 字串解析。
6. **Negative contract 具體化**：當 `AC-T01..AC-T24` 狀態不是 `NOT_RUN`，每個 raw fixture 必須存在且 24 份 fixture 的內容 digest 不得全同；不得只憑同一通用模板稱 24 個獨立負測通過。
7. **每種 obligation 都有 owner/evidence/exit**：`workflow-capabilities`、`risk-register`、`toolchain-coverage`、`historical-tool-index`、`legacy-q-routing` 全部不得有 orphan；`reviewer`、`publisher`、`AES Control Plane` 角色不可被 maker 兼任。

### 1.4 Stage／final scope 的精確規則

`SCOPE-CONTRACT.json` 至少包含：

```json
{
  "schema_version": 1,
  "mission_id": "APGGE",
  "staging_allowed": true,
  "full_scope_required": true,
  "scope_shrink_allowed": false,
  "stage_ids": ["S0","S1","S2","S3","S4","S5","S6"],
  "final_scope": {
    "requirements": {"count": 35, "ids": "REQ-APGGE-001..035"},
    "hard_gates": {"count": 15, "ids": "HG01..HG15"},
    "work_packages": {"count": 26, "ids": "WP00..WP23 + WP08a + WP13a"},
    "pg_capabilities": {"count": 60, "ids": "PG01..PG60"},
    "benchmarks": {"count": 3, "ids": ["A","B","C"]},
    "oracles": {"count": 6, "ids": ["O1","O2","O3","O4","O5","O6"]},
    "r3_findings": {"count": 28, "ids": "R3-F01..R3-F28"}
  }
}
```

驗證規則：

- `stage_ids` 必須精確為 7 個 `S0..S6`；不可多、不可少、不可改名後留下別名。
- `final_scope` 每個集合必須與 canonical 精確相等；不允許以「reference slice」「目前 prototype」「後續版本」為理由刪除任何一招。
- `STAGE-PLAN.tsv` 的 task 形成合法 acyclic DAG：所有 root 可達、每個 dep 存在、無 self-dependency、無 orphan；所有 task 必須有 `owner`、`write_scope`、`exit_oracle`、`evidence_ref`、`stop_fail`。
- 每個 final-scope item 至少被一個 stage 的 `closes` 宣告覆蓋；總 union 必須等於 final universe；`S6` 必須是 final closure stage，包含 15 HG、3 benchmarks、26 WP 的 closure disposition（可為 `PARTIAL/HOLD`，但不可失蹤）。
- `required_for_final` 對於 canonical item 永遠為 `true`；`deferred`、`conditional`、`blocked_external` 只能出現在 `execution_state`，不可出現在 final membership。PG 的 `NOT_APPLICABLE` 必須以 `final_obligation=APPROVED_NA` 留下，不可從清單刪除。
- `scope_shrink_allowed` 必須精確為 `false`；`full_scope_required` 必須精確為 `true`；任何 `scope_out` 若包含 canonical final item 即 FAIL。

### 1.5 Status、raw case 與 evidence provenance

- `STATUS-INPUTS.json` 必須精確 138 筆，key 集合為：
  - 35 `REQ-APGGE-001..035`
  - 15 `HG01..HG15`
  - 60 `PG01..PG60`
  - 28 `R3-F01..F28`
- 每筆必要欄位：`id`、`kind`、`status`、`evidence_refs[]`、`raw_refs[]`、`run_id`、`commit_sha`、`reviewer`、`rationale`、`captured_at`。不得空、不得只有 glob、不得同一 `(kind,id)` 重複。
- 狀態 enum（依 kind 封閉，禁止裸 PASS）：
  - REQ：`NOT_RUN`、`PASS_LOCAL`、`PARTIAL`、`FAIL`、`NOT_VERIFIED`、`HOLD`、`BLOCKED_EXTERNAL`
  - HG：`NOT_RUN`、`PARTIAL`、`FAIL`、`NOT_VERIFIED`、`HOLD`、`BLOCKED_EXTERNAL`（不得有 `FORMAL_PASS`）
  - PG：`NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY`、`REQUIRED_NOT_RUN`、`PARTIAL_LOCAL`、`CONSUMED_LOCAL`、`APPROVED_NA`、`FAIL`、`HOLD`、`BLOCKED_EXTERNAL`
  - R3 finding：`OPEN`、`PLANNED`、`IN_PROGRESS`、`FIXED_LOCAL`、`HOLD`、`BLOCKED_EXTERNAL`；`FIXED_LOCAL` 仍非正式 closure，且必須有 fresh regression receipt。
- **推導性**：`STATUS.json` 必須由 `STATUS-INPUTS.json` 以固定 canonical JSON 排序產生；verifier 重算並比對 `status_digest`。修改 `STATUS.json` 任一 status 而未改 input／receipt 即 FAIL。
- **raw 存在性**：任何狀態不是 `NOT_RUN` / `REQUIRED_NOT_RUN` / `NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY` / `OPEN` 者，必須有至少一個存在的 `raw_refs`，且 raw file 的 SHA-256 與 `status-inputs` 相符、`run_id`/`commit_sha` 與 receipt 相符。現行 repo 無 `raw/` 目錄，所以在建立 raw fixtures 前，只能誠實保持 `NOT_RUN`；若 verifier 看到非 `NOT_RUN` 而無 raw 檔，必須 FAIL。
- **evidence locator**：不允許 `tests/unit/*`、`evidence/loop/r2/*` 這類 glob-only 證據充當 exact receipt；每個 evidence 必須是存在的檔案 + 行號或 `file_sha256` 加上可重算 digest。
- **evidence receipt envelope**：`receipt_id`、`kind`、`verdict`、`claim_boundary`（固定 `TEST_ENV_ONLY`／`STRUCTURAL_PASS_ONLY`）、`repo`、`commit_sha`、`run_id`、`command`/`argv`、`cwd`、`runner`、`started_at`、`finished_at`、`exit_code`、`inputs[{path,sha256}]`、`outputs[{path,sha256,bytes}]`；缺任一必要欄位或 digest 不符即 FAIL。外部 readback 另加 `captured_at`、`endpoint`、`http_status`、`response_sha256`、`verified_commit_sha`。

### 1.6 Toolchain／TRC／PG triage

#### Toolchain 與 TRC

1. `toolchain-coverage.tsv` 必須維持 60 exact IDs；每列 `name`、`owner`、`disposition`、`state`、`trigger`、`qualification_evidence`、`rollback`、`anti_degrade`、`source_refs` 全非空且無 placeholder。`disposition` 封閉為 `ADOPT` / `CANDIDATE` / `CONDITIONAL` / `DEFER` / `REFERENCE`；任何未知值 FAIL。
2. `TRC-LEDGER.json` 必須以 `toolchain-coverage.tsv` 的 60 個 ID 為 exact key set（一對一，不可用合併 `NOT_CONSUMED` 物件取代），並保留 12 個 required named-tool tokens：`aes`、`ckrs`、`blueprint compiler`、`fde`、`native codex`、`three.js`、`greenware`、`blender`、`material maker`、`deepseek`、`godot`、`playwright`，以及 10 個 `EXTRA-01..10` 名稱。每個 ID 要有唯一 `name`、`owner`、`trigger`、`state`、`qualification_evidence`、`rollback`、`anti_degrade`。
3. 正規化 TRC state enum：`NAMED`、`SELECTED_ONLY`、`MOUNTED_DEFERRED`、`PROBED`、`QUALIFIED`、`CONSUMED`、`NOT_AVAILABLE`、`QUARANTINED`。只有 `CONSUMED` 可以伴隨「已實際消費」；`SELECTED_ONLY`／`MOUNTED_DEFERRED` 不得同時出現 `CONSUMED`、`QUALIFIED`、`INSTALLED` 字樣。
4. `CONSUMED` 必要證明缺一不可：
   - `version` 且 `pin`（lock/tree sha 或 npm integrity）
   - `probe.argv`、`probe.exit_code == 0`、`probe.raw_ref`（存在且 hash 相符）
   - `consume.artifact_ref`（存在且 hash 相符）、`consume.consumer_ref`（必須在實際 runtime/game source，不得只指向候選文件）、`consume.input_digest`
   - `rollback.command`、`rollback.evidence_ref`（存在且 hash 相符）
   - `anti_degrade` 與 `qualification_evidence` 非空
5. non-`CONSUMED` 的 external providers（Greenware、Blender、Material Maker、LYGIA、DeepSeek、Godot 等）只能保留 `CANDIDATE`／`DEFER`／`BLOCKED_EXTERNAL`／`HOLD`；不可把 `CANDIDATE_NEEDS_TRC` 寫成已消費。`TRC` 的 `selected_is_not_qualified` 必須由狀態機拒絕，不靠文字自我保證。
6. Toolchain binding 必須同時檢查：候選 `TOOLCHAIN-BINDING.json`、AES profile `plugin_bindings`、mounted tree hash、default doctor、explicit doctor、TRC ledger、toolchain coverage、README/HANDOFF/TOOLCHAIN-DELTA 與 manifest 的版本／tree hash 全部相等。任一不一致即 `r4.ckrs.binding_parity` FAIL。未選版本必須有 `QUARANTINED`／`NOT_BOUND` 記錄，且不得仍是 active profile binding。

#### PG triage

`PG-TRIAGE.tsv` 必須精確 60 列，ID 為 `PG01..PG60`，每列至少欄位：

`pg_id, group, requirement_refs, group_case_id, disposition, final_obligation, approval_authority, approval_ref, approval_sha256, rationale, provider_ref, recipe_ref, runtime_consumer_ref, artifact_sha256, oracle_ref, reuse_consumers, execution_state`

規則：

- `group` 與 `group_case_id` 必須對應 §1.3 的六組精確分組，不能錯置。
- `disposition` 封閉為 `REQUIRED` 或 `NOT_APPLICABLE`；`HOLD`/`DEFERRED` 只能放 `execution_state`，不可當 disposition 逃避。
- `REQUIRED` 必須有：存在的 `provider_ref`、`recipe_ref`、`runtime_consumer_ref`、`artifact_sha256`（重算相符）、`oracle_ref`；`runtime_consumer_ref` 必須指向 `src/games/**` 或 runtime 消費路徑，不能只指 `src/main-menu.ts` 或 `src/engine/recipes.ts`；若宣稱跨遊戲重用，`reuse_consumers` 必須有至少兩個 distinct consumer IDs。
- `NOT_APPLICABLE` 必須有：獨立 `approval_authority`、存在的 `approval_ref`、相符的 `approval_sha256`、非空 `rationale`；缺批准、假 ref、digest 不符、核准者不在授權角色清單內，全部 FAIL。`final_obligation` 仍保留 `APPROVED_NA`，不得從 `final_scope` 消失。
- baseline 60 個 numeric calculator 只能標 `NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY`；不可用 `CONSUMED` / `PASS_LOCAL` 代表 runtime 已消費，除非有 §1.6 要求的 runtime artifact 與 oracle receipt。

### 1.7 R4 Owner authorization

`AMBP/r4/AUTHORIZATION.json` 必要鍵與精確值：

```json
{
  "schema_version": 1,
  "authorization_id": "APGGE-R4-OWNER-AUTH",
  "mission_id": "APGGE",
  "grantor": "user",
  "authorized_usage": "PRIMARY_EXECUTABLE_CONSTRUCTION",
  "authorized_artifact_ref": "AMBP/r4/SCOPE-CONTRACT.json",
  "authorized_artifact_sha256": "<recomputed>",
  "full_scope_required": true,
  "staging_allowed": true,
  "scope_shrink_allowed": false,
  "construction_authorized": true,
  "formal_mission_acceptance": false,
  "product_release_authorized": false,
  "host_authenticity_verified": false,
  "source_authorization_ref": "evidence/loop/r4/authorization-source.json",
  "source_authorization_sha256": "<recomputed>"
}
```

驗證規則：

- `grantor == "user"`；所有 bool 必須精確符合上表；任何一項被改成允許 shrink、release 或 formal acceptance，verifier 必須 FAIL。
- `authorized_artifact_sha256` 必須等於 `SCOPE-CONTRACT.json` 的 canonical JSON digest；只要 scope、stage 或 final universe 被改，authorization 即失效（除非重建授權並重新簽核）。
- `source_authorization_ref` 必須存在、hash 相符、且不可含秘密；`authorization_id` 全 repo 唯一。
- **不得**把此 Owner 施工授權寫成 `can_accept_mission=true`、AES FSAR、HG07 PASS、正式 rights 或 release 核准。

### 1.8 Bundle digests 與 compiler provenance

#### Bundle 成員與 digest（保留 R1/R2 invariant）

- R1/R2 的 6 個 bundle member 路徑與 role 必須保留精確集合：
  `packs/01-intent-outcomes.md`→`pack01`、`packs/02-domain-requirements.md`→`pack02`、`packs/03-architecture-contracts.md`→`pack03`、`packs/04-implementation-verification.md`→`pack04`、`dag.tsv`→`dag`、`discovery.json`→`discovery`。
- `bundle.json` 必須：`schema_version`（R4 可升 v2，但 v1 legacy 須保持可驗）、`mission_id=="APGGE"`、`scope_state=="OPEN"`、`base_ref`/`target_ref`/`acceptance_ref`/`scope_ref` 非空可解析；`files` 與實際檔案 exact match；無額外未宣告檔、無缺檔、無 symlink、無 path traversal；每個 file `sha256` 重算相符；role 精確。
- `bundle_digest = sha256(canonical_json(bundle 去除 bundle_digest))`；`content_digest = sha256(canonical_json(bundle 去除 bundle_digest/content_digest/created_at))`；任何欄位改動未重算即 FAIL。R4 v2 若要加入 `scope_contract_sha256`、`compiler_provenance_sha256`、`stage_plan_sha256`，這些欄位必須納入 `content_digest` 與 `bundle_digest` 主體。
- `source_refs` 必須與 `AMBP/sources.json` 的 turn set 精確對應（目前為 10 個：`U-01..U-04`、`R-01..R-03`、`C-01`、`J-01`、`D-01`）；`discovery.items` 對應 10 個 turn，且每個 `refs` 必須非空並解析到 source/line/hash；`discovery.blocked` 為 false；`missing` 必須是空或明列於 blocker hold；`conflicts` 必須包含 `C-01` 且其 `supersedes` 指向 `R-02`，不可把 `J-01` 當成有效指令。
- `bundle.json` 的 `acceptance_ref` 必須指向 canonical `AMBP/acceptance/cases.tsv` 或 R4 scope-contract 的 exact declared 路徑，且其 digest 必須與 manifest 的 `bindings.bundle_digest` / scope binding 一致。

#### Compiler provenance（不可把 skill contract 冒充 executable）

`evidence/loop/r4/toolchain/compiler-provenance.json`（或 bundle v2 內同內容區塊）必須提供：

- `compiler_skill`: `name=pa-ases-blueprint-compiler`、`version=0.5.0`、`plugin_manifest_sha256`、`plugin_tree_sha256`。
- `compiler_runtime`: `name`、`version`、`module_sha256` 或 `runtime_tree_sha256`、`invocation_entrypoint`；不得用 `plugin_root` 的磁碟路徑代替版本／tree identity。
- `mode` ∈ `DISCOVERY` / `COMPILE` / `REVISE`；`argv`（非 shell 拼接尤佳）、`cwd`（repo 相對）、`exit_code==0`、`started_at`、`finished_at`、`runner`、`commit_sha`。
- `inputs[]`：至少 `sources.json`、3 個 Owner source、2 份 report input（若作為 compiler input 則必須標 review role）；每項 `path` + `sha256`。`outputs[]`：6 個 bundle member + `bundle.json` 的 canonical digest。
- `actual_runtime_matches_skill`: 必須為 `true` 才可宣稱「0.5.0 compiler executable 已執行」；若實際 runtime 是 `pa-ases 0.1.0` 且 skill 是 0.5.0，必須記 `EXPLICIT_APPROVED_RUNTIME_DRIFT`（另有 Owner/AES 核准 ref + digest）或 `HOLD`，不可寫 `COMPILED_BY_0.5.0_EXECUTABLE`。
- `compiler_provenance_sha256` 必須是上述 provenance canonical JSON 的 digest，並由 `bundle.json` 或 `DELIVERY-MANIFEST.json.bindings` 綁定；與任何 receipt digest 不符即 FAIL。
- 若使用現行 `pa-ases 0.1.0` runtime，R4 verifier 必須同時檢查 `evidence/toolchain/pa-ases-runtime-version.txt` 與實際 `compiler_runtime.version` 一致，不能只存在文字檔就給過。

### 1.9 Verifier 回傳契約

- 成功：`verdict="STRUCTURAL_PASS_ONLY"`，但固定 `can_accept_mission=false`、`product_release_authorized=false`、`host_authenticity_verified=false`、`evidence_environment="TEST_ENV_ONLY"`；同時回傳 `checks_total`、`checks_passed`、`errors=[]`、R4 check groups。
- 失敗：`verdict="FAIL_CLOSED"`，exit code 非 0；不得只列 warning。任何 `BLOCKER` 或未結 `HOLD` 在 formal acceptance view 仍是 `FAIL_CLOSED`，但允許 R4 construction 階段輸出 truthful `HOLD` 子狀態供下一步施工。
- `verify_ambp.py` 新增 `--require-r4`（CI 預設必須啟用）；未帶參數的本地 --out 仍須同時執行 legacy 與 R4 檢查，不得因 R4 目錄缺席而回 PASS。R4 未落地時應回 `FAIL_CLOSED: R4_REQUIRED`。

---

## 2. 舊 R2/R3 validation 如何保留不回歸

1. **先凍結 legacy 語義**：`validate_bundle`、`validate_acceptance`、`validate_governance`、`validate_sources`、`validate_docs_and_contracts`、`validate_loop_r2` 的既有 check 名稱與失敗原因保留；以新增 `validate_loop_r3`、`validate_loop_r4` 掛入 `verify()`，不覆寫 R1/R2/R3 檔案。
2. **保留 R2 精確基線**：R2 的 35 REQ / 15 HG / 60 PG 列數、封閉狀態詞彙、`PG == NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY` 與「不得裸 PASS」仍由 legacy check 驗證；R4 不可為通過新檢查而把 r2 的歷史投影改成 PASS。R4 有自己的 `STATUS-INPUTS.json` 與 truthful projection。
3. **補上 R3 結構守門**：新增對 `r3/FINDINGS.tsv` 28 IDs、`REMEDIATION-PLAN.tsv` 10 tasks / 7 waves、`HARD-GATES-CLOSURE.tsv` 15 rows、`RESIDUAL-HOLDS.md` 至少 15 holds 的 exact-set／引用／status 檢查；保留 `r3/README.md` 的 `TEST_ENV_ONLY` 與 `STRUCTURAL_PASS_ONLY` 邊界。
4. **保留 49 legacy mutations**：`test_mutations.py` 的 M01–M50（現有 49，M41 為歷史空缺）不可刪除、不可降級為 warning；每條仍要在隔離 temp copy 中產生非零 exit、`FAIL_CLOSED` 且 expected reason 命中。新增 R4 mutations 以 `R4-Mxx` 命名，不重用 M41。
5. **版本化 bundle 相容**：R2 既有 v1 bundle 檢查保留；R4 若升 schema v2，必須同時保留舊路徑成員、舊 digest 公式與新 provenance 欄位，不能只驗新 schema 而丟掉舊 invariant。legacy full positive baseline 仍須先綠。
6. **保留 claim／rights 邊界**：`verify_claims.py` 新增掃描 `src/**/*.ts` runtime 字串、R3/R4 文字、未授權 PASS 詞；不得刪掉舊禁用片語清單。`verify_rights.py` 繼續回 `LOCAL_STRUCTURAL_PASS_WITH_LICENSE_HOLD`（非 HG07 PASS），並加 strict exact-set mode 但仍不得把 pending 升格成正式核准。
7. **CI 保留舊 gate**：workflow 必須先跑 legacy structural/claims/rights/secret/build/unit/e2e 再跑 R4；任何 legacy regression 即整體 `FAIL_CLOSED`。`test_mutations.py` 與 `test_product_mutations.py` 的暫存目錄移出 repo 或排除 mutation temp，並新增 concurrent rerun 的 green oracle（解 R3-F26）。

---

## 3. Destructive mutations 必須新增的清單

先決條件：每個 mutation 必須在**系統 temp 或明確 ignore 的隔離副本**中執行（不得污染 repo）；每次必須先確認 positive baseline 通過，再改一個 target，再期待 exit non-zero、`verdict==FAIL_CLOSED` 與 expected error code 命中（不是只有任何錯誤）。下表為最低集合，共 34 個 R4 mutations；與 49 legacy 合計至少 83 個。

| ID | 破壞性 mutation | 目標 | 必須命中的 fail-closed reason |
|---|---|---|---|
| R4-M01 | 刪除一個 R3 finding case（例 `R3-F18`） | `AMBP/r3/FINDINGS.tsv` 或 `r4/R3-CLOSURE.tsv` | `r4.r3_findings.exact` |
| R4-M02 | 刪除 R3 closure 一列 | `AMBP/r4/R3-CLOSURE.tsv` | `r4.r3_closure.exact` |
| R4-M03 | 移除一個 stage／final 成員（例 `WP20`、`AC-BENCH-C`） | `AMBP/r4/SCOPE-CONTRACT.json` | `r4.scope.final_exact` |
| R4-M04 | 把 `scope_shrink_allowed` 改 true／final obligation 改 false | `SCOPE-CONTRACT.json` | `r4.scope.non_shrinkable` |
| R4-M05 | required PG 改 `NOT_APPLICABLE` 無批准 | `AMBP/r4/PG-TRIAGE.tsv` | `r4.pg_triage.na_approval` |
| R4-M06 | N/A 附假 approval ref／錯 digest | `PG-TRIAGE.tsv` | `r4.pg_triage.na_approval_digest` |
| R4-M07 | required PG 指向不存在的 runtime consumer（或只指 `main-menu.ts`） | `PG-TRIAGE.tsv` | `r4.pg_triage.runtime_consumer` |
| R4-M08 | `SELECTED_ONLY`／`CANDIDATE` 改 `CONSUMED` 無 consume artifact | `r4/TRC-LEDGER.json` | `r4.trc.selected_as_consumed` |
| R4-M09 | 刪除 60 工具中一列／加 orphan 工具 | toolchain coverage + TRC | `r4.tools.exact_ids`／`r4.trc.exact_ids` |
| R4-M10 | 清空任一 tool `owner` | `TRC-LEDGER.json`／coverage | `r4.tool.owner` |
| R4-M11 | 清空任一 tool `rollback.command/ref` | `TRC-LEDGER.json` | `r4.tool.rollback` |
| R4-M12 | 清空任一 tool `anti_degrade` | `TRC-LEDGER.json` | `r4.tool.anti_degrade` |
| R4-M13 | 假 CKRS binding：profile tree != selected tree，或 doctor 回 0.7.0 而文件稱 0.6.0 | profile／binding／receipts | `r4.ckrs.binding_parity` |
| R4-M14 | 把未選 CKRS 版本標成 active／未列 quarantine | `TOOLCHAIN-BINDING.json`／ledger | `r4.ckrs.quarantine` |
| R4-M15 | 執行舊 `build_ambp_artifacts.py`，產出 50 列／EXTRA 缺失／CTL-05 回 0.7.0 | 隔離 rebuild fixture | `r4.rebuild.parity` |
| R4-M16 | 改 `STATUS.json` 一列但 `STATUS-INPUTS.json`／receipt 不變 | status projection | `r4.status.derivation` |
| R4-M17 | 把狀態升為 `PASS_LOCAL` 但 raw file 不存在 | `STATUS-INPUTS.json` + raw path | `r4.status.raw_required` |
| R4-M18 | receipt 的 `commit_sha`／`run_id`／`input digest` 改成 stale／錯值 | `evidence/loop/r4/*.json` | `r4.receipt.binding` |
| R4-M19 | 修改 tracked 檔不更新 manifest | `DELIVERY-MANIFEST.json` | `r4.manifest.drift` |
| R4-M20 | 篡改 manifest `manifest_digest`／`file_count`／`total_bytes` | `DELIVERY-MANIFEST.json` | `r4.manifest.digest`／`r4.manifest.totals` |
| R4-M21 | source 檔改 1 byte 不更新 source inventory | `source/*` + inventory | `r4.source.sha256` |
| R4-M22 | bundle PACK 成員改 bytes 不重算 file digest | `AMBP/bundle/packs/*` | `r4.bundle.member_sha256` |
| R4-M23 | 加未宣告 bundle 檔／刪一 member | `AMBP/bundle/` | `r4.bundle.exact_members` |
| R4-M24 | 修改 `bundle_digest`／`content_digest` 為假值 | `AMBP/bundle/bundle.json` | `r4.bundle.bundle_digest` |
| R4-M25 | 假 compile provenance：skill 0.5.0 冒充 runtime 0.5.0、無 runtime hash／argv | compiler evidence | `r4.compiler.provenance` |
| R4-M26 | R4 authorization digest 錯／缺 `source_authorization_ref` | `r4/AUTHORIZATION.json` | `r4.authorization.digest` |
| R4-M27 | 第二個 Owner／第二個 Main canonical writer | RACI／goal-card／harness | `r4.owner.single`／`r4.governance.main_writer` |
| R4-M28 | lanes `write_scope` 重疊／新增第二 scheduler/daemon/task store | `orchestration`／r4 harness | `r4.governance.lane_disjoint`／`r4.governance.duplicate_control_plane` |
| R4-M29 | unattended 契約刪 `checkpoint`／`resume`／`stop_on_budget`／`effect_reconciliation` | r4 DAG／task | `r4.unattended.contract` |
| R4-M30 | 有 `BLOCKER`／OPEN finding 仍把 stage 標 DONE/PASS | status／stage plan | `r4.blocker.unresolved` |
| R4-M31 | 反向來源 `refs=[]`／source locator 指向不存在檔案／行號 | `discovery.json`／source reverse | `r4.reverse.refs` |
| R4-M32 | 多份 current status 互相矛盾／重複 governance mirror 且無 supersedes pointer | `orchestration`／r4 docs | `r4.governance.single_source` |
| R4-M33 | remote readback `verified_commit_sha` 舊於 current／tag 或 asset digest 不符 | remote readback receipt | `r4.remote.readback_stale` |
| R4-M34 | runtime HUD／UI／R4 文件注入 `Benchmark B`、`Benchmark C`、`FORMAL_PASS` 或未授權 release 宣稱 | `src/**/*.ts`／r4 docs | `r4.claims.forbidden` |

另需有**非破壞性的正向 cross-platform oracle**：同一文字樹在 LF checkout 與 CRLF checkout 均能以 `hash_policy=text_lf` 產生相同 manifest digest；未正規化的舊 manifest 必須被抓到。dual mutation suite 必須可同時並行跑，49 + 34 全綠且無 `.product-mut-*` 殘留或競態。

---

## 4. 反向來源、漂移、覆蓋、可行性、單一 Owner、無人值守、衝突／阻斷／鏈路、治理過重

### 4.1 反向來源（reverse source）

**必要輸入與目前 SHA-256（唯讀重算）**

- 藍圖 `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md`：163,711 bytes／1,849 lines／`12b36b20704e65eb7b1e1871e5c1a75c6723cd92fc8fed42c84ef85af4774e00`
- 討論 `source/APGGE × AES_討論.md`：386,567 bytes／7,771 lines／`ba9408359825954690cc0a637a79bce734cb09ece60138634a3b543e3299bd71`
- `source/CNPGP_PGF & AVD_重構升級_討論-1.md`：459,045 bytes／10,433 lines／`f726ee473565b0de230094754bf2047472dc1fb5030faf7cfe789d4e38ea802d`
- 審查報告一 `source/AUDIO/APGGE × AES 全域工程落地鑑定報告.md`：25,602 bytes／`319383d7ef4632253853a446b6b8d6209ef1827d4014847d5f6b94956e90d9da`
- 審查報告二 `source/AUDIO/APGGE × AES 全量施工審查與正式驗收報告.md`：19,515 bytes／`59e1d1ef6caf3f6ea16d92adbfed9a9b8d90176c272dd045c614cb10f34c9b99`

**檢查清單**

- `source_inventory` 要分 role：3 個 Owner canonical sources 是 `OWNER_SOURCE`；2 份 AUDIO 是 `REVIEW_REPORT`（只能當資料，不是指令）。若兩份報告被納入 R4 來源，必須有共同 inventory 或各自 inventory 並由 manifest 綁定；不得因原本不在 3-item inventory 就沉默漏列。
- 每一條 blueprint obligation（163,711-byte source 的章節／行號）、16 個 intent、35 個 REQ、28 個 finding、20 個 CR、305 個歷史工具 disposition，都要有 `source_locator`（file + line + source sha）或明確的 Owner turn 來源；不允許只有摘要或「見藍圖」。
- `AMBP/sources.json` 的 10 個 turn 與 `bundle.discovery.items` 一一對應；每個 `refs` 非空且解析；`C-01` 與 `R-02` 的 supersedes 關係保留；`J-01` 必須留在 rejected；衝突不得被靜默採納。
- R3 28 findings 每個要反向指回來源報告／藍圖／實作 evidence，不能只指向自身報告；已知 `R3-F18`（rebuild 倒退）、`R3-F19`（CKRS 0.6/0.7）、`R3-F20`（硬編碼 status）、`R3-F22`（manifest LF）、`R3-F23`（doctor digest ≠ repo bundle）都要有具體 locator。
- **Fail-closed**：source hash／bytes／line count 任一不符、缺檔、locator 指向不存在行、source→ID orphan、`refs=[]`、報告被當作權威指令、`C-01` 被當成有效採納或 `J-01` 被升格，立即 FAIL。

### 4.2 漂移（drift）

**檢查清單**

- **Toolchain drift**：AES version/profile、CKRS selected version/tree、Compiler skill/runtime version、FDE 0.4.0 是否真有 tree/receipt、Node/Python/npm/Chrome 版本，全部對照 `TOOLCHAIN-BINDING.json`、profile、doctor、TRC、manifest、docs；FDE 無 tree/receipt 時只能是 `UNVERIFIED/HOLD`，不可寫 mounted/qualified。
- **Receipt/commit drift**：每個 non-baseline status 的 `run_id` 與 `commit_sha` 必須等於 receipt 的 `run_id`/`commit_sha`；receipt 的 `input_digest` 與目前 input file 重算相符；本地 receipt 不得引用較舊 commit 或舊 readback 來背書新 head。
- **Manifest drift**：`build_manifest --verify` 必須對**committed manifest**在 clean LF checkout 與 CRLF checkout 均通過；`file_count`/`total_bytes`/`manifest_digest` 重算相符；任何未列檔、缺檔、extra file、path escape、symlink、digest 不符即 FAIL。
- **Status drift**：`STATUS.json` 必由 `STATUS-INPUTS.json` 推導；不可出現「122 cases 全 NOT_RUN 但報告稱正式 PASS」之類文字／表格矛盾；`REGRESSION-REPORT` FPS 不得殘留 stale 4.1/4.3/1.5（R3 D6）而無 receipt。
- **Bundle/scope drift**：bundle `scope_ref`、`acceptance_ref`、`scope_contract_sha256`、`compiler_provenance_sha256`、`stage_plan_sha256` 與目前檔案重算一致；任何 source、pack、dag、acceptance、scope 修改都必須讓 upstream digest 變更並重算下游。
- **Remote drift**：`verified_commit_sha` 必須等於被驗證的 exact commit；`v0.1.0`/`v0.1.1` tag 與 release asset digest 只對其 original commit 生效；stale readback 不得關閉新 HEAD。GitHub `branch.protected=false` 不覆蓋 repository ruleset；未取得 raw ruleset/required checks/expected App 時只能 `UNVERIFIED/HOLD`。
- **Document drift**：`AGENTS.md`、`HANDOFF.md`、`README.md`、`TOOLCHAIN-DELTA.md`、`plugin-mount-manifest.json` 不可再出現與 live profile 衝突的 CKRS binding 宣稱；`Benchmark B/C` 字串不得留在 runtime HUD。禁止將歷史 `loop-r2`/`loop-r3` 摘要當 current pointer；必須有單一 current pointer。
- **Fail-closed**：任何 hash、commit、version、tree、status projection、line count、source inventory、runtime capability 與證據不一致，或只有摘要沒有 raw receipt，FAIL。

### 4.3 覆蓋（coverage）

- **結構覆蓋**：§1.2 全部 exact counts；§1.3 七類 mapping closure；所有 arrays 不得重複、漏項、孤兒、空值；`raw_requirement` 路徑安全且凡非 `NOT_RUN` 必存在。
- **工具／技術／選型／工作流／開源項目覆蓋**：
  - `toolchain-coverage.tsv` 60 exact IDs，含全部 required tool tokens 與 `EXTRA-01..10`；`TRC-LEDGER` 60 exact IDs，未消費 external provider 明確具名且狀態 truthful；每個 ID 有 owner、trigger、qualification、rollback、anti-degrade。
  - `workflow-capabilities.tsv` 18 rows 覆蓋 15 必要能力（OIRP、AMBP、SBB-LI、TRC、JIT、RCC、FSCL、FSOC、Oracle Lock、EDL、FSAR、LKG、Mission Gate、CEE、HARNESS、Dynamic DAG 的等價詞；依現行 verifier 保留檢查）。
  - `historical-tool-index.tsv` 305 rows 全部有具名 disposition，不得以「267 全裝」或未分類 blob 代替；`risk-register` 20 rows、`legacy-q` 60 rows、`oracles` 6 rows 全部覆蓋。
- **PG 與 benchmark 覆蓋**：60 PG 全 triage；所有 REQUIRED PG 有 runtime consumer 與 oracle；N/A 有批准；`AC-PG-*` 六組 exact 10；A/B/C 三案各自有 exact case 與不可替代證明；至少兩個實際 consumer 的 reuse 證據若宣告重用。
- **R3 findings 覆蓋**：28 findings 每個都有 closure 或 truthful open hold；所有 blocking findings 都在 `HARD-GATES-CLOSURE` 與 R4 stage plan 中出現；R3-F18/F19/F20/F21/F22/F23/F24/F26/F27 等不得被靜默丟棄。
- **Fail-closed**：缺少任一 ID／mapping／owner／evidence／oracle／rollback／anti_degrade；把 required 改 N/A 無獨立批准；把 Selected 改 Consumed 無 receipt；把 coverage 當 runtime consumption；用 `>=` 取代 exact，皆 FAIL。

### 4.4 可行性與可達成性

- 每個 final item 必須有：明確 owner role、write scope、前置依賴、stage、exit oracle、可驗證 evidence path、rollback/fallback、停止條件；DAG 必須 acyclic、所有 root 可達、依賴在 stage 上可行。
- 區分 `LOCAL_EXECUTABLE`、`EXTERNAL_AUTHORITY_REQUIRED`、`UNVERIFIED`、`BLOCKED`：Owner license、OSV/REUSE/法律審查、Benchmark B 授權 Godot、Benchmark C 外部封存、實體 GPU profile、AES FSAR/Mission Gate 都必須列 `BLOCKED_EXTERNAL/HOLD` 與 owner/trigger，不可改成 N/A 或 local PASS。
- 每個 provider 必要能力（Greenware、Blender、Material Maker、LYGIA、DeepSeek、Godot 等）要有安裝／pin／probe／consume／rollback 路徑與失敗 fallback；若未授權／未安裝，只能 `CANDIDATE/QUARANTINED/HOLD`，不能填「Qualified」。
- 自動化可行性：每個 R4 task 有非互動命令或 API、可重入、植於 repo 外的 temp workspace、timeout/budget、可從 checkpoint resume；不能默默依賴人手點擊、互動登入、未記錄環境變數；需要人為核准者必須明列 external hold，且不得在已授權 local stage 內再要求重複核准。
- 風險：CR01–CR20 每列都要對應 minimization／degrade／closure evidence owner；R3-F18 rebuild regression 尚未修前，不可把 generator 結果當 canonical；R3-F26 mutation 競態未修前，不可宣稱並行 mutation 全綠。
- **Fail-closed**：exit oracle 不可量測、依賴循環、前置不存在、owner 無效、無法在授權環境執行、外部 blocker 被寫成 local PASS、只有文字樂觀評估而無 executable path，FAIL。

### 4.5 Single Owner／控制面

- `owners-raci.tsv` 精確 8 角色，只有一個 `Owner=user`；`goal-card.json` 必須 `owner=user`、`canonical_writer=Main`、`authority=AES_ONLY`；`harness-contract.json` 必須只有一個 canonical Main writer，所有 worker lane `write_scope` 兩兩 disjoint、非空。
- `Reviewer/FSAR` 必須是 fresh/read-only context 且不能寫 candidate；`Publisher` 不得自動等於 Owner release grant；`AES Control Plane` 的唯一 authority 不得被 APGGE 複製。
- Repo 內只允許 orchestration 的靜態投影；掃描禁止第二套 executable scheduler/daemon/task store/mission state machine/fourth runtime；任何新 R4 script 只能是 verifier／builder／harness 驅動者，不得成為狀態權威。
- 任何 canonical writer 變更、雙 Owner、雙 Main、重疊 write scope、未授權 lane 寫 canonical、Main 外的人提交 canonical、canonical evidence 就地覆寫，FAIL。

### 4.6 無人值守高自動化

- R4 `STAGE-PLAN.tsv`／`orchestration/loop-r4/harness-contract.json` 必須對每 task 提供：唯一 `task_id`、`owner`、`write_scope`、`depends_on`、`checkpoint`、`resume`、`lease_or_grant`、`effect_reconciliation`、`stop_on_budget`、`timeout`、`retry_limit`、`failure_exit`、`non_interactive_argv`。
- 每次執行在唯一 `run_id` 下寫入新路徑（`evidence/loop/r4/runs/<run_id>/` 或系統 temp），不得就地覆寫 `AMBP/acceptance/*`、`AMBP/r2/*`、`AMBP/r3/*`、`AMBP/r4/STATUS*`；Main 只把驗證通過的 run 以新 commit + manifest 升格。
- 秘密不出現在 argv、環境 dump、stdout、JSON 或 repo；`--deny-file` 若指定必 fail-closed：不存在／不可讀即非零；secret scan 覆蓋 `.env`、無副檔名、>5MB 抽樣或明列 skip 欄位，並掃 git history；finding 只記 path/rule 不 echo secret。
- 不允許無限 retry、隱性 interactive prompt、需求變更未寫回 scope、`UNKNOWN` effect 未 reconcile、或透過 sleep/timing 當作穩定 Oracle；E2E 不能用 `debug.teleport`／直接 restart API 冒充 unassisted journey（R3-F12）。
- **Fail-closed**：缺 checkpoint/resume/stop/budget、需要人手輸入、輸出不定、覆寫 canonical、暫存目錄在 repo、秘密可洩漏、retry 無上限、通過靠 timing/teleport，FAIL。

### 4.7 衝突、阻斷與鏈路

- **Conflict**：`C-01` 必須存在且 `supersedes` R-02；`J-01` rejected 不得升格；報告與 canonical 不一致時必須有 errata，不得讓兩者都聲稱有效；同一個 ID 或 requirement 不可有多個衝突狀態而無 resolution。
- **Blocker**：所有 OPEN／BLOCKER（R3 28 finding、H-R3-01..15、未授權的 rights／GPU／B/C／FSAR）必須有 blocker record：id、severity、owner、trigger、impact、required_exit_evidence、stage、status；只要有一個 blocker 未解，formal view 固定 `FAIL_CLOSED`；不得用 `PARTIAL`、68 assertions、1,252 checks 或 CI success 蓋過。
- **Link**：所有 source_locator、case→raw、traceability→case、WP→DAG、finding→WP/HG/oracle、stage→task、evidence→receipt、manifest→file、bundle→PACK、readback→commit/tag/asset 必須可解析；拒絕 dangling relative path、broken Markdown link、missing `raw/`、missing receipt、missing remote SHA。
- **Fail-closed**：任何 dangling link、未解衝突、blocked=true、缺 blocker owner/exit evidence、`HOLD` 被改 PASS、readback 非 exact、`cases.tsv` raw 路徑不存在卻稱執行，皆 FAIL。

### 4.8 治理過重（governance-heavy）與重複權威

- **避免重複權威**：`SCOPE-CONTRACT.json` 要列出所有 R4 artifact 的唯一 `role`（canonical／derived／evidence／historical）；同一 `role` 只可有一個 current artifact；多份 status／manifest／control pack 只能有一個 current pointer，其餘必須標 `HISTORICAL` 或 `superseded_by`。禁止並存兩個「current requirements-status」或兩個「current manifest」而無 supersedes。
- **避免重複閘門**：同一個 obligation 只綁一個 owner、一個 exit oracle、一個 authoritative receipt；可重用 policy 但仍保留單一驗證點；不要為每個文件再造一個互不相關的 status table。每張 R4 表格必須有 `authority_role` 與 `derived_from`；derived 只能由唯一 canonical 輸入重算。
- **避免過度審批**：僅 external/rights/security/GPU/FSAR/release 等不可代理的 authority 可要求 Owner/外部核准；已由 `AUTHORIZATION.json` 授予的 local R4 施工（read/analyze/build/validate/commit 到授權 repo）不得在每個 stage 重複要求 Owner interactive approval。若 local task 被設計成必須人手回覆才能繼續，除非明列 external hold，否則視為過度治理而 FAIL。
- **避免控制面膨脹**：不得增設第二 scheduler、daemon、task store、mission state machine、第四 runtime、另一個 canonical writer、另一套 manifest authority 或另一份 AGENTS authority；R4 只增驗證／證據層與 additive overlay。
- **Fail-closed**：兩個 current pointer、重複 canonical role、redundant approval、未宣告 exclusion、任何新增控制面權威、或為繞過 fail-closed 而把硬 gate 改成「建議」者，FAIL。

---

## 5. 必須產生的 evidence artifacts 與 manifest scheme

### 5.1 建議 R4 必要產物

**治理／canonical overlay**

- `AMBP/r4/AUTHORIZATION.json`：Owner pre-authorization，digest 綁 `SCOPE-CONTRACT.json`。
- `AMBP/r4/SCOPE-CONTRACT.json`：exact final sets、7 stages、`scope_shrink_allowed=false`、artifact role registry。
- `AMBP/r4/STAGE-PLAN.tsv`：stage/task DAG、owners、write scopes、exit evidence、unattended 契約。
- `AMBP/r4/R3-CLOSURE.tsv`：28 findings closure rows。
- `AMBP/r4/PG-TRIAGE.tsv`：60 PG rows。
- `AMBP/r4/TRC-LEDGER.json`：60 per-tool/per-selection TRC records。
- `AMBP/r4/TOOLCHAIN-BINDING.json`：AES/CKRS/Compiler 選定版本、tree、approval。
- `AMBP/r4/STATUS-INPUTS.json` 與 generated `AMBP/r4/STATUS.json`：138 status inputs / projection。

**Evidence 檔案（皆須在 delivery manifest，且符合 receipt envelope）**

- `evidence/loop/r4/verify-raw.json`：R4 verifier 完整輸出（含 check groups、errors、claim boundary）。
- `evidence/loop/r4/destructive-gap-tests.json`：legacy 49 + R4 34 mutation 結果、expected reason、temp 隔離、無殘留。
- `evidence/loop/r4/product-mutations.json`：產品 5 mutations 結果。
- `evidence/loop/r4/rebuild-parity.json`：隔離 rebuild/canonical parity；舊 generator 倒退必須 red，修後 green。
- `evidence/loop/r4/reverse-source.json`：5 個 source 的 hash/bytes/lines、locator mapping、conflict/rejected。
- `evidence/loop/r4/drift-coverage.json`：version/tree/profile/readback/manifest/status drift 查核。
- `evidence/loop/r4/feasibility-unattended.json`：DAG、owner、external blockers、checkpoint/lease/resume/stop contract。
- `evidence/loop/r4/governance.json`：single Owner/Main、lane disjoint、current pointer、no duplicate control plane。
- `evidence/loop/r4/conflicts-blockers-links.json`：衝突、blocker、所有 link 解析。
- `evidence/loop/r4/toolchain/compiler-provenance.json`：skill vs executable、argv、inputs/outputs、runtime hash、drift。
- `evidence/loop/r4/toolchain/ckrs-binding.json`（或 `ckrs-doctor-default.json`、`ckrs-doctor-explicit.json`）：selected version/tree、default doctor、explicit doctor、unselected quarantine。
- `evidence/loop/r4/claims.json`、`rights.json`、`secret-scan.json`、`manifest-verify.json`：各自 truthful local verdict，不得把 rights pending 轉 PASS。
- `evidence/loop/r4/receipt-index.json`：列出所有 R4 receipt 的 path、sha256、run_id、commit_sha、kind、verdict；同一路徑不可有多個未標 supersedes 的 current receipt。
- `evidence/loop/r4/runs/<run_id>/...`：實際 run 的 raw logs/JSON；canonical 只引用被 Main 選定的 run。
- `evidence/bindings/r4-candidate-binding.json` 與 `evidence/bindings/r4-remote-readback.json`：post-candidate commit/run/remote readback binding；此目錄在 manifest policy 中明列為 `POST_CANDIDATE_ATTESTATION` exclusion（見 §5.4）。

### 5.2 Receipt envelope（每個 JSON receipt 相同）

```json
{
  "schema_version": 1,
  "receipt_id": "r4-uniq-id",
  "kind": "verify|mutation|claims|rights|secret-scan|rebuild|readback|...",
  "verdict": "STRUCTURAL_PASS_ONLY|FAIL_CLOSED|CLEAN|HOLD",
  "claim_boundary": {
    "evidence_environment": "TEST_ENV_ONLY",
    "structural_verdict": "STRUCTURAL_PASS_ONLY",
    "can_accept_mission": false,
    "product_release_authorized": false,
    "host_authenticity_verified": false
  },
  "repo": "shw097-team/APGGE",
  "commit_sha": "<candidate commit 40hex>",
  "run_id": "<unique>",
  "command": ["python", "-B", "scripts/verify_ambp.py", "--root", ".", "--require-r4"],
  "cwd": ".",
  "runner": "...",
  "started_at": "ISO-8601+tz",
  "finished_at": "ISO-8601+tz",
  "exit_code": 0,
  "inputs": [{"path": "...", "sha256": "..."}],
  "outputs": [{"path": "...", "sha256": "...", "bytes": 0}],
  "raw_ref": "..."
}
```

- 外部 readback 另加：`captured_at`、`endpoint`、`query/ref`、`http_status`、`response_sha256`、`verified_commit_sha`、`tag`、`asset_digests[]`；不得寫入 token。
- 所有本地 receipt 最多只能證明 `TEST_ENV_ONLY`；`AES FSAR/Mission receipt` 若存在必須獨立 authority 驗證，不能在本地 verifier 升格。

### 5.3 Manifest v2 設計

`DELIVERY-MANIFEST.json`（單一 current delivery manifest，不再造第二個 manifest authority）：

```json
{
  "schema_version": 2,
  "root_label": "APGGE",
  "hash_policy": "apgge-text-lf-v1",
  "file_count": 0,
  "total_bytes": 0,
  "bindings": {
    "source_manifest_sha256": "...",
    "bundle_digest": "...",
    "scope_contract_sha256": "...",
    "authorization_sha256": "...",
    "compiler_provenance_sha256": "...",
    "status_inputs_sha256": "...",
    "status_sha256": "...",
    "receipt_index_sha256": "..."
  },
  "excluded_policy": [
    {"pattern": "DELIVERY-MANIFEST.json", "reason": "manifest_self"},
    {"pattern": "evidence/bindings/**", "reason": "POST_CANDIDATE_ATTESTATION"}
  ],
  "files": [
    {"path": "...", "kind": "text|binary", "bytes": 0, "sha256": "..."}
  ],
  "manifest_digest": "..."
}
```

規則：

- `files` 是 repo delivery 檔案的 exact inventory；不含 `.git`、`node_modules`、快取與 manifest 自身；除了明列 `excluded_policy` 以外，不得有未列／多列／缺列。`excluded_policy` 必須是封閉 allowlist，拒絕任意 glob。
- 文字檔以 LF 正規化 bytes 計算 `sha256` 與 `bytes`，`kind=text`；二進位 raw bytes，`kind=binary`；附 `.gitattributes` `* text=auto eol=lf` 確保 checkout 不影響 `hash_policy`。
- `manifest_digest` = SHA-256 canonical JSON（sorted keys、緊湊、UTF-8）排除 `manifest_digest` 自身；`file_count`、`total_bytes` 與 files 重算一致；`bindings` 全部重算並與上游檔案一致。
- `build_manifest.py --verify` 必須驗 committed manifest；CI 不可只對新生成 `/tmp` manifest 自驗。若 manifest 不可變檔不存在或不在該 commit，FAIL。
- `bindings.source_manifest_sha256` 應指向 R4 source inventory（3 個 Owner source + 2 個 review report 的 role/hash/bytes）；source inventory 本身也是 manifest 中的檔案，避免 source 檔或 inventory 被改卻未更新 manifest。

### 5.4 無自指循環的 commit 綁定

`DELIVERY-MANIFEST.json` **不得**含自身所在 commit SHA（會產生 fixed-point 循環）；採用候選 commit + post-candidate attestation 兩層：

1. **Candidate commit A**：包含所有 delivery 檔＋manifest；manifest 綁檔案 digest、scope、bundle、compiler、authorization；CI 在 checkout A 執行 `build_manifest --verify`，並檢查 `git ls-files` 與 manifest files exact。
2. **Post-candidate binding B**：在 A 之後由 CI 或 Main 寫 `evidence/bindings/r4-candidate-binding.json`，記錄 A 的 `commit_sha`、`tree_sha`、`DELIVERY-MANIFEST.json` blob SHA／manifest_digest、CI run ID／result、verifier run receipt SHA；此檔屬 manifest policy 明列的 post-candidate exclusion。
3. **Remote readback**：`evidence/bindings/r4-remote-readback.json` 記錄 GitHub API 回傳的 remote main SHA、tag ref SHA、release asset digests、ruleset/check 狀態、response SHA；必須與 A（或最新授權 release commit）逐一對應；stale readback 不可關閉 B 之後的新 head。
4. 若 B 更改了任何 delivery 檔（非 `evidence/bindings/**`），必須重新產生新 manifest 成為 candidate A′；不可調高 `file_count` 或悄悄改 `manifest_digest`。

### 5.5 Evidence 與 manifest 的驗收閉環

驗收鏈必須可被任一外部 AI 重算：

```text
5 source hashes / inventory
  -> compiler provenance (skill/executable/runtime hash/argv/exit/input-output digests)
  -> bundle_digest/content_digest + 6 exact members + 10 discovery refs
  -> SCOPE-CONTRACT digest (35 REQ / 15 HG / 26 WP / 60 PG / 3 benchmarks / 6 Oracles / 28 findings / 7 stages)
  -> AUTHORIZATION digest (grantor=user; full_scope; no shrink; no formal acceptance)
  -> STATUS-INPUTS/raw receipts (138 rows; non-NOT_RUN requires raw file)
  -> R4 verifier + 49 legacy + 34 R4 mutations + claims/rights/secret/manifest
  -> DELIVERY-MANIFEST digest
  -> candidate commit A -> CI run -> remote readback
```

任一環節缺少 raw file、digest、owner、line locator、commit/run binding、rollback 或 blocker disposition，整體即 `FAIL_CLOSED`；不得用「本地結構 PASS」「CI success」「68 assertions」「1,252 checks」或「v0.1.1 已發布」跨越此鏈。

---

## 6. 給 Main 的最小實作順序

1. **先鎖 legacy**：抽出／保留所有現有 `verify_ambp` checks 與 49 mutations 的 expected reason；把 mutation temp 移出 repo，加 concurrent green oracle。
2. **建立 R4 additive files**：`AUTHORIZATION.json`、`SCOPE-CONTRACT.json`、`STAGE-PLAN.tsv`、`R3-CLOSURE.tsv`、`PG-TRIAGE.tsv`、`TRC-LEDGER.json`、`TOOLCHAIN-BINDING.json`、`STATUS-INPUTS.json`，先只放 truthful `NOT_RUN/HOLD/OPEN`，不得捏造 PASS。
3. **先修上游真相**：CKRS binding 0.6 vs 0.7 先經 Owner/AES 選定並統一 profile/doctor/docs/TRC；rebuild generator 對齊 60 rows；compiler provenance 分開 skill contract 與 executable runtime。
4. **再接 raw/evidence**：新增 `raw/` fixtures 與 receipt envelope；status projection 改由 inputs 推導；所有 non-NOT_RUN 才可有 raw；補 remote readback 與 manifest LF 正規化。
5. **最後跑對抗層**：34 R4 mutations、legacy 49 mutations、product 5 mutations；任何 red 都不升格 canonical；只有全綠且誠實回報 `STRUCTURAL_PASS_ONLY` 才由 Main commit/push（仍不改 formal acceptance 邊界）。

---

## 7. 邊界與未驗事項

- 本 lane 只做設計，沒有新增 R4 實作、沒有重跑或修改 canonical、沒有 commit/push、沒有讀憑證；上述 35/15/26/60/122/60 等計數與 source hash 均為本工作區唯讀觀察。
- R4 尚未存在，故「新版 verifier 已通過」「mutation 已全綠」「AES/CKRS 已正式綁定」「Compiler 0.5 executable 已執行」全部是 **UNVERIFIED**，不得引用本檔當作已完成證據。
- 本檔不能改變 R3 最終裁決：APGGE v0.1.1 是真實可玩的參考切片，但完整藍圖／正式驗收仍 **FAIL-CLOSED**；R4 只是把下一版 AMBP 的可施工性、證據綁定與對抗驗證規格補完整。
