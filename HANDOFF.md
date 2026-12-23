# HANDOFF — APGGE v0.3.0 + R58 全棧審查修補 SESSION

- **Fresh-session 入口：** 先讀本檔、`CLOSEOUT.md`、`deliverables/APGGE-R58-ART-PLAYABILITY-RCA.md`、`deliverables/APGGE-R58-FULLSTACK-REMEDY.md`、`orchestration/loop-r58/GOAL-CARD.json`、`orchestration/loop-r58/PLAN.md`、`orchestration/loop-r58/task-list.tsv`、`orchestration/loop-r58/DAG.tsv`、`workstreams/loop-r58/CONSOLIDATED.md` 與 `workstreams/loop-r58/R58-REVIEW-DISPOSITION.md`。
- **目前產品版本：** APGGE **0.3.0**（tag `v0.3.0`、release commit `d815803`；此 session 工作樹起始 HEAD 為 `6e95cea`）。AMBP base contract 為 `2026.12.23-r5-apgge-ambp`，R6/R58 audit overlay 保留於 `AMBP/r6/` 與 R58 session 目錄。R58 是 **audit/remedy-design session**，沒有新增產品版本、沒有修改 `src/`、沒有移動或覆寫任何歷史 tag/release。
- **控制面基線：** 專案既有證據為 AES 0.11.0 / AMBP 2026.12.22-r12、CKRS 0.6.0；R58 另以 **AES 1.0.0 / AMBP 2026.12.23-r14 source candidate** 與 **CKRS 0.7.0 local candidate plugin tree** 完成 readback／研究；因兩者為 dirty candidate 且 AES 自身 loop 未封閉，R58 僅記為 `PORTABLE_GOAL` / `aes_activation=NOT_ACTIVATED_PORTABLE_GOAL_ONLY`，不宣稱 released 或 activated。
- **宣稱邊界：** 所有本地收據為 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY`；`formal_qualification=false`、`host_authenticity_verified=false`、`can_accept_mission=false`。外部盲視覺／語意審查、external oracle anchor、external Benchmark C custodian、authentic AES FSAR/Mission Gate、Owner GDD/provider triage 全部仍 OPEN，從未偽報 PASS。

## R58 最終產品裁決

**v0.3.0/R6 是可信的本地原型／證據硬化，不是產品目標完成。** R6 真修好了 60/60 live PG consumers、determinism、save invariants、lifecycle、Benchmark B 40/40 legacy gameplay/save parity、Benchmark C 本地真鍵盤 route、Benchmark A failure/retry/save、raw PNG recompute、OSV/REUSE、CI/remote protection；但沒有修好 M1 professional art、完整 10–20 分鐘玩法、B paired art review、C external unseen 或外部視覺／AES formal acceptance。

原始規劃方向正確：External-First、Three.js/TS/Vite、Greenware/Blender/Material Maker/LYGIA/ThreeNative 候選、M1 professional scene stop-loss、A/B/C 三層 benchmark、Reference/Target/Golden 分離、盲審、Code-Native ≠ Code-Only Art。0.2.8 低美術／低可玩性的主因是施工順序偏離：**M1 沒有真正停止後續、External-First 降成 adapter-first、proxy metrics 被當品質、short smoke 被當完整玩法、AES 控制面被用成收據合規而不是產品否決權**。

## 本 session 已完成

- 五路並行稽核／研究：A1 產品美術玩法、A2 原始意圖需求、A3 AES/AES-CKRS 控制面、A4 驗收證據、A5 2026-11-01 後外部研究；Main 另派 R1 紅隊審查並完成 disposition。
- 產品主報告：`deliverables/APGGE-R58-ART-PLAYABILITY-RCA.md`。
- 全棧治理／milestone 方案：`deliverables/APGGE-R58-FULLSTACK-REMEDY.md`。
- 驗收契約（含 M0、絕對 M1 rubric、M2/M3A/M3B 防止 short-smoke／palette-only、truth migration、asset manifest baseline）：
  `workstreams/loop-r58/R58-ACCEPTANCE-CONTRACT.json`。
- External dependency register：`workstreams/loop-r58/R58-EXTERNAL-DEPENDENCY-REGISTER.tsv`；
  work packages：`workstreams/loop-r58/R58-WORK-PACKAGES.tsv`。
- CKRS 0.7.0：brief → JIT O0–O8 `COMPLETE`；strict report audit `ok=true`；
  evidence-verify `LIMITED`（Owner 規劃語料單一 origin）；query summary、delivery manifest（34 files）與 manifest verify 全部完成。
- R58 harness：`workstreams/loop-r58/verify_r58_harness.py --require-complete`
  → `ok=true`、11/11 tasks DONE、CKRS JIT COMPLETE（`evidence/loop/r58/harness-verify.json`）。
- Secret history scan：CLEAN（`evidence/loop/r58/secret-scan-history-post.json`）；`verify_claims.py`、`verify_r6.py`、`verify_rights.py` 在基線仍為本地綠燈。

## 下一步（新 session 直接從這裡接）

1. **R58-0 Owner Decision Gate：** Owner 逐一簽 `workstreams/loop-r58/R58-OWNER-DECISIONS.md` 的 OD-01..10；未簽項目一律 HOLD。同步建立 `docs/R58/INTENT-CONTRACT.json`、`PG-REQUIRED-NA-TRIAGE.tsv`、`ART-CONTRACT.json`、`PROVIDER-AND-RIGHTS-POLICY.md`。
2. **先做 M0 阻塞修補：** 重算 13 個 GLB 容器：實際 17,704 triangles，manifest 寫 13,868，Blender tower 實際 3,836 卻記 0；修正 `ASSET-MANIFEST.json` 並對 mismatch fail-closed。不要直接進 M1。
3. **Truth migration：** 封存 R5 `AMBP/acceptance` 全綠表；quarantine 173 個 R6 provisional pass 與錯分類 `AC-BENCH-A/B`；只有 per-case raw artifact + immutable obligation matrix 重推導的 R58 truth 才能當 current truth。
4. **M1 Art Vertical Slice（2 週）：** 只做 Breakwater 一個工業主場景、5–8 個具名 asset family；Blender／Material Maker／LYGIA（或通過 TRC 的候選）actual consume；3 位合格 non-maker blind reviewers、5-point absolute rubric 各軸 median >=4、無 critical defect；與舊版 pairwise 只做診斷。M1 FAIL 即 STOP M2–M5。
5. **M2 完整玩法（3 週）：** 同一款 Breakwater 擴成 10–20 分鐘三區任務鏈、資源／升級／敵人／boss 或 extraction、失敗／重試／讀寫存檔／replay、音訊／動畫／game feel；5 位非施工 playtester、5/5 完成完整 journey、至少 4/5 在 600–1200 秒；fun/clarity/control/presentation 分軸門檻不過就 HOLD。
6. **M3 Benchmark：** A 完整 600–1200s trace；B 保持 40/40 legacy 並做 3 zone art、具名 actor、NPR/PBR、動畫 VFX/UI、old/new paired review（禁止 palette-only）；C 只可經外部 custodian freeze/reveal，agent 不自簽。
7. **控制面：** 先完成 `evidence/loop/r58/toolchain/TOOLCHAIN-LOCK.json` 的 release 身分決策；AES 1.0.0/r14 要補 r14 registry、plugin-dist runtime 版本一致與自身 loop 成功，CKRS 0.7.0 要 commit/tag 後才可稱 released。新工具導入一律 SBB → TRC。

## 可重播驗證

```powershell
# R58 research / harness
python -B workstreams\\loop-r58\\verify_r58_harness.py --root . --require-complete --out evidence\\loop\\r58\\harness-verify.json
# 本地歷史基線（目前仍應綠）
npm run test:unit
python -B scripts\\verify_r6.py --root . --out evidence\\loop\\r58\\verify-r6-post.json
python -B scripts\\verify_claims.py
python -B scripts\\verify_rights.py
python -B scripts\\secret_scan.py --root . --history --out evidence\\loop\\r58\\secret-scan-history-post.json
# 交付 manifest（commit 前重建後驗證）
python -B scripts\\build_manifest.py --root . --out DELIVERY-MANIFEST.json
python -B scripts\\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```

## Remote / provenance

- Repository: `https://github.com/shw097-team/APGGE`，branch `main`；tag `v0.3.0` 與歷史 `v0.1.0..v0.3.0` 全部不可動。
- 本 session 已推送 `origin/main`：session commit `47d3e2d`；manifest 修正 commit `8d505ce`；GitHub Actions run `51383240759` 結論 **success**。完整 readback 在 `evidence/loop/r58/remote-readback.json`；首次 `47d3e2d` 的 CI 失敗與 dirty-HTML manifest 根因在 `evidence/loop/r58/ci-failure-rca.json`。
- 舊 v0.3.0 / R6 的原始 HANDOFF 已在 git 歷史 `6e95cea`，本檔保留其產品基線並新增 R58 continuation contract。
