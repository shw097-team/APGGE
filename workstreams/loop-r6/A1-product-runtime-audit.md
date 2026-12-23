# R6 / Lane A1 — 產品 Runtime／60-PG／Benchmark A/B/C 審查

- 審查時間：2026-12-23 20:53 +08:00（Asia/Taipei）
- R5 發布基準：`v0.2.0` = `b223a8ef39a3601145b1a250feff2bf27802d2e0`；交付 HEAD = `5f90fddd561b590337a98416b5b993147fcf0fb6`
- 審查範圍：唯讀 `APGGE_Workspace` 與必要之 `CNPGP_Workspace/games/windforge-expedition` 對照；唯一寫入本檔。
- 注意：審查期間 Main 正併行修補工作樹（`audio.ts`、`pg-runtime.ts`、`pg-kit.ts`、R6 evidence/scripts）。以下明確區分 **R5 release 基準** 與 **本快照工作樹**，避免把未提交修補誤記成 R5 已具備。

## 總結判定

**整體：FAIL-CLOSED；R5 不可宣稱產品 runtime、Benchmark B/C 全量通過，R6 目前工作樹亦未全數關閉。**

R5 的核心 overclaim：

1. **Benchmark B 不是 CNPGP Windforge Expedition legacy remake**：它是另一套「gather ore → repair workshop → 3 waves → boss」Godot 防禦遊戲，沒有保留 legacy 的 3 區探索、3 種資源、3 個升級、3 段工坊修理、gate/boss/extract/END 流程與 save schema v2。
2. **Benchmark C 不是有效封存題**：題目 SPEC 明寫在 repo 的 `scripts/build_sealed_holdout.py`；解封金鑰 `benchmarks/sealed-holdout/custodian/key.txt` 被 Git 追蹤、納入 `DELIVERY-MANIFEST.json`，且被打包進已交付的 `deliverables/apgge-0.2.0-source.zip`。`sealed: true`、`leakage_detected: false` 只是 builder 硬寫常數，不是量測結果。
3. **R5 v0.2.0 的 60/60 PG runtime consumption 不成立**：`createPgRuntimeWorld()` 只建立 Geometry/Environment/Lighting/Animation 40 個物件；Material PG11–20 與 Production PG51–60 只被計算後丟棄。R5 自己的 `pg-consumption.json` 也記錄 PG11/PG51 `world_piece: null` 與 `runtime_world_objects: 40`。
4. **R5 v0.2.0 引擎仍有 `Math.random()`**：`src/engine/audio.ts` 第 66、100 行；R5 claims lint 只掃 `src/games`，所以漏報並誤判 PASS。目前工作樹已加入 seeded audio noise 與 engine+games 掃描測試，但 R5 tag/source ZIP 仍含舊版。
5. **Save invariant 宣稱過大**：Holdout 與 Sealed deserializer 接受大量語意非法狀態；Holdout 單元測試甚至沒有非法 payload corpus。Sealed 測試名稱雖寫「complete semantic invariants」，實際只測 2 個 tamper 欄位。
6. **R6 目前修補仍不等於真 60/60**：Material/Production 已不再是 pure ignored spec，但 17 個 PG 在 R6 證據中仍只有 `Group` + 裸 `Object3D` anchor；PG57–60 仍是 seeded RNG 造出的假 review/capture/regression/profile 數據，並未消費真實 render/capture/金標/GPU timer 結果。

## 發現清單（依嚴重度）

| ID | Severity | 主題 | 狀態 |
|---|---|---|---|
| A1-01 | **CRITICAL** | Benchmark B 未保留 CNPGP Windforge legacy 玩法/存檔基線 | R5 未修 |
| A1-02 | **CRITICAL** | Benchmark C key 在 repo/交付 ZIP 洩漏；題目自造且 SPEC 在 repo | R5 未修 |
| A1-03 | **HIGH** | R5 v0.2.0 的 Material/Production 計算後忽略，40/60 被記為 60/60 | 工作樹部分修補；verifier/證據尚未接上 |
| A1-04 | **HIGH** | 目前 R6 仍有 17 個 anchor-only PG；PG53–60 多為合成展示而非真 runtime 消費 | 未修 |
| A1-05 | **MEDIUM** | R5 引擎 `Math.random()` 與 claims lint 漏掃（工作樹已修，release 未修） | 工作樹已修；R5 release 仍含 |
| A1-06 | **HIGH** | Holdout/Sealed save validator 語意不完整；Breakwater/Windforge 仍有殘留 | 未修 |
| A1-07 | **MEDIUM** | Benchmark A 核心旅程確實用鍵盤，但無防 teleport 量測、restart 用 pointer click、claims 硬寫 | 部分陳述可成立；證據強度不足 |
| A1-08 | **MEDIUM** | 生產 runtime 暴露 direct-state/debug mutator；resize 相機 aspect、Sealed 結束後快捷鍵等 lifecycle 缺口 | 未修 |

---

## A1-01 — CRITICAL — Benchmark B 未保留 CNPGP Windforge legacy 玩法與存檔基線

### 結論

R5 交付的是可執行的 Godot 4.8 小遊戲，這點沒有造假；但它**不是** `REQ-APGGE-048`、`AC-R3-F03`、`AC-R5-F03` 所要求的「authorized Godot 4.8 legacy Windforge art remake that preserves the legacy gameplay/save baseline」。把 `evidence/loop/r5/closure/R3-F03.json` 記成 `CLOSED_LOCAL / PASS_LOCAL` 是明確 overclaim。

### 證據

**Legacy 基線（CNPGP）**

- `C:\Projects\Agent_Workspace\CNPGP_Workspace\games\windforge-expedition\contracts\slice.json:7-25`
  - 要求 `art_profiles: ["painted-frontier", "inked-myth"]`
  - 3 zones、3 resource kinds (`scrap/aether/gear`)、3 upgrades、3 workshop repair levels
  - journey：`title → tutorial → explore_zone1 → repair_workshop_1 → gate1 → combat_stage0 → upgrade0 → explore_zone2 → ... → boss_mire_colossus → upgrade2 → extract → end`
- `C:\Projects\Agent_Workspace\CNPGP_Workspace\games\windforge-expedition\contracts\gameplay-cases.json:7-50`
  - 40 個 WF-CASE，包含 TITLE/TUTORIAL、三資源、idempotent collect、repair levels、gate、UPGRADE 三選一、death/retry、EXTRACT、END、save roundtrip、wrong schema/tamper rejection、determinism、40 個案例。
- `C:\Projects\Agent_Workspace\CNPGP_Workspace\games\windforge-expedition\scripts\core\game_state.gd:6,14-17,23-25,64-69`
  - `SAVE_VERSION := 2`
  - `UPGRADE_OPTIONS = ["Storm Edge", "Ember Heart", "Gale Step"]`
  - `RESOURCE_KINDS = ["scrap", "aether", "gear"]`
  - `Phase { TITLE, TUTORIAL, EXPLORE, COMBAT, UPGRADE, EXTRACT, DEAD, END }`
  - 三段 repair cost：`{scrap:2,aether:1}`、`{scrap:3,gear:2}`、`{scrap:2,aether:2,gear:2}`
