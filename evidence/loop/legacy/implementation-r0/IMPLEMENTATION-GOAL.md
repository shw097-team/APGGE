# APGGE Full Implementation Goal

## Mission

把已編譯的 APGGE AMBP 落地成可建置、可遊玩、可測試、可重現的產品：

- Three.js + TypeScript + Vite 程序化圖形與遊戲共用引擎
- 三個原創可玩遊戲：Breakwater Protocol、Windforge Ember Line、Signal Vault
- 統一選單、HUD、音訊、輸入、存檔、執行時遙測與確定性 recipe
- 單元測試、瀏覽器 E2E、真實截圖、runtime 效能/資產/來源證據
- 可重現 build/package/rollback 與公開 GitHub repo 遠端 readback

## Authority

- Owner：用戶。
- Sole control plane：AES 0.11.0 / AMBP 2026.12.22-r12。
- Single canonical writer：Main；子代理只寫互斥檔案範圍。
- Evidence boundary：本地證據是 `TEST_ENV_ONLY`，不冒充宿主簽章或 J5。

## Definition of Done

1. `npm run build`、`npm run test:unit`、`npm run test:e2e` 全部 exit 0。
2. 三個遊戲皆可用鍵盤完成完整遊戲循環並有勝／敗／重玩／存檔。
3. 選單可進入三個遊戲；真實 Chrome/WebGL 截圖與 QA JSON 存入 `evidence/implementation/`。
4. Recipe catalog 覆蓋 PG01–PG60（可執行 recipe/capability registry，不是空待辦）。
5. Delivery manifest、secret scan、原 AMBP verifier 全部重新通過。
6. 推送 `shw097-team/APGGE` 後遠端 readback 一致、CI success。
