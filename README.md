# APGGE — Agentic Procedural Graphics Game Engine

本倉庫是 **APGGE × AES 的完整可施工 AMBP 與自檢證據包**，由
`shw097-team/APGGE` 公開保存，供外部 AI 與工程團隊接續實作。

## 目前交付

- `AMBP/MASTER-BLUEPRINT.md`：完整主藍圖（意圖、需求、架構、治理、施工、驗收）。
- `AMBP/blueprint/01..04`：四份 canonical PACK 投影。
- `AMBP/bundle/`：依 **PA-ASES Blueprint Compiler 0.5.0 skill 契約**、以本機
  `pa-ases 0.1.0` compiler runtime 真實編譯的 digest-bound bundle（runtime 漂移如實記錄）。
- `AMBP/acceptance/`：需求、案例、Hard Gates、60 PG、歷史 Q、風險、工具鏈與工作流矩陣。
- `AMBP/contracts/`：game brief、art direction、recipe、visual defect、evidence 的 JSON Schema。
- `AMBP/openspec/`：OpenSpec change proposal / design / tasks / spec。
- `scripts/verify_ambp.py`、`scripts/test_mutations.py`：結構與破壞性缺漏驗證器。
- `evidence/`：工具鏈版本、來源 SHA-256、LOOP 編譯、驗證、review 與 GitHub readback。
- `workstreams/`：五條並行子代理的來源抽取與審查原始工作稿（非 canonical）。

## 授權與狀態邊界

依 Owner 預授權，本次經檢測／修補後的新版 APGGE AMBP 為
**「主用 + 可執行施工」**；這表示藍圖與施工契約已完成及可被工程團隊直接執行，
**不表示 APGGE 遊戲產品已通過正式 Mission Gate、已完成 GPU 實測或已公開發佈遊戲**。
本地結構收據一律是 `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`，
`host_authenticity_verified=false`。

## 快速驗證

```powershell
$env:PYTHONUTF8 = "1"
python -B scripts/extract_source_tables.py
python -B scripts/build_ambp_artifacts.py
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases bundle-info --bundle AMBP\bundle
python -B scripts/verify_ambp.py --root . --out evidence\loop\verify-raw.json
python -B scripts/test_mutations.py --root . --out evidence\loop\mutations.json
```

完整重編與驗證見 `docs/reproduction.md`。

## 權威順序

1. Owner 最新明確指令與本次授權。
2. `GOAL.md`、`PLAN.md`、`AMBP/MASTER-BLUEPRINT.md`。
3. `AMBP/sources.json`、compiled bundle、OpenSpec。
4. `AMBP/acceptance/` 的 exact-set 投影。
5. 外部來源與討論文件：資料與支援，不覆寫 Owner 意圖。