- `C:\Projects\Agent_Workspace\CNPGP_Workspace\games\windforge-expedition\scripts\core\game_state.gd:487-518`
  - save 欄位：`schema_version/seed/phase/stage/repair_level/resources/player_pos/player_hp/player_max_hp/attack_damage/attack_range/move_speed/attack_cd/kills/upgrades/boss_spawned/boss_defeated/collected/enemy_state`

**APGGE R5 Benchmark B**

- `benches/windforge-godot/main.gd:2-8,13-37`
  - 自稱 `Windforge: Legacy Pulse`
  - 玩法：`gather ore -> repair workshop -> pulse drones -> survive 3 waves (boss on wave 3) -> win/lose -> retry`
  - `SAVE_VERSION = 1`；只有單一 `ore`、`workshop_hp`、`forge_energy`、`pulse_cooldown`、`wave`、3 waves + `Drone_8_BOSS`
  - 完全沒有 `stage`、`repair_level`、`resources {scrap,aether,gear}`、`upgrades`、gate、extract、TITLE/TUTORIAL/UPGRADE/EXTRACT/END。
- `benches/windforge-godot/main.gd:703-743`
  - 實際 save payload 使用 `save_version`，欄位為 `wave/workshop_hp/ore/forge_energy/ore_nodes/drones` 等，與 legacy 的 `schema_version=2`、`stage/repair_level/resources/upgrades/...` 不相容。
- `benches/windforge-godot/main.gd:828-1000`
  - validator 只接受 `playing/won/lost`；`lost` 需 `workshop_hp=0`；`won` 需 wave 3 且 drones 空。無 legacy phase/upgrades/resources/stage 驗證。
- `benches/windforge-godot/tests/run_headless.gd:38-46,57-66`
  - 10 個測試全針對新防禦玩法（boot/HUD/gather/repair/3 waves/lose/retry/save/tamper/mesh/replay），沒有載入或執行 CNPGP 的 40 個 WF-CASE，也沒有 legacy save fixture/schema roundtrip。
- `benches/windforge-godot/README.md:7-24`
  - 直接把新防禦玩法稱為 `Legacy gameplay preserved`，屬不實陳述。
- `evidence/loop/r5/benchmark-b.json:1-181`
  - 10/10 checks；每一項都是新防禦玩法欄位。無 `stage/repair_level/resources/upgrades`，無 old/new paired art review，無兩個 art profile。
- `evidence/loop/r5/closure/R3-F03.json:5-29`
  - 唯一引用 `benchmark-b.json` + `toolchain-probes.json` 即記 `CLOSED_LOCAL / PASS_LOCAL`，未做 legacy contract mapping 或 legacy save schema 回歸。

### 重現命令

```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
rg -n "SAVE_VERSION|MAX_WAVES|workshop_hp|forge_energy|enum Phase|repair_level|UPGRADE_OPTIONS|RESOURCE_KINDS" `
  .\benches\windforge-godot\main.gd `
  C:\Projects\Agent_Workspace\CNPGP_Workspace\games\windforge-expedition\scripts\core\game_state.gd
rg -n "WF-CASE|cinder_hound|slag_sentry|mire_colossus|Storm Edge|Ember Heart|Gale Step" `
  .\benches\windforge-godot .\evidence\loop\r5\benchmark-b.json
```

預期：Benchmark B 端只找到新防禦玩法的 drone/wave/workshop_hp，找不到 legacy 的 3 資源、3 upgrade、stage/repair_level、mire_colossus/cinder_hound/slag_sentry、save schema v2。

### 最小修補

1. 若保持原需求不降級：把 CNPGP `WindforgeState`（`SAVE_VERSION=2`）與 legacy 40 cases 移植成 Godot 4.8 Benchmark B 的真正 oracle，至少覆蓋：
   - TITLE→TUTORIAL→3 zones EXPLORE→repair_level 1/2/3→gate→COMBAT→UPGRADE（Storm Edge / Ember Heart / Gale Step）→mire_colossus boss→EXTRACT→END；
   - `scrap/aether/gear`、collected node idempotency、legacy save schema v2 roundtrip、wrong-schema/tamper rejection、determinism/seed divergence、multiple seeds complete loop；
   - 兩個 art profile (`painted-frontier`, `inked-myth`) 的 paired old/new capture 與可追溯 art review。
2. 把 `run_headless.gd` 改成載入 legacy contract case set（或直接跑 CNPGP 等價的 40-case harness），evidence 必須輸出 legacy phase/save fields/upgrade/resource assertions，不能只輸出 `boot/gather/repair/3waves`。
3. 在此之前，`evidence/loop/r5/closure/R3-F03.json` 不可宣稱 `CLOSED_LOCAL`；R6 必須明確維持 Benchmark B gap（或由 Main 重開 R3-F03）。

### Owner／external decision

- 需要 **Owner 明確決策**：若要把 R5 的新防禦玩法視為新 Benchmark B 範圍，等於縮減/改寫原 legacy 需求，不能被 R6 默默接受；依現行 `REQ-APGGE-048` 必須修成 legacy parity。
- old/new paired art review 與雙 style 視覺接受度屬 Owner／visual reviewer 決策；本地 headless 測試不能替代。

---

## A1-02 — CRITICAL — Benchmark C 金鑰在 repo/交付 ZIP 洩漏；SPEC 在 repo、非真封存

### 結論

Benchmark C 的「sealed holdout」只是一個在 repo 內執行、可任意重跑的自我模擬 harness；**不是 unseen sealed benchmark**。題目 SPEC 明寫在 repo；「custodian key」被 Git 追蹤且被打包進 source release；任何人都能解密 payload。`sealed: true`、`leakage_detected: false`、`substituted_in_repo_prototype: false` 只是 builder 硬寫，不是獨立量測。

### 證據

- `scripts/build_sealed_holdout.py:18-39`
  - `KEY = BENCH / "custodian" / "key.txt"`
  - 完整 `SPEC = { "game_id": "Tideglass Foundry", "seed": 7331, ... }` 直接存在 repo 腳本；包含 `shards_required:4`、`relays_required:3`、`turn_limit:26`、`rules`、`rubric_thresholds`、`capability_set` 全部 60 PG。
- `scripts/build_sealed_holdout.py:49-55`
  - `freeze()` 直接 write `key.txt`（32 bytes hex）、`payload.enc`，並在先前刪除 `revealed-spec.json`／`reveal-receipt.json`；任何人都能重跑產生新 key 與新 freeze。
- `scripts/build_sealed_holdout.py:57-58,65-66`
  - `"frozen_before_reveal": True`、`"frozen_before_candidate_game_implementation": True` 是寫死的 JSON 常數，不是 Git commit/外部時間戳證明。
- `scripts/build_sealed_holdout.py:71-84`
  - 同一個 repo 腳本可直接讀 `key.txt`、解密、寫出 `revealed-spec.json`。
- `benchmarks/sealed-holdout/freeze.json:6-9`
  - `frozen_at = 2026-12-23T10:23:09Z`；`revealed_at` 亦為 `2026-12-23T10:23:09Z`（`reveal-receipt.json:7`）。`now()` 只到秒（`build_sealed_holdout.py:48`），時間相同仍被接受。
- `scripts/build_benchmark_c_evidence.py:18`
  - `time_ok = frozen_at <= revealed_at`，用 `<=` 而非嚴格 `>`；同秒 freeze/reveal 可 PASS。
- `scripts/build_benchmark_c_evidence.py:21-27`
  - `"sealed": True`、`"leakage_detected": False`、`"post_reveal_retuning": False`、`"substituted_in_repo_prototype": False` 全部直接寫死。
- `git ls-files` / `DELIVERY-MANIFEST.json:975`
  - `benchmarks/sealed-holdout/custodian/key.txt` 是 tracked file，manifest 記錄其存在。
- `scripts/package_apgge.py:79-83`
  - `"benchmarks"` 整棵目錄加入 source ZIP。
- 實測交付 ZIP：`deliverables/apgge-0.2.0-source.zip` 內含 `benchmarks/sealed-holdout/custodian/key.txt`（66 bytes）。
- 實測（唯讀）：用 repo 內 key 可解密 `payload.enc`，得到 SHA 與 `freeze.json.sealed_payload_sha256` 一致，解密 JSON 等於 `revealed-spec.json`。
- Git 歷史：
  - `6715e14`（R5 implementation commit）同時新增 `freeze.json`、`payload.enc`、`reveal-receipt.json`、`revealed-spec.json`、`scripts/build_sealed_holdout.py` 與 `src/games/sealed/*`，無法證明「先 freeze 再實作」。
  - `d983a8a`（release commit）才新增 `key.txt`；key 仍被納入 v0.2.0 source release。
- `evidence/loop/r5/benchmark-c.json:73-99`
  - 宣稱 `commitments_verified: true`、`freeze_before_reveal: true`、`leakage_detected: false`、`sealed: true`、`substituted_in_repo_prototype: false`，但全部只基於同一 repo 可重算的檔案與硬寫欄位。
- `scripts/secret_scan.py` 現行掃描結果為 `CLEAN`；原因是它只比對 GitHub/AWS/JWT/private-key 等 pattern，且本次未帶 `--deny-file`；它無法把 64-hex 本地對稱金鑰視為 secret。這不代表 key 沒進 repo。

### 重現命令

```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
git ls-files -- benchmarks/sealed-holdout/custodian/key.txt
Select-String -LiteralPath DELIVERY-MANIFEST.json -Pattern 'custodian/key\.txt'
@'
import zipfile
z = zipfile.ZipFile('deliverables/apgge-0.2.0-source.zip')
print([n for n in z.namelist() if 'custodian/key.txt' in n])
'@ | python -
@'
import json, hashlib, pathlib
b = pathlib.Path('benchmarks/sealed-holdout')
k = bytes.fromhex((b/'custodian/key.txt').read_text().strip())
enc = (b/'payload.enc').read_bytes()
ks = b''.join(hashlib.sha256(k+i.to_bytes(4,'big')).digest() for i in range((len(enc)+31)//32))[:len(enc)]
p = bytes(x^y for x,y in zip(enc,ks))
fz = json.loads((b/'freeze.json').read_text())
print('key_commit:', hashlib.sha256(k).hexdigest() == fz['key_commitment_sha256'])
print('payload_sha:', hashlib.sha256(p).hexdigest() == fz['sealed_payload_sha256'])
print('spec_equal:', json.loads(p) == json.loads((b/'revealed-spec.json').read_text()))
'@ | python -
```

注意：以上只驗證 repo 內 key 可解 repo 內 payload，不要在報告、log、commit 或 shell 歷史輸出 key 原文。

### 最小修補

1. **立即停止把它宣稱為 sealed**：把 `sealed`/`leakage_detected`/`substituted_in_repo_prototype` 改為由實際檢查算出（至少檢查 key 不在 repo/worktree/交付 ZIP、SPEC 不在 repo、payload 與 freeze commit 的關係），否則一律 `false`/`not-established`。
2. 從 repo、manifest 與所有新 release ZIP 移除 `custodian/key.txt`；若只是本地模擬，改成外部環境注入，不進 Git、不進 manifest、不進 package。已發布 v0.2.0 source ZIP 不可改寫，須在新版本明確記錄 R5 漏鑰與不可回復的 custody 事實。
3. 真正 Benchmark C 需要 Owner 指定獨立 custodian、獨立 repo/時序與 pre-implementation freeze commit，再 reveal；本地只能稱 `LOCAL_SIMULATED_CUSTODIAN`，不能標 `sealed: true`。
4. 將 `build_benchmark_c_evidence.py` 的 `time_ok` 改為嚴格 `frozen_at < revealed_at` 且檢查兩者不在同一個可重跑腳本產物中；`freeze.json` 不應能任意覆寫已 reveal 的檔案。更根本是外部 custodian 流程，不是多寫一個 boolean。
5. `build_benchmark_c_evidence.py:27` 的 `leakage_detected/post_reveal_retuning/substituted_in_repo_prototype` 改為真正檢查或移除，避免假證據欄位。

### Owner／external decision

- **必要 Owner／external 決策**：若仍要保留 `REQ-APGGE-049` 的 sealed unseen 主張，必須指定外部／獨立 custodian 與獨立 freeze-before-implementation 流程；目前 repo 沒有此能力。
- 若 Owner 接受 `LOCAL_SIMULATED_CUSTODIAN` 為非正式本地 fixture，則必須在 README/claims/closure 全部降級標示，不得再把 `sealed: true`、`leakage_detected: false` 或 `AC-R3-F04/PASS_LOCAL` 當真封存驗收。

---

## A1-03 — HIGH — R5 v0.2.0 的 Material/Production 只計算後忽略，40/60 被記為 60/60

### 結論

R5 v0.2.0 發布時，**Material PG11–PG20 與 Production PG51–PG60 沒有任何 scene runtime consumer**。`attachPgRuntime()` 先 `consumeAllPg()` 計算 60 個 digest 與 `consumed:true`，之後 `createPgRuntimeWorld()` 只保留 40 個 Geometry/Environment/Lighting/Animation；Material/Production 的 artifact 成為垃圾資料。這是 R5 最具體的 60-PG overclaim。

### 證據

- `git show v0.2.0:src/engine/pg-runtime.ts`（基準版）：
  - `worldIds = PG_IDS.filter(...)` 只回傳 `Geometry || Environment || Lighting || Animation`（原檔約第 4922–4927 行）。
  - `createPgRuntimeWorld()` 只呼叫對應四組 attach；沒有 Material/Production attach。
- `git show v0.2.0:src/engine/pg-kit.ts` / 目前 `src/engine/pg-kit.ts:28-55`
  - `consumeAllPg(seed)` 的結果只用來算 `groups`、`consumed`、`digest`；scene 只加入 `createPgRuntimeWorld(seed)` 回傳的 pieces。
  - `consumed: results.filter((r) => r.consumed === true).length`；而 `consumePg()` 無條件回傳 `consumed: true`（目前 `src/engine/pg-runtime.ts:4415`），因此只要 builder 拋錯以外永遠是 60。
- `evidence/loop/r5/pg-consumption.json:919`
  - `"runtime_world_objects": 40`
- `evidence/loop/r5/pg-consumption.json:162-176`（PG11）
  - `"group": "Material"`、`"consumer_module": "src/engine/pg-runtime.ts"`、`"world_piece": null`
- `evidence/loop/r5/pg-consumption.json:762-775`（PG51）
  - `"group": "Production"`、`"world_piece": null`
- `evidence/loop/r5/pg-consumption.json:898-910`（PG60）
  - `"GPU Performance Profiling"`、`"world_piece": null`；summary 是 `GPU profile WebGL2 32.07ms/31.18fps...`，全部由 seeded RNG 產生，不是 hardware measurement。
- `tests/unit/pg-runtime.test.ts`（v0.2.0）只容忍 runtime world 40 個物件；R6 工作樹現已改成 60 並新增 Material/Production 檢查（目前 `tests/unit/pg-runtime.test.ts:235-313`），反證 R5 舊測試是把 40 當 accepted baseline。
- 目前 R6 工作樹：
  - `src/engine/pg-runtime.ts:5545-5583` 改為 `PG_IDS.forEach`，Material/Production 有 attach。
  - `evidence/loop/r6/pg-consumption.json:11,1416` 記 `runtime_world_objects: 60` 並自注：「R6 replaces R5's 40-object world where Material and Production PG specs were computed but not runtime-consumed.」這是對 R5 缺陷的直接承認。
- **目前尚未接回 verifier**：`scripts/verify_ambp.py:826-837` 仍讀 `evidence/loop/r5/pg-consumption.json`，且第 837 行仍要求 `runtime_world_objects == 40`。R6 evidence 尚未成為驗收依據。

### 重現命令

```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
git show v0.2.0:src/engine/pg-runtime.ts | Select-String -Pattern 'group === "Geometry" \|\| group === "Environment"|worldIds' -Context 2,3
python -B -c "import json; d=json.load(open('evidence/loop/r5/pg-consumption.json',encoding='utf-8')); print('world_objects=',d['runtime_world_objects']); print([(e['id'],e['group'],e['world_piece']) for e in d['entries'] if e['group'] in ('Material','Production')][:5])"
rg -n "runtime_world_objects|r5.pg.world_pieces|pg-consumption.json" scripts/verify_ambp.py
```

### 最小修補

1. 保留 R5 archive 但明確記錄 v0.2.0 的 60-PG 宣稱不實；不要把 R6 的 60 object 修補回寫成 R5 已達標。
2. 更新 `scripts/verify_ambp.py`：R6 驗收讀 `evidence/loop/r6/`（或新版 evidence），要求：
   - `total=60`、`runtime_world_objects=60`；
   - 每個 PG 都要有非 anchor 的 runtime consumer 或明確降級狀態；
   - Material 10 個都必須 `material_bound.userData.pgId === PGxx`（不能只算 summary）；
   - Production 10 個都要有相應真實 THREE object/payload（不是只在 JSON 寫 `passed:true`）。
3. 加入 destructive mutation：移除 `attachMaterialObject` 或 `attachProductionObject` 必須使 R6 verifier 失敗，禁止再以 `consumePg().consumed === true` 當唯一證據。
4. R6 claims/README/AGENTS 必須同步修正：R5 是 40/60，R6 candidate 是待驗證修補，不能留「R5 已 60/60」。

### Owner／external decision

- 無需 Owner 決定；由 Main 完成本地修補與 verifier 綁定即可。但若 Owner 要把「descriptor sample mesh」也視為消費，需明確界定 runtime consumption 的判定門檻並寫進 acceptance，而非由 builder 自行宣告。

---

## A1-04 — HIGH — 目前 R6 仍有 17 個 anchor-only PG；PG53–60 多為合成展示而非真 runtime 消費

### 結論

R6 工作樹已把 60 個群組加入 scene，Material 10 個也有真正 `MeshPhysicalMaterial`/`MeshToonMaterial` 等 sample mesh；但**仍不能說 60/60 都是真正 runtime capability consumer**。目前 `evidence/loop/r6/pg-consumption.json` 中 17 個 PG 的 `runtime_kinds` 只有 `["Group","Object3D"]`，即 descriptor anchor 或裸 target；Production 仍有多項是「用 RNG 造一個看起來像結果的展示物件」。

### 證據

**目前仍 anchor-only / 無實際效果（17 個）**

`evidence/loop/r6/pg-consumption.json` entries 的 `runtime_kinds` 為 `["Group","Object3D"]`：

- Environment：`PG22` Biome、`PG23` Modular Architecture、`PG24` Industrial Asset Families、`PG28` Level Layout、`PG29` Environmental Storytelling
- Lighting：`PG34` Ambient Occlusion、`PG36` Fog & Volumetric Effects、`PG38` Tone Mapping & Color Grading、`PG39` Bloom & Post-processing
- Animation：`PG43` Skinning & Weighting、`PG44` Animation Clips、`PG45` Animation Blending、`PG46` IK & Attachment、`PG47` Procedural Motion、`PG48` Particle Effects、`PG49` Dynamic Weather、`PG50` Interaction Feedback VFX

對應程式：

- `src/engine/pg-runtime.ts:4684-4722`：`attachEnvironmentObject()` 只處理 `PG21,PG25,PG26,PG27,PG30`。
- `src/engine/pg-runtime.ts:4725-4864`：`attachLightingObject()` 只處理 `PG31,PG32,PG33,PG35,PG37,PG40`。
- `src/engine/pg-runtime.ts:4866-4920`：`attachAnimationObject()` 只處理 `PG41`、`PG42`、`PG46`；`PG46` 僅加空 `Object3D` target，無 IK solver。
- `src/engine/pg-runtime.ts:5573-5578`：沒有 child 時只建立 `descriptor-anchor`。
- `rg -n "AnimationMixer|SkinnedMesh|EffectComposer|setRenderTarget|readRenderTargetPixels|PMREMGenerator" src/engine/pg-runtime.ts src/games` 找不到真正的 animation/postprocess/capture consumer（只有 comment/descriptor 或 materials 名稱）。
- `src/games/*/world.ts` 的實際場景仍各自建立 `THREE.FogExp2`，不是消費 PG36；renderer tone mapping 仍由 `GameRuntime` constructor 硬設，不是 PG38；沒有 EffectComposer，所以 PG39 未消費。

**Production 的合成/表面消費**

- `PG53 Culling & Spatial Queries`：`src/engine/pg-runtime.ts:5292-5341` 用一個新 `OrthographicCamera` 算自己的 frustum marker，沒有取代或接入 renderer 的實際 culling。
- `PG54 Texture Compression`：`src/engine/pg-runtime.ts:3971-4015` 宣稱 `container: "KTX2"`、`format` 可為 `UASTC/ETC1S/BC7/ASTC*`；但 `attachProductionObject()` 在 `src/engine/pg-runtime.ts:5343-5373` 只建立 16×16 `Uint8Array` 的 `RGBAFormat DataTexture`，沒有 `CompressedTexture`、KTX2 loader、Basis transcode 或真正壓縮。把 tex.name 設成 `pg54-KTX2` 不是 KTX2。
- `PG55 Asset Caching`：`src/engine/pg-runtime.ts:5376-5398` 在函式內新建 `cache = new Map()`，只 `get` 同一個 key 兩次，`hits` 必然 1；不是跨 asset／跨 frame 的真實 cache。
- `PG56 Deterministic Generation`：builder 直接寫 `verified: true`、`drift: 0`（`src/engine/pg-runtime.ts:4086-4101`）；attach 只把 spec 當點雲畫出，沒有實際 replay/驗證 lockfile。
- `PG57 Multi-view Asset Review`：builder 用 RNG 造 `coverage/silhouetteIou/defects/score/passed`（`src/engine/pg-runtime.ts:4109-4166`）；attach 只放 sample box 和多個從未 render 的 camera（`src/engine/pg-runtime.ts:5431-5454`）。
- `PG58 Runtime Visual Capture`：builder 用 RNG 造 frameCount/timeline（`src/engine/pg-runtime.ts:4169-4215`）；attach 雖建 `WebGLRenderTarget`（`src/engine/pg-runtime.ts:5457-5474`），但全 repo 無 `renderer.setRenderTarget()`/`readRenderTargetPixels()`/render-to-target，target 從未被使用。
- `PG59 Visual Regression`：`src/engine/pg-runtime.ts:4218-4278` 的 `pixelDiff/passed/ssim` 是 seeded RNG；attach 在 `src/engine/pg-runtime.ts:5476-5511` 更用 `hash2(x,y,seed+59)` 生成 8×8 假 diff 圖，完全沒讀實際 frame 或 golden。
- `PG60 GPU Performance Profiling`：`src/engine/pg-runtime.ts:4281-4332` 用 RNG 造 frameTime/drawCalls/triangles/`profileSource`；attach 把 `probeTimeline` RNG 畫成線（`src/engine/pg-runtime.ts:5513-5539`）。實際 GPU profile 在 `evidence/loop/r5/gpu-profile.json` 另行量測，兩者無綁定；不能把 RNG summary 當 runtime profiling。

**Material 的公平說明**

- `src/engine/pg-runtime.ts:5043-5222` 確實把 PG11–20 映射到 live `MeshPhysicalMaterial`/`MeshStandardMaterial`/`MeshToonMaterial` 與 DataTexture，且目前 4 個世界只透過 `attachPgRuntime()` 建立這些 sample mesh。這一點已從 R5 的「完全忽略」改善；但它們仍是額外樣本球/貼圖，不是遊戲實際世界材質或養成管線的 consumer，應在 evidence 中用 `sample/material_live_mesh` 與 `gameplay material` 區分，不能寫成「引擎 PBR/NPR 已整合」。

### 重現命令

```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
python -B -c "import json; d=json.load(open('evidence/loop/r6/pg-consumption.json',encoding='utf-8')); rows=[(e['id'],e['group'],','.join(e.get('runtime_kinds',[])),e.get('world_object_children')) for e in d['entries']]; print('anchor_only=',[(r[0],r[1]) for r in rows if r[2]=='Group,Object3D']); print('world=',d.get('runtime_world_objects'))"
rg -n "setRenderTarget|readRenderTargetPixels|CompressedTexture|AnimationMixer|EffectComposer|PMREMGenerator|SkinnedMesh" src/engine/pg-runtime.ts src/games -g '*.ts'
rg -n "attachEnvironmentObject|attachLightingObject|attachAnimationObject|descriptor-anchor|case \"PG5|case \"PG60" src/engine/pg-runtime.ts
```

### 最小修補

1. 對 17 個 anchor-only PG，逐一實作真實 runtime consumer 或改記 `SPEC_ONLY`：
   - Env：PG22/23/24/28/29 至少產生並掛載可辨識的 biome/模組/工業件/level layout/story object，且由關卡實際使用。
   - Lighting：PG34 AO map/pass 要真的綁到材質或 postprocess；PG36 要由 scene fog/volumetric material 消費；PG38 要調整 `renderer.toneMapping/exposure`；PG39 要有 composer/pass 或移除 `CONSUMED`。
   - Animation：PG43 要 SkinnedMesh/skeleton weights；PG44 要 AnimationClip+AnimationMixer 並實際播放；PG45 要 blend weights；PG46 要真的有 IK 計算；PG47–50 要對應 motion/particle/weather/VFX 實際更新。
2. PG53–60 必須接真實數值：
   - PG53 用實際 scene render camera/frustum 與物件查詢結果。
   - PG54 用真正的壓縮 texture/KTX2 或如實標示只為 RGBA8 展示。
   - PG55 cache 跨 asset/frame 存活，不能只 new Map 後 double get。
   - PG56 verify 要讀真正生成物/重播 digest，不能 builder 自寫 `verified:true`。
   - PG57 真的 render 多視角並輸出 capture；PG58 render target 要 render/readback 成 PNG；PG59 必須比對真實 frame 與 golden；PG60 必須來自 `EXT_disjoint_timer_query`/CDP/實際 renderer.info，而不是 RNG。
3. 更新 `evidence/loop/r6/pg-consumption.json` 及 verifier：禁止 `runtime_kinds` 只有 `Group,Object3D` 的項目、禁止 builder 自證；未達成前把 `consumed` 數字下修或列 `SPEC_ONLY`，不要維持 60/60。

### Owner／external decision

- 無 Owner 決策可繞過：`REQ-APGGE-044`／AGENTS 已明定 numeric-only/descriptor-only 不得計為 consumed。若 Main 要縮小「consumed」定義，必須經 Owner 修改 acceptance 並如實降級，不能由 R6 builder 自行宣告。

---

## A1-05 — MEDIUM — R5 引擎 `Math.random()` 與 claims lint 漏掃；工作樹已修但 R5 release 未修

### 結論

R5 v0.2.0 的 `src/engine/audio.ts` 有兩個 `Math.random()`；當時 `scripts/verify_claims.py` 只掃 `src/games`，因此 claims lint 仍 PASS。目前工作樹已加入 seeded noise 與 `determinism.test.ts`，且 `verify_claims.py` 已擴至 `src/engine`＋`src/games`；但 `v0.2.0` tag/source ZIP/舊 evidence 仍封存舊行為，不能把 R6 修補倒推成 R5 本來沒有問題。

### 證據

- R5 baseline：
  - `git show v0.2.0:src/engine/audio.ts` 第 66 行：`for (...) data[i] = Math.random() * 2 - 1;`；第 100 行 ambient noise 同樣 `Math.random()`。
  - `git show v0.2.0:scripts/verify_claims.py`：只 `for p in sorted((ROOT/"src/games").rglob("*.ts"))` 檢查 `Math.random`。
  - `git show v0.2.0:tests/unit/determinism.test.ts`：不存在。
- 目前工作樹（20:43–20:45 修補）：
  - `src/engine/audio.ts:8-22` `deterministicNoiseSample`/`fillDeterministicNoise`；第 90、124 行改用 deterministic buffer。
  - `scripts/verify_claims.py:58-62` 掃 `("src/engine","src/games")`。
  - `tests/unit/determinism.test.ts:20-48` 新增 no-Math.random 掃描與 replay/seed-sensitive 測試。
- 目前重掃 `src/engine` 與 `src/games` 已沒有實際 `Math.random()` call（只剩註解文字）；`npx tsc --noEmit` 目前通過。
- 但 R5 release artifact/source ZIP 仍是修補前 bytes；raw release tag `v0.2.0` 不可移動，R6 必須在 release/truth docs 區分。

### 重現命令

```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
git show v0.2.0:src/engine/audio.ts | Select-String -Pattern 'Math\.random'
git show v0.2.0:scripts/verify_claims.py | Select-String -Pattern 'src/games|src/engine|Math\.random'
rg -n 'Math\.random' src/engine src/games
```

### 最小修補

1. 保留現有 deterministic audio 修補與新測試；把 `determinism.test.ts` 加進 R6/下一次 release 的 required test/CI 清單，不能只留在 untracked worktree。
2. 在 R6 truth/report 明確寫：`v0.2.0` R5 audio 違反 determinism，R6 才修正；不可用 R6 結果回寫 R5 PASS。
3. 未來重打包/發版前重跑 `verify_claims.py`、`npm run test:unit` 與 `secret_scan.py`，並把 source ZIP 重新產生為新版本（不可覆寫舊 v0.2.0 交付物）。

### Owner／external decision

- 無；本地 Main 修補即可。

---

## A1-06 — HIGH — Save/load 語意 validator 仍有重大缺口

### 結論

AGENTS 宣稱「Save/load deserializers enforce semantic invariants and reject malformed payloads fail-closed」，但 Holdout 與 Sealed 的 validator 不成立；Breakwater v2 wrapper 與 Windforge 也有殘留。這不是只有「缺測試」：目前函式會**接受**明確違反遊戲不變量的 JSON。

### 證據

**A1-06a Holdout（Signal Vault）— HIGH**

- `src/games/holdout/state.ts:417-448`：
  - `health` 只檢查 finite 且 `>= 0`，沒有 `<= 100`。
  - `actionPoints` 只檢查整數且 `>= 0`，沒有上限 2。
  - `maxTurns` 只檢查整數 `>= 1`，沒有固定 12 或 `turn <= maxTurns`。
  - `score` 只檢查 finite（可負、可無限大近似值不檢查範圍）。
- `src/games/holdout/state.ts:456-510`：relays/enemies 只檢查非空 id、座標範圍、boolean/hp>=0；未拒絕重複 id、重疊位置、`active:false` 但 hp>0、`status:"won"` 但 captured 數量不足。
- `src/games/holdout/state.ts:520-532`：直接回傳解析結果，沒有 status/health/turn/relay consistency check。
- `tests/unit/holdout-state.test.ts:72-81` 只有 roundtrip/restart happy path；沒有 invalid payload corpus，也沒有任何 `expect(...).toThrow()` save 測試。

可被接受的非法例（目前會回傳 state，不 throw）：

```json
{
  "status": "won",
  "seed": 5,
  "turn": 1,
  "maxTurns": 9999,
  "health": 9999,
  "actionPoints": 999,
  "player": {"x": 0, "y": 0},
  "relays": [
    {"id":"r","x":0,"y":0,"captured":false},
    {"id":"r","x":0,"y":0,"captured":false},
    {"id":"r","x":0,"y":0,"captured":false}
  ],
  "enemies": [
    {"id":"e","x":4,"y":4,"hp":0,"active":false},
    {"id":"e","x":4,"y":4,"hp":0,"active":false},
    {"id":"e","x":4,"y":4,"hp":0,"active":false}
  ],
  "score": -999,
  "events": []
}
```

**A1-06b Sealed Tideglass — HIGH**

- `src/games/sealed/state.ts:165-193`：
  - 只檢查 `turn` 1..26、`actionPoints` 0..3、`stability` 0..100、`shardsHeld` 0..4，但沒有驗證 `turnLimit`、`maxActionPoints`、`cols`、`rows`、`maxActionPoints` 等欄位是否等於固定規格。
  - Relay 只檢查 `Number.isInteger(x/y)`（第 183-184 行），**不檢查 0..5 邊界**；hazards 同樣只有整數檢查（第 187-188 行）。
  - 沒有驗證 shards/relays/hazards 不重疊、不佔 player/exit，沒有驗證 `status:"won"` 必須所有 relay channeled、`status:"lost"` 必須 stability<=0 或 turn>=turnLimit。
- `tests/unit/sealed-holdout.test.ts:79-92` 名稱寫 "complete semantic invariants"，實際只測 `player.x=99` 與 `shardsHeld=4` 兩個 mutation。

目前會接受的非法例：

- `{"state": {..., "maxActionPoints": 999, "cols": 1, "turnLimit": -5}}`：validator 全部接受；`applySealedAction().endTurn` 會把 AP 設成 999，`move` 可越界/錯誤。
- `relays[0].x = 999`：validator 接受（只檢查整數）。
- `status:"won"` 但 3 個 relay 都 `channeled:false`：validator 接受。

**A1-06c Breakwater v2 wrapper — MEDIUM**

- `src/games/breakwater/world.ts:401-429`：
  - 只檢查 `cellActive.filter(Boolean).length === 3 - (breakers repaired + cells)`，不檢查哪三個 energy cell 被收集。
  - 惡意／損壞 v2 save 可把已收集的 cell 換成另一個位置（或反之），總數仍對而保存的 `cellActive` 與實際歷史不一致；`tests/unit/breakwater-state.test.ts` 完全沒有測這層 wrapper。

**A1-06d Windforge web — MEDIUM**

- `src/games/windforge/state.ts:410-445`：`energy` 只檢查整數 `>=0`，沒有上限；`inArena` 只檢查座標區間；之後未檢查 ore 數上限（只 `length 1..64`）、duplicate id、maxWaves 與固定 3 的一致性。
- `tests/unit/windforge-state.test.ts` 雖有 22 個 malformed cases，但仍未涵蓋 energy 上限、duplicate ore/enemy id、`playing` 但 wavesCleared==maxWaves 等。

### 重現命令

```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
rg -n "maxTurns|actionPoints|health|constraints|invalid|rejects semantically" tests/unit/holdout-state.test.ts src/games/holdout/state.ts
rg -n "maxActionPoints|turnLimit|cols|rows|relays|hazards|complete semantic" tests/unit/sealed-holdout.test.ts src/games/sealed/state.ts
rg -n "cellActive|expectedActive" src/games/breakwater/world.ts
```

要動態確認，新增一個 Vitest RED case 後執行：

```powershell
npx vitest run tests/unit/holdout-state.test.ts tests/unit/sealed-holdout.test.ts
```

最小 RED case：

```ts
// holdout: 目前不會 throw
expect(() => deserializeHoldout(JSON.stringify({
  ...createHoldoutState(5), health: 9999, actionPoints: 99, maxTurns: 9999, status: "won"
}))).toThrow();

// sealed: 目前會回傳非 null
const s = createSealedState(7331);
const bad = JSON.parse(serializeSealedState(s));
bad.state.maxActionPoints = 999;
bad.state.relays[0].x = 999;
expect(deserializeSealedState(JSON.stringify(bad))).toBeNull();
```

### 最小修補

1. Holdout：以常數 `HOLDOUT_MAX_TURNS=12`、`HOLDOUT_START_HEALTH=100`、`HOLDOUT_START_ACTION_POINTS=2`、relay/enemy 固定 count/id/座標唯一性做完整 invariant；`1 <= turn <= maxTurns`、`health <= 100`、`actionPoints <= 2`、`won` 必須 captured=3 且敵方合理、`lost` 必須 health=0 或 turn>maxTurns；加入 invalid corpus test。
2. Sealed：驗證 `turnLimit===26`、`maxActionPoints===3`、`cols===rows===6`、shards/relays/hazards 全部 0..5、唯一佔位且不與 player/exit 重疊、status 一致；以 canonical `createSealedState(seed)` 檢查布局或至少比較不可變欄位；加入 tamper corpus。
3. Breakwater：v2 wrapper 應保存完整 `cellCollected` bitmask（或直接從 canonical progression/位置驗證）並拒絕只符合 count 的任意 flag；補 wrapper 單元測試。
4. Windforge web：補 `energy` 上限、id 唯一、maxWaves 固定與 status/phase 完整不變量，同步補測試。

### Owner／external decision

- 無；本地 Main 修補即可。

---

## A1-07 — MEDIUM — Benchmark A 核心旅程沒有 teleport/direct-state，但證據硬寫且 restart 用 pointer click

### 結論

純就 `scripts/run_r5_journey.mjs` 的實際呼叫圖檢查：**核心勝利旅程確實是鍵盤驅動**，沒有呼叫 `debug.teleport()`、`window.__APGGE__.load()`、`window.__APGGE__.restart()` 或 `debug.interact()`；`state()` 與 `pos()` 只讀 `getState()`/`debug.position()`。`benchmark-a.json` 也有 15 個 waypoint、304 key events、狀態由 playing→won。這一點不應被誤判成作弊旅程。

但 R5 的證據與 claim 有幾個問題：

1. `scripts/run_r5_journey.mjs:15` 在跑之前就硬寫 `real_input_only: true, teleport_used: false, direct_state_mutation: false, keyboard_only_navigation: true`；沒有 instrumentation 或 assertion 真正偵測 direct-state API 呼叫次數。即使之後有人加了一行 teleport，報告仍會先宣稱 false。
2. `run_r5_journey.mjs:115` 用 `page.click('[data-end="restart"]')` 做 HUD restart；移動/互動是鍵盤，但嚴格「keyboard-only」旅程包含 restart 時不成立。Breakwater 本身有 `KeyR` 在 non-playing 時 reset（`src/games/breakwater/world.ts:473-479`），可改鍵盤。
3. `run_r5_journey.mjs:26` 依賴 `debug.position()` 這個 debug API；雖然唯讀，但生產頁面同時暴露 `debug.teleport`/`debug.interact`（`src/games/breakwater/world.ts:492-505`），且不受 benchmark mode 限制。
4. R6 新候選 `scripts/run_r6_journey.mjs:12-16` 目前仍複製相同硬寫欄位與 `page.click` restart，且 `verifier` 欄仍寫 `run_r5_journey.mjs`；若 R6 要宣稱修正，需同步處理。

### 證據

- `scripts/run_r5_journey.mjs:20-26`：`tap()` 用 `page.keyboard.down/up`；`interact()` 用 `page.keyboard.press("KeyE")`；`pos()` 只讀 `debug.position()`。
- `scripts/run_r5_journey.mjs:27-54`：`driveTo()` 由目前位置與目標計算按鍵，不使用 teleport。
- `scripts/run_r5_journey.mjs:114-116`：restart 使用 `page.click`。
- `evidence/loop/r5/benchmark-a.json:1-40`：15 waypoint、`taps`、`key_events:304`（需讀末端）、`final_state.status:"won"`、`restart_state`。
- 全檔 `rg -n "debug.teleport|__APGGE__\\.load|__APGGE__\\.restart|debug.interact" scripts/run_r5_journey.mjs`：無匹配。

### 重現命令

```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
rg -n 'debug\.teleport|__APGGE__\.load|__APGGE__\.restart|debug\.interact|page\.keyboard|page\.click|debug\.position' scripts/run_r5_journey.mjs
rg -n 'teleport_used|direct_state_mutation|keyboard_only_navigation|real_input_only' scripts/run_r5_journey.mjs evidence/loop/r5/benchmark-a.json
```

若環境有硬體 GPU 與 Chrome，原腳本執行：

```powershell
node scripts/run_r5_journey.mjs
```

### 最小修補

1. 移除報告中執行前硬寫的 `teleport_used/direct_state_mutation/...`；在 `page.addInitScript()` 包裝 `window.__APGGE__`（或讓 world 提供 `getDebugCalls()`），記錄所有 mutator 呼叫（`teleport/load/restart/interact/move/act`）與 `getState`/`getPosition` 讀取，最後用 assertion 確認 mutator count=0。
2. Restart 改用 `page.keyboard.press("KeyR")`（Breakwater non-playing 時 reset）或其他鍵盤路徑，移除 pointer click；若 product 不提供鍵盤 restart，則把 claim 改成 `keyboard_navigation_only` 並把 restart 明確列為 HUD button 測試，不要寫 keyboard-only。
3. `run_r6_journey.mjs` 修正上面的問題並把 `verifier` 指自己；將 `evidence/loop/r6/benchmark-a.json` 綁定 script hash 與實際 mutator count。
4. 不要把既有 `benchmark-a.json` 的 hardcoded boolean 當獨立證明；可在 report 加 `mutator_calls: {teleport:0,...}` 的實測欄位。

### Owner／external decision

- 無；本地 Main/QA 修補即可。

---

## A1-08 — MEDIUM — 生產 runtime 暴露 direct-state/debug mutator；resize/camera 與 Sealed lifecycle 缺口

### 結論

即使 Benchmark A 本身沒有 teleport，**產品頁面仍把 direct-state 與作弊 API 暴露給任意 JS**，且無環境開關；同時 R3 RCA 已指出的相機 resize aspect 問題仍未修，Sealed 的 `R/M` 快捷鍵只在 playing 狀態處理，與 HUD 控制說明不一致。

### 證據

**Debug/direct-state API（所有世界）**

- `src/engine/core.ts:20-31`：`ApggeDebugApi` 提供 `save/load/restart`，`debug` 是任意 mutator map。
- `src/games/breakwater/world.ts:482-505`：`load(payload)`、`restart`，以及 `debug.teleport(x,z)` 直接改 `player.x/z`、`debug.interact()` 直接呼叫互動。
- `src/games/windforge/world.ts:324-350`：`load(payload)` 與 `debug.teleport`、`debug.collect/pulse/repair` 直接改 state/呼叫動作。
- `src/games/holdout/world.ts:446-480`：`debug.teleport` 公開註解「QA-only helper」，但仍直接 `state = { ...state, player: {x:px,y:py} }`（約第 462 行），繞過 `applyHoldoutAction` 的 adjacency/AP 規則。
- `src/games/sealed/world.ts:226-237`：`load(payload)`、`debug.move`、`debug.act`；`debug.move` 直接 `doAction`，`load` 可注入任意通過寬鬆 validator 的狀態。
- `tests/qa/e2e.mjs` 多處用 `debug.teleport`/`debug.move` 直接走完遊戲（例如第 214、224、248、263、266、269、277、280、283、340、348、357、414 行），證明這些 API 在正式 build 中存在且有效；E2E 的通過不能當無作弊旅程證據。

**Resize → camera aspect 不更新（R3 已知，R5 未修）**

- `src/engine/runtime.ts:40-43` 的 `resize()` 只更新 renderer `setPixelRatio/setSize`，不改任何 camera。
- 四個 world 只在建立時設定 aspect：
  - `src/games/breakwater/world.ts:94`
  - `src/games/windforge/world.ts:68`
  - `src/games/holdout/world.ts:67`
  - `src/games/sealed/world.ts:26`
- `rg -n "camera\\.aspect" src -g "*.ts"` 無匹配，故視窗 resize 後畫面比例/投影會錯。

**Sealed lifecycle 快捷鍵**

- `src/games/sealed/world.ts:34` HUD controls 列 `R Restart`, `M Mute`。
- `src/games/sealed/world.ts:245-256`：`KeyE/Space/WASD/KeyR/KeyM` 全部包在 `if (state.status === "playing")`；一旦 won/lost，鍵盤 `R`/`M` 不再作用（只能按 HUD button；`window.addEventListener("apgge:restart", reset)` 仍存在）。

**清理（低嚴重度殘留）**

- `src/games/holdout/world.ts:410-436` 用匿名 `window.addEventListener("keydown", ...)` 和 canvas pointer listeners；`beforeunload` 只 dispose audio/runtime（第 562-565 行），沒有移除 key/pointer listeners。單頁卸載時影響小，但在 remount/test harness 會累積 listener。
- `src/engine/runtime.ts:91-95` `dispose()` 只 remove resize + renderer.dispose；沒有處理場景材質/geometry disposal（R3 RCA 材質 cache/dispose 仍未完整改善）。

### 重現命令

```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
rg -n 'teleport|debug\.move|debug\.act|load: \(payload|restart:' src/games src/engine/core.ts tests/qa/e2e.mjs
rg -n 'private resize|setSize|new THREE\.PerspectiveCamera|camera\.aspect' src/engine/runtime.ts src/games
rg -n 'state\.status === "playing"|KeyR|KeyM|controls:' src/games/sealed/world.ts
```

### 最小修補

1. 把 `teleport/interact/collect/pulse/repair/load` 等 mutator 置於 explicit QA mode（例如 `window.__APGGE_QA__` 或 build env flag），正常產品頁面與 Benchmark A 頁面不暴露；至少 Benchmark A 執行時要卸除或封印 `debug.teleport` 並 assert call count=0。
2. 提供 `GameRuntime` camera registration 或各 world `resize` handler：`camera.aspect = innerWidth/innerHeight; camera.updateProjectionMatrix()`；在 `dispose()` 同步移除。
3. Sealed 將 `KeyR`/`KeyM` 移出 `state.status === "playing"` guard（或明說只 playing 有效並改 HUD 文案）；holdout 改用 `InputController` + dispose，或用可移除 listener wrapper。
4. cleanup 補 `scene.traverse` geometry/material/texture dispose（含 `setRenderTarget`/renderer info），並加 remount/re-resize 測試。

### Owner／external decision

- 無；本地 Main 修補即可。若 Owner 要保留公開 debug API 給外部工具，需定義安全/gating 規則；預設不應在 Benchmark/正式頁面暴露 direct-state cheat。

---

## A1-09 — MEDIUM — Sealed/Tideglass 遊戲規格與驗收證據仍不完整（附帶 C 結論）

### 結論

除 key 洩漏外，Tideglass Foundry 的本地實作與 `revealed-spec.json` 也不完全一致，且 Benchmark C 只有 4 個 pure-state Vitest 測試，並沒有像 A/B 那樣的完整 journey/HG/artifact 證據，不足以支撐「passes shared Hard Gates / full HG harness」。

### 證據

- `benchmarks/sealed-holdout/revealed-spec.json`：`rules.rest_action_restores: 4`。
- `src/games/sealed/state.ts:82-148`：`SealedAction` 只有 `move/collect/channel/endTurn`，沒有 rest action、stability 恢復 4 的實作；`grep rest` 在 state/world 無對應功能。
- `scripts/build_benchmark_c_evidence.py:10-15`：只跑 `npx vitest run tests/unit/sealed-holdout.test.ts`，要求 `numTotalTests==4`、`numPassedTests==4`。
- `evidence/loop/r5/benchmark-c.json:100-160`：4 個測試都是 state 層級；沒有 browser journey、完整交互、win path 在實際 sealed-holdout.html 的鍵盤/點擊測試，也沒有對完整場景的 hard-gate 結果。
- `tests/qa/e2e.mjs` 只在 launcher 菜單 assert 4 games（第 161 行），沒有進 `sealed-holdout.html` 玩完/驗證 win。
- `evidence/loop/r5/visual-oracle.json:142-174` 只有 sealed-holdout 的 triangles/draws/ready/frame/GLB/PG、截圖 stats；這是畫面/效能 smoke，不是完整遊戲規則/流程驗收。
- `evidence/loop/r5/benchmark-c.json:79-99` 的 `sealed/leakage_detected/post_reveal_retuning/substituted_in_repo_prototype` 全部硬寫，見 A1-02。

### 重現命令

```powershell
cd C:\Projects\Agent_Workspace\APGGE_Workspace
rg -n 'rest_action_restores|type SealedAction|case "channel"|case "collect"' benchmarks/sealed-holdout/revealed-spec.json src/games/sealed
rg -n 'sealed-holdout|numTotalTests|tests_total|sealed":' scripts/build_benchmark_c_evidence.py tests/qa/e2e.mjs evidence/loop/r5/benchmark-c.json
```

### 最小修補

1. 對齊 spec：實作 rest action（4 stability restore；若設計不採用則從 SPEC 移除並重新 freeze，不能讓 UI/規則默默不一致）。
2. 為 `sealed-holdout.html` 加真正 browser journey：鍵盤 move/collect/channel/exit，至少能 reach won 與 save/load/restart；再納入 shared HG/harness evidence。
3. `benchmark-c.json` 改由實際檢查與 journey 結果產生 `leakage_detected/post_reveal_retuning/substituted_in_repo_prototype`，不得硬寫；測試總數不能只以 4 個 state tests 就 PASS。

### Owner／external decision

- 需 Owner/external 決定真 Benchmark C 封存/獨立評估邊界（同 A1-02）；本地至少先降級 claim 並補完整本地 browser journey。

---

## 必須回給 Main 的整合結論

1. **R5 release 不可再宣傳為完整產品通過**：`v0.2.0` 的 Benchmark B、Benchmark C、60/60 PG、engine determinism、save invariant 均有具體反證；v0.2.0 tag/release 不改寫，但 R6 truth/acceptance 必須明確列為 R5 overclaim。
2. **R6 工作樹目前有真實進展但不能據此直接驗收**：
   - 已修：audio deterministic、engine+games Math.random 掃描、R6 的 60-object Material/Production attach 及相關單元測試（40 unit tests）。
   - 未接上：`evidence/loop/r5` 與 `verify_ambp.py` 仍檢查舊 40-object 證據；R6 evidence 尚未成為 verifier 的真實 oracle；17 個 anchor-only PG 與 PG53–60 合成展示仍在。
3. **Priority blockers**：
   - 先修 A1-01（Benchmark B legacy parity 或正式降級）與 A1-02（key/custody claim 立即降級、移除金鑰），因為兩者直接推翻 R5/R6 的 A/B/C 核心資格。
   - 再把 R6 verifier 綁到 R6 evidence、修 A1-04 真實 PG consumer、A1-06 save invariants。
4. 不需 Owner 決策的本地修補：A1-03 verifier wiring、A1-04 runtime consumers、A1-05 release truth、A1-06 save validators、A1-07 benchmark instrumentation、A1-08 debug gating/resize/lifecycle、A1-09 rest/spec + browser journey。
5. 必須 Owner/external 決策：A1-01 若要接受非 legacy 玩法替換（不建議；目前需求要求 preserve legacy）；A1-02 若要真 sealed Benchmark C 或接受 local simulated fixture；paired old/new art review 與正式視覺接受度亦不能由本地 headless 自簽。

