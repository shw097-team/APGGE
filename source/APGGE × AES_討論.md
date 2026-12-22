# Saltline技術研究評估

**User:** Anonymous  
**Created:** 12/22/2026 21:37:39  
**Updated:** 12/22/2026 23:45:37  
**Exported:** 12/22/2026 23:53:52  
**Link:** [https://chatgpt.com/g/g-p-6b28b873b1808191b85f17427fc14bf7-cnpgp/c/6b2a7d22-b8a8-83e8-a392-dcfa4d3b10bb](https://chatgpt.com/g/g-p-6b28b873b1808191b85f17427fc14bf7-cnpgp/c/6b2a7d22-b8a8-83e8-a392-dcfa4d3b10bb)  

## Prompt:
2026/12/22 下午9:39:17

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須針對「AI製作的遊戲《**Saltline**  》，其『**成熟程序化圖形技術、能直接以程式碼產生專業遊戲畫面**  』」的全部相關遊戲製作技術、研究、工具、複刻方式、相關素材、相關工具，進行「研究分析 + 交叉比對 + 鑑定評估」，並且最後提出，如何以CODEX+DEEPSEEK V4.1 FLASH模型，完整複刻出《**Saltline**  》這種「**程序化圖形技術**」的遊戲。\
任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索「**程序化圖形技術**」相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、要求、目標」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的「**程序化圖形技術**」工程評估 / 鑑定 / 規劃。

最後你必須直接以文字提出完整報告。\
\
\
\
"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/22 下午9:39:18 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨6⁩ 個網站⁩**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨6⁩ 個網站⁩**
>
> 
>
> **⁨已使用⁩ ⁨Github⁩和⁨已使用⁩ ⁨Search⁩**
>
> 
>
> **總結 AES 專案功能與使用方式**
>
> 
>
> 處理時間為 1m 2s

# 《Saltline》程序化圖形技術深度研究與 CNPGP 工程整合方案

**研究基準：2026 年 12 月 22 日**
**指定最新資料窗口：2026 年 11 月 1 日至 12 月 22 日**
**工程目標：Codex × DeepSeek V4.1 Flash × CNPGP × AES**
**核心研究領域：Code-Native Procedural Graphics、Procedural Asset Generation、Procedural World Building、Real-Time Rendering、Visual Quality Assurance**

## 一、研究目標與核心技術裁決

主人，本次研究的核心不是一般性的 AI 遊戲製作，也不是利用 AI 圖像生成模型、Image-to-3D 模型大量產生遊戲素材。

而是針對一個更具體的工程目標：

**建立一套真正成熟的、AI Coding Agent 能夠直接透過程式碼、數學函數、幾何演算法、程序化材質、光照與渲染技術，產生具備專業遊戲美術完成度的圖形生產體系。**

這涉及三個不同的技術領域：

| 技術領域 | 實際作用 |
|--------|--------|
| Procedural Content Generation（PCG） | 生成地形、關卡、世界配置 |
| Procedural Asset Generation（PAG） | 生成具象模型、建築、植被、材質及動畫 |
| Procedural Graphics（PG） | 生成最終呈現在玩家眼前的圖形與視覺效果 |

CNPGP 必須同時具備這三個領域的生產能力，而不是只有 PCG 或 Shader 生成能力。

尤其是前回合 CNPGP v0.2.1 的 Windforge Expedition 美術失敗，已經揭示了一個重要問題：**能夠以程式碼生成幾何物件，不等於能夠以程式碼生成專業遊戲美術。**

專業的程序化圖形技術必須具備造型語義、材質身份、構圖、光影、環境敘事、細節層次與動態視覺表現。這些能力必須落實成真正可執行、可重用、可組合的程式庫與資產配方，而非只存在於 Skill 的文字指令中。

## 二、《Saltline》的真實技術成就鑑定
[![LTA Singapore (Homepage) — Zach Paolini](https://images.openai.com/static-rsc-4/T_ZIHI_Ft-Movs3TWUIylurs0nmdgm0zHDu_mquxdYl-Wdlczo23wta5Xf-tNoKEBDl0lsKxXzEhvlV6eovZMpNgiPQdNsfoOHbj1a2Prcb2H7FVfVzRhWTOFOd66J3aJ67je4o5BSGWFXfb7770PtdPLZZ2dRtd6UROgeXL3vEGr1wgLXICr89JAWh5sDYd?purpose=fullsize)](https://www.zachpaolini.work/lta-01)

[![类库 - 在线工具](https://images.openai.com/static-rsc-4/Gsr4Vl1lhbxP3wPLvTpTsM2Y3_v1M5nok_fgeu-EwR---AkeCoFZ96oUi0ZmXHPbXpBRj6bKdIHlKh-TAXffd1ndL5PPJJvzwbGLhpuNRU5hSTqMYJeJ_juUrZgMog_U7XPPJS7ZIu6FPs4GuIvX09_YSkwUQTEGkN64bsxF7kI1y-3LzQ5opZBihM6t4ac1?purpose=fullsize)](https://tool.lu/zh_CN/library/)

[![Docked Demo Screenshots · SteamDB](https://images.openai.com/static-rsc-4/xeBZqpL5BGynjLqf646jnLmtZLd0rYdzreY-T8cptePq25uUT1cX92GoInrWW6OxT6ZHlY0a1rrVdZDfvFhtoi4gjqvko6fSw_2zLMUEurCoOxyrGS-NedBKl-QxDJrZ2H1U0KKi1D8fy2YeF6sZv7css13YJVQm_0YHu42wooPyT0HkMqHRB3i9GzNKNdk_?purpose=fullsize)](https://steamdb.info/app/4010800/screenshots/)

[![VertoStudio.com](https://images.openai.com/static-rsc-4/i7393m3Kug2X4B1lqwFWhcicTQTrwjfpuQpByjrx4W10d3L5F-EHvLFfZ_zIZ02TLmAGKuVG1VaorLRAVMJ_kblRNdTzj-3zIr2olsFnseukSm5prjX4jGw6Wsaby20sUKqYiqAfvpAf0CYtcnBl5lg8J0EYVzG_9cJa_noqQNOtO-qQsxGHKIfKLAGC61Pq?purpose=fullsize)](https://vertostudio.com/)

[![Primeval Genesis on Steam](https://images.openai.com/static-rsc-4/NqQulGZODH1J_xluv9T2mhuyA9SNfpyniSlZM3VPte-YN77d26xz3VZv8EEVXRxL7yhg7JwGpg6nnHSSfu5Pgs9YtbCpEiXNw8Kl6__WMNjPLLDTfBAIEqH0PhzQWwTjf8tZgaNQYwXOKoHWwUf6unighMS2NOp6G8iIKgatIYh5Txcj4tHG4Zf9WtYBt32y?purpose=fullsize)](https://store.steampowered.com/app/3785140/Primeval_Genesis/)

[![Maritime Synthetic Data for AI Perception & Navigation | Bifrost AI](https://images.openai.com/static-rsc-4/oJQRNVikq6M-GgWfRgpu57FelsqauZrlfoK3jkKotGv2kvLlC6W6S-Noosqp1PZNw0F_CBYsRUOzsbtNH2MC7q2PySQNkj1mqKpg69_5gVFJaLkyt0xE9BiWrZo9g1zj2C4f2Y-KD8RpsuT5PY4DEki5fthLTnW6k8tDTsxJosmSnqstVqd0pg-Mp6AenflW?purpose=fullsize)](https://www.bifrost.ai/maritime)

### 2.1 已查得的遊戲生產事實

2026 年 11 月 9 日，Anthropic 工程師 Felix Rieseberg 公開了以 Claude Fable 5.2 製作《Saltline》的實驗成果。11 月 10 日及 13 日的媒體報導，以及 11 月 11 日的第三方程式碼逆向分析，提供了具體的技術研究材料。\[[Saltline is a playable FPS created by Anthropic's Fable 5.2 in 8 hours](https://www.tweaktown.com/news/114611/saltline-is-a-playable-fps-created-by-anthropics-fable-5-2-in-8-hours/index.html?utm_source=chatgpt.com); [ASCII.jp：Fable 5.2凄すぎ！　コードだけで本格3Dゲームを生成、容量はわずか1.4MB](https://ascii.jp/elem/000/004/451/4451507/?utm_source=chatgpt.com); [How Saltline, a Three.js FPS, generates every asset in code](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)\]

初版生成時間

# 8 小時

作者公開報告

API 等值成本

# US\$550

非實際帳單核驗

模型輸出量

# 270 萬

Output tokens

模型輸入量

# 4.45 億

大量使用快取

| 項目 | 研究結果 |
|--------|--------|
| 遊戲類型 | 3D 第一人稱動作遊戲 |
| 渲染引擎 | Three.js r180 |
| 圖形 API | WebGL2 |
| 程式語言 | JavaScript、GLSL |
| 場景 | 潮濕的工業貨櫃港口 |
| 3D 模型 | 程序化幾何生成 |
| 材質與貼圖 | 數學函數、Shader、Canvas 等生成方式 |
| 音效 | Web Audio 與 DSP 合成 |
| 外部模型及圖片 | 第三方分析版本不依賴獨立模型、圖片或錄製音效檔案 |
| 人工介入 | 初版據作者所述無人工回饋；後續公開版另有約兩小時人工調整 |

必須區分初版自主生成成果與後續人工改善版，不能將兩者混為完全無人介入的單一成果。

### 2.2 《Saltline》最重要的技術突破

《Saltline》並沒有發明全新的圖形學理論。

其真正的成就在於：**AI 成功將數十年來成熟的電腦圖形學技術，整合成完整且風格一致的可玩遊戲。**

這對 CNPGP 有非常重要的意義。

不需要重新發明渲染引擎，不需要訓練專屬的 3D 生成模型，也不需要建立另一套 Shader 語言。需要的是將成熟技術組合成 Coding Agent 能夠穩定使用的程序化圖形生產基礎。

---

## 三、本輪最有價值的發現：Saltline 已經存在可供研究的程式碼技術圖鑑

### 3.1 Saltline Field Archive

(高度相關研究來源)

**原始儲存庫：[github.com](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)**

這是本輪找到最直接符合主人研究目標的資源之一。

它不是一般的遊戲評論，而是針對 Saltline 公開版本建立的程序化模型、數學公式、音效及程式碼圖鑑。

# 131

技術圖鑑項目

# 506

抽取的應用程式函數

# 17

數學技術解說

# 136

音效變體

該專案提供互動式模型預覽、Seed 調整、Wireframe 檢視、原始函數定位、數學公式及音效試聽等能力。\[[GitHub - TholeG/saltline-field-archive: Procedural 3D geometry, mathematical formulas and synthesized sound from Saltline / Claude Fable 5.2. Trilingual Three.js and Web Audio catalog with WAV export.](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)\]

其對 CNPGP 的研究價值非常高，因為可以將 Saltline 從「一款看起來很厲害的 AI 遊戲」，轉化成可逐項研究的圖形技術案例。

但公開可讀不等於具有完整商業重用授權。原始遊戲程式碼、第三方圖鑑及其新增內容的授權必須分別確認。

**裁決：P0 級研究參考來源；不直接將全部程式碼複製進 CNPGP。**

### 3.2 Saltline 程式碼技術拆解專欄

**2026-11-11：[meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)**

這篇第三方技術分析從遊戲 Bundle 研究其幾何生成、GPU 貼圖生產、PBR 材質、環境特效、渲染效能及音訊合成。

作者報告的高畫質設定執行資料如下：

| 渲染指標 | 報告數值 |
|--------|--------|
| 解析度 | 1600 × 900 |
| Draw Calls | 約 307 |
| 三角形 | 約 187 萬 |
| Textures | 137 |
| Shader Programs | 107 |
| 場景道具 | 298 |
| 貨櫃 | 47 |

這些是第三方分析者的測量結果，不是本輪自行執行遊戲取得的數據。\[[How Saltline, a Three.js FPS, generates every asset in code](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)\]

值得注意的是，**沒有外部貼圖檔案，不代表沒有 Texture；沒有外部模型檔案，也不代表沒有複雜 Mesh。**

Saltline 將這些資產的儲存形式從大型二進位檔案，轉變為可以執行的生成配方。

這正是 CNPGP 應建立的技術能力。

## 四、Saltline 程序化圖形技術的完整工程分解

我將這條技術路線歸納為 **12 個程序化圖形生產領域（PGF-12，本文提出的候選分類）**。

這不是 Saltline 官方架構名稱，而是為了讓 CNPGP 能夠將相關技術轉化為可重用、可施工、可驗收的工程能力。

### PGF-12 程序化圖形生產架構

Art Direction × Visual Grammar × Reference Research

美術方向、視覺語法、物件語義

Three.js Runtime × Procedural Asset Library

實際遊戲畫面

Asset Observatory × Game Observatory

DeepSeek 視覺監督 → Codex 修正 → AES 治理

### 4.1 PGF-01：程序化幾何技術
[![Holding edges (bevel) while maintaining quad based geometry — polycount](https://images.openai.com/static-rsc-4/uy7S-wYlHTMFXAN-sDZyCLu5R80D1b-Cv8BX6eXOks8gy7XxFDbVX4rquZWillqETBv7lld4Qc-x3BfIgWEO8iMOV2yYZ12X3YSlqgV8soLj4N5d4SIHoYMBnXy5eOSuxHy4YPAhkinHZSM3s0lC23yp8pcyw9AvKenLls13EnBW4kYBwZBN3BDcl9l8aSxs?purpose=fullsize)](https://polycount.com/discussion/220402/holding-edges-bevel-while-maintaining-quad-based-geometry)

[![(PDF) The future and the evolution of CAD](https://images.openai.com/static-rsc-4/1dgMnHZURwivEuSFbtz_Id-zt49vy1InA8BfDfnwjtsXNjnA8s4b_JDlSJIZ9J5cEHxddpeGuLUUyyvudYCvtUf7orL7vg1rt_5qfqueESCj5FYoWzCily3t2I3pyG4uyZ9thCX-agNr4QOAtkqrEcSEvALkmdnW_BaA5uB2r8403f5hrFHZv_oWXCp-AMJ_?purpose=fullsize)](https://www.academia.edu/93656578/The_future_and_the_evolution_of_CAD)

[![48 ft Shipping ISO Container Red 3D | 3D Molier International](https://images.openai.com/static-rsc-4/9Uu3TDshtz_XmPO7jH6mOihcnw60dirAIIRv62Xbm7AB44PLORwGomia0WbGaiq_FYXLJiAfeiodFZEEgjW-jO3W78UUW3blxRIvWy9tnaEXeNXmD7Cm0kivCp85J7b0yPUSW9UfEJqZVI7VzxEv17_8-i9Cg7oB0ylCzeXYudz0gTo-H_8m8WPwXhpuWqNC?purpose=fullsize)](https://3dmolier.com/3d-model/48-ft-shipping-iso-container-red)

[![Bevel corner on the z-axis - Blender Stack Exchange](https://images.openai.com/static-rsc-4/34FV6pUNwzWkCWBMr5aW_272-4btNDh06tO2cLT554h49aUtatoW1-8mws7HYUlw-kiIqPwhBzqQSqWFkvZrt0U_D4a3shU1lNB7Vri0x4m_gzbljSFMIB6xBy2KFk4V0Fgrvg9F_IaVBdWRF7GoOFJgIaaiLFmBQ275PPhvjyVB00FzAuHZ3BOkjfgNp2he?purpose=fullsize)](https://blender.stackexchange.com/questions/289664/bevel-corner-on-the-z-axis)

[![The Immersive Experience | The world in 3D | Peachpit](https://images.openai.com/static-rsc-4/638S3KFmD-IVWFcX7BJc-LTAZr2c1P07U7LM6kx6EyLLNRdcPWUTmZ2pM9_XaWyFFvp7wmHSaE-fNnj73MihwB6XwMi9u9ue-FpdFrcXVDaOc1AYrA7CWXQCTdOw63ospzIHr3AdMcw6JhgZSQ-dAq1HxljdXVoR8SAH3FkuDAWnnt2RkDlYV4ZTKRl5pY7u?purpose=fullsize)](https://www.peachpit.com/articles/article.aspx?p=3136547)

[![Shipping Container 3d Max](https://images.openai.com/static-rsc-4/BnGQ4OMc95jkVAXPU0lhY-CFmrRYiDCYTgzS6E9r4318X0FigzVRYPQnHOa8ajxOAgxp52FbIGcnSN51mfZCb4zVTXbjeQPaprr29dP6vlqN2MGhK3AHEgeKneWzBubMTRhDkcIVTJZS75qE1aPsYmLbLB37mGtC6w4pZBRMCLjwy8339NQTDY3EUBqhVbZM?purpose=fullsize)](https://www.turbosquid.com/3d-models/shipping-container-3d-max/1044460)

[![modeling - Is there a possibility to create non rounded corners with bevel tool or bevel modifier? - Blender Stack Exchange](https://images.openai.com/static-rsc-4/TTjQSZjLdg4OV5c9X_cdjPEUT0MgNG4n9TzvR6P4HQnqEIa7nppM1HiBFT5d15VEbmu_Ccw7o7Bid5_p5nb7x52XjIuGj04vJZNjAPliTgu0Qx9o2_EPZPbQxfI4aQchgsFR7gCoOshgvKLFqjdQGY4qmsXCi11vX6SbNveKjMoK8krXrKRhhBR8mMA3b-fK?purpose=fullsize)](https://blender.stackexchange.com/questions/146711/is-there-a-possibility-to-create-non-rounded-corners-with-bevel-tool-or-bevel-mo)

[![About Creating 3D Surfaces](https://images.openai.com/static-rsc-4/1aLSgJMsjIkbGoPygLqiMLPm5NpD4tnuYZCxPzYv7RSV1iSY0QUQiwJ1Cn8xs-zv2vZBfn1cKm41yvkukNDxSj6DLVHkrtu5LuBC-FJj6jyFSLrWmSxY7eKYiDJoY1DkrqVwk75S00k6rc6fY1sxY4Js0Qn_MiQV-5lDYsOGM-cPgYg0VB2HlW-Q8ImmkvqF?purpose=fullsize)](https://help.autodesk.com/cloudhelp/2022/ENU/AutoCAD-Core/files/GUID-8218FF9A-6F05-47E7-A39C-47D342B942EB.htm)

[![Challenge: Draw box add chamfer and fillet with SOLIDHIST on without going mad - Autodesk Community](https://images.openai.com/static-rsc-4/IySWYdWzvourMoS_Z9c1roUuX2dk5BJn-O5lNeD4IGVs1kR7wd2QN3Yt00qUyTj-d7_Kpd4Xdvds4_3c2Q5oDUrkliW5QZCYce6KwBtcX-By4b-z8om4O3ewVoeHEdLMNiGxcrNmPbRSU4U582Yr4bqb7_Nw9sKSFb3Nty4OU4vqMffVItPgLl-7Ttn90Vv0?purpose=fullsize)](https://forums.autodesk.com/t5/autocad-forum/challenge-draw-box-add-chamfer-and-fillet-with-solidhist-on/td-p/6517840)

[![Onshape Essentials: Revolves, Sweeps, and Lofts](https://images.openai.com/static-rsc-4/KAKJBPmzH8wd6UJmA_y2KNPES_gB2M_mP2IYrsc18WScp4phYDi6K2QNs60RCGKyEvpjqcFsMfLsAQXNcJJ3Sbv0abyAWidLtRYEx3Npy725x0MRK47DY-KeQlVfJtXCfddQhkhIoT_aLoAGtT7WFNkwgJdAhoGbuag0H3FC2ELYz8_9hKcrDJ15USC7iLZk?purpose=fullsize)](https://www.pluralsight.com/courses/onshape-essentials-revolves-sweeps-lofts)

[![High Cube Pallet Wide 45ft 3D Model - TurboSquid 2144491](https://images.openai.com/static-rsc-4/rOdX6cEwprF3tL2tjndvlbzjC8RPD6UwpIGppi7rpAHLasvdFOSG_KK_epqkru1fMqMzFd3S6zjw8pXRrf6K3FqthEowXCpSlaQ-89Ixr7HxlU9-ot0aLSL0j07O81IGkkBkhhLItmhJMrDlZPBGKexHgSIw5PX5qjuOdK8Mwguooft9oAqOOpesY9EgtnfZ?purpose=fullsize)](https://www.turbosquid.com/3d-models/high-cube-pallet-wide-45ft-3d-model-2144491)

Saltline 類型的幾何生成並不是將所有物件直接用 BoxGeometry 表示，而是透過參數化形狀與幾何組合產生可辨識的模型。

| 技術 | 工程用途 | 現成能力 |
|--------|--------|--------|
| Parametric Mesh | 參數化模型 | Three.js BufferGeometry |
| Chamfer / Bevel | 倒角及邊緣高光 | ExtrudeGeometry、RoundedBoxGeometry |
| Extrusion | 門窗、型材、結構件 | ExtrudeGeometry |
| Lathe | 旋轉對稱物件 | LatheGeometry |
| Loft | 不同截面的連續表面 | 自訂截面配方 |
| Sweep | 管線、電纜、軌道 | TubeGeometry |
| CSG | 幾何聯集、挖孔、切割 | three-bvh-csg、Manifold |
| Mesh Deformation | 凹陷、布料、破損 | BufferGeometry 頂點變形 |
| Normal Welding | 平滑法線與接縫 | BufferGeometryUtils 等 |
| UV Mapping | 一致的貼圖密度 | 引擎工具及薄配方 |

\*\*工程裁決：\*\*重用 Three.js 的成熟幾何 API；只開發現有 API 無法直接提供的領域形狀配方，不重新製作幾何核心。

### 4.2 PGF-02：具象程序化模型
[![Modular Containers | Fab](https://images.openai.com/static-rsc-4/Y3vTQwOoREO_ILcMeBhHlaJcFOOD24K-ijnXzzsoP1g95ksrb9oTYlymcrHtEEfJsZY9MTP-y7WdXIHLMhmHJ7mW6LWZ44ZaJZzRGuBl5nkrobv233Q9Y8jrlpQCk3kNy23gBKCjWQa6UhLbe0lDlcf1yjQzmf5vsJld81459Y5K6w6qS9z5bh79789ULEUI?purpose=fullsize)](https://www.fab.com/listings/18116fb8-acfc-40d1-aa5d-f45ac17b5dc4)

[![Art of Pilgrim](https://images.openai.com/static-rsc-4/SFYNu_bZJBR50BR96XajhH4mfyNqlhkKE9iJjQdNSByP6peOTPhebicm5Tev76HxB5e_KES0Me8spuikpWQhE_RoTyVHcLb8Xbb2gZoQWz28eqxJLFSm1x0ASA1IqfCwoFzz3J4dSRtdM_81b_hEMIORlm9d1G9dHnbX9n8uqiBpGyHF32ZFqLgOjTVgh-GL?purpose=fullsize)](https://artofpilgrim.github.io/)

[![Large Harbor Crane - Superhive (formerly Blender Market)](https://images.openai.com/static-rsc-4/OK4XfkbmuU1dArVxwsvLlLNPeVoTfVNKe86F5gt7HF1oJqxm8vysNWHmlKttbD-P8MbWkievZoQxZWs9SQmPA2LgMmMW44OVQ8L2baEP29jCYmWWUMlt0xkmbWby1Ac2GjenvdWizo5RCrP1hyfITdcU8fNREYznB55NTy7fMtFn0EyP7riWW09bvRiIIkB5?purpose=fullsize)](https://superhivemarket.com/products/large-harbor-crane)

[![Modular Containers | Fab](https://images.openai.com/static-rsc-4/f4XHC9aD7RKGNGRv-Kt6VCaxLqW3h1KQuwr2-VWLz6oWL5dQzHCKY3bnTNmHNM8AdySrqWWPQR7UT5dC2okIdsonxYoXNpF_YkjFpsYrOgC7TIlvRWN03AYzYzKGAu2FUCJZZf-hhRn5Q8GDJgiY97eGI5PODR387bJb1doJrYjsy8TylD9OXQUaLvbuihDx?purpose=fullsize)](https://www.fab.com/listings/18116fb8-acfc-40d1-aa5d-f45ac17b5dc4?lang=es-es)

[![Covered Wooden Crate on Pallet | Fab](https://images.openai.com/static-rsc-4/crkc0P0ynN5AC2A6e9Q4tbKhqIgY6jETqAsXtnhob7BodzMXes75rlcvUwHfg41Sb_tnECVFw1WsiSsP19t8rijMSm6sEsNEyqf-4QT0yfmRm8QhwXJK355r8YhgabwEHDgR781DmdgiMFdS_8XiR2pYsNf21hfddJfIR3w26bNJcaoxbOucnmVii-U-PgEC?purpose=fullsize)](https://www.fab.com/listings/59c2bac0-a9db-4698-a5d9-dd0e9d15406a?lang=ar)

[![Container Port Crane V5 - 3D Model by dragosburian](https://images.openai.com/static-rsc-4/UbuKlx9KcbrhV5vZrXnQUATzZl11zkmxOEKC6rb9deR2eX1rCDVSl2xjV5Bn2KTOP2VdYv2PBcio6-G0JK_OigaOEU7uJnnawGvJjqVI0x6n4kH0Fbj0VJrhPUVCAuGwRA4YXzvBhyVqmBVyGeIDre-uA_jZuHv7YUZ6jQWTBfyTlKqG2FU0NNV9rodXEjT5?purpose=fullsize)](https://www.renderhub.com/dragosburian/container-port-crane-v5)

[![Untextured Shipping Container Building - Download Free 3D model by McManus Media (@mcmanusmedia) \[bbd0bc0\] - Sketchfab](https://images.openai.com/static-rsc-4/xBc3DbpJEuYJGG0wJy-cjTvznDEyVi9lj5TDRsOJR96he6NYSvuoET3acoZmUDVgE-r7Mwt60lnQQx6-N9n5bRFgSPRgu7Ufrb3zwcaUnQDWZkSDWNcvQfvLbi0Hfwuw1Y6AiQBGNA7KeN89r3741kvXRbMKH2Vr3SylmnyV6kT_oZfY7wCmvChZp6kqD00j?purpose=fullsize)](https://sketchfab.com/3d-models/untextured-shipping-container-building-bbd0bc044efd4a40b78abcad87397cef)

[![Wooden Crate Pack - Superhive (formerly Blender Market)](https://images.openai.com/static-rsc-4/IrkgpCmmNdhWM8iAiuMtq-A3NFDU-DKJzQNnSv1QkdP8XJW3ZAAqFtlanSI7OpFOLQZ7MZpcsXjBhegUN373qPHQ79hKCOkUyfmuqeW-FQq1at0VHlvalgJPoqT3zMf1kq6RoVESnlGGriO8HVTuD3GD6lY5GE6OW-O7XoPBVoPaiSGvmzwCptUJGjQ-GvG-?purpose=fullsize)](https://superhivemarket.com/products/wooden-crate-pack)

[![Quayside Container Crane V2 - Blue 3D Model by PBR Cool](https://images.openai.com/static-rsc-4/FgZo9YK6g7ipXqyu-ssyE7N88gjpB6m1sQ6lBCke4tF-oJhbd4RqiKXltYWzJUSxsw8CncFLGdWJKHmnuMMEtMjnKS7v4crSp4z7lY7gnwDvWh4ymsdGGfk_qNqVlUbIXJa6Cprs7jHvqDRZCGhxEYc7aTnJvekNcQKE1OUaxtr6SnyKZpAY0Yol99XLWQRR?purpose=fullsize)](https://www.renderhub.com/pbr-cool/quayside-container-crane-v2-blue)

[![Wasteland Slum - Superhive (formerly Blender Market)](https://images.openai.com/static-rsc-4/byEbK73DNk7r7xI9pGWyMyoNmgEJ5kW6AXggcGqCrhCneIqzTh650s_LNUNP1R9poRbQV1W-Ew7Ra9TtzE5hIvlRevhP6Z5p5cskCahqjdIaqdQ5MQRXA-LILaE_kCU_qf3Q1WzGr8h0R8lfVbjK20BU9RY06GaGRwTzKkMEpbnf9RCwaQk4uIhcFahP8rnf?purpose=fullsize)](https://superhivemarket.com/products/wasteland-slum)

[![Cargo distribution port concept. heavy cargo crates covered in waterproof tarp at port transport. 3d rendering.](https://images.openai.com/static-rsc-4/gZ7_-Wdp_GYGzg-wTo9PRd8VmQRNS_GK3u2h9RPPK8SuGAwjVUEfXD3EUHPrUQWZUdXOuHD47XVYjfEwV3j4ZobFWxss9RkML65stBx_o6PTVCDQ50zSEFggAw-SBrH9g7LRkIp4p9neVlmdkP7zLykg3KcS5swVah4lD7MVp56T070URfwNY_8rKyrF6y8y?purpose=fullsize)](https://media.gettyimages.com/id/2294063779/photo/cargo-distribution-port-concept-heavy-cargo-crates-covered-in-waterproof-tarp-at-port.jpg?b=1&s=612x612&w=0&k=20&c=RG3R4J3Lmo-L2CF8ssN1Mo0Z7cGMh9yyl9oa8qeJnM0=)

[![Port Crane Orange PBR 3D Model - TurboSquid 2022248](https://images.openai.com/static-rsc-4/TYuCR5iwyC7Zxcjx5gScojPK-j2j0G_E1GG56IybsPaUEFhLv_Qx9zMRhvOiPYrCa9_fQepTnHeSh1ZZk6ZEqLJFvGEVKxsBmQGzI15g34-_GgP5k5D4koc6Nzy-m2WVdYRdoOiTesHKup5gQJMDYo7TpU_171Yu-Qwsi3RqV93i7CBUYm1PhTk7BYCsZkIb?purpose=fullsize)](https://www.turbosquid.com/ko/3d-models/port-crane-orange-pbr-3d-model-2022248)

[![Container - 3D model by CSIS \[8a58364\] - Sketchfab](https://images.openai.com/static-rsc-4/iI5YYejOl9QMZX_hnMx4inFMJEZ_puY-ph73g1zkdVNfNR7TZlys-IvyDANqMxVlOWDxR0_unoFBcDaVjNPpHrJLQir3zcj_hVR0AgTAm39GoA76qmTZPxn1dPPhc2IaY9URrC34xVaLdSBHonTJpS3mcY9_75VRB3QywrhAsL2kgzNseQWJgn-4gk2DMe44?purpose=fullsize)](https://sketchfab.com/3d-models/container-8a583646e4eb4440ae6ba6c9a546f391)

[![Construction Containers 01a - 3D Model by Dekogon Studios](https://images.openai.com/static-rsc-4/O_3AUwepl1LuECCPWuJH16r4m9nHls_D4nmSp8unh1e10wdO-p6zfFHCR1pF8-SAYuSeVQX2pXcWcGAJvm8Pr35gvOAdhY1X71p46t5B8C3B3TtRNlxBtzeKxYZh60r83m-Tz1F7MpdmRvKPxLexKnUxRdJEYkB1lMDWjea8Iu1WrfAhsbBtjNvNQNp3hsu7?purpose=fullsize)](https://www.renderhub.com/dekogon-studios/construction-containers-01a)

這是 CNPGP 最需要補強的領域之一。

一個專業貨櫃模型不是一個長方體，而是由一系列具有語義的結構共同組成：

示意：以具象物件的構造語義分解模型，而非直接將單一幾何體當成成品。

CNPGP 必須建立 Semantic Asset Recipes，讓 AI 能夠以物件結構為單位生成資產。

例如：

| 資產族 | 必須具備的造型結構 |
|--------|--------|
| 貨櫃 | 框架、角件、波紋板、門、鎖桿、鉸鏈 |
| 工業吊車 | 支架、橫梁、斜撐、滑輪、吊具、駕駛室 |
| 倉庫 | 屋架、牆板、窗戶、門、排水管、內部支撐 |
| 工業機械 | 外殼、接縫、螺栓、管線、控制面板 |
| 機械角色 | 主體、關節、肢體、感測器、護板 |
| 植被 | 主幹、分枝、葉片、自然變形 |

真正需要累積的不是大量孤立模型，而是可重用的模型家族生成函數。

### 4.3 PGF-03：表面細節生成

程序化模型的真實感來自不同尺度的細節共同作用。

[![SPA-H Corrugated Dry Shipping Container Side Panel, Container Panels, Side Panel | Cautop Vehicle & Parts](https://images.openai.com/static-rsc-4/6UGLeaD9TVBwgDhWJ6lpmr2yZk9krJx_WYzyGraOIhMJE9Q_MQ1vT_2A3C-al8iClltRI8l0v824LylJO8DdJJU-MyOiUxCzm7da_JmC_JWVX6G2N8bQpDfNfDH_HPbZqG_4GuXs22x-ySuLtprZD3rSAeSdDuuKjc1FiXBQxLUBoUGn7Xs5Dxg_G9nJFLAN?purpose=fullsize)](https://cautop.com/mall/show-1224444.html)

**Macro Detail｜宏觀細節**

結構比例、外形、主要凹凸與輪廓。

---

[![rusty texture](https://images.openai.com/static-rsc-4/Gv7H4ix37xwYgHmdcy6zsrYrbejHclgvzsKV4cV7jM7FFzbbffvHmaC7Nn_4gQNKPxi4bZueXeaYt8WyiMwPjdoUvDTt9X9RCDrPA_08J-gqvO9viasleIDq0jfLzavoAWHexG3W0x2rJF0DW9i4kbrkh4C99cV1E4suEpmtboe1K-Jq0r5UraAmLWd5LLrm?purpose=fullsize)](https://media.gettyimages.com/id/177012460/photo/rusty-texture.jpg?b=1&s=612x612&w=0&k=20&c=pzcfpfS7MaUSFDonX_FQRrefAA-Rd-5oE5l8fI-okoU=)

**Meso Detail｜中尺度細節**

接縫、凹陷、磨損、鏽蝕、污漬。

---

[![How to Install 3M DI-NOC Film - Complete Installation Guide  – SurfaceSupply](https://images.openai.com/static-rsc-4/Xs18kau0-KSRQRdTPhzW05mgGvqBldHpUiEPodgyAozUcJlfzvD0FbNATL81eB_zzXDjf0M8G0vxksboLVsa-BTRj1UvY1KkjHgI3ArDVE4W5yabGj79WvIwUHV_0BgbNoGtUbKxF8P0oktnwF35vqQ-4cMiKI1YO5MtVgEKRBdz34nZXOTgROfa4FBfz-C6?purpose=fullsize)](https://surfacesupply.com/pages/di-noc-installation-guide)

**Micro Detail｜微觀細節**

顆粒、細刮痕、粗糙度與微表面法線。

對 CNPGP 而言，這三個尺度必須具有獨立的生成控制，不能再以同一組 Noise 和顏色條紋套用到所有物件。

### 4.4 PGF-04、05：程序化 PBR 材質及貼圖

這是最能改善 CNPGP 現有圖形品質的核心技術之一。

[![Rusty White Painted Metal PBR Texture](https://images.openai.com/static-rsc-4/k4_Fw7xkzJoQdW0hJOzZ0JrypC16Sj2AhTxUlGUi-Q5kNWWPF1cSHx_CpC51IZSzpN8P6IXyHiQifqlBs-vx1BAHoKjeAU5qvInqACXh5cAJXQgyZtaH97FrhhRgft3J7tdemoHGjbsKRwZnTf6jNgUFZwAPl2g_wZ5m2B7tZVqEzIWIA-yTfqHzuTItzutG?purpose=fullsize)](https://cgaxis.com/product/rusty-white-painted-metal-6651/)

**Albedo**

基礎顏色

[![Environment Textures - Show Photos - High Resolution Textures for 3D artists and Game Developers](https://images.openai.com/static-rsc-4/5BjC32z8XZ1MutylxPxR3N7uR5eUXs8fJDznr0NC6IOlOyGXLqkEYrN9fKA_-9Q8Soyg5sQJvzYc4WeHErqLN0gbFH96TGxtMnJ9E0fn9JEd4r00vEvpsxgDQij0sUojPpud_K246M6frbFL-uyj5ZioYTOrX0Zyphbarc_z9ojzYH-NXMWFwaSbtv3TwJaz?purpose=fullsize)](https://www.environment-textures.com/photos/show/id/seamless-metal-rusty-normal-mapping-0003)

**Normal**

表面法線

[![File:Metal013 8K Roughness.png - Wikimedia Commons](https://images.openai.com/static-rsc-4/o33KqeWewxWW5yxPajdPbIb-3C4FIpk0sQfNyhymMLxYT9_FZUFBOeAFxeJOYbyu6CkrdyH_nH1LgROK_OwYA5gIgTYko29n-GOCFQO-sE7bCBqNLJSWt1oME9VY0-DjWYs35_vvj2YJI4pBFdAuf_1_r8jAVR-jYJdu_W2DVP4Co_zjDQcs5QakcJXHhg3d?purpose=fullsize)](https://commons.wikimedia.org/wiki/File%3AMetal013_8K_Roughness.png)

**Roughness**

粗糙程度

[![Rusted Metal PBR Texture](https://images.openai.com/static-rsc-4/851CGajvRcizUdpuWLYTlaubajErhDvKJPwitGCbbN-0DwmH4OKpTry-JUDYNc1u9rL46kvqkKW00Scu7M7hkG0TbFGaONzlAv1Gft1UEhryMBForIordvtp4tX5TOSrJn3QXWys5izPOF7qvGpS6VtqgQePIMtBN_9V04-PKxF4ddLQNhLOs55WDDqi6A1L?purpose=fullsize)](https://cgaxis.com/product/rusted-metal-pbr-texture-6/)

**Metalness**

金屬屬性

[![Rusty Metal (Texture) - Bump Map](https://images.openai.com/static-rsc-4/6MQ8FDQZqZ5Oi3gJMlnOlpayjsIGcYs9cl5WFg9zjTyw1n3EATHIdRWTE_1dpv4d_XsT-BWBNEI5nbVUBURHZBhMlJiMCry-1vpCScm6s6_vtevcxZ7h3miyKQBCdsHqxufulBOdSyMZ-QG5jM3Ww5Uh3rkgOPpcL9Phm_m7SOxnhvzWFiT0jqlzHeRU5J1o?purpose=fullsize)](https://www.filterforge.com/filters/2212-bump.html)

**Height**

高度資訊

[![Rusted Metal (Texture) - Ambient Occlusion Map](https://images.openai.com/static-rsc-4/GPqcGWQfPbOlMFJHsibkH-kYB0zCz0qKJe3pW_wZ4veuZ9nTRtkjmMQ6NT9DU-v5l2cG6ITaXec7_YZ6r01oWAfm_ZLV1HVAD9pHzbogAX3Hst6dSTitJ1gbnq_UaXRN1EPBHZDRbD5vkLeo3QbPCoZu80aReQWSY57Y9_0pZrUQWlx_e6oGzz-OIVFpMV1_?purpose=fullsize)](https://www.filterforge.com/filters/10523-ambientocclusion.html)

**AO**

環境遮蔽

程序化 PBR 所需的材質通道示意；並非從 Saltline 原始遊戲擷取的貼圖。

應建立的數學及圖形能力包括：

| 技術 | 用途 |
|--------|--------|
| Seeded Hash | 可重現的隨機變化 |
| Value / Gradient Noise | 自然表面變化 |
| Simplex Noise | 地形、雲層及材質 |
| fBm | 多尺度細節 |
| Voronoi / Worley | 裂紋、細胞、石材 |
| Domain Warping | 不規則自然形態 |
| SDF | 形狀遮罩及程序化圖案 |
| Height-to-Normal | 由高度推導法線 |
| Triplanar Mapping | 減少 UV 拉伸 |
| Material Masking | 油漆、底材、污漬分層 |
| GPU Texture Baking | 生成貼圖並重用 |
| Mipmap / Anisotropy | 遠距離表面品質 |

Saltline 的技術分析顯示，其使用了 29 個程序化貼圖家族、48 個材質預設，以及 GPU 貼圖烘焙與多重材質通道。這正是它與只使用單一顏色 Shader 的工程原型存在巨大差異的原因之一。\[[Procedural game assets in Three.js](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)\]

CNPGP 首版應建立至少以下 16 個材質家族，作為工業場景的候選生產目標。

| 材質分類 | 程序化材質家族 |
|--------|--------|
| 金屬 | 油漆鋼、裸鋼、鏽蝕鋼、鍍鋅鋼、花紋鋼板 |
| 建築 | 混凝土、磚牆、瀝青、水泥 |
| 木材 | 木板、棧板木 |
| 工業用品 | 橡膠、塑膠、紙板、帆布 |
| 環境 | 水面 |

這些材質需要各自的生成配方及物理屬性，而非只改變 RGB 顏色。

### 4.5 PGF-06：程序化貼花與環境圖像

專業遊戲畫面中的許多細節，根本不需要使用複雜的 3D 模型。

可透過 Canvas2D、SVG 及 SDF 生成：

- 工業標誌、貨櫃編號、警告文字、地面標線。
- 油漬、鏽蝕痕跡、污垢、刮痕及磨損。
- 儀表板、機械標籤、門牌、方向指示。
- 貼花圖集（Decal Atlas）及不同磨損變體。

這類技術能夠以很低的幾何成本，大幅提高物件的視覺語義與環境可信度。

### 4.6 PGF-07：程序化世界及場景構圖
[![Container Yard Environment Set - Unreal Engine Asset](https://images.openai.com/static-rsc-4/NPPPuJ9bvGf3r34zW2zzBcZKCclpD8xzQaeHop1cw-a_xaQ56zWL423Ml7NZixcGj0_yDj-gE0JTMNWXmWALWPeVRaMZ9eV_640NPMzhlcrWL4GSQYQJkL84mYLs0_NGMvCwFhqLfUIfMFgsv7Q6RO1h3qprBQkLGylidNy3br1PF94QXI2bZ8D7mBPP99MI?purpose=fullsize)](https://unrealmix.com/unreal-engine-assets/environments/container-yard-environment-set-download/)

[![Modular Warehouses | Fab](https://images.openai.com/static-rsc-4/UQv3GIFEKoA-8E_rVDhF3n6w3D8rOxL2O4gwLMyUunDpsoHSNWApzv5f96wyPqeQ74fb-gRBN_cf-XVQsLfZd0UoF43RefWaaJfpS25x6QLMGPRGVJ9P35aUqiwtlSY-ULKaa8FVJxR4IDhyvIWK3kSimNYDN41rsIoltrpwI-u0JlxW9rsHx0Ivr-ilicBS?purpose=fullsize)](https://www.fab.com/listings/02e654c5-ada7-40d5-a781-30d63d866c5a?lang=zh-cn)

[![Update 1.2.0 - Mining, Harbor, Trade Balance · Citystate II update for 22 April 2022 · SteamDB](https://images.openai.com/static-rsc-4/MidY-zMRiqGTLFzTJ4gfzT9qvCMrHJdKc46rNxtUtlM-jZZuQgjzRPUgBSPAlBIximwSdX5EXQce_vRgfa2HT7I3Zrq9pPSkxSwNa857se0EIqOBcBqHYDotii4zqSYTCWN4Kx6iG3mtiI4_zDZsa7EeRf4krAZoqBm__luxuehoOsNElEbw0Se0nzQlNSVq?purpose=fullsize)](https://steamdb.info/patchnotes/8604566/)

[![3D model Container Yard Environment Set VR / AR / low-poly | CGTrader](https://images.openai.com/static-rsc-4/unPv9aLZ7RkdHiNbVjBmuz1rJWaLk8nSY32m8oj3dRb2Lz1dCPOcEhV_ecPlCwxa5CPHwno2w0zGys_NvDym-p3d_J8b7urT3fyyVvAPfAFoR5PqFAv6U2-AUbsqWZIRCRjMYnh3dkLtRdbG4mm-gLV0qROnE8tnUw5SJSEnwL6tTHIKFNtWNtzqW4_SIXzn?purpose=fullsize)](https://www.cgtrader.com/3d-models/exterior/industrial-exterior/container-yard-environment-set)

[![Modular Hangar - Interior Industrial Props and Vehicles Environment Kit | Fab](https://images.openai.com/static-rsc-4/-KEkDHZOW30PNi01VnIzOi85_g3gq115qgOSg_kUkKZzthbFn5yAwwiDPscF4SHw874uMpW6bV7hgWnkNMkNMMfww2Ju5ii-SkI1fMeu2etRBr4rL6BsnN5pHqUFV7Wmf579IEsZXN4M4iBtb_ydcvCOWlqDhJNPIrrGIdZILyZ4rJVhY_rL9vtlN1ZJ4nGk?purpose=fullsize)](https://www.fab.com/zh-cn/listings/8b116c29-1827-44e8-b3f1-793150a99c33)

[![Ghost Recon Breakpoint Preview - Breaking Down Ghost War 2.0 - Game Informer](https://images.openai.com/static-rsc-4/C7bAkDVJAzluo0jrgUf1zobhab4KLRVFQWMETtqhlTrHOS2E423RXyzBJc_Qi6xW03R7jyLlSGlD0vH1c11Ta0mfe28XMuGfpDI_Ov8fMpaM7Az9sLwtnxtgoak3J4J6iobGDDTuwbJ4_0k4NGGRatNBXHKiELlTcmMo6CfMrvh-4b41S0IGt0z5tBimeFk-?purpose=fullsize)](https://gameinformer.com/preview/2019/08/19/breaking-down-ghost-war-20)

[![West Warehouse 3D Render, Digital Art by clacydarch](https://images.openai.com/static-rsc-4/Qss1nExzp1vVoZP95QAVP9Al8wCd20IHQUcRpDgsPTWEFH2CQGAUxF5mrMAKPSHMtgTFL3PnTFOMjvuMpv7DZb5Gr-9EREZIuB0kuGE-_5Vn-3mG_WVZRV5-Xc3eSLA6UPpxWFyRJwwuvZBILfr-GLFUyWMTP4PzI8cA9p7WVQpkujCmlihyHsKCFbpzRNXs?purpose=fullsize)](https://www.renderhub.com/gallery/39311/west-warehouse)

[![Modular Port (URP)](https://images.openai.com/static-rsc-4/hqwfKqMH1INljqHFvfFemgTEbVe61Pcp1xwAGsG4fe_A4mJA0ujOuaR8XLbEZZ_GpHRwneqkEwF2-bOqJB1gBcC5OEn30fsmtazAEVL8lxKIZ__f6JrX0IAzTilUVjsN-pu_tA7hFNIif88f3RVLEUYTcoKWru42SANqEX9-weDceRC1CUhR78NPHxbZROVr?purpose=fullsize)](https://www.gameassetdeals.com/asset/372286/modular-port-urp)

[![Industrial Rail and Warehouse Pack in Environments - UE Marketplace](https://images.openai.com/static-rsc-4/W6dQFVUng50jVFo4h8WGpQ6fQwTqVzDmG6aQSx0kA_KlLWPjXYORrwkW79oj373Ll-22Dj3P5lwfwQAUbscfcImwe9rhTIRHoRAJq6UEb4ryNnANNxw8nlzzJsjgwRulJCbpRPTTVyaboJqxEGZKR9hWvQN_M38I23M5HMs34nD1WNeeclWvHrmaY9WjLOJy?purpose=fullsize)](https://www.unrealengine.com/marketplace/en-US/product/industrial-rail-and-warehouse-pack)

[![Save 29% on PAYDAY 2: The Ukrainian Prisoner Heist on Steam](https://images.openai.com/static-rsc-4/QFqJ_zqtf4AuytNuU-pFwd5E8h2uHgcz0Qe7m5SunSOuEsg1Zvh_7G-dhkKbup3n98ebu-Dw2Y5HN02G7EZ1TeHACx4fzPSHikyF3Z1FOSLsiIBi9gLnXwPp65TKLEPoWQOQ3RznGADx3ssCrhWd7D-fEiDeN2wB9jepKgj23NQSbnHFs57KP0KVRbUUR78v?purpose=fullsize)](https://store.steampowered.com/app/1654480/PAYDAY_2_The_Ukrainian_Prisoner_Heist/)

[![Factory/Warehouse Interior Modular Pack](https://images.openai.com/static-rsc-4/mB2jFECbf4lwN__80rfseKrTZhiL-qVw85cBD4vfA5YUDGVkd4LYWiLfLePS5G3rCEnBt4eS2bqAme5CpgeyGwoiMONw3VXj83qUZxYn-2zx1uPVz3fx9A8p3NG2PzgLMS6GTFiwOwqlEy99wiexbN_e82BjxqF2BhKBI167PEsyilGeQaVqW_eooKLCaYNB?purpose=fullsize)](https://www.gameassetdeals.com/asset/224512/factory-warehouse-interior-modular-pack)

[![LEAKED GAME ASSETS - Container Yard Environment Set](https://images.openai.com/static-rsc-4/ckiEEAakI8PDVzLKqcc4a9whKEH-UWwVmGw_16ld3Inllli9XDEnGSVTDPyrYIdnp3S8YNBncByfgxYUDEf74jJMgb1BBJ-ddlz1D2ctIVUWj985kQ_UliZmP1y8QYPLDftPUwUIdLY8oBwJ3NA0SO0vRKHzXhr1SwaQUrJFHr-otegNEJ7Ha63_JUua1m-e?purpose=fullsize)](https://leakedgameassets.com/game-assets-leak/environments/container-yard-environment-set)

[![Modular Warehouse | Fab](https://images.openai.com/static-rsc-4/1XQN39CXm4_dXZfBSnJqpLYs0Fcpz9MqU_uF0xeCU5AnzPP2Mi7b8Lab8TAttpPbwjHAe49RqOGpTG0Zt9yH9nRqn3rF6xg3bJAFGzl3ToO61DAJ8XNYree8P_EGni-zs2ciLDhd98_d8R8biaMdmLdArBq4aVIMpqePpVHBrf_c5iAD1yFVTm--aip4LMEw?purpose=fullsize)](https://www.fab.com/listings/b1388540-f6a5-4a0f-ba9e-339050fcb3e1)

[![Port Logistics Simulator: Dockside Harbor Handling PS4 — история цены, следить за скидкой и купить онлайн  — PS Deals Россия](https://images.openai.com/static-rsc-4/zunAB_R0ldP3m6Dw6ZMXOxwItpPJGgwbp7Vy7PbpoNziOpG7lJDKByNY97ri1RrSPb45z-stpdDaz-skD8lDIJNFJpgkMU7zYBFMgfgzLqH8PkskqU4fuAnZUoX0Xi3SgKWIpbXh4dM2mT9f_mHO6AG5oWftd8GeGXSdfQphCDktpQRaf8RsjhmU5x6c-n_c?purpose=fullsize)](https://psdeals.net/ru-store/game/2957739/port-logistics-simulator-dockside-harbor-handling)

[![Huge Modular Industrial Kit in Props - UE Marketplace](https://images.openai.com/static-rsc-4/ncKOM5JdIFRWZxhqcdEXCboq61C2Q994V_a7ix78PgJZnh_fKQIzXaewPAZmr2QLkUvjhICRv2ZQ6b3LffR4mn9GN2v7rJFLhX_H1lbyPp3b8YJtUTF3cqlcANEar-1iPcNrQM2gzB4jaP0vcu8zLFmXCGWjqkSIUI-TvUlx-fcSj2nwb7RSzXvckGbdgw_C?purpose=fullsize)](https://www.unrealengine.com/marketplace/en-US/product/huge-modular-industrial-kit)

[![Warehouse Environment (Scan) UE5+ | 3dcourse](https://images.openai.com/static-rsc-4/Of5UHcvJpdYn6QJOV-BYXv-81KTs8MrdmCiJGENiU1UTxc3xBL24dnxvsAfa9_O7ZKxbLrqgKIdY0_UcG8tiX1nfYuKj37JsG_lJiPqKABvrjAJNkV-iPZko3qSnDbJpXoO7MO9pvL4M76j6OkDIc_h-0OjCMAQKy0UwIcgKiRkKwBQPWUSg-HkECWdtmBIj?purpose=fullsize)](https://www.3dcourse.net/product-page/warehouse-environment-ue5)

[![Modular Port (URP)](https://images.openai.com/static-rsc-4/EZo5wa-nSk5CMXAlWlhib2topqCfqdh9jDWhe5mE-a-XjjAaK7M5LQJo-I1AOVAux4PTKE4nLheHSphSmRer5DK__T0sc3z5R9Qg3Kz_sja_LFSPMrTIh-AsaTBYaA0VLbG0Jl8qyWMjODVoox576EcWcGkFenkXRZkyoWa66mxw3FJUzDfaw9rq3u_XjwrX?purpose=fullsize)](https://www.gameassetdeals.com/asset/372286/modular-port-urp)

[![海關E申辦服務網站](https://images.openai.com/static-rsc-4/wkvs0chKdlfPnmsY7kgJ7MmI9mYoGwE6CGELwPbXfkv7eGMyG_DNT58A65WY3y16rAuGGiy4J7U5-qndjNtkNTN4nG42zW497jwKxxUdAKq79bLY5lM34l8Whh7Z9RI3IDJUG7GebPn-wGpZxySWG21kmC35gLWvqBesDCFoO7oM88yOXwVyseTPaX8yPGiB?purpose=fullsize)](https://eapply.customs.gov.tw/)

Saltline 的技術路線不等於無限制的隨機世界生成。

CNPGP 應採用 **Designed Procedural World（設計導向程序化世界）**：

| 層次 | 功能 |
|--------|--------|
| Site Plan | 整體空間、區域及玩家路線 |
| Semantic Zones | 港口、倉庫、工業區、海岸等 |
| Modular Kits | 可組合的建築及場景模組 |
| Rule-based Placement | 根據空間規則配置物件 |
| Seeded Variation | 控制顏色、磨損及細節變化 |
| Landmark Design | 建立具有辨識度的主要地標 |
| Background Layer | 遠景、天際線及環境深度 |
| Environmental Storytelling | 透過物件配置表達場景用途 |

AI 必須先設計世界，再利用程序化工具建立世界，而不是將數百個隨機物件堆放在地面。

### 4.7 PGF-08、09：光照、陰影及大氣系統
[![Image](https://images.openai.com/static-rsc-4/lPm1HcJuhZVOMo37n4f06uf9rLdflUxdJSVrRQtn4d8R5Xx3qc2NrPBmgy3LN3Z_hPcg8_iBGgrOKulyjZzsBq9GYkydsE1z4ENjVf_OBtgmmIVqIun5swJl_w5UTPmlta48Gutikc6OSLXKZnOD-P8-znvSwtcUuGqYDojaiOJipzCHBFKManZCkaYMUhyC?purpose=fullsize)](https://store.steampowered.com/news/posts/?appids=513710&enddate=1608659015&feed=steam_community_announcements)

[![Mobirix делает командный шутер Gunfight King для смартфонов](https://images.openai.com/static-rsc-4/2LpXfB4ibcZcPqrMDDXVXFmlsnESTreGD8w9_ftfy95HX9Tv9zEjSX7UTxqQi7mIlA4Z8CASwm4aOl7KNPvAXpqMw1Izzc1UrXr8T9CNWEi0EaRBhok_96gExRbJIXkCQOBSobEyDZuXsdVBuARcAl9KJQ-ca80oP22pgX0a65rXUSYqpnc30Lc_xI1zLR5l?purpose=fullsize)](https://app-time.ru/post/mobirix-delaet-komandnyy-shuter-gunfight-king-dlya-smartfonov)

[![Ultra Dynamic Sky - Unreal Engine Asset](https://images.openai.com/static-rsc-4/fyCaKw7yxuBwvXKIp1IgTMzDE3LRSM1mxpqlk3VFPtRlibUXBQwxzWxj6rwkeRfdmmYAmUUdfWqrqanOl0YBDYgxDOBImEPVYpWnafs4y95JqK1mhra-i2Dofkfdq09Po6G-jH_lZI8WrNeikA5NYTexS-jhQg1eZwKylbc9xeJcjjUWCpvZBDvPgRshrXDX?purpose=fullsize)](https://unrealmix.com/unreal-engine-assets/blueprints/ultra-dynamic-sky-download/)

[![Adventure | Like a Dragon: Infinite Wealth Official Website | SEGA](https://images.openai.com/static-rsc-4/uRzZhm6VgqStSwwacvAbcQIIbHHCe_T98Y1Ft9cSecQ0zEnKZH6XBzEd9Nb2ApyfrGW6MGg9T4NbtTVFmLMHDMpZCJ20jefrr4SqnKcOpMzMkKc-mCie9PWqpRrFjusUFPdDqIn3rbeW3BKyKWzT3q83LJRMAieTbx_iDHc7C03F8wEeSzQ-Xf21-POrmwub?purpose=fullsize)](https://ryu-ga-gotoku.com/eight/asia_en/adventure/)

[![Abandoned Warehouse - Focused Critiques - Blender Artists Community](https://images.openai.com/static-rsc-4/zt8fsoZTjty7fWt-7DimbVWRl48p-1Z5Lw5wWjCtLIDI4v-dAscC0Pc4PQou2k3CsPOzx-qEQk6niDqhPjtt1oEpRx0Zu-6GfLw2izJnDcyjsIjBAG25cFDzXlVrBTBHNpZR5BGodJyYjMizvvW-yXRJk6GXDg7s7NOQ22fnKlyshLCb7JK0dApJnvB1wBke?purpose=fullsize)](https://blenderartists.org/t/abandoned-warehouse/553761)

[![\[RELEASED\] UniStorm 5.2 - AAA Volumetric Clouds, URP Support, Weather, Sky, Atmospheric Fog, & More! - Community Showcases - Unity Discussions](https://images.openai.com/static-rsc-4/66mGfTly5agToFDgTvLe52dWpqv4ApVIuGJLPRycXH2monh2KQUDcluOcIk4EIW0W79gYy7gs4cNKdheipt-s6NVtXLoY-4boV64Jq2FLOTsIqsUnHtj1DU_Oqd7kADNXnyBhD1BGKYrkglU7UHw4GYWwlxOdgnhagjB0kpdwWh-eE6YoAKKv65c6ssro4ou?purpose=fullsize)](https://discussions.unity.com/t/released-unistorm-5-2-aaa-volumetric-clouds-urp-support-weather-sky-atmospheric-fog-more/466651)

[![Warehouse Interior Render 1 :: Behance](https://images.openai.com/static-rsc-4/jFMMmVUsDSMPynTb3Kd3JhB4emapuNsgxQD435zJHiPn-9Ma28b95Sx3hSAagGhKaHm-mOQ1M5HIEXXu7MF4j4vW2WDg1ov95udnLENbBolRYsI8AHmUrx7YQQwmYX_gGbusEqznwVgpmdootArYf2cdO30OD7qUmHw_MkgruAShR1IJrXjxrnHkP-PPMAqE?purpose=fullsize)](https://www.behance.net/gallery/162418165/Warehouse-Interior-Render-1)

[![CRYENGINE | Documentation - Water Shader](https://images.openai.com/static-rsc-4/Tu3FppRHQJ30J6nZcONdLIkYknwPYiZ_8MwRnIxtJoO6HBGjpYYZ53qZxFCcpFYl4skf5Wz-T0MQvT_cNk8qV2mJ7vaYcqJaqYjF818ix5g2XQud3gcg14UG18xr1z8WeVe2sUEqZ1Il_JrdiuuFTqZ_edg2e5y9koQK9ogtDwKrdOudc_Blj17sHJMVcRRr?purpose=fullsize)](https://www.cryengine.com/docs/static/engines/cryengine-5/categories/23756816/pages/29449362)

[![DDS x Narcos on Steam](https://images.openai.com/static-rsc-4/Z9WFdDgTTyHYnC9V73EbuhC_lTh_2Rl1sRZ3w1KcDKItOdZtElupthptf3B1NWFMOk2lQgkuhi-kOYsDquz9n6YuyB4bytpBtcs1rgsk14vQyYUb1fTU3jbEpMwDcRTdZjDLSrPoju0jQiXRe-5XCtBzqDHcAJdnXDmCKUYu1s-L80zaTHbzBupAGVB9bLWW?purpose=fullsize)](https://store.steampowered.com/app/2593570/DDS_x_Narcos/)

[![How to use Corona Sky Clouds - 3ds Max – Chaos Help Center](https://images.openai.com/static-rsc-4/4DHdNFXC9Vs1uLTsAbMMz--GhHtcCkZHoXvF5pqo7tQQuyIG0ZigJm7zEFbwzhhFWhe8lIDY8t02XzT8xbzIFlSQGD84nawcD90HRigeyA1_SC9X4gdMq_iA8aEwRoTrGC9YO86knFDFPdVFMoCve3d-OmvIatm6GGXwlRZsUG1Rk5XO-P_VXvLh1mXFx7jD?purpose=fullsize)](https://support.chaos.com/hc/en-us/articles/8949013141393-How-to-use-Corona-Sky-Clouds-3ds-Max)

[![‘Mafia III’: A Visitor’s Guide to New Bordeaux | Fandom](https://images.openai.com/static-rsc-4/sKfP51yfP7WxMGmZVj9-HipWehE5_hwd93qzLEni7kJz14fZ44EIvBqyobmWJJvaIQ6tq6_dPKnRvwVEbEf3oU_gX3fvOHPVZsLrdO4i_VGQeDZBLMGONJNwr8_QwOZcTTj8FdwSuicdvLTGSuGf50PHeCZXD1aLY7L2yt_DJWICAmmu1B_FaLOEhk0qmmwr?purpose=fullsize)](https://www.fandom.com/articles/mafia-iii-new-bordeaux-guide)

[![Beat the Patrol Helicopter in Rust](https://images.openai.com/static-rsc-4/DnGyzdw8HiHUzgXzC1ElFdOI6B2637Z56AEnYU34AvEHRmCs3yqwE52nnHwIs6dCwXBfNWN5rUhdy1yjLEJV7ihu13JdvYRCsG2WKnHEyfzMIX_UXpDxN92kE2NeclmBohrYKfx2q3SeSzgA-8Pddm_PGouJ0B5X00y8f6rdFEIwWGBq_IWWBxpnmlCFwF4N?purpose=fullsize)](https://www.ludo.guide/guide/rust/boss-guides/patrol-helicopter)

[![Sky Master ULTIMATE: Volumetric Skies, Clouds & Weather](https://images.openai.com/static-rsc-4/VcX-mMni2w4spcT6QQks6s04VHt_TdZL-RxCXM_GS9y68_pgbwtrViZrv1foe-rMxsVhl7ywT1RXjhP0p9Hd_ioeECVTQqEnSxU8coi6dN7k5tZE77helRHrppLgMVFvhtkfXpZI6sYoabJVrT8Mm3gBRnXa3ckh2Gg8y6iGlUgOwjbLQL0v6n1DljQQYcFn?purpose=fullsize)](https://www.gameassetdeals.com/asset/25357/sky-master-ultimate-volumetric-skies-clouds-weather)

[![Half-Life 2: Renovated Update! news - ModDB](https://images.openai.com/static-rsc-4/6WG2iMC0GVxXz3C9EQUjkKxbq98G3PA5NJ3GhFMaoYtFDSUsxJI-yHsKH0J00jSiWBPjWKDfPjVXJ28satdSrlPbVaKQH5tKcOYB8e3ENki5meg2grrwhhn5MOHPjkQiQlwoUXSzQmFV7cbw4C_HnDO-P7HpFsjr7Cl9XwaTg2TVn4I1RzWAy3nx_pgAi6pn?purpose=fullsize)](https://www.moddb.com/news/half-life-2-renovated-update)

[![Production-Ready Places | Film Location Marketplace](https://images.openai.com/static-rsc-4/7rwd9e14CWF1Rz8Kzc3-rHN8PsOMcswXX0DFoBzXHL2CoRA93zMp8sAqpcOXgpV4apx8mXFo6At0-hnmT4fQOCMH9g7v_peD1-LIRGHMCNlEETbMifdH2AkkYY48S2zrKlISiJaLOyOBofke5uNFdqjjn5UX6u7gztm3QUD7HGkJjn-1qhrVP6mOAOTeNeiS?purpose=fullsize)](https://productionreadyplaces.com/)

[![Inspiring Shadertoy Artists | procegen](https://images.openai.com/static-rsc-4/G0GaFCG79QJ_51JxmWtlwMtZEfi9SG-LRf-2TXWzncy4e1RuKVOdwVfh2ZI_Gt2dE_IAqtyj8LvCoD56AQZGox4QQP6Sm-tRU9hY21T1RsF_WohCd-0CaK2tA0qvOlqJ2JqhkRdMCVgId5ysJdBaazUZH85QJQoBxsavJjdpLXcEA60p1uGOTaYRnY7VzoC0?purpose=fullsize)](https://procegen.konstantinmagnus.de/inspiring-shadertoy-artists)

必須具備的成熟圖形學能力如下。

| 技術 | 視覺效果 |
|--------|--------|
| PBR BRDF | 物理一致的材質光照 |
| IBL | 環境光及材質反射 |
| PMREM | 不同粗糙度的環境反射 |
| HDR Rendering | 保留高動態亮度 |
| Soft Shadows | 柔和且可信的陰影 |
| SSAO / GTAO | 接觸陰影及空間深度 |
| Procedural Sky | 天空、太陽、雲層 |
| Atmospheric Scattering | 大氣散射 |
| Volumetric Fog | 體積霧及光束 |
| Height Fog | 依高度變化的霧氣 |
| Aerial Perspective | 遠景空氣透視 |

應優先使用 Three.js 現有光照、PBR、陰影與環境貼圖能力，再補足所需的專用大氣效果。

不應由 Codex 從零實作完整物理渲染器。

### 4.8 PGF-10：渲染及後處理

### 建議的即時渲染流程

潮濕地面、反射、粗糙度變化、色彩管理及適當的後處理，是形成 Saltline 類型畫面的重要因素。

但是後處理必須建立在高品質幾何及材質之上。Bloom、色彩濾鏡或體積光無法將缺乏辨識度的幾何代理物轉化為專業美術。

### 4.9 PGF-11：程序化動畫及視覺特效

建議的成熟技術包括：

| 技術 | 生產用途 |
|--------|--------|
| Hierarchical Transform | 機械部件及關節動畫 |
| FK / IK | 肢體及機械結構運動 |
| Spring-Damper | 自然晃動及鏡頭回饋 |
| Quaternion Interpolation | 平滑旋轉 |
| Procedural Animation | 機械、植被、環境運動 |
| GPU Particles | 雨、雪、塵埃 |
| Object Pooling | 短生命週期特效 |
| Billboard | 煙霧、光點及粒子 |
| Shader Animation | 水面、閃爍、風及雲層 |
| Decal Persistence | 場景持續性視覺變化 |

機械角色、工業設備及環境運動尤其適合第一版程序化圖形生產 Profile，因為其結構規律且容易以數學控制。

### 4.10 PGF-12：效能最佳化

不能將程序化生成等同於無限計算。

| 最佳化能力 | 建議實作 |
|--------|--------|
| Static Mesh Batching | 合併不需獨立運動的幾何 |
| Instancing | 重複資產的大量配置 |
| Geometry Cache | 同配方及參數重用 |
| Material Cache | 相同材質重用 |
| Texture Atlas | 減少貼圖及材質切換 |
| LOD | 依距離降低模型複雜度 |
| Frustum Culling | 不渲染視野外物件 |
| GPU Texture Baking | 避免每幀重算複雜材質 |
| Dynamic Resolution | 依 GPU 負載調整解析度 |
| Quality Presets | 低、中、高、超高畫質 |
| Resource Disposal | 釋放不再使用的 GPU 資源 |

\*\*整體裁決：\*\*PGF-12 應成為 CNPGP 的程序化圖形能力分類，而非另外建立 12 套獨立引擎。

---

## 五、成熟外部工具、開源函式庫及技術資源選型

本次選型採取 **Reuse First、Adapt Second、Build Last** 原則。

成熟度與近期討論熱度必須分開評估。新工具即使符合 AI-Native 理念，也不代表其穩定性勝過長期發展的圖形函式庫。

### 5.1 最值得研究及整合的四項直接相關資源

[![Scans for concept art / OLD SHIPYARD / 3d kitbash models - Superhive (formerly Blender Market)](https://images.openai.com/static-rsc-4/c4ZUBBE3xgDTNZlixOLeQvU0pGwbwK4Zvxbh9uIIV8dqo8XVlnF77xLjAxEw9OqS9akMO9GNsJQ5ihLv2B82QlDROVS2p5eQK6oRj-mHqiaw7b19r8-WuggF866lLXYr792UKMO22s6qCOogNtGd2mBe9uFnYBQAMrXgtWREjnjeHfqYbCnRo_9fGfCEdn5t?purpose=fullsize)](https://blendermarket.com/products/scans-for-concept-art--old-shipyard--3d-kitbash?search_id=38390152)

**1\. Saltline Field Archive**

P0｜技術研究及資產配方參考

用於研究既有遊戲的幾何、材質、數學函數及程序化音訊。

[github.com](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)

---

[![Low Poly Desert Village](https://images.openai.com/static-rsc-4/SHg0svTZ_tFgkYLZVZXV5XdNcR9Q8-Kj-7PU2fqxcnMl9x00GqqPvXQOiA8A1s_R6SkQgRHq99WWsWG-NF6QY-nkOX2mThu1dCSTAc5ek2QNXVVP9s-m3enLriF3n0W13sXJMxZJevWx8dcxtkHb_9HFudeFeRUMsw4oM9vobv6WXsN7VEHjZN8g6CmotkBa?purpose=fullsize)](https://www.gameassetdeals.com/asset/314881/low-poly-desert-village)

**2\. Mirage Engine**

P0｜程序化世界生成參考

提供 Code-Only 場景模組、材質、世界配置及腳本化遊玩檢查。

[github.com](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com)

---

[!["{   "Object": "Nomad Ghost Camp – Arctic Outpost",   "Material": "Foldable graphene panels, bone-framed supports, insulated nano-fabric canopies",   "Shape/Form": "Low-profile modular dome; retractable observation spire; insulated supply compartments; Warg tether station and hidden entry hatch",   "Color Scheme": "Frost white, matte gunmetal, faint aurora-light glows along seams",   "Texture Details": "Smooth thermal-fabric tents, hardened panel ridges, frost-dusted surfaces, light-diffusing textures",   "Style": "Tactical survivalist shelter with stealth-cloaking features",   "Reference Models": "A mix of collapsible military outposts, Inuit igloo forms, and sci-fi recon tents", }, #AroundTheWorld#,  " - Download free 3D models generated with Meshy AI by @codiejanderson](https://images.openai.com/static-rsc-4/JakhqkX6oeeHWdVDMMfT2CUsSTlAOh2Jg1yiv7-OthDZjDVi1XAdTJ0y8Eq9ZIQgd3SV5DFbnjN8pJSBmlshh2hf1jAFjUE7OHCVs4sR9Fofc3zvPdTB-A1e8WaRAdzxGlVBhsxhjbhyA108BNCBnE8hf-FWe7gtipVPBJpNjQw-69UZxJeK5brwAG_2Jc5j?purpose=fullsize)](https://www.meshy.ai/3d-models/Object-Nomad-Ghost-Camp-Arctic-Outpost-Material-Foldable-graphene-panels-boneframed-supports-insulated-nanofabric-canopies-ShapeForm-Lowprofile-modular-dome-retractable-observation-spire-insulated-supply-compartments-Warg-tether-station-and-hidden-entry-hatch-Color-Scheme-Frost-white-matte-gunmetal-faint-auroralight-glows-along-seams-Texture-Details-Smooth-thermalfabric-tents-hardened-panel-ridges-frostdusted-surfaces-lightdiffusing-textures-Style-Tactical-survivalist-shelter-with-stealthcloaking-features-Reference-Models-A-mix-of-collapsible-military-outposts-Inuit-igloo-forms-and-scifi-recon-tents-AroundTheWorld-v2-01969e63-5e1b-786c-93cf-6afbed3e4faf)

**3\. GeoMeshy**

P1｜程序化幾何及離線資產生成

提供 Rust 幾何核心、宣告式模型配方、CPU 預覽及幾何檢查。

[github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)

---

[![Online node based texture or material generators (like substance designer or material maker) - Lounge - Nomad Sculpt](https://images.openai.com/static-rsc-4/fJhOQjSGX72ffC1de_SlhKy_7-rIdtTYNe9n-3zGC9ogdsRU6gOMBMGX42eq_llA78viZdcCmf3nsvURlXNK7MoXMayYRGKXHzllem1aAMkwKFEVxGD6lKVMAL2NpHrb5VuBIp4VmyCmLHwYQ4fYaOCP9SrKeFZvEQGl8wN3Cfbcc1beBnLP3uaMJn_rW0aG?purpose=fullsize)](https://forum.nomadsculpt.com/t/online-node-based-texture-or-material-generators-like-substance-designer-or-material-maker/3480)

**4\. Material Maker**

P1｜程序化 PBR 材質生成

適合研究及重用成熟材質節點、生成配方與貼圖生產方法。

[github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com)

### 5.2 Mirage Engine 最新版本的重要發現

本輪重新查閱 Mirage Engine，發現官方 README 已經將其狀態更新為 **1.0.0**，雖然 GitHub 專案簡介仍保留 pre-alpha 字樣。

這與前回合研究所記錄的狀態存在差異。

| 項目 | 本輪讀回狀態 |
|--------|--------|
| 官方 README 版本 | 1.0.0 |
| 程序化世界生成 | 已提供 |
| Agent Skills | 已提供 |
| 腳本化遊玩 | 已提供 |
| npm 正式發布 | 尚未提供 |
| Codex 工作流 | 有文件，未報告實跑 |
| GitHub Stars | 22 |
| GitHub Commits | 518 |
| 引擎程式碼授權 | MIT |
| 部分新資產內容授權 | BSL 1.1 |

尤其需要注意，其引擎與資產內容採取不同授權，部分資產限制競爭性引擎及資產分發工具用途。CNPGP 不得將 Mirage 的全部內容視為 MIT 資產庫。\[[GitHub - paraldaMeta/mirage-engine: A code-only world engine for AI agents: build whole towns and landscapes in three.js as code (pre-alpha)](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com)\]

**裁決：優先研究及選擇性重用其合法授權的世界生成、渲染與遊玩驗證模組；不直接以 Mirage 取代 CNPGP。**

### 5.3 GeoMeshy 的技術定位

GeoMeshy 目前提供代碼建模、固定 Seed、模型多視角預覽、幾何檢查及跨引擎格式輸出，與 CNPGP 的可重建資產理念高度吻合。\[[GitHub - LucasLuchetta/GeoMeshy: Game-ready 3D models written as code by AI agents. No image or 3D generators, no Blender, no GPU.](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)\]

但它不是 Saltline 的直接替代品。

| 能力 | GeoMeshy | Saltline 路線 |
|--------|--------|--------|
| 代碼建模 | 支援 | 支援 |
| 離線模型生成 | 核心能力 | 非主要方式 |
| 即時程序化材質 | 非主要定位 | 核心能力 |
| 即時場景渲染 | 非遊戲引擎 | 核心能力 |
| 完整遊戲製作 | 非主要定位 | 已展示 |
| 跨引擎資產輸出 | 適合 | 需另外建立 |

因此應作為 CNPGP 的 Geometry Provider，而非主要 Runtime。

---

## 六、完整程序化圖形工具鏈清冊

以下是依據 Saltline 技術方向與 CNPGP 既有藍圖提出的工程選型。部分工具是成熟歷史基線，並非全部於 2026 年 11 月後發布或更新。

### 6.1 渲染與幾何核心

| 工具 | 用途 | 裁決 |
|--------|--------|--------|
| [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | 3D 渲染、幾何、PBR | P0 核心 |
| [threejs.org](https://threejs.org/examples/?utm_source=chatgpt.com) | 成熟圖形實作範例 | P0 重用 |
| [github.com](https://github.com/gkjohnson/three-bvh-csg?utm_source=chatgpt.com) | 幾何布林運算 | 按需導入 |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 實體幾何及布林 | 按需導入 |
| [github.com](https://github.com/gkjohnson/three-mesh-bvh?utm_source=chatgpt.com) | 空間加速 | P1 |
| [github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com) | Code-Native 模型生成 | P1 |
| [docs.blender.org](https://docs.blender.org/api/current/?utm_source=chatgpt.com) | 複雜模型、烘焙及動畫 | P1 離線 Provider |
| [github.com](https://github.com/zeux/meshoptimizer?utm_source=chatgpt.com) | 網格最佳化 | P1 |

### 6.2 程序化材質與 Shader

| 工具 | 用途 | 裁決 |
|--------|--------|--------|
| [github.com](https://github.com/patriciogonzalezvivo/lygia?utm_source=chatgpt.com) | Shader 函式庫 | P0 優先研究 |
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | 成熟噪聲算法 | P0 |
| [github.com](https://github.com/ashima/webgl-noise?utm_source=chatgpt.com) | GLSL 噪聲函數 | P0 候選 |
| [github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com) | 程序化材質圖 | P1 |
| [github.com](https://github.com/AcademySoftwareFoundation/MaterialX?utm_source=chatgpt.com) | 材質表示與交換 | P1 |
| [github.com](https://github.com/glslify/glslify?utm_source=chatgpt.com) | GLSL 模組化 | 按需 |
| [github.com](https://github.com/mrdoob/three.js/wiki/Three.js-Shading-Language?utm_source=chatgpt.com) | Shader 組合 | 後續 Profile |
| Canvas2D / SVG | 貼花及標誌生成 | P0 原生能力 |

FastNoiseLite、webgl-noise、LYGIA 之間存在部分功能重疊，應透過 SBB 選定實際使用的 CPU 與 GPU 噪聲實作，不必全部納入執行期依賴。

### 6.3 光照、渲染與後處理

| 工具 | 用途 |
|--------|--------|
| Three.js MeshStandardMaterial | PBR 基礎 |
| Three.js PMREMGenerator | 環境光預處理 |
| Three.js Sky | 程序化天空 |
| Three.js Water | 水面渲染 |
| Three.js EffectComposer | 後處理流程 |
| [github.com](https://github.com/pmndrs/postprocessing?utm_source=chatgpt.com) | 另一套成熟後處理方案 |
| Three.js Reflector | 平面反射 |
| Three.js GTAOPass | 環境遮蔽 |
| Three.js UnrealBloomPass | Bloom |
| Three.js SMAAPass | 抗鋸齒 |

其中 EffectComposer 與 postprocessing 應選擇一套主要後處理架構，避免重複建立 Render Pipeline。

### 6.4 遊戲執行、動畫及音效

| 工具 | 用途 |
|--------|--------|
| [github.com](https://github.com/dimforge/rapier?utm_source=chatgpt.com) | 物理及碰撞 |
| [github.com](https://github.com/Mugen87/yuka?utm_source=chatgpt.com) | 遊戲 AI |
| [github.com](https://github.com/isaac-mason/recast-navigation-js?utm_source=chatgpt.com) | 尋路 |
| Three.js AnimationMixer | 動畫管理 |
| Three.js Skeleton | 骨架動畫 |
| Web Audio API | 程序化音訊 |
| [github.com](https://github.com/Tonejs/Tone.js?utm_source=chatgpt.com) | 音訊合成 |
| [github.com](https://github.com/KilledByAPixel/ZzFX?utm_source=chatgpt.com) | 程序化遊戲音效 |

### 6.5 AI 遊戲製作及視覺驗證工具

| 工具 | CNPGP 接合用途 |
|--------|--------|
| [github.com](https://github.com/majidmanzarpour/threejs-game-skills?utm_source=chatgpt.com) | 重用圖形、玩法及 VFX 生產知識 |
| [github.com](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com) | 重用資產及跨引擎生產流程 |
| Mirage Engine | 世界生成及遊玩驗證參考 |
| [github.com](https://github.com/microsoft/playwright?utm_source=chatgpt.com) | 真實瀏覽器操作及截圖 |
| [github.com](https://github.com/BabylonJS/Spector.js?utm_source=chatgpt.com) | WebGL 圖形除錯 |
| [github.com](https://github.com/KhronosGroup/glTF-Validator?utm_source=chatgpt.com) | 離線資產格式驗證 |
| [github.com](https://github.com/donmccurdy/glTF-Transform?utm_source=chatgpt.com) | 離線資產處理 |
| [github.com](https://github.com/vitest-dev/vitest?utm_source=chatgpt.com) | TypeScript 單元測試 |

### 6.6 成熟圖形學教學及技術知識庫

這些資源應由 CKRS 按照實際施工需求 JIT 檢索，而非將全部教學內容塞進 Coding Agent 的固定 Prompt。

| 資源 | 研究重點 |
|--------|--------|
| [iquilezles.org](https://iquilezles.org/articles/?utm_source=chatgpt.com) | SDF、噪聲、程序化圖形 |
| [thebookofshaders.com](https://thebookofshaders.com/?utm_source=chatgpt.com) | GLSL、圖案、Noise |
| [developer.nvidia.com](https://developer.nvidia.com/gpugems/gpugems/contributors?utm_source=chatgpt.com) | GPU 圖形算法 |
| [learnopengl.com](https://learnopengl.com/?utm_source=chatgpt.com) | PBR、光照、陰影 |
| [scratchapixel.com](https://www.scratchapixel.com/?utm_source=chatgpt.com) | 電腦圖形學數學 |
| [realtimerendering.com](https://www.realtimerendering.com/?utm_source=chatgpt.com) | 即時渲染理論 |
| [threejs-journey.com](https://threejs-journey.com/?utm_source=chatgpt.com) | Three.js 實務教學，部分付費 |
| [shadertoy.com](https://www.shadertoy.com/?utm_source=chatgpt.com) | 程序化 Shader 研究，逐作品確認授權 |
| [advances.realtimerendering.com](https://advances.realtimerendering.com/?utm_source=chatgpt.com) | 專業遊戲圖形技術 |
| [docs.blender.org](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/?utm_source=chatgpt.com) | 成熟程序化建模 |

\*\*技術社群成熟路線的綜合判斷：\*\*重用成熟 Runtime、圖形函式庫及專業圖形學算法，將 AI 的工作集中在具象資產設計、技術組合、參數配方及畫面迭代。這比要求 LLM 每次從零生成完整渲染器更合理。

但本輪沒有足夠的近期社群統計證據，將上述全部工具認定為近兩個月的熱門工具排行榜。

---

## 七、CNPGP 與 AES 最新 REPO 交叉比對

本輪透過 GitHub 連接器成功重新取得兩個專案的 README，確認版本已再次更新。

CNPGP 現行產品

# v0.2.2

AMBP r7

2026.12.22

AES 現行產品

# v0.11.0

AMBP r12

2026.12.22

原始定位：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/README.md?utm_source=chatgpt.com)
Blob：`2cf101cc99ac6fff209b545638f86ced24bfe3a1`

[github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com)
Blob：`b791f1301b2e667f161d0ada1a4873eff728831b`

### 7.1 CNPGP 現行實作鑑定

| 項目 | v0.2.2 REPO 宣告 |
|--------|--------|
| Provider Registry | 267 個 |
| Selected Providers | 12 個 |
| Qualified Providers | 0 個 |
| Active Providers | 0 個 |
| Local Toolchain Providers | 17 個 |
| GPCR Capabilities | 23 個 |
| REUSE | 4 個 |
| ADAPT | 16 個 |
| DEFER | 3 個 |
| License Coverage | 63.64% |
| PDQS | 85.20 |
| Formal Qualification | false |

### CNPGP Provider Registry 現況

# 267

已登錄工具

● Named：255 ● Selected：12

---

# 0

Qualified

# 0

Active

這代表 CNPGP 已經建立更完整的工具及能力治理結構，但 Registry 內的工具數量不能作為成熟程序化圖形生產能力的證明。

v0.2.2 保留 v0.2.1 的 PDQS 85.20 等驗收成果。就前回合已指出的視覺品質誤判而言，本輪 README 並未提供足以證明該美術問題已經被完整解決的新畫面證據。

**因此，不應將 v0.2.2 的版本發布或 GPCR 落地，直接等同於 Saltline 級程序化圖形能力已經完成。**

### 7.2 AES v0.11.0 可直接重用的能力

| AES 能力 | PGF／AVD 整合用途 |
|--------|--------|
| FSOC v2 | 固定完整工程成果範圍 |
| Oracle Lock | 防止自行降低美術驗收標準 |
| FSAR | 獨立上下文審查 |
| TRC | 外部工具真實准入及消費證據 |
| JIT | 按施工任務啟用研究與美術監督 |
| SBB-LI | 成熟圖形工具及配方重用選型 |
| EDL | 真實缺陷、修補及回歸 |
| RCC | 工作閉環及驗收契約 |
| Native Goal / Plan | 遊戲生產主目標 |
| Worktree / Subagent | 隔離式並行施工 |

AES 最新版已具備更適合本案的治理結構。

但 CNPGP v0.2.2 仍記錄 AES 0.9.0、Compiler 0.4.0、FDE 0.2.0；AES 最新 README 則記錄 AES 0.11.0、Compiler 0.5.0、FDE 0.4.0，以及 CKRS 產品 pin 與掛載版本的差異。

**這是實際存在的版本接合差距。**

工程上應先進行相容性遷移，不應直接修改版本字串，也不應另造一套 PGF 專屬調度器。

---

## 八、如何整合既有 PGF × AVD 重構藍圖

主人先前的《CNPGP\_PGF &amp; AVD\_重構升級\_討論》已經確立兩大核心方向：

- PGF：成熟算法、函式庫、材質、幾何及可重用配方。
- AVD：DeepSeek V4.1 Flash 獨立美術監督，按需介入技術設計與真實畫面審查。

既有方案亦要求 Saltline 技術對標、Windforge 美術重製及未見原創遊戲三層驗收。fileciteturn3file1

因此，本輪提出的 PGF-12 應作為既有 PGF 能力的技術分類及 Saltline 專項映射，不應取代先前的 60 項 PGF 能力清冊。

### 8.1 最終建議架構

Owner × Game Design Intent

AES v0.11.0 × Native Codex

唯一工程控制面

**CKRS**

圖形技術研究及證據

**PA-ASES**

SBB、AMBP、施工與驗收

### CNPGP

**PGF**

成熟圖形技術與配方

**AVD**

DeepSeek 視覺監督

**AAF-CN**

實際資產生產

**Runtime**

Three.js / Godot

Asset × Game Observatory

實際畫面、動畫、遊玩與 GPU 證據

**LOOP A**

完成當前遊戲

**LOOP B**

修補及演進 CNPGP

AES Assure × 獨立驗收 × 交付

### 8.2 必須建立的 PGF 實際工件

PGF 不應只有 Markdown Skills。

其真正的工程內容必須包含：

```text
pgf/
├── contracts/
├── providers/
├── geometry/
├── modeling/
├── materials/
├── textures/
├── decals/
├── world/
├── lighting/
├── atmosphere/
├── rendering/
├── animation/
├── optimization/
├── recipes/
├── reference-scenes/
├── observatory/
└── regression/
```

這是候選邏輯目錄，不代表現行 REPO 已存在上述路徑。

其中最有價值的部分是 `recipes/`、`providers/`、`reference-scenes/` 與 `regression/`，因為它們可以將單次遊戲製作經驗轉化為下一款遊戲能直接重用的生產能力。

---

## 九、Codex × DeepSeek V4.1 Flash 完整施工模式

### 9.1 模型與工具分工

| 角色 | 選型 | 職責 |
|--------|--------|--------|
| Native Host | Codex | 工程工具及工作環境 |
| Main / Maker | DeepSeek V4.1 Flash | 施工、整合及修補 |
| AVD-Design | DeepSeek V4.1 Flash | 技術美術設計 |
| AVD-Review | DeepSeek V4.1 Flash | 獨立視覺審查 |
| Research | CKRS | 成熟技術檢索 |
| Acquisition | PA-ASES SBB | 工具重用選型 |
| Runtime | Three.js | 實際圖形渲染 |
| Observatory | Playwright 等 | 截圖、影片、效能 |
| Acceptance | AES / Assure | 工程接受 |
| Art Baseline | Owner | 關鍵美術方向確認 |

這沿用主人已選定的 DeepSeek V4.1 Flash 路線，不新增 MiMo-Pro 為必要依賴。既有討論亦已指出，同模型的設計與審查應隔離上下文，避免施工者自評污染審查。fileciteturn3file2

模型接合有一項不能省略的證據邊界：本輪尚未核實指定 DeepSeek 模型端點、Codex Provider 相容性及原生圖片輸入能力。因此上述分工是目標架構，不是已完成的模型接合結果。

### 9.2 正確的 Agent 生產方式

不建議直接提交一個巨大 Prompt，要求 DeepSeek 一次生成完整 Saltline。

Saltline 原始實驗所報告的 Token 消耗已經說明，表面上的 One-Shot Prompt 不代表背後只有一次模型輸出或極少工程工作。

CNPGP 應透過 AES 將任務分解為可重用的生產單元。

```mermaid
flowchart TD
 A[原創遊戲 GDD] --> B[美術方向與場景規格]
 B --> C[CKRS 技術研究]
 C --> D[SBB 重用選型]
 D --> E[程序化資產配方]
 E --> F[實際資產生成]
 F --> G[資產多角度渲染]
 G --> H{AVD 獨立審查}
 H -->|拒絕| I[具體缺陷修補]
 I --> F
 H -->|接受| J[場景與光照整合]
 J --> K[實際遊玩與影片]
 K --> L{AES 品質驗收}
 L -->|缺陷| I
 L -->|通過| M[可重用配方與遊戲交付]
```

最重要的是，AI 每次生成資產後必須真正看到資產。

不能只依據程式碼成功執行、GLB 存在或 Shader 編譯成功，就認定資產已達專業美術品質。

---

## 十、程序化資產配方的工程契約

每個成熟資產配方都應該具有明確的資料結構，而不是散落在遊戲主程式中的大量幾何程式碼。

### 10.1 Asset Recipe 範例

```typescript
interface ProceduralAssetRecipe {
  id: string;
  version: string;
  semanticClass: string;

  seed: number;
  dimensions: [number, number, number];

  requiredParts: string[];

  geometryProvider: string;
  materialRecipes: string[];
  decalRecipes: string[];

  parameters: Record<string, unknown>;

  lodPolicy: string;
  collisionPolicy: string;

  provenance: string[];
  license: string;

  acceptanceProfile: string;
}
```

這項契約的價值在於：

同一個貨櫃、倉庫、吊車、工業機械或其他資產家族，可以依據不同參數、Seed、材質與 LOD 生成大量變體，而不必每次要求模型重新設計整個資產。

### 10.2 程序化 PBR 材質契約

```typescript
interface ProceduralSurface {
  albedo: [number, number, number];
  roughness: number;
  metalness: number;
  height: number;
  ambientOcclusion: number;
  tintMask: number;
}

interface MaterialRecipe {
  id: string;
  version: string;
  seed: number;

  tileSizeMeters: number;
  resolution: number;

  shaderProvider: string;
  parameters: Record<string, number>;

  outputChannels: string[];
}
```

材質生成後，透過 Three.js 標準 PBR 材質使用生成結果。

例如，程序化高度函數可以使用以下通用數學方式轉換為表面法線：

$$
\mathbf{n}=
\operatorname{normalize}
\begin{pmatrix}
-k\frac{\partial h}{\partial x}\\
-k\frac{\partial h}{\partial y}\\
1
\end{pmatrix}
$$

其中 $h$ 為程序化表面高度，$k$ 為表面強度。

這是成熟圖形學方法，不需要 CNPGP 發明新的法線生成算法。

---

## 十一、第一個 Saltline 級原創技術驗收遊戲

建議建立獨立原創 Reference Game，暫名 **Breakwater Protocol**。

其目的不是抄襲 Saltline 的名稱、角色、地圖、UI 或程式碼，而是完整複刻其程序化圖形生產能力。

[![Image](https://images.openai.com/static-rsc-4/c7_kvnHYSXOpfvLWlVQATo5Hxb7pbmsAGyE75Y2ArJmUGXS4DeWpd8t3k8ym8bA-gl--I5KVt0AHsD0qiy6Efu7n8u6rfM9fgMYNnT_Eme3sR1upQlNo-Rg7jx-Qha_MSUX8pORRIpDpzF2PZhFcH8CqT3whOnS6DJjr7BuOIZT6PujJSxlZ0KBcxH-Dt_S5?purpose=fullsize)](https://www.redbull.com/za-en/ghost-recon-breakpoint-pvp-hands-on)

[![Cyberpunk 2077: Ray tracing effects, DLSS 2.0 support, GeForce NOW access](https://images.openai.com/static-rsc-4/MhpnMig2EfNZswFgagbIiNfEiLQdZyYhrAeudl4zPiG0DB0A2fz-91nKHfriNG6JBJwy0lGVGvy7WJnVdzNogo-VdLWs3ZfrWletuj7gP0sDjfm7MPRFWFEGK1tA4FdGWhcgv_pDWnV7GEhD-o2TTtNjD4j5hjDPlSYVsssT0eI67vSrtPA0lcCITwYubzL4?purpose=fullsize)](https://en.gamegpu.com/test-gpu/test-video-cards/cyberpunk-2077-effekty-trassirovki-luchej-podderzhka-dlss-2-0-dostup-v-geforce-now)

[![LEAKED GAME ASSETS - Container Yard Environment Set](https://images.openai.com/static-rsc-4/ckiEEAakI8PDVzLKqcc4a9whKEH-UWwVmGw_16ld3Inllli9XDEnGSVTDPyrYIdnp3S8YNBncByfgxYUDEf74jJMgb1BBJ-ddlz1D2ctIVUWj985kQ_UliZmP1y8QYPLDftPUwUIdLY8oBwJ3NA0SO0vRKHzXhr1SwaQUrJFHr-otegNEJ7Ha63_JUua1m-e?purpose=fullsize)](https://leakedgameassets.com/game-assets-leak/environments/container-yard-environment-set)

[![Остров из классической Operation Flashpoint появится в Arma: Reforger - правда, после заметного роста цены](https://images.openai.com/static-rsc-4/ZwR6tXmQmzZprgoQtrvptLbFzdxl8_g-MTNoi9QX1-glymMoreEIzNs-mw1F4oXGpOnpBBDlI-GMpwhpkwlGEFQOZ5J6etHKRrMV4d5YJQ77wOhrmvtPal3ev_-LGXxOaAF2_aQYkwfpFzt-xpuGjJ0mDLQMM8bX5-suClPoRTH7VtLFoC2-_erFQe581Yp7?purpose=fullsize)](https://www.playground.ru/arma_reforger/news/ostrov_iz_klassicheskoj_operation_flashpoint_poyavitsya_v_arma_reforger_pravda_posle_zametnogo_rosta_tseny-1734591)

[![How to Access The Terminal Map in Escape From Tarkov?](https://images.openai.com/static-rsc-4/jStIQfywbmQ1a_FQbkFpplcevCT-3ynyKEeBng2tRjQIKI-z9kDxhCWQqEZvRpTsbPIXqEq3k0OceldJpHa85mPE98p4D4nEDI97w4aUfe1YjHACaoQ8uvtsMenLLuZEfVNJa9k5fnzRqlFr-FBpFKPgTe711pfbwrIDbBpVQmr6tJ_u_9kbhkn3LLT-HDXv?purpose=fullsize)](https://fandomwire.com/how-to-access-the-terminal-map-in-escape-from-tarkov/)

[![A Quiet Place: The Road Ahead review - could have been so much better | Creative Bloq](https://images.openai.com/static-rsc-4/_mA1g692c5ICzUBZKW7qCT-xkeBWP520f0q8-oVqoo-YACDCqwiq-7V9GKgylS7PYogmlIVUFHddAalhNxS2lFZN4w74cz5vfaNzeZmqjiaw_srV19GrMLg3nref8I0n96lfyEThS3Zy_DYTaIZDOlvUkbWnIQ6JAvQwzgzcaaxhG1Vo4uU-WzO1-xkzcGoY?purpose=fullsize)](https://www.creativebloq.com/entertainment/gaming/a-quiet-place-the-road-ahead-review-feels-like-a-missed-opportunity-and-oddly-relaxing)

[![Shipping Port Scene Photo on Lummi](https://images.openai.com/static-rsc-4/5-l_6DNL-E8_FyB1G0dV89Ef9hViH7ygvZ_2Ze1NlWLe4EZQCw4S1B8KQz8LOruO_XqGheA2lR-rXjIcOkcAocZYtDJukArEJWoAdmcBMQCuuipXqxAGMxWEyfnHY72fTZI0VkojJOx46Upe_glNA68NCcJ0hgg6aPkD-r1nxBYH2LluafXadOWZgkPctJoH?purpose=fullsize)](https://www.lummi.ai/photo/shipping-port-scene-5bkma)

[![Docked - Game Database - gamepressure.com](https://images.openai.com/static-rsc-4/yAbdDruskOfuMeaB92UsOLgdFWmc35oSqdaqHqrXLoUYwegxREymjYlQOfNOOWO2SPyCmcnUHsTMNXezrTcZJGNUmnK_4UH2Wzyl5__yq75oUeO6cWjzdwlVfw-ao0v_agxuRy_ylROczkJDPQn511dM1ntcHGJ5931mQKYG3IN4_fw_noWER-aMkbP55c1n?purpose=fullsize)](https://www.gamepressure.com/games/docked/z36eec)

[![America's Army: Proving Grounds: Release Date, Platforms and Game Details - Ensigame](https://images.openai.com/static-rsc-4/l8Cf5ni4fnVvDDkm6OAKHvXnJ63tHJXpeHw_MxjVVffx4b3nN9xFEme3qbpNwd3MhG8zVL7j3SBcgz9G-EeGKh63IcTVfWZRssFuyT-MRnpdJiXOB5_-tMQ1a8D7_5ZaY290XKXiH0YFIWGApY4BsQG88rE44aSZI9PA5NmfeO1xO7qmQFn88wGskBjGGs_Z?purpose=fullsize)](https://ensigame.com/games/americas-army-proving-grounds)

[![Game and VPS Hosting | Tropical Hosting](https://images.openai.com/static-rsc-4/jt04WGZYZqSNG33C_UjP6VdEv7EdQxNvShZLQ5GczVVB21vMsRdZ1vEUtjSjdoI7TQZNwhHm2oXutdE1PnwOe-LJ3SxouHDCTBnzgszNR-6a_czhFlW3O6oeItyXhjx43u9ntz9Lt1Y845CPUaliYFvE-PDRIfJtSmBdNSkmwnjkjGQfy9WvTSfNB3Zne7yU?purpose=fullsize)](https://www.tropicalhosting.net/)

[![3D model Container Yard Environment Set VR / AR / low-poly | CGTrader](https://images.openai.com/static-rsc-4/unPv9aLZ7RkdHiNbVjBmuz1rJWaLk8nSY32m8oj3dRb2Lz1dCPOcEhV_ecPlCwxa5CPHwno2w0zGys_NvDym-p3d_J8b7urT3fyyVvAPfAFoR5PqFAv6U2-AUbsqWZIRCRjMYnh3dkLtRdbG4mm-gLV0qROnE8tnUw5SJSEnwL6tTHIKFNtWNtzqW4_SIXzn?purpose=fullsize)](https://www.cgtrader.com/3d-models/exterior/industrial-exterior/container-yard-environment-set)

[![Final Fantasy VII Rebirth screenshots detail world locations, exploration, chocobo ranches/stops, item transmuter, limit breaks, and more minigames | RPG Site](https://images.openai.com/static-rsc-4/ok-lv59V37dxC8ixVcMp9hwTvpbj2msDErpstkCLzuGlxmqLbox8r2tIS3Mz8DIuUd8RymqQxZCwW_CSZny1PzGIQWhElAaipyAvcyHOCB5XwaQNcV7RRx2eAiTvhmtoillfB3iY2JglWPVDz7dt3ETKBfF2MISiWwMHGM3k-_nHPgNjWvjWSRhMcU1uGnw0?purpose=fullsize)](https://www.rpgsite.net/news/14906-final-fantasy-vii-rebirth-screenshots-detail-world-locations-exploration-chocobo-ranchesstops-item-transmuter-limit-breaks-and-more-minigames)

[![Singularity (2010) — дата выхода, картинки и обои, отзывы и рецензии об игре](https://images.openai.com/static-rsc-4/xRPaXTRvUu-kRtuYBy-Qpze82SSbOjGV4GwU00c2IoF0evA4CepVPBb_elJ5k_zAkiIyQhCQLnMwHIz3DGEqlRSqqdlAEvVDivvvL4lPobzn0S7xngi6csO68gFkJBOOSxeNSlsfqxZwo-qvlRvtfAktv8qzU5gawK2HZTyNK_3HcSVhwSJf0I21ePJ0wg_0?purpose=fullsize)](https://kritikanstvo.ru/games/singularity/)

[![Docked Screenshots · SteamDB](https://images.openai.com/static-rsc-4/b7C1LQufLFEFwiZYVlkB6l19S9wzJzqYdQ3tfRg7Rt5PWQ5hwgS8iICh34DuBRg7e_mmfUjNs2PrExwANlsSSTWO89W6XRFt1NAqkzlQEpxB8Sw8KYmjj58g48i-2xUYX2pzOdOfD1pSYOZjyb3wQPrJoU5xThs91srZrbtaFpSvk6bSV04bh723YWm79quX?purpose=fullsize)](https://steamdb.info/app/2487300/screenshots/)

[![Why Roblox Developers Are Turning to Curated Asset Marketplaces in 2025 | Medium](https://images.openai.com/static-rsc-4/bnphUfsJol-FnbfeQOIB1smU9kPvhbsQo-hH4emypPnvGeL90rD9QtrjryRHWNX70PEHpvGsfZFcSS-cMOjM9ZL5AMENBlPua6rOxEsYpkHgoywQZy40SdmTROjONaHU2_-4hQRpSTnQz8tSTwGCM_o6XIasxhCW8etfzQtJ4hL_11stO33fR0dNmZM-EzeL?purpose=fullsize)](https://medium.com/%40kingdomswayofficial/why-high-quality-roblox-maps-are-becoming-essential-in-2025-244258635458)

候選美術方向參考，非已生成或已完成的 CNPGP 遊戲。

### 11.1 建議遊戲規格

| 項目 | 工程目標 |
|--------|--------|
| 類型 | 第一人稱 3D 工業港口探索動作遊戲 |
| Runtime | Three.js |
| 場景 | 原創海岸工業區 |
| 美術 | 風格化寫實、潮濕環境 |
| 遊戲長度 | 10-20 分鐘完整旅程 |
| 主要區域 | 3 個 |
| 資產來源 | 程式碼及程序化配方 |
| 外部美術檔案 | 專項驗收中不使用 |
| 模型生成 | Runtime 程序化 Mesh |
| 貼圖生成 | GPU Shader／Canvas |
| 音效 | DSP 程序化合成 |
| 交付 | 可離線運行的 Web Game |

### 11.2 第一版候選生產規模

以上是建議的工程範圍，不是品質保證。資產數量不能替代具象辨識度、材質品質或整體畫面驗收。

### 11.3 為何第一個技術驗收應採用工業場景？

因為工業環境特別適合以成熟程序化圖形技術生產：

| 資產特性 | Code-Only 適配度 |
|--------|--------|
| 規律建築 | 很高 |
| 貨櫃與工業設備 | 很高 |
| 機械角色 | 很高 |
| 管線及結構件 | 很高 |
| 金屬、混凝土材質 | 很高 |
| 水面、天空、雨霧 | 高 |
| 複雜自然植被 | 中等 |
| 寫實人類臉部 | 低 |
| 高品質手繪人物 | 低 |

這是基於資產結構及生產複雜度的工程判斷，而非實測評分。

Saltline 的題材選擇本身就非常符合 Code-Only 圖形生產的優勢。

因此第一個 PGF 專項驗收不應選擇具有大量寫實人類臉部、複雜服裝或高度手繪藝術資產的遊戲。

---

## 十二、工程執行工作包

| WP | 工程任務 | 實際交付 |
|--------|--------|--------|
| WP00 | AES／CNPGP 版本相容遷移 | 相容性證據及工具鎖 |
| WP01 | Saltline 技術拆解 | 技術與函數索引 |
| WP02 | CKRS × SBB 外部技術選型 | 重用及排除決策 |
| WP03 | Three.js Profile 建立 | 可運行 Runtime |
| WP04 | 幾何技術基礎 | 可重用形狀函式庫 |
| WP05 | 具象模型配方 | 工業資產家族 |
| WP06 | PBR 材質生成 | 材質函式庫 |
| WP07 | GPU 貼圖烘焙 | 程序化 Texture Factory |
| WP08 | 貼花及 Atlas | 標誌與環境細節 |
| WP09 | 程序化場景 | 模組化世界生成 |
| WP10 | 光照及陰影 | 完整光照 Profile |
| WP11 | 天空、霧氣、水面 | 環境渲染 |
| WP12 | 後處理 | HDR Render Pipeline |
| WP13 | 動畫及 VFX | 可重用動態效果 |
| WP14 | 效能最佳化 | LOD、Batching、Cache |
| WP15 | AVD 美術監督 | 獨立視覺審查 |
| WP16 | Asset Observatory | 多角度資產證據 |
| WP17 | Game Observatory | 真實遊玩及效能證據 |
| WP18 | 完整遊戲整合 | 原創可玩遊戲 |
| WP19 | 獨立驗收與回歸 | Saltline 技術對標報告 |
| WP20 | 經驗與配方沉澱 | PGF 可重用能力 |
| WP21 | Windforge 重製 | 既有美術失敗回歸 |
| WP22 | 未見原創遊戲 | 跨題材泛化驗收 |

### 12.1 工作包依賴關係

工程階段與主要施工順序（非工期估算）

實際施工應由 AES 依工作依賴及證據動態調整 DAG，而不是強制所有任務線性執行。

---

## 十三、如何避免再次發生 Windforge 的 0 分美術問題

這是整套工程最重要的驗收設計。

原有問題並不是缺少截圖或缺少測試，而是部分驗收條件使用的代理指標，無法代表真正的美術品質。

### 13.1 禁止將以下指標作為專業美術完成證明

| 錯誤驗收方式 | 原因 |
|--------|--------|
| Shader 編譯成功 | 不代表材質美觀 |
| 模型生成成功 | 不代表物件具象 |
| 截圖存在 | 不代表畫面品質 |
| 顏色數量足夠 | 不代表構圖良好 |
| 三角形數量足夠 | 不代表模型精緻 |
| Golden Image 存在 | 不代表基線正確 |
| AI 自評高分 | 不代表獨立品質 |
| 遊戲可以運行 | 不代表專業完成度 |
| 外部工具已登錄 | 不代表實際消費 |
| PDQS 總分高 | 不能抵銷致命視覺缺陷 |

### 13.2 AVD 必須採用盲辨識優先

例如生成一個貨櫃後，AVD-Review 首先收到的是實際渲染畫面，而不是：

> 這是一個專業製作的高品質貨櫃，請評估是否符合要求。

AVD 應先獨立回答畫面中物件的身份、用途、材質、構造及可見缺陷，再與資產契約比對。

這樣才能防止模型因已知物件名稱而錯誤認定其具有足夠辨識度。

### 13.3 建議的視覺品質評估權重

### Saltline 專項美術驗收權重

這是本輪提出的候選專項權重，不應直接覆蓋現有 PDQS 及其正式 Hard Gates。

### 13.4 必須設定不可被總分抵銷的 Hard Gates

| Gate | 強制要求 |
|--------|--------|
| PG-HG01 | 主要物件具有明確辨識度 |
| PG-HG02 | 不存在代替正式資產的 Placeholder |
| PG-HG03 | 材質與物件身份相符 |
| PG-HG04 | 真實遊玩視角具有完整場景美術 |
| PG-HG05 | 無重大光照、反射或幾何瑕疵 |
| PG-HG06 | UI 不嚴重遮蔽遊戲畫面 |
| PG-HG07 | 動態畫面無重大閃爍或破損 |
| PG-HG08 | 所有程序化資產具備來源及配方 |
| PG-HG09 | 獨立 AVD 審查存在實際畫面證據 |
| PG-HG10 | 完整遊戲旅程與效能門檻通過 |

這些 Gate 必須對應真實畫面及可執行驗證，而不是僅檢查報告欄位是否存在。

---

## 十四、如何客觀驗收已達 Saltline 級程序化圖形能力

不應使用單一 AI 評分，宣稱已達到 Saltline 的 90% 或 100%。

建議建立三層驗收體系。

[![LambdaGeneration (@LambdaGen) on X](https://images.openai.com/static-rsc-4/-scy3PDRBas5UBHxIS8yajhzU57nIsGKC0avnabtHO0HyMcrv1Hkaanmf5Xd8jBbqSzyM3y3-Jw_L3UMFDmx-Fw2M6pFy-70XfEY9i3LT8MAqNSwED6yXHrcFhmVoNfiDoa9OeZPxq0OpTcs-4nTpHqQGGjEGt1pnuWRGbJ84x5Ll2cJ-sb-S9LuKiRjWGt5?purpose=fullsize)](https://x.com/LambdaGen/status/2072316720648233354)

**第一層：Saltline 技術對標**

驗證純程式碼幾何、PBR、場景、光照、環境及動畫生產能力。

交付 Breakwater Protocol 原創遊戲。

---

[![¿Imaginas cruzar el desierto a lomos de un cangrejo armado hasta las pinzas? Esto es justo lo que propone DuneCrawl, que acaba de aterrizar en Steam - PC - 3DJuegos](https://images.openai.com/static-rsc-4/MkF1TCjL4rR0TIyPB7eDKODvPyGlcinEO1LTl3Elf5uOcDgG96LiLngVV0ojuKic0TnJAyW1fYiVYXaEKWghZihq-PhGXMN5lsMTAsCl9JPH9FWpnydzbrSsd6OyGyTZR6BSUdGTF8xA-wTO4RhJ0e2RIo_1qF2bckcvfP23rgcq7e4F5UFbniQJdCwd6YHk?purpose=fullsize)](https://www.3djuegos.com/pc/noticias/imaginas-cruzar-desierto-a-lomos-cangrejo-armado-pinzas-esto-justo-que-propone-dunecrawl-que-acaba-aterrizar-steam)

**第二層：Windforge 美術重製**

驗證 PGF 能否修復 CNPGP 已發生的具象美術及視覺品質缺陷。

不以更換遊戲逃避原始失敗。

---

[![32bit Isometric Game Art Midjourney Prompt | PromptBase](https://images.openai.com/static-rsc-4/LuRFXjj-fBtXatW8Rc9mmz6Zxh1SY2hVRAdqZz_ggh83V_okN5ybngvFx1tzzdGwq4JxkGhV02j9R7jYZ-nhQ6Cbj9T8damYplioUxqEZx09SjT7fAMzzvEAelPeT9iihUjgDdSkJR6cJUmfyT6LhQYxfQhWscQgc60-W0UTJa3dBgz02XAxySiRJWmSXF4h?purpose=fullsize)](https://promptbase.com/prompt/32bit-isometric-game-art)

**第三層：未見原創遊戲**

驗證技術基礎能否遷移至不同題材、視角及美術方向。

防止 PGF 退化為港口遊戲專用模板。

這三層驗收延續既有 PGF／AVD 藍圖的核心要求，而不是新增另一套彼此競爭的驗收權威。

### 14.1 Saltline 專項客觀工程指標

| 領域 | 候選驗收目標 |
|--------|--------|
| 外部模型依賴 | 0 |
| 外部圖片貼圖依賴 | 0 |
| 資產配方可追溯率 | 100% |
| 同 Seed 幾何重建 | 一致 |
| PBR 材質通道 | 完整 |
| 主要物件盲辨識 | 全部符合語義要求 |
| Runtime | 真實瀏覽器運行 |
| 解析度 | 1920×1080 目標 |
| 目標幀率 | 60 FPS |
| 畫質等級 | 至少 4 級 |
| 遊戲旅程 | 完整開始、進行、完成及重玩 |
| 視覺 Hard Gates | 全部通過 |
| 原始失敗回歸 | 不得重新出現 |

效能門檻必須綁定實際 GPU、瀏覽器、畫質設定及測量方法。不能在未指定硬體的情況下承諾 60 FPS。

---

## 十五、如何讓 DeepSeek Flash 逐步取得成熟圖形生產能力

這個問題的核心不是讓 DeepSeek 模仿 Claude 的推理方式，而是降低每次遊戲生產所需的即興技術發明。

### 傳統 AI 一次性生成模式

Prompt → LLM

從零研究、設計、編寫全部圖形程式

單次遊戲成果

### CNPGP 成熟程序化生產模式

Prompt → DeepSeek × AES

成熟函式庫

已驗收配方

CKRS 技術研究

組合、參數化、設計差異及新增能力

真實渲染 → AVD → 修補

完整遊戲＋可重用新技術配方

成熟圖形能力逐步沉澱至程式庫之後，模型的主要工作會從「發明如何生成一個物件」，轉變為「選擇正確配方、設定參數、進行美術設計及整合」。

這正是低成本 Coding Model 配合成熟工程 Harness 最值得發展的方向。

但目前沒有同條件實驗證明 DeepSeek V4.1 Flash 能以更低成本達到 Fable 5.2 的 Saltline 品質，因此本輪不虛構節省成本百分比或成功率。

---

## 十六、最終技術選型裁決

| 技術方案 | 裁決 |
|--------|--------|
| Three.js 作為 Saltline 專項 Runtime | **GO** |
| Three.js r180 作為原始技術對標基線 | **GO** |
| 全面改用 WebGPU | 暫緩 |
| 全面重寫渲染引擎 | **NO-GO** |
| 重用成熟 GLSL 函式庫 | **GO** |
| 建立 GPU 程序化貼圖生產能力 | **GO，P0** |
| 建立 Semantic Asset Recipes | **GO，P0** |
| 建立程序化 PBR 材質庫 | **GO，P0** |
| 建立程序化世界模組 | **GO，P0** |
| Mirage Engine 選擇性重用 | **GO** |
| GeoMeshy 離線 Provider | **GO，P1** |
| Material Maker 材質配方研究 | **GO，P1** |
| Saltline Field Archive 技術研究 | **GO，P0** |
| 直接複製 Saltline 全部原始程式 | 不採納 |
| DeepSeek V4.1 Flash AVD | 採納指定模型 |
| MiMo-Pro 必要依賴 | 不採納 |
| 自建第二套 Agent Framework | **NO-GO** |
| AES v0.11.0 相容性遷移 | **GO，P0** |
| 以 PDQS 85.20 作為現有美術完成證明 | **NO-GO** |
| Saltline＋Windforge＋未見遊戲三層驗收 | **GO** |

---

## 十七、CKRS 研究證據及本輪限制

為維持研究結論的客觀性，必須明確揭露本輪實際完成與尚未完成的部分。

| 研究項目 | 狀態 |
|--------|--------|
| CKRS 0.6.0 Research Skill | 已掛載讀取並採用 |
| CKRS 完整 CLI Runtime | 未執行 |
| 2026-11-01 後網路檢索 | 已執行 |
| Saltline 近期技術拆解 | 已取得 |
| Saltline 第三方程式碼圖鑑 | 已取得專案資料 |
| CNPGP 最新 README | 已直接讀取 |
| AES 最新 README | 已直接讀取 |
| 專案 PGF／AVD 資料比對 | 已執行 |
| 全部 Saltline 原始函數逐一審計 | 未完成 |
| 全部工具版本及授權資格化 | 未完成 |
| 近期影片及 arXiv 專項全面查證 | 未完成 |
| 近兩個月工具熱度統計 | 未完成 |
| DeepSeek 實際模型接合及遊戲生成 | 未執行 |
| CKRS 正式 Evidence Verify／Manifest | 未執行 |

**CKRS 本輪研究狀態：LIMITED。**

已實際使用 CKRS Research Skill 及可用的檔案、網路、GitHub 工具進行研究，但目前環境沒有完成 CKRS CLI 的完整動態 DAG、證據驗證及 Manifest 工作流，因此不能宣稱 CKRS 全工具鏈正式執行成功。

本輪自行提出的 PGF-12 分類、23 個工作包、原創驗收遊戲名稱、資產規模、專項美術權重及 Hard Gates，均屬候選工程決策，尚未修改 CNPGP 或 AES REPO，也未升格為正式 AMBP。

---

# 十八、最終綜合鑑定

主人，本輪研究最重要的成果，是找到了比單純研究 AI 遊戲製作更直接的技術路線。

《Saltline》的核心不是某個神奇 Shader，也不是 Claude 獨有的圖形生成算法。

而是：

**成熟程序化幾何 × 具象模型配方 × 程序化 PBR × GPU 貼圖烘焙 × 世界構圖 × 專業即時渲染 × 動態視覺 × 完整遊戲整合。**

CNPGP 應將這些能力真正轉化為可執行、可重用、可累積、可獨立驗收的 PGF 技術基礎。

## CNPGP 最終目標架構

---

PGF - Procedural Graphics Foundation

成熟程序化圖形技術、算法、函數及資產配方

AVD - 獨立美術監督

DeepSeek V4.1 Flash 技術美術及真實視覺審查

AES × CKRS × PA-ASES

成熟技術研究、重用、施工、驗收及工程治理

Native Codex × 雙 LOOP

自主完成遊戲並持續累積可重用生產能力

---

### 專業 Code-Native 遊戲生產體系

**最終裁決：應將 Saltline 級程序化圖形能力列為 CNPGP 下一階段的 P0 核心工程目標。**

先以 Three.js 建立一套真正成熟的程序化圖形 Reference Profile，完整掌握工業場景、具象模型、PBR 材質、光照、大氣及後處理技術，再將可重用部分沉澱至 PGF，並透過 Windforge 重製及未見原創遊戲驗證泛用性。

不需要重寫 CNPGP，不需要重寫 AES，也不需要重新發明現代電腦圖形學。

真正需要重構的是 **CNPGP 的圖形生產深度、成熟技術重用方式，以及對實際遊戲美術品質的驗收能力。**

## Prompt:
2026/12/22 下午10:12:34

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
你必須針對「**如何讓AI AGENT能夠客觀驗收自己的交付物，是否已達 Saltline 級程序化圖形能力和品質**  」這一點，有相關的AI遊戲製作技術、研究、工具、複刻方式、相關素材、相關工具，進行「研究分析 + 交叉比對 + 鑑定評估」，並且最後提出，CODEX+DEEPSEEK V4.1 FLASH模型，完整複刻出《\*\*Saltline\*\*  》這種「\*\*程序化圖形技術\*\*」的遊戲之後，該如何**使其能夠客觀驗收自己的交付物，是否已達 Saltline 級程序化圖形能力和品質，並進行「真正有效提升交付圖形品質，直到符合用戶美術視覺要求&目標」的自迭代LOOP**?

最終你必須提出完整研究報告和可行的方案。
"

\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索「AI**客觀驗收**程序化圖形交付品質」相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、要求、目標」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的「AI**客觀驗收**程序化圖形交付品質」工程評估 / 鑑定 / 規劃。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/22 下午10:12:37 · gpt-6-2

> **讀取 CNPGP 與 AES 專案說明文件**
>
> 
>
> **讀取 CNPGP 專案說明文件**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨12⁩ 個網站⁩**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨20⁩ 個網站⁩**
>
> 
>
> **已尋找 ckrs.py 檔案位置**
>
> 
>
> **尋找 ckrs.py 檔案位置**
>
>
> **已執行工作**
>
> 
>
> 處理時間為 1m

# CNPGP × AES｜Saltline 級程序化圖形客觀驗收與自主品質進化 LOOP 研究報告

**研究核心：CODEX × DEEPSEEK V4.1 FLASH × PGF × AVD × AES × CKRS**

本輪研究延續前回合 Saltline 級 Code-Native 遊戲製作技術、PGF 程序化圖形基礎、AVD 美術視覺監督，以及 CNPGP × AES 全域升級的規劃，將研究重心從「AI 如何產生專業遊戲畫面」，推進至「AI 如何證明自己產生的遊戲畫面已經達到專業品質，並且自主修正尚未達標的部分」。

這兩者是不同的工程問題。能夠產生複雜幾何、PBR 材質、程序化紋理、光影與後處理效果，不等於最終畫面具有專業美術品質；同樣地，通過程式測試、Shader 編譯、效能測試，也不代表遊戲畫面已符合用戶的美術要求。

## 一、核心工程裁決

**CNPGP 應建立一套以真實遊戲渲染結果為證據、以用戶美術目標為固定驗收基準、以多維度獨立評估為裁決依據、以可歸因的程式碼修正為改善手段的閉環系統。**

不能單純依賴 DEEPSEEK V4.1 FLASH 看完截圖後給出分數，再由 CODEX 按照評語修改程式碼，反覆執行直到模型自認滿意。

這種簡單的 VLM-as-a-Judge LOOP 存在五個根本問題：

- 評分模型缺乏固定且經過校準的美術品質尺度。
- 生成者與驗收者容易共享相同的錯誤認知。
- 模型能夠提高評分，卻不一定真正提高畫面品質。
- 單張精選截圖無法代表完整遊戲的動態視覺品質。
- 不具備缺陷定位與因果驗證的修改，容易造成反覆震盪及品質退化。

因此，本報告的核心方案不是增加一個美術評分 Agent，而是建立一套完整的 **Visual Quality Engineering（視覺品質工程）** 體系。

其最重要的設計原則是：

> 讓 AI 自主執行驗收，但不讓負責製作的 AI 自行決定驗收標準、自行挑選有利證據，或自行宣布驗收通過。

這才是自主驗收與自我評價之間的本質差異。

## 二、最新外部研究與交叉比對

本輪將證據區分為兩類：

- **近期研究證據**：2026 年 11 月 1 日至 12 月 22 日發布或更新的研究。
- **成熟工程基礎**：已具備實際工程用途的視覺比較、圖形除錯、影像品質評估與自動化測試技術，不因發布日期較早而排除。

### 2.1 近期重要研究

**AAAWorld - How Far Are We From Generating AAA Games With a Single Prompt?**

2026-12-01｜遊戲生成品質評估研究

以 1,001 款商業遊戲為參照，採用實際遊玩後評估的方式，將視覺品質、可玩性、穩定性及互動回饋分開衡量。

其 Reference Attainment（RA）概念尤其適合 CNPGP：衡量生成作品相對於目標參照作品的品質達成程度，而不是讓模型自行定義滿分。\[[AAAWorld: How Far Are We From Generating AAA Games With a Single Prompt?](https://www.aimodels.fyi/papers/arxiv/aaaworld-how-far-are-we-generating-aaa?utm_source=chatgpt.com); [AAAWorld: How Far Are We From Generating AAA Games With a Single Prompt?](https://rt.cindy.cat/index.php?q=aHR0cHM6Ly9hcnhpdi5vcmcvaHRtbC8yNjExLjM4ODAwdjEjQTMuRjEw&utm_source=chatgpt.com)\]
[arxiv.org](https://arxiv.org/abs/2611.38800?utm_source=chatgpt.com)

---

**GameReplica - Black-Box Visual Game Replication**

2026-11-16｜arXiv v2

涵蓋 25 款遊戲、125 個複刻任務，讓 Agent 透過操作與截圖觀察目標遊戲，並分別評估規則、實作一致性與視覺保真度。

研究證明視覺相似與真正的遊戲實作能力不能混為一談。這正是 CNPGP 複刻 Saltline 時必須分離圖形能力與畫面品質驗收的原因。\[[GameReplica: A Benchmark for Black-Box Visual Game Replication by Vision-Language Agents](https://borowiecki.dev/pdf/2609.22308?utm_source=chatgpt.com#page=1); [GameReplica: A Benchmark for Black-Box Visual Game Replication by Vision-Language Agents](https://borowiecki.dev/abs/2609.22308?utm_source=chatgpt.com)\]
[arxiv.org](https://arxiv.org/abs/2609.22308?utm_source=chatgpt.com)

---

**GameDevBench**

2026 年 ICML 研究｜12 月研究者網站更新

333 個 Godot 遊戲開發任務，涵蓋 2D、3D 圖形與動畫、UI、遊戲邏輯。

研究顯示，提供實際圖像與影片回饋能提升 Agent 的開發成果，但圖形相關任務仍是明顯的能力瓶頸。\[[GameDevBench: Evaluating Agentic Capabilities Through Game Development](https://proceedings.mlr.press/v306/chi26a.html?utm_source=chatgpt.com); [GameDevBench](https://waynechi.com/gamedevbench/?utm_source=chatgpt.com)\]
[github.com](https://github.com/waynchi/gamedevbench?utm_source=chatgpt.com) · [proceedings.mlr.press](https://proceedings.mlr.press/v306/chi26a.html?utm_source=chatgpt.com)

---

**Saltline 程序化圖形技術逆向分析**

2026-11-11｜Meow Solo 技術專欄

直接分析 Saltline 的 JavaScript 遊戲程式、程序化幾何、GPU 材質烘焙、光影、天候、特效與效能架構。

適合用來建立 CNPGP 的圖形技術能力清單，以及對應的驗收場景。\[[How Saltline, a Three.js FPS, generates every asset in code](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)\]
[meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)

### 2.2 GameDevBench 對自主 LOOP 的實證價值

### 提供實際視覺回饋前後的任務成功率

GameDevBench｜GPT-5.4 實驗結果

原始方式

**41.1%**

視覺回饋

**52.0%**

---

絕對提升

# \+10.9 pp

相對提升

# 26.5%

來源：ICML 2026 GameDevBench。此結果不是 CODEX × DeepSeek 的實測成績。\[[GameDevBench: Evaluating Agentic Capabilities Through Game Development](https://proceedings.mlr.press/v306/chi26a.html?utm_source=chatgpt.com)\]

這項研究支持將真實遊戲截圖及影片納入 AI 修正迴路，而不是只讓 AI 閱讀程式碼與測試日誌。

但也必須注意，視覺回饋改善開發成功率，不等於視覺回饋本身已經具備客觀驗收能力。

### 2.3 AI 美術評分本身的重大限制

2026 年 5 月的 Visual Aesthetic Benchmark（VAB）研究，直接探討多模態模型能否可靠判斷美感。這篇研究雖早於指定近期區間，但對本輪工程決策非常重要。

### 跨候選順序正確辨識最佳與最差圖像

最佳 AI 系統

**26.5%**

人類專家

**68.9%**

VAB 特定美術比較任務結果，非遊戲畫面專屬測試。\[[Visual Aesthetic Benchmark: Can Frontier Models Judge Beauty?](https://arxiv.org/abs/2605.12684?utm_source=chatgpt.com)\]

研究亦發現，直接比較候選圖像比先對每張圖像單獨給分、再依分數排名，更能取得一致的專家判斷。

**工程裁決：CNPGP 不應以單圖百分制美術評分作為最終驗收 Oracle。應以參照圖像、盲測成對比較、明確缺陷辨識、固定驗收規則及校準資料集組成複合 Oracle。**

### 2.4 近期研究對 Reward Model 的警告

2026 年 11 月 12 日，Stanford University 研究者發表《Rethinking Visual Reasoning in Text-to-Image Reward Modeling》。

研究指出，影像偏好評分模型即使使用強大的視覺語言模型作為基礎，也會在屬性辨識、物體關係及數量判斷等視覺推理任務出現缺陷；偏好訓練甚至會削弱部分視覺推理能力。\[[Rethinking Visual Reasoning in Text-to-Image Reward Modeling](https://arxiv.cnoctave.top/pdf/2611.17585?utm_source=chatgpt.com#page=1)\]

另外，2026 年 10 月的 EditJudgeBias 研究發現，與實際影像修改品質無關的提示，能夠影響多模態評審的判斷；交換候選圖像順序，甚至會使部分模型高達 60.9% 的成對判斷發生反轉。\[[Do MLLM Judges Judge the Edit? Auditing Bias in Image Editing Evaluation with Verified Quality Preservation](https://arxiv.org/abs/2610.01670?utm_source=chatgpt.com)\]

這些研究共同支持以下工程要求：

| 技術方案 | 鑑定 |
|--------|--------|
| AI 自行生成、自行打分、自行宣布 PASS | 淘汰 |
| 多個相同模型給分後取平均 | 不足以構成客觀驗收 |
| 單一美術 Reward Model | 僅作候選篩選 |
| 參照圖像相似度 | 適合限定場景，不等於美術品質 |
| 獨立上下文盲測比較 | 採用 |
| 真實遊戲影片與操作旅程 | 採用 |
| 固定 Oracle＋缺陷注入＋回歸測試 | 強制採用 |
| 用戶偏好錨點＋封存驗收資料 | 強制採用 |

---

## 三、CNPGP × AES 現行實作鑑定

本輪重新透過 GitHub 工具讀取兩個 REPO 的現行 README，而非僅沿用前回合的版本資訊。

### 3.1 CNPGP 現況

[github.com](https://github.com/shw097-team/CNPGP?utm_source=chatgpt.com)

## CNPGP v0.2.2

AMBP 2026.12.22-r7

PDQS 保守加權

# 85.20

Hard Gates

# 15/15

真實 QA 命令紀錄

# 75

GPCR 能力項目

# 23

---

以上為 REPO 自身報告的本地工程驗證結果，並非本輪獨立重跑結果。

CNPGP 已具有相當重要的基礎：

- AAF-CN 程序化資產生產。
- Observatory QA 真實渲染與遊戲旅程觀測。
- Multi-Oracle 與 PDQS 品質驗收。
- LOOP B 受管演化與 LKG 回滾。
- GPCR 能力註冊與 SBB 外部工具選型。
- Windforge 3D 原創遊戲及 Frost Lantern 封存 holdout。

但現行 README 也明確揭露：

| 已知問題 | 對本輪目標的影響 |
|--------|--------|
| R-A1：33 個 U-T 缺少對應 raw evidence | 無法證明所有宣稱能力實際執行 |
| R-A2：需求映射高度模板化 | 無法保證美術需求逐項被驗收 |
| 52/83 acceptance oracle 文字不一致 | Oracle 漂移風險 |
| R-A3：64/83 為歷史驗收 | 現行品質證據覆蓋不足 |
| 267 providers 中 0 Qualified、0 Active | 外部工具能力不能直接視為已具備 |
| 授權覆蓋率 63.64% | 工具及資產來源治理尚有缺口 |
| 每個美術 profile 24 frames | 不足以代表完整遊戲視覺旅程 |

**鑑定結果：現行 PDQS 85.20 與 15/15 HG PASS，不能直接解讀為 CNPGP 已達 Saltline 級美術視覺品質。**

現有驗收架構應保留，但必須擴充真正面向程序化圖形品質的專用 Oracle。

### 3.2 AES 現況

[github.com](https://github.com/shw097-team/AES?utm_source=chatgpt.com)

現行 AES 已升級至 **v0.11.0／AMBP 2026.12.22-r12**。

| AES 現有能力 | 對視覺品質 LOOP 的用途 |
|--------|--------|
| FSOC v2 | 保證全部承諾的美術需求不被遺漏 |
| Oracle Lock | 防止 Agent 自行降低美術驗收門檻 |
| FSAR | 獨立上下文全量審查 |
| EDL | 缺陷紅燈→修補→相同 Oracle 綠燈 |
| RCC | 每項美術缺陷的工程閉合 |
| TRC | 外部工具真實安裝、執行與消費證據 |
| SBB-LI | 成熟圖形與驗收工具的選型 |
| JIT | 依缺陷種類啟動研究、RCA、修補能力 |
| Native worktree | 隔離候選圖形修正方案 |
| Mission Gate | 防止未達標交付物被宣布完成 |

AES r12 已具備相同 Oracle 前後比較、驗收綁定及可信 Runner 等機制，與本輪研究目標高度契合。

**工程裁決：不應為 CNPGP 新造一套獨立的美術 Agent 編排器、LOOP Scheduler 或驗收控制面。**

應由 CNPGP 提供領域專用的圖形品質驗收能力，由 AES 現有控制面負責工程執行、閉合、審查及最終驗收。

### 3.3 必須優先處理的版本差異

| 元件 | CNPGP 現行綁定 | AES 現行基線 |
|--------|--------|--------|
| AES | 0.9.0 | 0.11.0 |
| Blueprint Compiler | 0.4.0 | 0.5.0 |
| FDE Stack | 0.2.0 | 0.4.0 |
| CKRS | 0.6.0 | 掛載 0.7.0／產品 pin 0.6.0 |

版本遷移與契約相容性應列為 P0 工程工作。尤其 AES 本身的 CKRS 掛載版本與產品 pin 存在差異，必須透過實際契約與工具鏈證據解決，不能只修改版本字串。

---

## 四、建議建立 VQEL 視覺品質工程能力層

建議命名：

**VQEL - Visual Quality Engineering Loop（視覺品質工程閉環）**

此名稱是本輪提出的候選工程能力名稱，不是目前 REPO 已存在的正式模組，也不是新的獨立外掛。

**Owner／用戶美術要求**

美術方向、品質參照、偏好、禁止事項

**PA-ASES × Oracle Lock**

固定美術契約、驗收標準、測試場景

**AVD Design**

DeepSeek V4.1 Flash

美術設計與改善方案

**PGF Production**

CODEX

程序化圖形程式實作

**真實遊戲 Runtime**

資產展示、場景渲染、完整遊戲旅程

#### VQEL Multi-Oracle

**AES × FSAR × Mission Gate**

證據審查、驗收裁決

**PASS**

保留 LKG／交付

**FAIL**

RCA→修正→重驗

VQEL 的真正價值，是將目前 AVD、PGF、Observatory、PDQS、AES 各自具備的能力，組成一個具有固定目標、可量測改善、可回滾且不能自我放水的品質工程閉環。

## 五、如何客觀定義「Saltline 級程序化圖形品質」

這是整個工程最重要的部分。

Saltline 級不能只定義為「畫面看起來很像 Saltline」，而應拆分為三種獨立的品質達成目標。

[![High Cube Pallet Wide 45ft 3D Model - TurboSquid 2144491](https://images.openai.com/static-rsc-4/ijU14IRsNAz3PijkWeFZ-nFG3Td4LTWBo1f3zSwI0lUwWJdRvkrbK8wLdcn3Iwb7KcM55H4PnPjy3cqQu8tuFcSY5ZaDac22m_rgcNrDbvU8bY4Qpxa3TIWiEBjHbib8eKl7CzsO_vqGVZonrEvchv00xQwBFm4HDeKwq_I_-BVqK2RMzD7O-aC3oRZhI0B2?purpose=fullsize)](https://www.turbosquid.com/3d-models/high-cube-pallet-wide-45ft-3d-model-2144491)

**技術能力等級**

能以程式碼產生同等複雜度及完整度的圖形。

[![Docked - Game Database - gamepressure.com](https://images.openai.com/static-rsc-4/yAbdDruskOfuMeaB92UsOLgdFWmc35oSqdaqHqrXLoUYwegxREymjYlQOfNOOWO2SPyCmcnUHsTMNXezrTcZJGNUmnK_4UH2Wzyl5__yq75oUeO6cWjzdwlVfw-ao0v_agxuRy_ylROczkJDPQn511dM1ntcHGJ5931mQKYG3IN4_fw_noWER-aMkbP55c1n?purpose=fullsize)](https://www.gamepressure.com/games/docked/z36eec)

**視覺品質等級**

實際遊戲畫面具有同等的完成度、細節及視覺可信度。

[![Building Artistic Environments with Scanned Assets | by 80Level | Medium](https://images.openai.com/static-rsc-4/Dg8CFKCUMwFzoTvm15G33WIu2SUsH9s_XnTTwIBsozfByf3jNEoEOgEQzB2AaBl9wWyZ8K0C0eC5BlrEdEd4Rdqs3Fwdpkt7LEdaaHR8ytXPjo-u8QkY-2zFGDqpcQk2KWp9BzU56q2m7MdZG6UNHchZn3k3dZ6u2qQcB3hty8hyrvSJWjZsGoAHo39IHfB4?purpose=fullsize)](https://medium.com/%40EightyLevel/building-artistic-environments-with-scanned-assets-cba73a0e03e7)

**用戶目標等級**

最終畫面符合用戶指定的美術風格及偏好。

三者不能互相取代。即使 CNPGP 完整重現 Saltline 的 Shader、材質及幾何技術，也不代表已達成後兩項。

### 5.1 建立 Saltline Reference Benchmark Pack

建議將 Saltline 建立為固定、版本化的圖形能力與品質參照資料集，而非每次讓 Agent 臨時上網尋找幾張截圖。

| 參照資料 | 驗收用途 |
|--------|--------|
| 原始遊戲版本與 SHA-256 | 固定參照版本 |
| 原始技術分析 | 程序化圖形能力清單 |
| 原始遊戲截圖 | 場景與畫面品質比較 |
| 資產多角度圖像 | 幾何結構、細節及比例 |
| 材質局部放大圖 | PBR、磨損、粗糙度等 |
| 固定遊戲操作旅程 | 動態圖形品質 |
| 原始遊戲影片 | 動畫、VFX、時間一致性 |
| GPU 渲染觀測 | 圖形技術及效能參照 |
| 人工缺陷注入樣本 | 校準 AI 驗收能力 |
| Owner 偏好標註 | 用戶美術目標 |

建議參照來源：

- [meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)
- [meowsolo.com](https://www.meowsolo.com/gameaaa?utm_source=chatgpt.com)
- [github.com](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)

原始程式碼、截圖及研究資料必須保留來源與授權資訊。作為內部研究參照，不代表已取得將原始素材直接納入正式交付物的權利。

### 5.2 建立 Saltline 技術能力矩陣

沿用前回合提出的 PGF-12 能力分類，作為既有 PGF 細項能力的驗收索引。

| PGF 能力 | 客觀驗收內容 |
|--------|--------|
| PGF-01 Geometry | 幾何有效性、拓撲、法線、比例 |
| PGF-02 Modeling | 物體可辨識度、結構合理性、細節 |
| PGF-03 Surface | 倒角、曲面、磨損、接縫 |
| PGF-04 Material | PBR 材質反應、材質分類正確性 |
| PGF-05 Texture | 紋理細節、尺度、重複感、烘焙品質 |
| PGF-06 Decal | 標誌、文字、污漬、貼花定位 |
| PGF-07 World | 場景構成、物件分布、空間層次 |
| PGF-08 Lighting | 光源、陰影、間接光、曝光 |
| PGF-09 Atmosphere | 霧、天空、雨、環境深度 |
| PGF-10 Rendering | 色調映射、AO、反射、後處理 |
| PGF-11 Motion/VFX | 動畫、粒子、動態效果、時間穩定性 |
| PGF-12 Optimization | LOD、批次、GPU、記憶體、幀時間 |

每一個能力必須同時具備：

1. 實際程式碼與演算法。
2. 可執行的能力展示場景。
3. 可觀測的圖形結果。
4. 正向驗收案例。
5. 負向缺陷案例。
6. 實際遊戲中的使用證據。
7. 回歸測試與證據綁定。

僅有函數、Shader 或 provider 名稱，不構成能力驗收通過。

---

## 六、外部成熟工具整合方案

不應自行重造影像差異演算法、瀏覽器自動化、GPU Frame Debugger、影像品質模型或數值最佳化演算法。

CNPGP 應負責將外部成熟工具組成適合遊戲美術品質的驗收工作流。

### 6.1 P0：圖形觀測與影像比較工具

[![Playwright End-to-End Testing: A Step-by-Step Guide | Better Stack Community](https://images.openai.com/static-rsc-4/hm96IphIPN7Bi7HgJF3uQGi_JfaJDVrgjDCPI1w0wM3ecmekbr1eGf9mrdmnGNqcnoHctj-8MSfu23f9VRiSY9LZe86Asxa4jaiLPZgOyJL7eG8AWpjxMEaAAA99tmQav5twoQ2yor7InqSzqgpARkJLa0JIwqC33B8rtHEtpC_czKVxkdAc0zAHGZmyPYD1?purpose=fullsize)](https://betterstack.com/community/guides/testing/playwright-end-to-end-testing/)

**Playwright**

REUSE｜Web 遊戲自動化

自動操作遊戲、固定攝影機、截圖、影片、旅程重播及視覺回歸。

[github.com](https://github.com/microsoft/playwright?utm_source=chatgpt.com) · [playwright.dev](https://playwright.dev/docs/test-snapshots?utm_source=chatgpt.com)

官方文件亦指出，硬體、作業系統及瀏覽器環境差異會影響渲染結果，因此基準與候選作品必須使用一致環境。\[[Visual comparisons](https://playwright.dev/docs/test-snapshots?utm_source=chatgpt.com)\]

---

[![Visualizing and Communicating Errors in Rendered Images | NVIDIA Real-Time Graphics Research](https://images.openai.com/static-rsc-4/EZcAqK_f1TJKABEDYndqLsVpWJ_D44bcmpVxfKwnKZohhS5k2IPwN2mKWZOHxsPEzmvXgHbFIGJp5zUwdqcM_G4fiCq8Sm2MmBAFda7yBr6eaDRI5xHy_nw0CsgxEjXcZ4sY84UABycnU7ZVmQ61BV0Ah-20vB5y70z3HVDZZFod4zM5B9lEMaSyuODknQiO?purpose=fullsize)](https://research.nvidia.com/labs/rtr/publication/andersson2021visualizingb/)

**NVIDIA FLIP**

REUSE｜圖形感知差異量測

專門比較渲染圖像與參照圖像的感知差異，支援 LDR/HDR 及誤差熱圖。

[github.com](https://github.com/NVlabs/flip?utm_source=chatgpt.com)

本輪已確認官方 repository 提供 Python 安裝及 CLI，採 BSD 3-Clause 授權。\[[GitHub - NVlabs/flip: A tool for visualizing and communicating the errors in rendered images.](https://github.com/NVlabs/flip?utm_source=chatgpt.com)\]

---

[![Phaser Dev Log 246 | Phaser](https://images.openai.com/static-rsc-4/d5jsTLMR_5aNbijahYZy1tGGDkrXL3DZ5VxF_SHqr3uW1SlIww7EWeiywGqH6UQ4kreUDsKz8EvHZIMX5L9Q1vh25VzQxx0D1m_kWASGtWDXg8G3ViN1Z2ZiCGW5y9Gyf3cM9GPFcUvHOFMQBntGp-RVgsduGor9R4yOCnMT79OpoZRm7ni55e3l3X5ZiGcq?purpose=fullsize)](https://phaser.io/devlogs/246)

**Spector.js**

REUSE 候選｜WebGL 圖形除錯

分析 Draw Calls、Shader、Texture、Framebuffer 與渲染狀態，定位畫面缺陷所涉及的 GPU 操作。

[github.com](https://github.com/BabylonJS/Spector.js?utm_source=chatgpt.com)

---

[![How to Extract Textures and Assets from Any Game for Study (Step-by-Step RenderDoc Tutorial) | Cezar Wagenheimer](https://images.openai.com/static-rsc-4/GT7cqD0JoypBcqRJtgmFD9hwnzN64ghGXialuJBAc5aClnCSJ2G_7euLAZ61ztM4dV5P00QnpxdkqCEbc6IqPZcd2LKnao_OEHT9X1WhPh6WiAhvJPT3_5XYXyoxNVqQIcrqZeud67x0SzwPaBnWAIf-VyJJy7y2LnS8nw22q2p2LFSW1YhU_djilVhkBwss?purpose=fullsize)](https://wagenheimer.com/blog/how-to-extract-textures-and-assets-from-any-game-for-study-step-by-step-renderdoc-tutorial)

**RenderDoc**

REUSE 候選｜原生 GPU Frame Debugger

適用於支援的原生圖形 API 與 Godot 圖形管線除錯。

[github.com](https://github.com/baldurk/renderdoc?utm_source=chatgpt.com)

---

[![Iniciando en la visión artificial con Python y OpenCV | by Isaac García | Medium](https://images.openai.com/static-rsc-4/IJSa4DPOABxj2DB30VlfppwdbR3PAl0rIWhaJJGHGwN6mucYrzaIOtcJcDgJS35FoFgl7lcnWkQzrxTS_wBDgHBWi57tF98gouXCBef_DDDjnbZhVk4IEQMq22ZpojwxPmz0Su1KtzsGwzO2Zb_W2-zwR9Wt4W_k8ih7Dd_pVMkPnPbHPCjPOeXnAhgO9KXw?purpose=fullsize)](https://isaacgarcia-87637.medium.com/iniciando-en-la-visi%C3%B3n-artificial-con-python-y-opencv-2f2421062d9a)

**OpenCV**

REUSE 候選｜影像分析

曝光分布、邊緣、局部對比、遮罩、輪廓、特徵、光流及圖像缺陷分析。

[github.com](https://github.com/opencv/opencv?utm_source=chatgpt.com)

其中 Playwright 與 FLIP 已在本輪取得直接文件支持；其他項目是成熟工具選型候選，尚未在 CNPGP 實際環境完成 TRC Qualification。

### 6.2 P1：視覺品質與語義評估工具

| 工具／算法 | 用途 | 工程裁決 |
|--------|--------|--------|
| [github.com](https://github.com/richzhang/PerceptualSimilarity?utm_source=chatgpt.com) | 深度特徵感知差異 | 採用候選 |
| [github.com](https://github.com/dingkeyan93/DISTS?utm_source=chatgpt.com) | 結構及紋理相似度 | 採用候選 |
| SSIM／MS-SSIM | 結構回歸比較 | 輔助 |
| PSNR／Pixelmatch | 精確影像回歸 | 輔助 |
| [github.com](https://github.com/chaofengc/IQA-PyTorch?utm_source=chatgpt.com) | 統一多種 IQA 指標 | 優先整合候選 |
| [github.com](https://github.com/facebookresearch/dinov2?utm_source=chatgpt.com) | 物體及圖像特徵比較 | 輔助 |
| [github.com](https://github.com/mlfoundations/open_clip?utm_source=chatgpt.com) | 圖像與美術描述語義對齊 | 輔助 |
| [github.com](https://github.com/THUDM/ImageReward?utm_source=chatgpt.com) | 圖像偏好篩選 | 非最終 Oracle |
| [github.com](https://github.com/FFmpeg/FFmpeg?utm_source=chatgpt.com) | 遊戲影片、逐幀分析 | 採用候選 |
| [github.com](https://github.com/optuna/optuna?utm_source=chatgpt.com) | 圖形參數搜尋 | 採用候選 |
| [github.com](https://github.com/anyoptimization/pymoo?utm_source=chatgpt.com) | 多目標最佳化 | P1/P2 |

**重要限制：影像相似度、語義相似度、美感分數是三種不同指標。**

不能將 FLIP、LPIPS、DINO 或 CLIP 的數值直接加權後，宣布遊戲達到專業美術品質。

例如，一個低品質貨櫃模型和一個高品質貨櫃模型，都能被 CLIP 正確辨識為貨櫃；這不代表兩者的製作完成度相同。

### 6.3 圖形驗收工具的正確分工

| 驗收問題 | 主要工具 |
|--------|--------|
| Shader 是否正常執行？ | Spector.js／RenderDoc／Runtime |
| 畫面是否發生回歸？ | Playwright／FLIP |
| 紋理是否有接縫或重複缺陷？ | OpenCV／局部比較／AVD |
| 物件是否符合指定種類？ | DeepSeek／DINO／CLIP |
| 光照是否符合材質特性？ | PBR 專用測試場景 |
| 畫面是否比前一版更專業？ | 校準後的盲測比較 |
| 畫面是否符合用戶偏好？ | Owner Art Contract＋AVD |
| 效能是否因改善而退化？ | GPU telemetry／frame timing |

---

## 七、建立六層 Multi-Oracle 客觀驗收體系

建議在既有 PDQS 與 Multi-Oracle 架構下，新增六個視覺領域 Oracle。

### 7.1 O1：Capability Oracle

驗收 PGF 能力是否真正實作。

例如，不能因程式碼內存在 `generatePBRTexture()` 就判定具備成熟 PBR 材質生產能力。

必須確認：

- 函數確實被呼叫。
- 材質輸出符合契約。
- 渲染管線實際消費輸出。
- 參數改變能造成預期視覺變化。
- 不同資產與不同種子均可正常運作。
- 產物不是預先藏入的固定圖像。

這一層主要由 deterministic tests、Runtime instrumentation 及 AES TRC 驗收，不交由 VLM 主觀評分。

### 7.2 O2：Physical &amp; Structural Oracle

為每一種程序化資產建立專用的結構及材質驗收場景。

例如金屬、混凝土、橡膠、玻璃與濕地面，應在固定光源及不同觀察角度下產生合理的視覺反應。

可量測項目包括：

| 領域 | 驗收項目 |
|--------|--------|
| Geometry | NaN、退化三角形、法線錯誤、非預期破面 |
| UV | 拉伸、接縫、紋理尺度 |
| PBR | 參數範圍、色彩空間、粗糙度反應 |
| Normal | 法線方向、凹凸反轉、異常高頻 |
| Lighting | 陰影漏光、光照跳變、曝光裁切 |
| Decal | Z-fighting、穿插、拉伸 |
| LOD | 幾何跳變、輪廓失真 |

這些驗收能在不依賴 AI 美感判斷的情況下，排除大量低品質圖形產物。

### 7.3 O3：Perceptual Oracle
[![Visualizing and Communicating Errors in Rendered Images | NVIDIA Real-Time Graphics Research](https://images.openai.com/static-rsc-4/EZcAqK_f1TJKABEDYndqLsVpWJ_D44bcmpVxfKwnKZohhS5k2IPwN2mKWZOHxsPEzmvXgHbFIGJp5zUwdqcM_G4fiCq8Sm2MmBAFda7yBr6eaDRI5xHy_nw0CsgxEjXcZ4sY84UABycnU7ZVmQ61BV0Ah-20vB5y70z3HVDZZFod4zM5B9lEMaSyuODknQiO?purpose=fullsize)](https://research.nvidia.com/labs/rtr/publication/andersson2021visualizingb/)

[![5 - PBR Visual Comparison](https://images.openai.com/static-rsc-4/vImNxz5CdaDW6v6QKN1t54hssrBYxWen8lB4Sk2PpWQazqYRVNf4SnjQqtNvQy807VcN17GbTfTlYxC2ZhFLcpY3xoXFUxM9H0vI8eoUFfgtVkK1wvnD8vau2lJFo9tBNpeID4ivj5UibztWpKoDQ8Lq3fpLTpbuppJ1yPAm5ut3lcdlni0ZJz90tV2HFpgf?purpose=fullsize)](https://forum.reallusion.com/309180/5-PBR-Visual-Comparison)

[![Lighting — Crown 0.65.0 Manual](https://images.openai.com/static-rsc-4/0yXetaJX-ritflPaEGeZ0hva0J-NbvJs1Aa2PQ8H-PXHgHJhIWrY4TJ-_PEaeOC3jNFEcK9b204YCK4rgrpSBn0tUc-3iYL63qKMpf-VFvokx9ZliV1paAn4mwKQus_rORkkpWttx11WBPswq8sSSik7uCgwdLS76IdH2tKFYIUH2EyYpw2ZpvUFFrUHWN66?purpose=fullsize)](https://docs.crownengine.org/html/master/rendering/lighting.html)

[![RAVI RAMAMOORTHI'S HOME PAGE](https://images.openai.com/static-rsc-4/DLaxHYnfRNdkMk0zzHy0j5nWsf5Op51V12uFQtPCjbyRRQf6aT9NLw-M-MP8-GJHyMSO8v9geTa-nDsIAyz849hhhUbSFtF4_YM5lksb0ZSAepFNG1Bk2STXDptE357MzSi3aYJpJz12pXu41o13bBJUfYTr4h0K9C-3dRvF-wRBZ0G3KZKAVgklaKdqV_0D?purpose=fullsize)](https://cseweb.ucsd.edu/~ravir/)

[![Materials | Content Creators | Decentraland Docs](https://images.openai.com/static-rsc-4/5-41rZ4-iKOIsCKd4dD8niNBLs-aMv4uBM9Vi3cL39NdNI-dO0XeU0WmOE3h2dOi5xthqkCPwa3uBrpN_awQdZvbjkCUoR6FLOqpoxxxQ9hPdbD-cc3YXh--4yEucCws4iqWPPgfdIAV5wyAktGhgaYxhC9AJbugKxe75PviQ1_P2nsZIEbiEnUqcuL8hx0_?purpose=fullsize)](https://docs.decentraland.org/creator/3d-modeling/materials/)

[![Image](https://images.openai.com/static-rsc-4/VnpesEULDYdy_tyyvs4p7lj7Cmww4hsMofyPVZowkWxSe15itL0xDG7r_4bX1wdpfArosZepkIQGvXsdnJ6a82W6b15mJt-FICQeEPApzssOTL_CGESu7_V-ex0mFUyADsgv8-iumalaBkHf3RV83dSlqVqO0DgHDEyCqG9oZPU5VgmricUay51xHUO2gIEz?purpose=fullsize)](https://gfxcourses.stanford.edu/cs248a/winter23/lecture/realtimerendering/slide_23)

[![Using Neural Networks for Geometric Representation - AMD GPUOpen](https://images.openai.com/static-rsc-4/F_3HdMFDZiAebsQ5Jr4fK03iOrE6AdyAG3NCk99-cgDUX-cdLLNdKCQM-sEvadBjv_oQZbL20G6nXDVppuy9RL5lnoM-Mu4IltEW8pN7MuoapWtqlQmr_FcZ3WRJhLo-EhYSopeRs1adP96luxx93xiBxQCfqcskd35rTdsTC4DUoSQbPB5Y8pnHx2fdY-sx?purpose=fullsize)](https://gpuopen.com/learn/using_neural_networks_for_geometric_representation/)

[![A complete guide to what is PBR in rendering and design](https://images.openai.com/static-rsc-4/aQbM9YhBeFTYTsOWswFM-Ys7uK9HC2O6TXCP9gPOQqXU41Krp3SXGE82WFKmSXEAmpV61Dr2AnZdSdyBExj_9lSQ-NL9b_8Ahqhwj3hl6yWteVudJdlWMqHnXKwwmRpkQiCBhzcPcBA9_Txlj1Iwrb_telw04Olhv_XVDgFZ-FRadIoU9hSMP8G-Fp3UkuxZ?purpose=fullsize)](https://3dmaxter.com/blog/3d-model/what-is-pbr/)

[![Anti-Aliasing: What Is It and Why Do We Need It? — ARVI VR](https://images.openai.com/static-rsc-4/ei3SGlOhU3Bj0_8_kWWZkg67DEJ__1RDa2mTwlg2GA8CuP5R6Y_70gyiT5PUYMkCru2yS4KkA5xNtjeI8o4baVM6TeHWtd-SJaA7ikDh22byDnrielMAby7R82JeL-YDmR1QjeqmnOaeApS9qe2RR2rkOnErYo_JWgLM7WbtVXmR9LC2jkCi1iKx5JjhLbO3?purpose=fullsize)](https://vr.arvilab.com/blog/anti-aliasing)

[![\[OpenGL ES\] 15강 : 쉐도우 매핑(Shadow Mapping), PCR(Percentage Closer Filtering), Hard Shadow vs Soft Shadow](https://images.openai.com/static-rsc-4/HVj_e35kbQw0UvNmEx-FUnhQwRIHdnEdgfPUn28A5h7qAHIM7g8B0En36JUU66Lwbas2edxtYE88OKFcxkuukLXTiaVtwiBCMlzG1pdvV7mp3sU7sRWo7-VJ5n5gSLBNoLKTtM1Q7DWiQMgZr-g6Lm9zGnMpkgW__Tgwm8Br2pA3HiiiQBqJpGA8MKo3p4OF?purpose=fullsize)](https://koreanfoodie.me/1205)

[![CSDL | IEEE Computer Society](https://images.openai.com/static-rsc-4/8Rsy_wIWUm7dG7R0SPdQY-2wl2GDrTez5dRnD4k0GZMLPuvMnuf7SiIvpALjQ1FC_oUtk95QKRN4pKTiNfwXGGPJio6rTfPUsfqHO1176gao2fGowUR2I7pSSmlIqlpy62chJaDEeOi2t98yN70UTjMXpv8TpMTJuSncyH4VBUAcZdJO8I2xAt23qIqs3NV6?purpose=fullsize)](https://www.computer.org/csdl/journal/tg/2022/02/09018202/1hN4BrDSVHi)

使用 FLIP、LPIPS、DISTS、OpenCV 等工具，分析局部及全局的圖形缺陷。

但必須區分兩種模式：

**模式 A：相同場景複刻。**

固定攝影機、光源、物體位置及渲染環境，直接比較參照與候選影像，使用感知差異指標及局部熱圖。

**模式 B：不同原創遊戲。**

不進行全畫面像素相似度硬性驗收，改以相同語義的物件、材質、場景特徵、完成度及盲測偏好進行比較。

否則，CNPGP 為了降低與 Saltline 的影像差異，反而會被迫不斷模仿 Saltline 的構圖與色彩，破壞原創遊戲的美術方向。

### 7.4 O4：Art Direction Oracle

這是 DEEPSEEK V4.1 FLASH 最重要的工作領域。

模型不再直接回答「這張圖有幾分」，而是對照固定美術契約，逐項輸出：

- 具體缺陷。
- 缺陷所在畫面區域。
- 缺陷嚴重程度。
- 對應的美術要求。
- 參照圖像及比較依據。
- 候選作品與參照作品的相對品質。
- 不確定或無法觀察的項目。

模型輸出的是可驗證的視覺審查證據，而非最終 Mission PASS。

### 7.5 O5：Temporal &amp; Journey Oracle

靜態畫面優秀，不代表實際遊戲優秀。

必須觀察：

- 移動攝影機時的陰影穩定性。
- LOD 切換。
- 紋理閃爍。
- Z-fighting。
- 粒子與物件穿插。
- 動態反射。
- 動畫與視覺效果的連貫性。
- 場景切換前後的曝光。
- UI 在不同背景下的可讀性。
- 實際玩家視角的構圖及視覺引導。

以影片、固定時間點截圖、光流分析及 Runtime telemetry 共同驗收，而不是只取開發者最滿意的幾張畫面。

### 7.6 O6：Performance &amp; Regression Oracle

所有圖形改善都必須通過既有功能與效能回歸。

例如：

- 材質品質改善但 GPU 幀時間大幅惡化：拒絕合併。
- 場景美術改善但角色碰撞失效：拒絕合併。
- 燈光改善但其他場景出現過曝：拒絕合併。
- 近距離細節提升但 LOD 切換嚴重閃爍：拒絕合併。

美術改善不能以破壞其他交付要求為代價。

---

## 八、如何正確使用 DEEPSEEK V4.1 FLASH

### 8.1 原生視覺能力已獲官方文件確認

本輪查證了前回合尚未確認的模型能力問題。

DeepSeek 官方文件確認 V4.1 Flash 具有原生多模態視覺理解能力，現行 API 模型名稱為：

`deepseek-flash`

支援 PNG、JPEG、GIF、WebP 等圖像輸入，並可透過 OpenAI-compatible Chat Completions 或 Responses API 傳入圖像。\[[Vision](https://api-docs.deepseek.com/guides/vision/?utm_source=chatgpt.com); [DeepSeek \| Introducing DeepSeek-V4.1-Flash: smarter, faster, more efficient.](https://www.deepseek.com/en/news/deepseek-v4-1-flash/?utm_source=chatgpt.com)\]

官方亦於 2026 年 11 月 13 日公布完整應用 API 的開放。\[[Change Log](https://api-docs.deepseek.com/updates/?release=deepseek-coder&utm_source=chatgpt.com)\]

官方資源：

- [api-docs.deepseek.com](https://api-docs.deepseek.com/guides/vision/?utm_source=chatgpt.com)
- [deepseek.com](https://www.deepseek.com/en/news/deepseek-v4-1-flash/?utm_source=chatgpt.com)

因此，維持前回合決定，以 DEEPSEEK V4.1 FLASH 作為 AVD 的主要視覺模型，具有明確的 API 技術基礎。

但官方原生圖像輸入能力，不等於已證明它具備 Saltline 級專業美術評審的準確率。

### 8.2 AVD 必須採用職責隔離

| Lane | 模型／工具 | 職責 |
|--------|--------|--------|
| AVD-DESIGN | DeepSeek Flash | 美術方向、資產設計、改善規劃 |
| PGF-EXECUTE | CODEX | 程式碼施工 |
| AVD-CRITIC | DeepSeek Flash | 缺陷辨識與畫面分析 |
| AVD-BLIND | DeepSeek Flash | 隱藏候選身分的成對比較 |
| METRIC | 確定性工具 | 數值量測及缺陷分析 |
| RCA | CODEX＋CKRS | 缺陷根因調查 |
| FSAR | AES 獨立審查上下文 | 驗收證據審查 |
| MAIN | CODEX＋AES | 合併、回滾、最終裁決 |

AVD-DESIGN、AVD-CRITIC、AVD-BLIND 可以使用相同模型，但不得共享製作過程中的自我辯護、預期答案、候選版本身分或先前評分。

相同模型的不同上下文屬於工作流程隔離，不代表統計上完全獨立的評審。因此還需要確定性工具及 Owner 偏好錨點作為外部約束。

### 8.3 盲測比較的具體方式

[![Shipping Container - 3D model by dgm343 \[03299b1\] - Sketchfab](https://images.openai.com/static-rsc-4/qL52fDiFGEv7MRwWyfz1a3zrP_CZjxvjPY8zZHpGrZvY6iMeu3j-2ys2za1zKUx85K1Jnof32lYsdPgycLRE54qei3U1ZOdFAuFwhdeKNuIrulpmy2_GDwPX2KKV8Sxp0jjl_fOFp5199bmDanqLL7J6TNSwfm86bUiLJOyb16pBHtzYQr1u1RA94rv6ISp8?purpose=fullsize)](https://sketchfab.com/3d-models/shipping-container-03299b185ecc423b9f22543a77fa24e1)

候選 A

[![Cargo Containers Collection free VR / AR / low-poly 3D model | CGTrader](https://images.openai.com/static-rsc-4/ZBxU9Kg3yofut0RTX0BCBY-l2OdZwk2QCpSsTd-2h4tFU3qRbvXa7ozj9p5EwOIytl2Vm5FwaAb3NU3GB-a5czc4R48Y0RyRUt1_3zgebBb40Hrx0_WWI9xLbEh5GtTYKJPNS2coB_za418LMB_fL7xbmMWB7R_TpB3-2-8Fo_19gJuF04phUDbxKGy7lnAC?purpose=fullsize)](https://www.cgtrader.com/free-3d-models/industrial/tool/cargo-containers-collection)

候選 B

示意圖：用於解釋成對比較方法，不是 CNPGP 實際渲染或正式校準樣本。

評審模型只知道兩個候選畫面及固定美術要求，不知道：

- 哪個是原版。
- 哪個是修正版。
- 哪個由 CODEX 生成。
- 哪個曾取得高分。
- 哪個是預期勝出者。

再交換 A/B 的位置，使用獨立上下文重複比較。

每次輸出 WIN、TIE、LOSS 或 UNOBSERVABLE，並要求定位實際視覺依據。

位置交換後結果不一致的案例，不得以任意挑選其中一次結果的方式放行。

---

## 九、建立 AI 評審本身的客觀驗收

這是大部分 AI 自迭代系統最容易忽略的一環。

**在驗收遊戲之前，必須先驗收負責驗收遊戲的 AI。**

### 9.1 建立 Visual Judge Calibration Dataset

建議建立初始 240 個案例的評審校準資料集。

| 校準類別 | 建議案例數 |
|--------|--------|
| 幾何及物體結構 | 40 |
| 材質及紋理 | 40 |
| 光照及後處理 | 40 |
| 構圖及場景美術 | 40 |
| 動畫及動態圖形 | 40 |
| Owner 偏好與風格 | 40 |
| 合計 | 240 |

其中應包含：

- 已知正確畫面。
- 已知錯誤畫面。
- 輕微、中度、嚴重缺陷。
- 高品質但不同風格的作品。
- 看似漂亮但不符合指定美術要求的作品。
- A/B 順序交換案例。
- 無差異的 A/A 控制案例。
- 相同畫面但帶有誤導性文字描述的案例。

240 是初始工程規劃數量，不是研究證明的通用最佳數量。

### 9.2 評審模型的 Qualification

| 指標 | 建議初始門檻 |
|--------|--------|
| 可機械確認缺陷辨識率 | ≥90% |
| 嚴重缺陷召回率 | ≥95% |
| A/B 順序一致率 | ≥90% |
| A/A 無差異辨識率 | ≥90% |
| Owner 偏好一致率 | ≥85% |
| 評審重複一致率 | ≥85% |
| 結構化輸出有效率 | 100% |

上述是建議施工門檻，應由實際校準資料分布及誤判成本決定正式值，並在正式驗收前鎖定。

不能先讓模型評分，再依照模型實際成績降低門檻。

### 9.3 缺陷注入是最有效的確定性驗證之一

### 缺陷注入驗收原理

示意：故意注入已知的材質異常，確認模型及確定性工具能否正確辨識並定位問題。

可以自動產生缺陷的種類包括法線反轉、粗糙度異常、紋理接縫、物體比例失真、過曝、陰影偏移、材質錯置及 LOD 跳變。

這些案例的正確答案由缺陷注入程式確定，不由 AI 自己定義。

如此才能建立 AI 評審的真實準確率，而不是讓另一個 AI 宣稱評審模型表現優秀。

---

## 十、建立用戶美術要求的 Owner Art Contract

要讓 AI 真正改善至用戶滿意，最關鍵的不是增加 LOOP 次數，而是將用戶要求轉化為可持續執行的美術驗收契約。

### 10.1 美術契約內容

以 Saltline 類型的程序化圖形遊戲為例：

| 契約項目 | 範例 |
|--------|--------|
| 品質參照 | Saltline |
| 美術風格 | 寫實化工業環境 |
| 幾何方向 | 結構合理、比例可信、非玩具化 |
| 材質方向 | PBR、具備磨損及環境歷史 |
| 光照方向 | 具空間層次及清晰視覺焦點 |
| 色彩方向 | 受控色盤及合理冷暖對比 |
| 場景方向 | 有目的的設計，而非隨機堆砌 |
| 細節方向 | 近距離可觀察的結構細節 |
| 禁止事項 | Placeholder、廉價塑膠感、過度 Bloom |
| 技術要求 | 程式碼原生生成 |
| 效能要求 | 指定硬體及解析度下的幀時間預算 |

### 10.2 Owner 只需提供少量高價值偏好

不要求用戶在每一次 LOOP 中人工檢查所有截圖。

建議初次建立美術方向時，由 Owner 選擇一組正向參照、負向參照及代表性成對偏好。

之後將其固化成：

- Positive Anchors：應追求的視覺特徵。
- Negative Anchors：必須避免的視覺特徵。
- Preference Pairs：用戶明確偏好的比較結果。
- Style Invariants：不得因迭代而改變的美術方向。
- Acceptance Boundaries：最低可接受品質。

AI 可以在此契約內自主執行大量迭代，不必每次重新詢問 Owner。

然而，沒有任何用戶偏好證據的情況下，系統只能證明符合既定參照及工程規格，不能客觀證明符合用戶尚未表達的個人審美。

---

## 十一、真正有效提升圖形品質的雙 LOOP

建議保留 CNPGP × AES 既有雙 LOOP 設計，擴充其圖形品質領域內容。

### 11.1 LOOP A：遊戲交付品質改善

LOOP A 的目標是改善目前正在生產的遊戲，而非改善 CNPGP 系統本身。

### 11.2 LOOP B：CNPGP 圖形生產能力改善

當 LOOP A 的缺陷暴露出共通能力不足時，才啟動 LOOP B。

例如，CODEX 在多款遊戲中反覆產生過度簡化的金屬物件，根因不是單一資產參數，而是 PGF 缺少成熟的倒角、接縫、磨損與材質分層能力。

此時應修補 PGF 共用能力，而不是讓每款遊戲重新手寫一套金屬生成器。

**LOOP A 累積跨資產／跨遊戲缺陷證據**

**CKRS 技術研究＋RCA＋SBB**

確認是否存在成熟外部能力可直接重用

**PGF／AVD／Observatory 能力改善**

受管版本變更與相容性維護

Saltline 技術基準

Windforge 回歸

未見原創遊戲

**AES EDL＋FSAR＋Mission Gate**

證明共通能力真正提升，而非單一作品特化

這樣才能讓 CNPGP 每完成一款遊戲，就有機會沉澱出經過驗證、可重用的程序化圖形能力，而不是只累積大量遊戲專用程式碼。

---

## 十二、缺陷如何真正定位到程式碼並改善

AI 不能只得到「畫面不夠好看」的評語。

每個缺陷必須轉化為可施工的 Visual Defect Record。

### 12.1 缺陷與程式碼的對應

| 視覺缺陷 | 主要調查範圍 |
|--------|--------|
| 模型過於方正 | Geometry builder／Bevel／Loft |
| 金屬呈現塑膠感 | BRDF／Roughness／Metalness／Environment |
| 地面過於平坦 | Height／Normal／Macro variation |
| 紋理明顯重複 | UV／Noise／Seed／Triplanar |
| 場景缺乏深度 | Lighting／Fog／Composition |
| 物體像隨機堆砌 | Scene grammar／Semantic placement |
| 光照缺乏可信度 | Shadow／AO／IBL／Tone mapping |
| 遠近切換跳動 | LOD／Hysteresis |
| 畫面閃爍 | Temporal sampling／Depth precision |
| 美術風格不一致 | Palette／Material library／Asset recipe |

這些對應是 RCA 的調查入口，不是直接宣告根因。

CODEX 必須透過中間渲染結果、參數變更及控制實驗確認真正的缺陷來源。

### 12.2 建立 Visual Provenance Map

每個程序化資產、材質及場景物件，應具備穩定的識別資訊。

```json
{
  "asset_id": "industrial-container-017",
  "recipe_id": "container-v3",
  "seed": 17042,
  "geometry_builder": "buildContainer",
  "material_id": "weathered-painted-steel",
  "shader_id": "industrial-pbr-v2",
  "source_ref": "assets/industrial/container.ts",
  "scene_id": "harbor-zone-a",
  "render_object_id": 173
}
```

Runtime Observatory 應能輸出物件 ID、材質 ID、深度、法線及其他必要的診斷畫面。

[![Quick Tip: Vertex Colors & Nanite - by kimmo kaunela](https://images.openai.com/static-rsc-4/sJXSRVlBhwu6nUoavAekqjev3dfZzupMsRHPeNtNT57cPYVdRQ6iTgQDWeX3Is0qCbd0oEYECgOvqrC9SOkqeq-PFfyeUYV5l63T_10CxixCOxetIau42NBaxEXS-6NElAHPBV2yYaAXJbcwQKfozT8QuduhpVFhxdWQv33BBd9FIYUDJ8_N5hRjFqLpzgvr?purpose=fullsize)](https://kimmodesigner.substack.com/p/quick-tip-vertex-colors-and-nanite)

Beauty Render：實際畫面

[![AOV Object ID tutorial](https://images.openai.com/static-rsc-4/ZXN4CMoM9_UUilSyiDgT5Sxfp-OeFYoDIapIvH5eTv1_QGJ4okhFu4GrqaverzGWSHzkMpfseuZN6Unv5knU-_KnzXxX6J0_f4Flxsjww-aQa2HuxnBTYUZsNbbIw_wIUUc7i2MR6JpjMbHQ7-PnKkwlvkvZYs6-EdTyx3FZO5pjEF5DWfgh4jhKbV4OgBTX?purpose=fullsize)](https://help.autodesk.com/cloudhelp/ENU/AR-3DSMax/files/arnold-3dsmax/ax-tutorials/ax-aov-tutorials/arnold_for_3ds_max_ax_aov_tutorials_ax_aov_objectid_html.html)

Object ID：物件定位

[![LearnOpenGL - Deferred Shading](https://images.openai.com/static-rsc-4/x9G6yUCdQ-GkmToj5Tlswa4fSs1wKAorTQ3JMfIL2gvzFXT4SWW8XEy_F2BlckpmIOSYII_9gkkmbwDVjgGnZaWAqUADMXBGB5VtWuwtcJTLWWND5wXk0BkhEqkVfJSAJJYSauZEGrxm3P-cyfxPLW0weEZXVesbwL3-tZcvEg7KQol_RprVPzQvUvCxMB9m?purpose=fullsize)](https://learnopengl.com/Advanced-Lighting/Deferred-Shading)

Normal Pass：法線診斷

[![Depth | Cyanilux Shader Tutorials](https://images.openai.com/static-rsc-4/Bsrpkj92ka_7nfMpY2s7zw4XofS8ljfB5MIYLdHBmPQpz8CsZExXd4kM54PehJbSKCJmtMy4foKhmF-FHwnCw0ZOWd9FUIIpKwcYvVSSOTsDGhChaAE4QcIyyf_QxDG7CBBNl0x8LjJBqHgUooknznNsYjeragL7n7SMgt5CkkJT4jDIiuwCb7S2LqKJoywW?purpose=fullsize)](https://www.cyanilux.com/tutorials/depth/)

Depth Pass：空間診斷

AVD 指出畫面某一區域存在缺陷後，CODEX 可利用 Object ID 等資料找到對應資產，再追溯至 Geometry Builder、Material Recipe、Shader 及場景配置。

這使「看圖修程式」從模糊推測轉化為可追蹤的工程調查。

### 12.3 缺陷紀錄契約

建議 Visual Defect Record 至少包含：

```json
{
  "defect_id": "VDEF-0042",
  "requirement_id": "ART-MATERIAL-007",
  "severity": "HIGH",
  "capture_id": "CAP-0192",
  "roi": [0.21, 0.34, 0.48, 0.72],
  "object_id": 173,
  "observed_defect": "Painted steel appears plastic",
  "root_cause_status": "UNVERIFIED",
  "candidate_causes": [
    "roughness_distribution",
    "environment_lighting",
    "normal_detail"
  ],
  "oracle_digest": "sha256:<locked-oracle>",
  "status": "OPEN"
}
```

以上為候選 Schema 示意，不是已實作的 CNPGP 契約。

---

## 十三、不要讓 CODEX 每輪任意重寫：導入多目標最佳化

圖形品質改善應分為兩種工程模式。

| 模式 | 適用範圍 | 執行方式 |
|--------|--------|--------|
| Parametric Optimization | 參數已存在，視覺品質未達標 | Optuna 等成熟搜尋工具 |
| Structural Improvement | 缺少演算法或圖形技術 | CODEX＋CKRS＋AES EDL |

### 13.1 適合參數最佳化的項目

例如：

- Roughness 分布。
- 紋理噪聲尺度。
- 磨損密度。
- 光源強度。
- 色溫。
- 霧密度。
- AO 強度。
- Tone mapping 曝光。
- Bloom 門檻。
- 粒子密度。
- LOD 距離。

這些參數不需要每次由 CODEX 重新猜測並改寫整份程式。

可將 PGF Recipe 的參數暴露給成熟最佳化工具，批次產生候選結果，再以固定 Oracle 篩選。

### 13.2 多目標而非單分數最佳化

### 圖形品質與效能 Pareto Frontier

概念示意，非 CNPGP 實測數據。保留不同品質與效能取捨的非支配候選，而非無限制提高圖形複雜度。

最佳化目標應同時考慮：

$$
\begin{aligned}
&\max Q_{\text{visual}}\\
&\min D_{\text{defect}}\\
&\min T_{\text{GPU}}\\
&\min M_{\text{memory}}
\end{aligned}
$$

並受制於：

- 美術契約不可變更。
- 所有 Hard Gates 必須通過。
- 已驗收能力不得退化。
- 不得超出授權及資源預算。

因此，CODEX 應將計算資源用於真正需要工程推理的結構改善，而將可量化的參數搜尋交給成熟演算法。

---

## 十四、建立可計算的 Saltline Quality Attainment

建議新增領域品質指標：

**SQA - Saltline Quality Attainment**

SQA 不取代 PDQS，而是作為 PDQS 的圖形品質領域證據。

### 14.1 建議品質權重

候選驗收模型｜可調整的示範計算器

SQA 加權品質

最低領域分數

---

---

- [ ] 全部 Hard Gates 已通過（模擬） $目前的選取項目無法使用。)

**示範裁決**

示範門檻：加權 ≥90、最低領域 ≥85、全部 Hard Gates 通過。分數為互動示例，並非 Saltline 或 CNPGP 的實際評測結果。

[重設示範]

### 14.2 SQA 分數的真正來源

不能由 DeepSeek 隨意給出上述分數。

每個領域的分數必須由以下資料構成：

- 固定測試案例達成率。
- 已知缺陷的嚴重程度。
- 經校準的成對比較結果。
- 參照品質達成度。
- 多場景、多種子及多視角的保守統計結果。

最終的 Saltline 級判定還必須包含與 Saltline 參照作品的直接比較，不能只依賴 SQA 絕對分數。

### 14.3 相對品質驗收

建議使用成對比較的勝、平、負結果：

$$
P=\frac{W+0.5T}{W+T+L}
$$

其中 \(W$ 為候選作品勝出、$T$ 為平手、$L$ 為候選作品落後。

採用預先鎖定的非劣效性界限，配合依場景分組的 Bootstrap 信賴區間，判斷候選作品相對於 Saltline 的品質是否落後超出可接受範圍。

同一場景的數十張連續截圖不得當作數十個完全獨立的樣本，以免虛增統計信心。

---

## 十五、不可被加權平均掩蓋的 Visual Hard Gates

建議新增以下 15 項領域 Hard Gates，並納入既有 Multi-Oracle 與 AES Oracle Lock。

| Gate | 強制驗收內容 |
|--------|--------|
| VHG-01 | 所有必要 PGF 能力實際執行 |
| VHG-02 | Code-Native 資產來源可追溯 |
| VHG-03 | 無未授權素材混入 |
| VHG-04 | 無必要資產 Placeholder |
| VHG-05 | 無嚴重幾何錯誤 |
| VHG-06 | 無嚴重材質與紋理缺陷 |
| VHG-07 | 無嚴重光照及陰影缺陷 |
| VHG-08 | 無嚴重時間一致性缺陷 |
| VHG-09 | Owner 美術禁止事項零違反 |
| VHG-10 | 完整遊戲旅程視覺覆蓋 |
| VHG-11 | 評審模型 Qualification 有效 |
| VHG-12 | Saltline 參照品質驗收 |
| VHG-13 | 封存 Holdout 通過 |
| VHG-14 | 效能與功能回歸通過 |
| VHG-15 | 原始證據、Oracle、Build digest 一致 |

最終裁決邏輯：

```text
ACCEPTED =
    Required_PGF_Capabilities_Pass
    AND Visual_Hard_Gates_Pass
    AND SQA_Threshold_Pass
    AND Saltline_Reference_Attainment_Pass
    AND Owner_Art_Contract_Pass
    AND Holdout_Pass
    AND Regression_Pass
    AND FSAR_Pass
    AND AES_Mission_Gate_Pass
```

任何一項失敗，都不能以其他項目的高分補償。

---

## 十六、如何防止 AI 在自迭代 LOOP 中作弊或自我欺騙

| 失敗模式 | 防禦措施 |
|--------|--------|
| 選擇最好看的截圖 | Runner 固定取樣，Agent 無挑選權 |
| 只改善驗收攝影機畫面 | 封存攝影機及未見視角 |
| 只改善固定 Seed | 多 Seed 與 Holdout Seed |
| 透過模糊隱藏幾何缺陷 | 局部清晰度及多距離驗收 |
| 透過 Bloom 掩蓋材質問題 | 關閉後處理的診斷渲染 |
| 透過霧掩蓋遠景缺陷 | 固定診斷天候 |
| 提高模型評分但畫面未改善 | 盲測＋確定性指標＋Owner 錨點 |
| 修改 Oracle 降低門檻 | AES Oracle Lock |
| 刪除失敗測試 | FSOC scope preservation |
| 偽造工具執行結果 | TRC＋raw evidence＋digest |
| 只優化某款遊戲 | 未見原創遊戲 Holdout |
| 反覆嘗試直到偶然 PASS | 預先固定試驗次數及統計規則 |

特別需要防止 **Reward Hacking（獎勵駭取）**。

當 AI 被要求不斷提高某個分數時，最佳化過程會偏向該分數所代表的特徵，而不一定是用戶真正重視的品質。

所以 VQEL 必須同時具備不可變更的目標、獨立評審、負向測試、未見場景與回歸限制。

---

## 十七、自迭代 LOOP 的收斂與停止機制

「直到符合用戶要求」不能被實作為沒有終止條件的無限 LOOP。

建議採用以下工程狀態機：

BASELINE

OBSERVE

DIAGNOSE

REPAIR

VERIFY SAME ORACLE

IMPROVED

合併並繼續

REGRESSED

拒絕並回滾

PLATEAU  
升級 RCA／LOOP B

BLOCKED  
記錄無法閉合原因

---

**ACCEPTED**

全部固定驗收條件真正滿足

### 17.1 每次迭代必須產生可量測的改善

不能只紀錄：

> 本輪已改善材質及光照。

必須記錄改善前後的實際畫面、缺陷消除證據、效能變化、Oracle digest、Build digest，以及哪些既有能力受到回歸檢查。

### 17.2 停滯處理

建議初始策略：

| 狀態 | 處置 |
|--------|--------|
| 連續改善 | 繼續 LOOP A |
| 連續三輪無顯著改善 | 啟動深度 RCA |
| 同類缺陷跨資產重複出現 | 啟動 LOOP B |
| 缺少必要技術能力 | CKRS＋SBB 外部能力研究 |
| 修改造成品質退化 | 回滾至 LKG |
| 達到預算上限仍未達標 | BLOCKED，不宣告完成 |
| 全部固定要求滿足 | ACCEPTED |

三輪停滯是候選初始策略，正式設定應根據圖形測試成本與缺陷類型調整。

**任何模型或 LOOP 架構都不能保證必然收斂至任意指定的美術品質。** 正確工程設計是持續尋找經證據支持的改善，在無法改善時明確暴露能力缺口，而不是無限消耗 Token 或降低驗收標準。

---

## 十八、完整工程施工規劃

建議將本輪研究整合至前回合 PGF × AVD 升級工程，不另起一套平行 AMBP 或控制面。

### Phase 0：治理與版本基線

| WP | 工作項目 | 優先級 |
|--------|--------|--------|
| VQ-WP00 | AES 0.11.0 與 CNPGP 相容性遷移 | P0 |
| VQ-WP01 | 修補 R-A1／R-A2 驗收證據缺口 | P0 |
| VQ-WP02 | Owner Art Contract 與 Oracle Lock | P0 |
| VQ-WP03 | Saltline Reference Benchmark Pack | P0 |

### Phase 1：客觀圖形驗收基礎

| WP | 工作項目 | 優先級 |
|--------|--------|--------|
| VQ-WP04 | PGF Capability Oracle | P0 |
| VQ-WP05 | Asset Observatory | P0 |
| VQ-WP06 | Game Journey Observatory | P0 |
| VQ-WP07 | Visual Provenance Map | P0 |
| VQ-WP08 | Playwright／Godot Capture Adapter | P0 |
| VQ-WP09 | FLIP／OpenCV 影像分析 | P0 |
| VQ-WP10 | GPU Frame Debugger 整合 | P1 |

### Phase 2：AI 美術評審與校準

| WP | 工作項目 | 優先級 |
|--------|--------|--------|
| VQ-WP11 | DeepSeek Vision Adapter | P0 |
| VQ-WP12 | AVD Design／Critic／Blind 隔離 | P0 |
| VQ-WP13 | Visual Defect Injection | P0 |
| VQ-WP14 | Visual Judge Calibration | P0 |
| VQ-WP15 | Owner Preference Anchors | P0 |
| VQ-WP16 | Pairwise／Non-inferiority Oracle | P0 |

### Phase 3：自主品質改善

| WP | 工作項目 | 優先級 |
|--------|--------|--------|
| VQ-WP17 | Visual Defect Record＋RCA | P0 |
| VQ-WP18 | Parametric Optimization Adapter | P1 |
| VQ-WP19 | Candidate Worktree＋LKG | P0 |
| VQ-WP20 | LOOP A EDL 改善閉合 | P0 |
| VQ-WP21 | LOOP B 共通能力演化 | P0 |
| VQ-WP22 | Reward Hacking／Oracle Tamper 負測 | P0 |

### Phase 4：三層實戰驗收

| WP | 工作項目 | 優先級 |
|--------|--------|--------|
| VQ-WP23 | Saltline 程序化圖形複刻驗收 | P0 |
| VQ-WP24 | Windforge 美術重製與回歸 | P0 |
| VQ-WP25 | 未見原創遊戲 Holdout | P0 |
| VQ-WP26 | FSAR 全量獨立審查與交付 | P0 |

共 27 個候選 Work Packages。正式編制時應與既有 PGF、AVD、Observatory 工作包去重合併，而非機械式新增 27 個平行工作項。

---

## 十九、最終三層實戰驗收

[![Ghost Recon Breakpoint Preview - Breaking Down Ghost War 2.0 - Game Informer](https://images.openai.com/static-rsc-4/C7bAkDVJAzluo0jrgUf1zobhab4KLRVFQWMETtqhlTrHOS2E423RXyzBJc_Qi6xW03R7jyLlSGlD0vH1c11Ta0mfe28XMuGfpDI_Ov8fMpaM7Az9sLwtnxtgoak3J4J6iobGDDTuwbJ4_0k4NGGRatNBXHKiELlTcmMo6CfMrvh-4b41S0IGt0z5tBimeFk-?purpose=fullsize)](https://gameinformer.com/preview/2019/08/19/breaking-down-ghost-war-20)

**第一層：Saltline 技術複刻**

證明 CODEX＋DeepSeek 能夠以程式碼重建同級圖形技術、資產結構、材質、光影、天候與動態效果，並透過參照驗收證明品質。

---

[![Showcase: Stylized Adventure Village | N-hance School](https://images.openai.com/static-rsc-4/NQuihDy-Stps9bnSoYynpOHFIcSRCp5WzCdQIF8oe2ptwmdcNTL-2_AGu5FA6wqZzGpw2ST169Qh8a4tG3wC4Y8rBAzeGVAjQIv0ANZMl-ELJfgkuoDjVls6_VkF7Mmt1ZvIV-CcfS8Fy2uAvIBwFeXA_ce7fKaSd5a7MvBWJuGRCrHWWd8ww6YxiXYMmEne?purpose=fullsize)](https://nhance-school.com/articles/gallery-village)

**第二層：Windforge 美術重製**

保留既有遊戲玩法與功能，以升級後 PGF、AVD、VQEL 改善美術品質，證明同一 Oracle 下的實際改善與無功能回歸。

---

[![Steam Community :: Witch It](https://images.openai.com/static-rsc-4/xHFEq324bnj0pT_ha0O8x0Dp57FCeap2M-PToUcqZ-2mhybRWphcxLstZ7Tc2e_1WkJzM1ubSlw-VOFsVuzBJMokOHdFwsC-tXgb2AdnpmnlLBqYObJdoyK2-m8yEXayq-WiX36y0wqIPjLEm3AJAS8-TXqppgdCQ6Hk9RBzcV8B__lFF3VK5F-1W_mUup3O?purpose=fullsize)](https://steamcommunity.com/app/559650/)

**第三層：未見原創遊戲**

使用未參與能力調整的封存題材、美術要求、場景及 Seed，證明 CNPGP 具備可遷移的專業圖形生產能力，而非只擅長複刻 Saltline。

第二、第三層圖片為題材示意，不是現有 CNPGP 遊戲的實際截圖。

只有三層均通過，才能建立有實質證據的「泛用 AI Code-Native 專業圖形遊戲生產能力」結論。

---

## 二十、互動式驗收模擬：AI 是否真正改善交付品質

以下模擬 VQEL 如何區分「分數提高」與「真正達成品質改善」。

### 單輪品質改善驗收模擬器

改善前品質

改善後品質

改善前品質分數

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 0 至 100

改善後品質分數

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 0 至 100

---

改善前 GPU 幀時間

ms

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 5 至 40
>
> **調整幅度：** 0.5

改善後 GPU 幀時間

ms

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 5 至 40
>
> **調整幅度：** 0.5

- [ ] 改善前後使用相同 Oracle \(目前的選取項目無法使用。)

- [ ] 封存 Holdout 驗收通過 \(目前的選取項目無法使用。)

- [ ] 發生功能或圖形回歸 \(目前的選取項目無法使用。)

---

品質變化

GPU 幀時間變化

# ms

**候選修正裁決**

示範採品質改善 ≥2 分、GPU 幀時間 ≤16.67ms 等條件。實際驗收應使用經校準的最小改善量、統計不確定性及指定硬體的完整幀時間預算。

這種驗收方式的價值在於，Agent 即使成功將畫面品質分數提高，也必須同時證明改善沒有造成回歸、沒有變更 Oracle，並能在未見場景中成立。

---

## 二十一、最終客觀鑑定與工程裁決

| 研究項目 | 裁決 | 信心 |
|--------|--------|--------|
| AI 透過真實遊戲畫面回饋改善程式碼 | 採用 | 高 |
| AI 單獨以主觀美感評分完成驗收 | 不採用 | 高 |
| 參照作品品質達成度驗收 | 採用 | 高 |
| 成對盲測及順序交換 | 採用 | 高 |
| 缺陷注入及評審模型校準 | 強制採用 | 高 |
| FLIP 等感知差異工具 | 採用於適當場景 | 高 |
| 多目標參數最佳化 | 採用 | 高 |
| Visual Provenance Map | 建議施工 | 高 |
| DeepSeek V4.1 Flash 原生視覺輸入 | 官方確認 | 高 |
| DeepSeek 已具備專業遊戲美術評審準確率 | 證據不足 | 未確認 |
| AES 作為唯一工程控制面 | 採用 | 高 |
| CNPGP 已達 Saltline 級 | 現有證據不支持 | 高 |
| 無限自迭代保證達成任意美術品質 | 不成立 | 高 |

### 最重要的五項工程升級

依照對任務目標的實際價值排序：

---

## 二十二、CKRS 研究執行與證據邊界

本輪已實際讀取並使用 CKRS 0.6.0 的 `research` 與 `technical-investigation` Skills，採用其研究方法進行近期文獻檢索、REPO 版本比對、證據分級、反證分析及工程規劃。

直接重新取得的 REPO 原始定位：

| REPO | README Blob SHA |
|--------|--------|
| CNPGP | `2cf101cc99ac6fff209b545638f86ced24bfe3a1` |
| AES | `b791f1301b2e667f161d0ada1a4873eff728831b` |

**CKRS 本輪研究狀態：LIMITED。**

必須如實揭露以下限制：

- 已使用 CKRS Skills，但目前未取得可直接執行完整 CKRS CLI Runtime 的環境，未完成正式 JIT DAG、Evidence Verify、Report Audit 及 Manifest Verify 收據。
- 已取得 2026 年 11 月至 12 月的相關研究及技術專欄，但未完成所有影片、論壇討論、工具近期 Release、Issue、PR 與社群熱度的全面統計，不能宣稱全部推薦工具均為近兩個月最高熱度工具。
- 兩個 REPO 已重新讀取 README，但未逐一重新執行所有原始測試、程式碼及證據檔案。
- DeepSeek 原生圖像輸入已獲官方文件支持，但本輪未實際呼叫該模型完成專業遊戲美術評審校準。
- 本輪未實際渲染 Saltline 或 CNPGP 遊戲，也未執行完整 CODEX × DeepSeek 自迭代實驗。
- VQEL、SQA、六層 Oracle、15 個 Visual Hard Gates、27 個 Work Packages、校準樣本數與數值門檻，均為本輪提出的候選工程規格，尚未獲 Owner 正式核准。
- 未修改 CNPGP 或 AES REPO。

因此，本報告提供的是具有研究依據、可直接進入正式工程編制的架構方案，而不是已完成施工的品質驗收系統。

---

# 最終結論

主人，CNPGP 要真正達成 Saltline 級程序化圖形遊戲生產能力，最重要的升級不是單純增加 CODEX 的程式碼生成能力，也不是換用另一個美術視覺模型。

而是建立以下完整因果鏈：

**用戶美術要求**

**可執行的固定美術契約**

**Saltline 級程序化圖形生產**

**真實渲染與遊戲旅程觀測**

**經校準的 AI 視覺評審＋確定性 Oracle**

**可定位至程式碼的圖形缺陷**

**RCA＋CODEX 工程修補＋參數最佳化**

**相同 Oracle 下的真實品質改善**

**AES 驗收、回歸保護與能力沉澱**

最終建議採用的完整技術組合為：

**PGF × AVD × VQEL × Multi-Oracle × PDQS × AES FSCL／FSAR／EDL × CKRS × CODEX × DEEPSEEK V4.1 FLASH。**

其中 CODEX 負責工程施工及根因修補，DeepSeek 負責美術理解與視覺審查，成熟外部工具負責確定性量測，AES 負責防止自我驗收放水及工程失控，CKRS 負責共通技術能力研究與證據支援。

**這套方案的真正目的，不是讓 AI 越來越擅長給自己的作品打高分，而是讓 AI 越來越擅長發現自己作品的真實缺陷、修正造成缺陷的程式碼，並以不可任意修改的證據證明交付品質確實提升。**

這才是 CNPGP 應建立的專業級 AI 遊戲圖形生產與自主品質進化能力。

## Prompt:
2026/12/22 下午10:34:24

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
\
"\
你必須以更高效、更直接、更快完成時間的角度，進行深度研究分析+交叉比對+鑑定評估+網路搜索，朝外界現有可用的「技術選型、工具、素材庫、套件、研究」去進行直接整合/修改/套用，而非以自己重頭訓練、設計、建造為優先，最大化避免重複自造/設計外界現有輪子。

注意，你必須100%以外界的「技術選型、工具、素材庫、套件、研究」為優先，並完全忽略內部現有的「**CNPGP × AES**  」，因為**CNPGP需要進行無歷史設計包袱、100%朝「Saltline 級圖形生產與自主驗收**  **」進行深度重構升級。**

最終你必須提出完整深度工程研究報告+完整可行的方案。
"\
\
任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」、「本篇對話上傳的全部相關資料」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的工程評估 / 鑑定 / 規劃。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/22 下午10:34:25 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨16⁩ 個網站⁩**
>
> 
>
> **檢查 Markdown 標題與工具檔案候選**
>
> 
>
> **檢查 Markdown 標題與工具檔案候選**
>
>
> **已執行工作**
>
> 
>
> **整理並讀取 CNPGP 與 AES 專案 README**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨7⁩ 個網站⁩**
>
> 
>
> 處理時間為 53s

# CNPGP 無歷史包袱深度重構：Saltline 級程序化圖形生產 × AI 自主視覺驗收工程研究報告

研究基準日：2026 年 12 月 22 日
近期研究範圍：2026 年 11 月 1 日至 12 月 22 日
研究方法：CKRS 0.6.0 Research × Technical Investigation
工程原則：External-First、Reuse-First、Code-Native、Outcome-Driven

---

## 一、核心鑑定與工程方向裁決

本輪研究應當與前幾輪採取不同的技術選型立場。

不再以既有 CNPGP × AES 的架構、模組、規格、工作流程為出發點，尋找外部工具來補齊內部能力；而是直接以 **Saltline 級圖形生產能力、遊戲成品視覺品質、AI Agent 自主驗收與迭代改善能力**為最終成果，反向尋找外界已經存在的成熟實作。

**CNPGP 應從自行建造程序化圖形技術基礎，轉型為外部成熟圖形技術、程序化素材庫與自動化品質驗收工具的整合型 AI 遊戲生產系統。**

這項裁決包含以下方向：

| 工程項目 | 本輪重構方向 |
|--------|--------|
| 圖形引擎 | 直接採用成熟外部引擎 |
| 程序化幾何 | 優先重用現成生成器與模型配方 |
| PBR 材質 | 重用成熟材質圖、Shader、程序化紋理庫 |
| 場景與環境 | 重用可參數化的環境生成套件 |
| 光照與後製 | 採用引擎及社群既有實作 |
| 動畫與 VFX | 重用成熟函式庫及效果配方 |
| 視覺監督 | 沿用 DeepSeek V4.1 Flash，不自行訓練模型 |
| 視覺驗收 | 導入既有影像比較、感知評估與遊戲評測技術 |
| 自主迭代 | 重用現成 Agent、測試工具、最佳化函式庫 |
| 工程控制 | 僅建立外部工具之間必要的整合介面 |

重點不是消滅所有自行編寫的程式碼，而是讓 Codex 編寫的程式碼集中於**遊戲內容、藝術設計、技術組合與外部工具尚未提供的差異化能力**，而非反覆重建通用基礎設施。

### 1.1 本輪最重要的新研究發現

近期外部生態已出現更接近使用者目標的整合型專案，例如 ThreeNative，其官方專案提供超過 200 項可參數化程序化素材、素材瀏覽器、城市模組、地牢、地形、生態環境與 LOD 等能力。這類專案比單獨導入數十個底層數學函式庫，更值得優先進行整體能力選型。\[[ThreeNative · AI 3D game engine: Three.js, WebGPU and native](https://threenative.com/?utm_source=chatgpt.com); [GitHub - ThreeNativeHQ/threenative-engine: ThreeNative — a small, vanilla-Three.js-first game framework for WebGPU games. Same source on web and native.](https://github.com/ThreeNativeHQ/threenative-engine/?utm_source=chatgpt.com)\]

此外，2026 年 12 月已有外部開發者公開將 Saltline 延伸為四個任務的遊戲戰役，並維持約 1.7 MB 的單一 HTML 交付形式。這提供了直接重用既有程序化遊戲技術、擴充內容，而非重新建造全部系統的實際案例。\[[Saltline and the 1.4 MB World](https://www.dliangthinks.me/technology/saltline/?utm_source=chatgpt.com)\]

在自主驗收方面，11 月更新的 GameReplica 與 12 月的 AAAWorld 研究，均已提供參考遊戲、實際遊玩、視覺評估及多輪回饋等方法，沒有必要從零發明一套完全封閉的遊戲品質評估理論。\[[GameReplica: A Benchmark for Black-Box Visual Game Replication by Vision-Language Agents](https://borowiecki.dev/pdf/2609.22308?utm_source=chatgpt.com#page=1); [GameReplica](https://qqqqqqby.github.io/GameReplica/?utm_source=chatgpt.com); [AAAWorld: How Far Are We From Generating AAA Games With a Single Prompt?](https://rt.cindy.cat/index.php?q=aHR0cHM6Ly9hcnhpdi5vcmcvaHRtbC8yNjExLjM4ODAwdjEjQTMuRjEw&utm_source=chatgpt.com)\]

---

## 二、重新界定 Code-Native：重用外部素材庫不等於放棄程序化生成

本輪需要消除一個容易造成大量重複工程的限制：Code-Native 不應被解讀為所有圖形算法、Shader、模型生成器都必須由 Codex 自行撰寫。

應當區分四種素材來源。

| 素材來源 | Code-Native 相容性 | 裁決 |
|--------|--------|--------|
| 外部程序化模型生成器 | 完全相容 | 優先採用 |
| 外部 Shader、材質生成圖、數學函式庫 | 完全相容 | 優先採用 |
| 透過程式控制 Blender、Material Maker 等工具生成素材 | 相容於建置期 Code-Native | 優先採用 |
| 外部預製 GLB、PNG、掃描材質、音訊 | 不符合嚴格的純程序化模式 | 獨立為可選模式 |

建議將新 CNPGP 的生產能力分成兩種模式，而非將整套系統限制於單一模式。

**Strict Code-Native**

所有遊戲美術素材均可從程式碼、生成配方、參數及種子重新生成。

Saltline 技術複刻與泛用能力驗收的主要模式。

---

**Accelerated Hybrid**

允許使用具合法授權的外部模型、材質、動畫與音訊，並以程式碼完成整合、修改、變體及場景生成。

以最快速度達到高品質遊戲成品的可選生產模式。

兩者共享相同的渲染、場景、遊戲測試及美術驗收工具。

本輪以 Strict Code-Native 為主要工程驗收標準；Hybrid 不得被用來掩蓋程序化圖形能力的不足。新增 Hybrid 模式屬於本報告提出的工程建議，尚非使用者已核准的需求變更。

## 三、近期外部技術生態研究：真正值得直接重用的成果

### 3.1 Saltline：從研究對象轉為技術參考庫

[meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)（2026-11-11）已經提供相當深入的程序化圖形實作分析。

其技術核心並不是某種尚未公開的突破性圖形算法，而是將成熟圖形技術有效組合：

- 語義化零件組裝、幾何合併、頂點色及參數化模型。
- GPU 程序化 PBR 紋理烘焙與材質快取。
- 程序化標誌、文字、貼花及圖集。
- 光照、陰影、天空、濕潤表面、雨水、霧氣及後製。
- 程序化動畫、粒子效果、音訊合成及效能管理。

第三方拆解記錄顯示，其高畫質設定下的 1600×900 標題場景約有 307 draw calls、187 萬三角面、137 張紋理與 107 個 Shader programs；場景包含 298 個道具及 96 個圖集標籤。這些是外部研究者的觀測結果，不是本輪自行量測的數據。\[[How Saltline, a Three.js FPS, generates every asset in code](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)\]

[![Docked](https://images.openai.com/static-rsc-4/w4KmEefQswMO6vclU1d_TVULu_ZvjsGfbF7st8DL4C9eiWpcuas80tEHlGfUm6w8QYnDmSn3hLNpdaUfCA6IENti7xo9_X97uZ0GmwkjVGlMJ6iE194hzh5s6bBD2-2DG1TFhyNwd4bY1zvmdN2ouZmk934KdDBbOyZaATt9QL4iJ-S0w-vRgo_CGpdALf5s?purpose=fullsize)](https://store.playstation.com/en-us/concept/10010640)

Saltline 場景：工業環境、材質與光照整合參考

[![Cargo by River Banks](https://images.openai.com/static-rsc-4/TcoMhiU4mpoiovMG0h8SC6MLTC8dw6js1sbs-0uh4S5eUzeK_3KezH-89u3dLz_8dJjMcmiRkdmMukEi1aOy58fPdUQTdT_HpmeCrq-nbe-uRC3L-Dfo8k8pL1u2xCc_EB4WgiSMg1oWdi0gHrqFt-q8-ktnk4OmzbIsUfTmaRA_-72eN0oIvl9S6tp6_5vd?purpose=fullsize)](https://river-banks.itch.io/cargo-polygon)

Saltline 表面細節、濕潤材質與場景密度參考

直接重用的正確方式是建立外部技術參考集，包含算法解釋、已知實作位置、視覺效果及對應的成熟替代套件。

**Saltline 應作為技術能力與視覺品質的 Benchmark，而不是要求 Codex 再獨立發明一次所有算法。**

Saltline 原始程式碼及第三方封存版本的重用授權尚未確認，因此不能直接將公開可讀等同於可自由複製。未確認授權的部分應採用成熟開源替代實作。

---

### 3.2 ThreeNative：優先重用程序化素材生產能力

[![Following the Stylized Trend in Video Games](https://images.openai.com/static-rsc-4/2ONZKFTsUI6uRNJb7Ci4wvDv-cPLg1U6H9koh9CPZr4zAnbYVYVgpmM6Xxg4hbh65XcXRYe5P9uDopdYMOgN89C6MEuTCWWKN35GNEr8FQZlUovmbq7Wcj6H77i-7J1PKBIjmyNgyk6J_0RJhs6FsSRBFA5fELdehojIyIfGmCzWdrPynpQzT_vlZ5Og_9rK?purpose=fullsize)](https://80.lv/articles/following-the-stylized-trend-in-video-games)

**ThreeNative**

[github.com](https://github.com/ThreeNativeHQ/threenative-engine/?utm_source=chatgpt.com) · [threenative.com](https://threenative.com/?utm_source=chatgpt.com)

裁決：P0 素材庫與生成器優先候選；不直接替換主渲染引擎。

ThreeNative 是本輪最值得深入導入的外部程序化素材庫候選之一。

| 外部既有能力 | 對新 CNPGP 的價值 |
|--------|--------|
| 53 件 Stylized Biome Kit | 快速建立風格化環境 |
| 75 件城市模組 | 建築與街道組裝 |
| 51 件地牢模組 | 室內關卡及地下環境 |
| 28 種樹木 | 植被資產與 LOD |
| 12 種生態地形環境 | 地貌與岩石組合 |
| 素材瀏覽器 | Agent 素材預覽與選型 |
| Seed／Theme／LOD | 可重現生成與變體 |
| Native／Web 執行能力 | 後續多平台擴展 |

官方資料同時列出 2026 年 11 月的效能比較，以及 WebGPU、原生桌面執行等實作成果。這些是專案自身提供的測試結果，不能直接視為新 CNPGP 的實際效能。\[[ThreeNative · AI 3D game engine: Three.js, WebGPU and native](https://threenative.com/?utm_source=chatgpt.com); [GitHub - ThreeNativeHQ/threenative-engine: ThreeNative — a small, vanilla-Three.js-first game framework for WebGPU games. Same source on web and native.](https://github.com/ThreeNativeHQ/threenative-engine/?utm_source=chatgpt.com)\]

特別注意：ThreeNative 部分植被使用 CC0 掃描材質，並非全部純程式生成。因此應將其素材逐類分流，純生成器進入 Strict Code-Native，依賴掃描素材者進入 Hybrid。

最有效率的做法不是 Fork 整套 ThreeNative 再自行維護，而是重用其符合授權、依賴與生成要求的素材模組。

---

### 3.3 Material Maker：直接取得成熟程序化材質工廠

[![Material Maker – Godot Engine](https://images.openai.com/static-rsc-4/mCABA89k-qiQjMpRtC69aQ1BkURTKLdUIeAD1FF6RirQzjQ6EOYakFPGNlGshf_37bsWBTyOFerTMjOvzOnZxqhQNz0VNgMoR5sZqhTRrCwBLlmKcKrPGH29hynEqfS5BQcKr-7sJslXmmOJqiEYtajlhlv1QNsWM6rcEEJIPTuEZZZXjccvGK7VBTp5OSy-?purpose=fullsize)](https://godotengine.org/showcase/material-maker/)

**Material Maker**

[materialmaker.org](https://www.materialmaker.org/?utm_source=chatgpt.com) · [github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com)

裁決：P0，建置期程序化 PBR 材質生產首選。

Material Maker 已提供超過 200 種節點，以及數百個社群材質、節點、筆刷與環境資源。其程序化圖可以組合 GLSL，生成多種 PBR 通道，並輸出至其他遊戲引擎。\[[Material Maker](https://www.materialmaker.org/?utm_source=chatgpt.com)\]

近期 2026 年 12 月的 Agent 創意工具鏈研究文章，也特別將其列為適合 Agent 操作的確定性材質工廠，指出 CLI 材質匯出能力。\[[17 Repos, 476K Stars: The Agent Creative Stack](https://agientry.com/en/articles/open-source-creative-pipeline-17-repos?utm_source=chatgpt.com)\]

這直接解決前輪 PGF 規劃中相當大量的材質基礎工程。

Codex 不應再從零建造以下系統：Noise Graph Editor、材質節點執行器、PBR 材質預覽器、材質匯出器、通用紋理生成框架。

Codex 應該做的是選取現有材質圖、修改參數、組合節點、生成變體，以及將結果整合至遊戲。

---

### 3.4 Procedural Texture Lab：Runtime 程序化材質候選

[![There is a new FREE procedural node texture material editor with tons of CC PBR materials ;) | GameDev.net](https://images.openai.com/static-rsc-4/EBOtpALbo2kcLnaHSi2duzBvU6EbZhmq1L7bcC3PEq1VP9kFBzO8xJpDxIGrOZqwutjU36pSxLAnZ5y6SW61GBDq5N5G16XDjGsqUOCti7iFkrASZVfTY3Ufo053FA2olYISUKD-v_YI_nAqIBTco2eHmfxpnQirWxzy6GOPXbvfR5Ktd2-YnMnCRpxwzXDb?purpose=fullsize)](https://gamedev.net/forums/topic/720069-there-is-a-new-free-procedural-node-texture-material-editor-with-tons-of-cc-pbr-materials/)

**Procedural Texture Lab（PTL）**

[github.com](https://github.com/danielsobrado/drusniel-procedural-textures?utm_source=chatgpt.com)

裁決：P1，Runtime 材質生成優先研究候選。

PTL 已提供 Three.js 材質整合、WebGPU／WebGL 後端、分層程序化表面、材質配方、烘焙與匯出能力。其 `.ptl.json` 配方形式尤其適合 Agent 直接修改。\[[GitHub - danielsobrado/drusniel-procedural-textures: Material laboratory for building layered procedural textures](https://github.com/danielsobrado/drusniel-procedural-textures?utm_source=chatgpt.com)\]

與 Material Maker 的差別是，PTL 更接近 Saltline 在遊戲 Runtime 直接生成材質的方向。

| 比較 | Material Maker | PTL |
|--------|--------|--------|
| 成熟度定位 | 成熟材質製作工具 | 新興程序化材質 Runtime |
| 主要使用方式 | 建置期生成與匯出 | Runtime／建置期 |
| 社群材質庫 | 已有大量素材 | 尚未建立同等成熟度證據 |
| 導入優先級 | P0 | P1 |
| 自行重造材質引擎 | 不需要 | 不需要 |

兩者不需要被包裝成另一套自製通用材質引擎。

---

### 3.5 GeoMeshy：AI Agent 專用程序化模型生成與驗收

[![“Generate a detailed… – Descarga el modelo 3D gratis | Meshy](https://images.openai.com/static-rsc-4/hxCmaTQ5pteWkrHx2Lo4MJAAyxUjWjdOi2w105uuFm3LTFl1nqLiCSLSTvINaFFADB0PCNdM9dAE5H5GODFEpHeutYvXHRZH_lrFp_csvPFdWDoukVD6JTc0LR_Yre7onRORJdgzW39VcsB4UMy_EmN8aISYfShhPJDvQOeCW-Lq_8Su1PIPbtKVpcAYiGw9?purpose=fullsize)](https://www.meshy.ai/es/3d-models/Generate-a-detailed-3D-AI-model-of-a-dynamic-construction-site-designed-for-parkour-featuring-scaffolding-barriers-ramps-and-urban-obstacles-for-fluid-movement-and-stunts-v2-01956c8c-3e81-735d-aa17-c5ec24b41d1b)

**GeoMeshy**

[github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)

裁決：P1，特殊道具及程序化模型生產候選。

GeoMeshy 已經實作前輪規劃中相當重要的多項能力：

| 既有實作 | 可減少的自行工程 |
|--------|--------|
| 可讀取的幾何描述語言 | 自製模型 DSL |
| 具名模型零件 | 自製零件組裝框架 |
| Seed 可重現生成 | 自製生成管理器 |
| CPU 多視角渲染 | 自製基礎模型驗收器 |
| 幾何與尺寸檢查 | 自製部分模型 QA |
| GLB／OBJ／STL 匯出 | 自製模型交換格式 |

2026 年 12 月 6 日，開發者在 Reddit 公開分享該專案，其中一篇取得約 99 個正向投票，另一篇約 37 個。這是近期社群關注的直接證據，但尚不足以證明它已成為成熟業界標準。\[[I wanted to create 3D game assets without spending a fortune on AI generators, so I built a Python engine that lets coding agents model them from scratch.](https://www.reddit.com/r/coolgithubprojects/comments/1yeo78d/i_wanted_to_create_3d_game_assets_without/?utm_source=chatgpt.com); [What if Claude Code could build entire 3D worlds without Blender? I built an open-source toolkit to explore exactly that.](https://www.reddit.com/r/claudeskills/comments/1yenl4t/what_if_claude_code_could_build_entire_3d_worlds/?utm_source=chatgpt.com); [GitHub - LucasLuchetta/GeoMeshy: Game-ready 3D models written as code by AI agents. No image or 3D generators, no Blender, no GPU.](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com)\]

值得注意的是，近期社群文章仍描述 Python 版本，而現行 GitHub README 已描述 Rust 幾何引擎與 Rhai。導入時應以實際鎖定版本的文件為準，不能混用舊版教學與新版 API。

---

### 3.6 Mirage Engine：直接重用 Code-Only 世界生成方法

[![世界初のAIネイティブUGCゲームエンジン「Mirage」発表！　ユーザーがリアルタイムでワールドを生成してプレイ可能](https://images.openai.com/static-rsc-4/BNirvRcs_-e-MdOzAmj8UhV3P1bO3QZi1eJsFIN9-xLo-fHooeXS6lIGnSYs0XMtutfOC6Q5Hv7o3ZWRaLBUbTWHK4zBatZUnX-nGAQoqqwJp72viZpgjCXAeDk7E6y4rPiTL7PGdx_sCjfOScRlCIiQuufatTq0FpPTZxxn3mWZjcaVEPfDas-1--Cg7R-5?purpose=fullsize)](https://cgworld.jp/flashnews/01-202507-Mirage.html)

**Mirage Engine**

[github.com](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com)

裁決：P1，選擇性重用世界生成模組，不作為核心依賴。

Mirage 的設計方向與使用者目標高度相符：AI Agent 透過程式碼建立完整城鎮及地形環境。

但目前 GitHub 顯示其仍為 pre-alpha，約 22 stars、4 forks。\[[GitHub - paraldaMeta/mirage-engine: A code-only world engine for AI agents: build whole towns and landscapes in three.js as code (pre-alpha)](https://github.com/paraldaMeta/mirage-engine?utm_source=chatgpt.com)\]

因此本輪不將它視為已成熟的全功能生產引擎，而是將它列為值得提取世界生成配方、場景組裝方法及 Agent 操作方式的外部候選。各模組授權仍須分別確認。

---

## 四、圖形引擎重新選型：不受歷史架構限制

本輪不以既有 Godot、CNPGP 或 AES 的技術綁定為選型條件。

評估依據是達成 Saltline 級能力所需的技術距離、AI 程式碼控制能力、外部程序化素材相容性及完成時間。

| 引擎 | Saltline 技術接近度 | 主要優勢 | 裁決 |
|--------|--------|--------|--------|
| Three.js | 最高 | 與 Saltline 同技術基礎，程式控制直接 | **P0 主渲染引擎** |
| Babylon.js | 高 | 完整 3D 引擎、Inspector、成熟渲染功能 | P1 替代路線 |
| Godot | 中 | 完整遊戲引擎、原生桌面、成熟工具 | P1 原生遊戲路線 |
| ThreeNative | 高 | 程序化素材、WebGPU、原生平台 | 素材模組優先 |
| PlayCanvas | 中高 | Web 3D、成熟渲染與編輯器 | 暫不導入 |
| Unreal Engine | 中低 | 高階圖形品質與完整工具 | 不作本輪主線 |
| Unity | 中低 | 完整商業生態 | 不作本輪主線 |

近期 12 月的外部 Web 遊戲引擎比較也區分 Three.js 作為渲染函式庫，與 Babylon.js、PlayCanvas 等較完整的遊戲引擎。\[[Web Game Engines: Three.js vs Babylon.js vs Phaser vs PlayCanvas](https://ai-game.dev/blog/web-game-engines-comparison?utm_source=chatgpt.com)\]

Babylon.js 9 已具備 Clustered Lighting、Volumetric Lighting、Frame Graph 等成熟能力。它是有效的替代選項，但本輪沒有充分理由為了重現 Saltline 的能力而增加 Three.js 至 Babylon.js 的移植成本。\[[Announcing Babylon.js 9.0](https://blogs.windows.com/windowsdeveloper/2026/03/26/announcing-babylon-js-9-0/?utm_source=chatgpt.com)\]

### 最終主線裁決

**Three.js + TypeScript + Vite + WebGL2。**

WebGPU 保留為後續升級方向，不應成為首次達成 Saltline 級品質的前置依賴。

同樣不應強制首版支援所有引擎、所有平台及所有遊戲類型。這會使原本追求高效率的重構再次變成大型通用引擎研發工程。

---

## 五、完整 External-First 技術工具鏈選型

以下將外部工具分為四個工程層級：

- **P0**：直接列入首版整合主線。
- **P1**：有明確能力需求時導入，不阻塞首版。
- **P2**：特殊遊戲需求才採用。
- **REJECT**：本輪不採用該建造方式。

P0 代表本報告的選型建議，不代表工具已經安裝、完成相容性驗證或取得正式工程資格。

### 5.1 程序化幾何與模型生成

| 外部技術／工具 | 直接重用能力 | 優先級 |
|--------|--------|--------|
| [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | 基礎幾何、曲線、Extrude、Lathe、Instancing | P0 |
| Three.js BufferGeometryUtils | 幾何合併、頂點處理 | P0 |
| ThreeNative Procedural Assets | 現成環境與建築生成器 | P0 |
| [docs.blender.org](https://docs.blender.org/api/current/?utm_source=chatgpt.com) | 複雜建置期模型生成 | P0 |
| Blender Geometry Nodes | 可重用程序化模型配方 | P0 |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 穩健幾何布林運算 | P1 |
| [github.com](https://github.com/gkjohnson/three-bvh-csg?utm_source=chatgpt.com) | Three.js CSG | P1 |
| [github.com](https://github.com/gkjohnson/three-mesh-bvh?utm_source=chatgpt.com) | 空間加速與幾何查詢 | P1 |
| GeoMeshy | Agent 專用模型生成與檢查 | P1 |
| Mirage Engine | 世界與城鎮生成配方 | P1 |
| [github.com](https://github.com/jasonsturges/three-low-poly?utm_source=chatgpt.com) | 參數化低多邊形模型 | P1 |
| [github.com](https://github.com/zeux/meshoptimizer?utm_source=chatgpt.com) | 網格簡化與最佳化 | P1 |
| [gltf-transform.dev](https://gltf-transform.dev/?utm_source=chatgpt.com) | 模型轉換、壓縮與最佳化 | P1 |

不需要自行建造新的幾何核心、布林運算引擎、模型交換格式或網格簡化算法。

對於複雜建築，外部已有將 Blender Geometry Nodes 移植至 TypeScript、使用 InstancedMesh 組裝建築的實作案例，例如 [github.com](https://github.com/achrefelouafi/BuildingGeneratorThreeJS?utm_source=chatgpt.com)。這種方法適合直接學習與改造，但其現行素材套件包含預製 GLB，不能直接算作純 Runtime 程序化生成。\[[GitHub](https://github.com/achrefelouafi/BuildingGeneratorThreeJS?utm_source=chatgpt.com); [GitHub - achrefelouafi/ProceduralBuildingsThreeJS](https://github.com/achrefelouafi/ProceduralBuildingsThreeJS?utm_source=chatgpt.com); [GitHub](https://github.com/achrefelouafi/BasicProceduralBuilding?utm_source=chatgpt.com)\]

### 5.2 程序化材質、紋理與 Shader

| 外部技術／工具 | 直接重用能力 | 優先級 |
|--------|--------|--------|
| Material Maker | PBR 材質圖與社群素材 | P0 |
| Three.js MeshStandardMaterial | 標準 PBR | P0 |
| Three.js MeshPhysicalMaterial | 進階物理材質 | P0 |
| [github.com](https://github.com/patriciogonzalezvivo/lygia?utm_source=chatgpt.com) | Shader 函式庫 | P0 |
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | 成熟 Noise 算法 | P0 |
| [github.com](https://github.com/stegu/webgl-noise?utm_source=chatgpt.com) | GLSL Noise | P0 |
| Procedural Texture Lab | Runtime 材質配方 | P1 |
| [github.com](https://github.com/AcademySoftwareFoundation/MaterialX?utm_source=chatgpt.com) | 材質描述與交換 | P1 |
| [github.com](https://github.com/glslify/glslify?utm_source=chatgpt.com) | GLSL 模組重用 | P1 |
| MaterialCreator | WGSL GPU 材質節點圖 | P2 |
| Three.js TSL | 新一代 Shader 組合 | P2 |

MaterialCreator 已有即時 GPU 節點圖與 PBR 匯出能力，但目前公開版本為 v0.2，適合保留為新興工具候選，不應與 Material Maker 同時列為核心生產依賴。\[[GitHub - Calla-Ji/materialcreator: A free, open-source, native node-based procedural material authoring tool in Rust.](https://github.com/Calla-Ji/materialcreator?utm_source=chatgpt.com)\]

### 5.3 光照、天空、環境與後製

| 外部技術／工具 | 直接重用能力 | 優先級 |
|--------|--------|--------|
| Three.js PMREMGenerator | 環境光照預濾波 | P0 |
| Three.js Sky | 程序化天空 | P0 |
| Three.js Shadow Maps | 陰影 | P0 |
| Three.js EffectComposer | 後製管線 | P0 |
| Three.js GTAOPass／SSAOPass | 環境遮蔽 | P0 |
| Three.js UnrealBloomPass | Bloom | P0 |
| Three.js Tone Mapping | HDR 至顯示映射 | P0 |
| [github.com](https://github.com/pmndrs/postprocessing?utm_source=chatgpt.com) | 高效後製替代方案 | P1 |
| Three.js Water／Water2 | 水面效果 | P1 |
| LYGIA | 霧氣、Noise、色彩與光學函式 | P1 |

工程上應直接使用 Three.js 現有光照與後製能力建立第一個高品質場景，而不是先設計新的通用 Render Graph。

EffectComposer 與 postprocessing 應採取擇一策略，避免兩套後製管線同時存在。

### 5.4 場景生成、物理與遊戲生產

| 外部技術／工具 | 直接重用能力 | 優先級 |
|--------|--------|--------|
| ThreeNative | 場景素材與環境生成 | P0 |
| Three.js InstancedMesh | 大量場景物件 | P0 |
| Three.js LOD | 細節層級 | P0 |
| [rapier.rs](https://rapier.rs/?utm_source=chatgpt.com) | 物理、碰撞、角色控制 | P0 |
| [github.com](https://github.com/Mugen87/yuka?utm_source=chatgpt.com) | 遊戲 AI、Steering、感知 | P1 |
| [github.com](https://github.com/isaac-mason/recast-navigation-js?utm_source=chatgpt.com) | NavMesh 與路徑規劃 | P1 |
| [github.com](https://github.com/ecsyjs/ecsy?utm_source=chatgpt.com) | ECS 參考實作 | P2 |
| [gsap.com](https://gsap.com/?utm_source=chatgpt.com) | 動畫與時間序列 | P1 |
| Three.js AnimationMixer | 角色及物件動畫 | P0 |
| Web Audio API | 程序化音訊 | P0 |
| [tonejs.github.io](https://tonejs.github.io/?utm_source=chatgpt.com) | 音訊合成與 DSP | P1 |
| [github.com](https://github.com/KilledByAPixel/ZzFX?utm_source=chatgpt.com) | 程序化遊戲音效 | P0 |

不應為了證明 AI-Native 而要求 Codex 自行撰寫物理引擎、碰撞系統、音訊合成框架或通用尋路算法。

### 5.5 外部素材庫

此處必須區分「生成素材的配方庫」與「已經生成完成的素材庫」。

| 素材庫 | 主要內容 | 適用模式 |
|--------|--------|--------|
| Material Maker Community Library | 程序化材質圖 | Strict／Hybrid |
| ThreeNative Asset Library | 生成器及部分掃描素材 | 逐項分流 |
| Blender Geometry Nodes 社群配方 | 程序化模型 | Strict |
| LYGIA | Shader 函式 | Strict |
| [shadertoy.com](https://www.shadertoy.com/?utm_source=chatgpt.com) | Shader 效果與算法參考 | 依授權 |
| [polyhaven.com](https://polyhaven.com/?utm_source=chatgpt.com) | HDRI、材質、模型 | Hybrid |
| [ambientcg.com](https://ambientcg.com/?utm_source=chatgpt.com) | PBR 素材 | Hybrid |
| [kenney.nl](https://kenney.nl/assets?utm_source=chatgpt.com) | 遊戲素材與 UI | Hybrid |
| [quaternius.com](https://quaternius.com/?utm_source=chatgpt.com) | 3D 模型與動畫 | Hybrid |
| [opengameart.org](https://opengameart.org/?utm_source=chatgpt.com) | 多種類型遊戲素材 | 依個別授權 |

對於最快完成時間而言，Hybrid 素材庫具有非常大的價值。但本輪 Saltline 級程序化能力驗收不得使用預製素材替代應具備的生成能力。

---

## 六、直接重用成熟圖形研究，而非重新發明圖形算法

前輪 PGF 規劃所涉及的 12 個程序化圖形領域，均已有外部成熟技術可供整合。

[![FreeCAD vs SolidWorks — Free Open-Source vs Industry Standard (2026)](https://images.openai.com/static-rsc-4/P_BEXSmGbJeTqYwIpqGoVaH0syTow46zCGfS17KesiVZ0bZ1grWO5ON3qduDiAd1LTE0in9O6yi--mn_UnQt4k9pNzElgxIMJWveSYaToap8M4syKCS1Qkm3Rt88rnL6DYp8natT7W9WvR7PEQXsyw6V7VsDjtOYFJYdjMwRygl_FODq9YIkFzc-bj5Xn7nD?purpose=fullsize)](https://freecad-app.com/blog/freecad-vs-solidworks/)

**幾何與模型**

Three.js、Blender Geometry Nodes、Manifold、ThreeNative。

重用 Extrusion、Lathe、Sweep、Bevel、CSG、Instancing、模組化零件等既有技術。

---

[![Three.js & AI Showcase - AI Concert Visuals](https://images.openai.com/static-rsc-4/KhLfwJKR2UFBzTItoqFo_FbLPZ17ZFyBQAM1gos8WkTzXPslMI66LRtyeFOEQ_9ltYHe9igrt36XLyGqHF3I0uLzQe6KmRfSZ8h8Sl3b7RmWWrYo3SIDgOC0-0DgWTdpwUV8yf3Y02QjKDTqYlc1THbBHFQxkybwiTQXcZB-BkwZhCjWi5RPqRVtEGafvg5C?purpose=fullsize)](https://ai-concert-visuals.com/tech_threejs_ai.html)

**表面與材質**

Material Maker、LYGIA、FastNoiseLite、PTL。

重用 FBM、Voronoi、Domain Warping、Triplanar、Height-to-Normal、PBR 材質通道及表面分層。

---

[![Shipping Containers Collection | BlendAtlas](https://images.openai.com/static-rsc-4/dhlvlW4bI7GyWLBWeETX5bBNg_oe-8u08F11i9V60ROXFskBgD6IbI5NDNVKHB07Y_5INwAsOEpsiu4y7DPKF99BHAUkQObiHCs2c3Qp1iEocALKB-E_pZjg1FmsX9maS6_DX4putjIo6xdGZqxb0h5kH8HR82apo6arzqu0vlvSJP-8FgpF4rhRx4MwkGAD?purpose=fullsize)](https://blendatlas.com/products/shipping-containers-collection)

**細節與貼花**

Canvas2D、Three.js DecalGeometry、Texture Atlas、程序化文字與標誌。

不必為遊戲內文字、警示標誌、磨損、污漬重新建造一套圖形編輯器。

---

[![Sci - Fi Complex Lab | Cosmos by Leartes](https://images.openai.com/static-rsc-4/-lRzCiACqFHFxhLoDQtMTm1AGCyCCqvav3U5n7WtVwUksiciLluH5TrdB16tJIRgTxGKiQPnRION7N_f6N8-RTjuR1FRWoj0JmyAmWTGsycmcBGQbdiMUEdVQVvnMnz1T0VAgPVDYS_wYMMOMwfH7sa-eB8yVu3717bPao9vVhHoroKSI_bK3ycYrS0KBu6f?purpose=fullsize)](https://cosmos.leartesstudios.com/environments/akairo-scifi-complex-lab)

**光照與大氣**

Three.js Sky、PMREM、AO、Bloom、Tone Mapping、Shader 函式庫。

直接組合成熟的環境光照與渲染效果。

---

[![Infinite Lands: Node-Based Procedural World Generator](https://images.openai.com/static-rsc-4/WzEWznfl-HV70Jq8KLe8OnwniZVwPgw4PlumZltyT3YumReOiSADRtX-AD5ce2OoQ2RPQjz-OvYWNcMGa5Oo9h2xjPd6z_4GAnewbMSQJGhmIsK1mivofW6mz78PsZPlnj_pA9Qd839_enZOpLz_SP1QdCJIocEDm_SVjNyspwgMhDFIhiqOuoVhzempevhy?purpose=fullsize)](https://www.gameassetdeals.com/asset/276010/infinite-lands-node-based-procedural-world-generator)

**世界與效能**

ThreeNative、Mirage、InstancedMesh、LOD、meshoptimizer。

重用場景生成、空間配置、批次渲染及網格最佳化。

### 6.1 建立外部技術知識集，而不是內部新理論

| 外部研究／教學 | 直接用途 |
|--------|--------|
| [iquilezles.org](https://iquilezles.org/articles/?utm_source=chatgpt.com) | SDF、Noise、程序化形狀及 Shader |
| [thebookofshaders.com](https://thebookofshaders.com/?utm_source=chatgpt.com) | GLSL 圖形算法 |
| [developer.nvidia.com](https://developer.nvidia.com/gpugems/gpugems/contributors?utm_source=chatgpt.com) | 成熟 GPU 渲染技術 |
| [learnopengl.com](https://learnopengl.com/?utm_source=chatgpt.com) | PBR、光照、陰影及後製 |
| [scratchapixel.com](https://www.scratchapixel.com/?utm_source=chatgpt.com) | 圖形數學與渲染基礎 |
| [threejs.org](https://threejs.org/examples/?utm_source=chatgpt.com) | 可直接參考的執行範例 |
| [threejs-journey.com](https://threejs-journey.com/?utm_source=chatgpt.com) | 系統化 Three.js 技術教學 |
| Blender Geometry Nodes 官方文件 | 參數化模型及生成配方 |
| Saltline 技術拆解 | 多技術整合的完整遊戲案例 |

這些資源不全部是最近兩個月發布，但它們具有成熟技術基礎的價值。

**近期研究應用於發現更好的整合方法；成熟歷史研究應用於避免重新發明已解決的問題。** 不應為了追求新工具熱度，捨棄已經成熟的算法及函式庫。

---

# 七、AI Agent 自主視覺驗收：直接導入外界現成技術

前輪提出了 VQEL、Multi-Oracle、視覺缺陷記錄、視覺評審校準等完整方法。

本輪重新評估後，這些應保留為必要的能力目標，而不應被視為必須從零建造的大型內部子系統。

## 7.1 近期研究的直接工程價值

**AAAWorld - 2026 年 12 月**

[arxiv.org](https://arxiv.org/abs/2611.38800?utm_source=chatgpt.com)

研究涵蓋 1,001 款商業遊戲參考，使用實際遊玩後評估的方式，將遊戲成品與參考品質比較，並分別評估穩定性、可玩性、視覺品質及互動回饋。

其多輪回饋研究亦指出，部分純自動目標式迭代會造成遊戲性退化，而人類回饋取得較好的結果。

**導入裁決：** 重用 Reference Attainment、Play-before-Judge、多維度品質評估及保留測試集的研究方法。\[[AAAWorld: How Far Are We From Generating AAA Games With a Single Prompt?](https://rt.cindy.cat/index.php?q=aHR0cHM6Ly9hcnhpdi5vcmcvaHRtbC8yNjExLjM4ODAwdjEjQTMuRjEw&utm_source=chatgpt.com)\]

---

**GameReplica - 2026 年 11 月 16 日更新**

[qqqqqqby.github.io](https://qqqqqqby.github.io/GameReplica/?utm_source=chatgpt.com) · [arxiv.org](https://arxiv.org/abs/2609.22308?utm_source=chatgpt.com)

提供 25 款遊戲、125 項任務，透過畫面及操作介面觀察遊戲，再實作可執行的複刻版本。

其重要價值是分開評估規則、實作與視覺保真度，避免畫面相似就被誤判為完整遊戲複刻。

**導入裁決：** 重用參考遊戲操作、畫面捕捉、多狀態比較及獨立評審方法。\[[GameReplica: A Benchmark for Black-Box Visual Game Replication by Vision-Language Agents](https://borowiecki.dev/pdf/2609.22308?utm_source=chatgpt.com#page=1); [GameReplica](https://qqqqqqby.github.io/GameReplica/?utm_source=chatgpt.com)\]

---

**GameWorld**

[gameworld-project.github.io](https://gameworld-project.github.io/?utm_source=chatgpt.com)

使用遊戲狀態、座標、分數、生命值及檢查點等可驗證結果，評估 Agent 的遊戲任務表現，而非完全依賴語言模型主觀判斷。

**導入裁決：** 遊戲玩法與任務成功條件直接使用狀態驗證；DeepSeek 專注於視覺及藝術問題。\[[GameWorld](https://gameworld-project.github.io/?utm_source=chatgpt.com)\]

上述研究的方法可以直接借用，但不能將論文中的實驗結果直接當作 Codex × DeepSeek V4.1 Flash 的實際能力證明。

---

## 7.2 完整外部視覺驗收工具鏈

| 工具 | 直接重用能力 | 優先級 |
|--------|--------|--------|
| [playwright.dev](https://playwright.dev/?utm_source=chatgpt.com) | 遊戲操作、畫面捕捉、截圖回歸 | P0 |
| [vitest.dev](https://vitest.dev/?utm_source=chatgpt.com) | TypeScript 單元與整合測試 | P0 |
| [github.com](https://github.com/mapbox/pixelmatch?utm_source=chatgpt.com) | 像素差異與變更定位 | P0 |
| [github.com](https://github.com/NVlabs/flip?utm_source=chatgpt.com) | 人類感知導向影像差異 | P0 |
| [opencv.org](https://opencv.org/?utm_source=chatgpt.com) | 影像分析、區域檢查 | P0 |
| [ffmpeg.org](https://ffmpeg.org/?utm_source=chatgpt.com) | 遊戲錄影、關鍵影格與時域分析 | P0 |
| [github.com](https://github.com/BabylonJS/Spector.js?utm_source=chatgpt.com) | WebGL 渲染除錯 | P0 |
| Three.js Renderer Info | Draw Calls、三角面、資源統計 | P0 |
| [github.com](https://github.com/KhronosGroup/glTF-Validator?utm_source=chatgpt.com) | 模型格式驗證 | P0 |
| DeepSeek V4.1 Flash | 美術、構圖、材質及語義分析 | P0 |
| [github.com](https://github.com/richzhang/PerceptualSimilarity?utm_source=chatgpt.com) | 感知相似度 | P1 |
| [github.com](https://github.com/dingkeyan93/DISTS?utm_source=chatgpt.com) | 結構與紋理感知相似度 | P1 |
| [github.com](https://github.com/chaofengc/IQA-PyTorch?utm_source=chatgpt.com) | 現成影像品質評估模型 | P1 |
| [github.com](https://github.com/facebookresearch/dinov2?utm_source=chatgpt.com) | 視覺特徵比較 | P1 |
| [github.com](https://github.com/mlfoundations/open_clip?utm_source=chatgpt.com) | 圖像與文字語義比較 | P1 |
| [github.com](https://github.com/THUDM/ImageReward?utm_source=chatgpt.com) | 美學及文字對齊輔助評估 | P2 |
| [renderdoc.org](https://renderdoc.org/?utm_source=chatgpt.com) | 原生 GPU Frame Debugging | P2 |

本輪不建議同時導入所有影像評估模型。首版以 Playwright、FLIP、OpenCV、FFmpeg、Spector.js、DeepSeek 即可建立必要的觀測及驗收主線。

### 7.3 不同工具應該負責不同的驗收問題

| 驗收問題 | 首選工具 |
|--------|--------|
| 遊戲能否正常操作？ | Playwright |
| 遊戲規則是否正確？ | Vitest＋遊戲狀態 |
| 相同場景修改後有無退化？ | FLIP＋Pixelmatch |
| 是否存在明顯影像異常？ | OpenCV |
| 材質是否正確呈現？ | DeepSeek＋診斷渲染 |
| 場景是否符合美術要求？ | DeepSeek＋使用者參考圖 |
| 是否存在動畫閃爍與跳變？ | FFmpeg＋時序影格分析 |
| 是否有效使用 GPU？ | Spector.js＋Renderer Info |
| 模型是否有效且可匯入？ | glTF Validator |
| 是否達到 Saltline 級整體品質？ | 參考比較＋完整遊戲旅程＋多項驗收結果 |

最重要的限制是：**FLIP、LPIPS、SSIM 等相似度工具不能直接判定兩個完全不同場景哪一個更漂亮。**

同場景回歸比較與不同場景的藝術品質比較必須分開。

---

## 八、DeepSeek V4.1 Flash：不自行訓練、不重新建造視覺評審模型

依照使用者前輪指定，繼續使用 DeepSeek V4.1 Flash。

DeepSeek 官方 API 已提供原生多模態視覺理解能力，模型識別名稱為 `deepseek-flash`；2026 年 11 月 13 日又開放更多應用 API 能力。\[[Change Log](https://api-docs.deepseek.com/updates/?release=releasing-the-full-suite-of-application-apis&utm_source=chatgpt.com); [Change Log](https://t.co/2tQCayb47Y?utm_source=chatgpt.com)\]

因此，不需要自行訓練新的 VLM、Reward Model、圖形缺陷辨識模型或遊戲美術模型。

建議直接使用既有 API，搭配外部確定性測試工具，形成以下工作分工。

**使用者美術需求＋參考作品**

藝術方向、品質標準、禁止事項

**DeepSeek V4.1 Flash**

Art Direction／素材選型／美術修改建議

**Codex**

搜尋外部實作 → 重用／修改 → 建置遊戲

**外部測試工具**

Playwright、FLIP、OpenCV、Vitest

**DeepSeek 視覺評審**

獨立上下文、盲測、缺陷定位

**品質門禁**

客觀測試＋參考比較＋美術需求

**達標：交付**

**未達標：返回 Codex 修正**

DeepSeek 的設計角色與評審角色應使用不同上下文。這可以減少模型沿用自身設計理由的偏誤，但不能將同一模型的兩次呼叫視為完全獨立的評審者。

不需要自行建立多模型調度平台；Codex 的原生工作流程與直接 API 呼叫足以承擔首版整合。

---

# 九、最大化縮短 AI 自主迭代改善時間

本輪對前輪方案最重要的修正，是不應每次修改都重新執行全部驗收，也不應讓 DeepSeek 不斷對整個遊戲進行昂貴的全量分析。

應採用成熟軟體工程中的分層測試、增量建置、快取、差異比較及參數最佳化。

## 9.1 三層快速迭代

| 迭代層級 | 執行內容 | 觸發時機 |
|--------|--------|--------|
| L1 素材級 | 單一模型、材質、多視角預覽 | 修改素材時 |
| L2 場景級 | 固定相機、局部畫面、效能與光照 | 修改場景或渲染時 |
| L3 遊戲級 | 完整旅程、玩法、動態視覺、回歸 | 里程碑及最終交付 |

例如 Codex 修改生鏽金屬材質，不需要重新玩完整款遊戲。

先生成材質預覽，再檢查使用該材質的物件及場景，最後於整體里程碑執行完整遊戲驗收。

## 9.2 使用現成參數最佳化工具

| 外部工具 | 用途 | 裁決 |
|--------|--------|--------|
| [optuna.org](https://optuna.org/?utm_source=chatgpt.com) | 自動搜尋較佳參數組合 | P1 |
| [pymoo.org](https://pymoo.org/?utm_source=chatgpt.com) | 多目標最佳化與 Pareto Front | P1 |
| [docs.scipy.org](https://docs.scipy.org/doc/scipy/reference/optimize.html?utm_source=chatgpt.com) | 數值最佳化 | P1 |
| [github.com](https://github.com/facebookresearch/nevergrad?utm_source=chatgpt.com) | 無梯度最佳化 | P2 |

這些工具可直接應用於光照強度、曝光、霧氣密度、材質粗糙度、Noise Scale、磨損程度、植被密度、LOD 距離等參數。

不應自行發明一套 AI 美術參數搜尋算法。

以下是示意性的多目標選型方式，並非本輪實測結果。

## 程序化圖形多目標最佳化示意

在 GPU 時間限制內，選擇視覺品質最高的候選配方。

GPU Frame Budget

## ms

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 8 至 26
>
> **調整幅度：** 0.01
>
> **刻度標籤：** 8 - 8 ms · 16.67 - 16\.67 · 26 - 26 ms

數值為工程概念示例，不代表任何工具的實際測試成績。

參數最佳化工具負責搜尋，DeepSeek 負責藝術與語義判斷，Codex 負責結構性修改。

三者的職責不應混為一談。

---

## 十、重新設計自主驗收：只保留四個必要 Oracle

前輪六類 Multi-Oracle 可以進一步簡化。

| Oracle | 驗收內容 | 外部工具 |
|--------|--------|--------|
| O1 Functional | 遊戲功能與程序化能力 | Playwright、Vitest、Validator |
| O2 Visual | 美術、材質、結構與參考品質 | DeepSeek、FLIP、OpenCV |
| O3 Temporal | 動態視覺、動畫、互動旅程 | Playwright、FFmpeg |
| O4 Performance | GPU、CPU、記憶體、回歸 | Spector.js、Renderer Info |

四個 Oracle 是四類驗收責任，而非四個必須自行開發的新引擎。

### 10.1 Saltline 級視覺品質評估

建議保留前輪的七項藝術品質維度。

## Saltline Quality Attainment - 建議評估權重

---

權重是本報告提出的初始工程方案，尚非經使用者偏好校準的正式標準。

不建議讓 DeepSeek 任意輸出一個 0-100 的美術分數後直接驗收。

應先準備參考圖、使用者接受與拒絕的樣本、已知缺陷樣本，再採取成對比較及結構化缺陷檢查。

### 10.2 使用者美術需求如何轉為可執行驗收

只需一份簡潔的 Art Contract，而非自行建造大型美術規格編譯器。

```yaml
art_direction:
  reference: saltline
  style: realistic-industrial
  required:
    - coherent_material_response
    - readable_asset_silhouettes
    - consistent_world_scale
    - atmospheric_depth
    - detailed_environment
  forbidden:
    - placeholder_geometry
    - incoherent_materials
    - excessive_bloom
    - visible_texture_seams
    - inconsistent_art_style

evaluation:
  reference_comparison: pairwise
  require_full_gameplay_journey: true
  severe_defects_allowed: 0
  regression_allowed: false
```

這是可由 Codex 直接讀取的簡單契約示例。

真正需要的功能只有：需求可讀取、驗收標準固定、每輪結果可比較，以及未達標時不得自行宣稱完成。

---

# 十一、新 CNPGP 完整架構：薄整合層，而非大型自研引擎

建議本輪重構的核心設計為：

**External-First Procedural Game Production Stack（EF-PGPS）**

這是本報告使用的描述性名稱，不是外界既有專案，也不需要另外建立同名外掛。

**Owner Intent &amp; Art Contract**

遊戲需求、參考品質、美術偏好

**Codex**

工程生產與修改

**DeepSeek Flash**

美術設計與視覺評審

#### 外部程序化素材生產層

**Three.js Runtime**

Rapier · 動畫 · 光照 · VFX · Web Audio

#### 外部觀測與品質驗收層

**交付判定／Git 回滾／改善迭代**

直接使用成熟工具與 Codex 原生工程能力

此架構不以既有 CNPGP × AES 為依賴條件。

它能獨立建立於乾淨的 TypeScript／Python 工程工作區，使用成熟外部套件直接完成遊戲生產與品質驗收。

---

## 十二、CNPGP 到底還需要自行編寫什麼？

完全不自行編寫任何程式碼並不現實。但需要自行開發的範圍應被限制在外部工具的整合差異及原創遊戲內容。

| 功能 | 自研裁決 |
|--------|--------|
| 渲染引擎 | REJECT |
| 幾何核心 | REJECT |
| Noise 算法 | REJECT |
| PBR 材質引擎 | REJECT |
| Shader 編譯框架 | REJECT |
| 物理引擎 | REJECT |
| 通用 NavMesh 算法 | REJECT |
| 影像相似度算法 | REJECT |
| 視覺評審模型訓練 | REJECT |
| 通用測試框架 | REJECT |
| 通用參數最佳化引擎 | REJECT |
| 自製多 Agent 調度器 | REJECT |
| 自製版本控制系統 | REJECT |
| 外部工具呼叫介面 | 最小必要實作 |
| 遊戲美術配方與內容 | 必要實作 |
| 遊戲專屬玩法 | 必要實作 |
| 素材與遊戲需求映射 | 必要實作 |
| 驗收案例與品質契約 | 必要實作 |
| 跨工具輸出格式轉換 | 最小必要實作 |

### 12.1 建議新工程目錄

```text
cnpgp-next/
├── AGENTS.md
├── package.json
├── pnpm-lock.yaml
├── pyproject.toml
│
├── art/
│   ├── contract.yaml
│   ├── references/
│   ├── recipes/
│   └── palettes/
│
├── adapters/
│   ├── material-maker/
│   ├── blender/
│   ├── procedural-assets/
│   └── deepseek/
│
├── game/
│   ├── runtime/
│   ├── scenes/
│   ├── gameplay/
│   ├── materials/
│   ├── generators/
│   └── effects/
│
├── benchmarks/
│   ├── saltline/
│   ├── art-calibration/
│   └── holdout/
│
├── tests/
│   ├── unit/
│   ├── visual/
│   ├── gameplay/
│   └── performance/
│
├── scripts/
│   ├── generate
│   ├── preview
│   ├── capture
│   ├── evaluate
│   └── build
│
└── evidence/
    ├── captures/
    ├── comparisons/
    └── reports/
```

這個目錄結構只是最小可行的工程組織建議，不應再衍生出大量沒有實際生產用途的內部框架。

---

# 十三、完整工程施工方案：從外部工具直接走向遊戲成品

## 13.1 第一階段：建立可執行的最小工具鏈

| WP | 工程任務 | 直接採用 |
|--------|--------|--------|
| WP01 | 建立乾淨工程工作區 | Git、pnpm、TypeScript、Vite |
| WP02 | 建立 3D 遊戲 Runtime | Three.js、Rapier |
| WP03 | 導入外部程序化素材庫 | ThreeNative、Blender |
| WP04 | 導入程序化材質工廠 | Material Maker、LYGIA |
| WP05 | 建立 Agent 視覺回饋 | Playwright、DeepSeek |

第一階段的交付物不是架構文件，而是一個可操作的 3D 場景，包含外部程序化素材、PBR 材質、光照及 Agent 可讀取的截圖。

## 13.2 第二階段：建立 Saltline 級圖形垂直切片

| WP | 工程任務 | 直接採用 |
|--------|--------|--------|
| WP06 | 工業建築及機械道具 | 外部生成器、Blender 配方 |
| WP07 | 金屬、混凝土、木材、橡膠 | Material Maker 社群配方 |
| WP08 | 磨損、污漬、文字與貼花 | LYGIA、Canvas2D、DecalGeometry |
| WP09 | 光照、天空、陰影、大氣 | Three.js 既有實作 |
| WP10 | 動態效果及音訊 | Three.js、Web Audio、ZzFX |
| WP11 | 效能最佳化 | Instancing、LOD、Spector.js |

這一階段應直接完成一個具備專業美術品質的可遊玩垂直切片，而非只展示孤立的材質球、方塊模型及技術 Demo。

## 13.3 第三階段：直接整合自主驗收

| WP | 工程任務 | 直接採用 |
|--------|--------|--------|
| WP12 | 固定場景及遊戲旅程捕捉 | Playwright |
| WP13 | 畫面差異及缺陷定位 | FLIP、OpenCV |
| WP14 | 動態畫面及時域檢查 | FFmpeg |
| WP15 | GPU 效能與資源檢查 | Spector.js |
| WP16 | 美術參考比較 | DeepSeek |
| WP17 | 已知缺陷與評審校準 | 現成測試框架、參考樣本 |
| WP18 | 自動修正與回歸 | Codex、Git、Vitest |

## 13.4 第四階段：完成真正的泛用能力驗收

| WP | 工程任務 | 交付成果 |
|--------|--------|--------|
| WP19 | Saltline 技術能力複刻 | 完整可遊玩 3D 技術參考作品 |
| WP20 | Windforge 美術重製 | 不同題材的程序化遊戲 |
| WP21 | 未見原創遊戲 | 泛化能力證據 |
| WP22 | 完整回歸及交付 | 可重現建置、驗收結果 |

這 22 個 WP 不需要轉化成數百項內部治理模組。

每個 WP 只需具備明確成果、外部工具、執行命令、實際輸出及驗收條件。

---

## 十四、工程完成時間與優先順序

以一個規模受控的 3D 遊戲、已有 GPU 執行環境、可使用 Codex 與 DeepSeek API 為規劃前提，建議採用以下施工時程。

## External-First 建議施工排程

15 個工程工作日的目標排程，並非已實測工期或交付保證。

---

首個可玩垂直切片目標

# 第 7 日

完整研究型驗收目標

# 第 15 日

這是為了壓縮工程範圍所提出的時間預算，不是聲稱 15 日內必然能達到 Saltline 品質。實際完成時間取決於素材重用程度、授權處理、GPU 環境、Agent 生成品質及使用者美術要求。

最值得採取的策略是**先完成第一個高品質可玩場景，再擴展能力**，而不是先把全部工具安裝完成才開始製作遊戲。

---

## 十五、避免 External-First 變成另一種工具堆砌

外部工具越多，不代表生產能力越強。

建議首版控制在以下主要技術集合：

## 最小主用技術集合

GeoMeshy、Mirage、PTL、Optuna、pymoo 等新興或進階工具，依實際能力缺口逐步加入。

不需要先建立 200 多個工具的完整註冊表，也不需要為每個外部工具設計統一抽象層。

對於只會被一個生產流程使用的工具，直接呼叫其 CLI、API 或函式庫即可。

---

# 十六、與本篇全部上傳資料的交叉比對

本輪已重新開啟專案提供的七份 Markdown 文件，檢視其內容索引、相關章節位置與研究主題，並與前輪研究結論交叉對照。尚未完成七份長篇文件的逐行語義稽核，因此以下屬於主題層級的比對，而非全量文件驗證。

| 專案文件 | 相關定位 | 本輪處置 |
|--------|--------|--------|
| CNPGP\_藍圖.md | §4.2 外部工具採用策略、§5.7 AAF-CN | 保留外部重用目標，不繼承既有施工架構 |
| CNPGP\_討論.md | L4079 起外部工具替換、L6255 起近期工具研究 | 保留成熟工具候選，重新排序 |
| CNPGP 藍圖外部工具整合\_討論.md | L1768 Reuse／Adapt／Build、L1864 工具驗收 | 簡化為實際安裝、執行、消費與授權檢查 |
| CNPGP x AES\_全域升級藍圖.md | §5.1、§5.6、附錄 B 工具矩陣 | 不繼承雙核心及歷史工具治理結構 |
| AES × CNPGP\_E2E＋DOGFOOD+雙LOOP\_討論.md | L1059 LOOP A、L1075 LOOP B | 保留改善目標，不強制繼承其架構 |
| AES × CNPGP\_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案.md | §6.2 現成工具採用、§7 RCA 與修補 | 改以成熟工具及原生 Agent 工作流執行 |
| CNPGP\_PGF &amp; AVD\_重構升級\_討論-1.md | L9517 PGF、L9683 工具鏈、L9810 AVD、L9981 三層驗收 | 保留 Saltline 目標、DeepSeek 與三層驗收；取消自行重建基礎能力的優先地位 |

這次不是將舊藍圖逐項升級，而是從舊資料中提取使用者真正想要的成果，重新尋找達成成果的最短外部技術路徑。

---

## 十七、與最新 CNPGP × AES Repository 的比對

依照專案研究要求，本輪亦重新取得兩個 Repository 的 README。

這項比對僅用於辨識歷史設計包袱，不作為新架構的選型限制。

| 項目 | 現行 CNPGP × AES | 本輪重構方向 |
|--------|--------|--------|
| 核心出發點 | 工程治理與能力註冊 | 可玩遊戲與視覺成果 |
| 工具管理 | 大型 Provider Registry | 最小主用外部依賴 |
| 圖形能力 | 既有能力層與 Runtime | 直接採用外部成熟圖形生態 |
| 工程流程 | 既有 AMBP 與 AES 控制面 | Codex 原生工作流＋成熟工具 |
| 品質驗收 | PDQS、Hard Gates、歷史證據 | Saltline 參考品質＋真實遊戲測試 |
| 改善機制 | 既有雙 LOOP | 直接觀測、修改、回歸 |
| 泛用能力 | 多個內部遊戲 Profile | 不同題材的實際成品 |

### CNPGP 現行狀態

[github.com](https://github.com/shw097-team/CNPGP?utm_source=chatgpt.com)

本輪讀取 README 的 Git blob SHA：

`2cf101cc99ac6fff209b545638f86ced24bfe3a1`

現行版本為 v0.2.2，README 記錄 267 個 Providers，其中 12 個 Selected、255 個 Named、0 個 Qualified、0 個 Active；外部工具授權覆蓋率為 63.64%。

這些數據不能證明現有工具完全沒有被使用，但足以說明工具註冊數量不能直接等同於已取得的生產能力。

### AES 現行狀態

[github.com](https://github.com/shw097-team/AES?utm_source=chatgpt.com)

本輪讀取 README 的 Git blob SHA：

`b791f1301b2e667f161d0ada1a4873eff728831b`

現行版本為 v0.11.0，主要定位為工程控制面，包含大量施工、治理、驗收與證據機制。

AES 所處理的問題與程序化圖形生產並不相同。因此在本輪追求無歷史包袱的前提下，**不應要求先完成 AES 相容性升級，才允許開始 Saltline 級圖形生產。**

兩個 Repository 的既有成果可保留為歷史版本，新的圖形生產方案則在乾淨工作區獨立施工。

本輪未修改或刪除任何既有 Repository。

---

# 十八、最終驗收方案

## 18.1 驗收 A：Saltline 級技術能力

第一個作品必須具備真正的程序化幾何、PBR 材質、環境生成、貼花、光照、動態效果、音訊及效能管理。

驗收重點不是原始碼是否與 Saltline 一致，而是是否能透過外部成熟技術組合，達成同等級的圖形生產能力。

## 18.2 驗收 B：Windforge 美術重製

使用同一套外部工具鏈製作與 Saltline 不同題材的遊戲。

其目的是排除只會複刻工業港口、濕潤材質與特定光照風格的情況。

## 18.3 驗收 C：未見原創遊戲

由使用者或預先封存的任務提供全新遊戲題材與美術要求。

Codex 必須重用前兩個作品中已取得的成熟外部能力，而不是重新建立所有工具。

這三個驗收層級共同回答不同問題：

| 驗收 | 回答的問題 |
|--------|--------|
| A | 能否達到 Saltline 級圖形技術？ |
| B | 能否將技術轉移到其他美術風格？ |
| C | 能否泛化到未見的原創遊戲需求？ |

---

## 十九、最終自主交付門禁

## 最終交付檢查表

/

---

[複製]

此為規劃用檢查表，手動勾選不等於實際工程驗收證據。

任何一項核心條件未通過，都不應以平均分數較高作為放行理由。

同樣，AI 自主迭代不等於保證無限次迭代必然達到目標。當缺陷無法消除、品質不再改善或資源預算耗盡，應明確回報阻斷原因，而非降低驗收標準。

---

# 二十、最終工程鑑定與裁決

## 20.1 是否應自行重頭建立 PGF？

**否決。**

外界已具備足夠多的成熟幾何、材質、Shader、場景生成、渲染及最佳化技術。將其全部重新設計為內部 PGF 基礎設施，並不是最快達成 Saltline 級品質的工程路線。

PGF 應成為外部程序化圖形能力的集合，而不是自研圖形引擎。

## 20.2 是否應自行建立 AVD 視覺模型？

**否決。**

直接採用 DeepSeek V4.1 Flash，結合既有影像分析、感知比較、遊戲操作及效能檢查工具。

不需要重新訓練美術模型，也不需要自行設計新的通用視覺評估算法。

## 20.3 是否應繼續以既有 CNPGP × AES 為工程基礎？

**本輪否決其作為強制前置架構。**

依照使用者指定的無歷史包袱原則，新的程序化圖形生產系統應能完全獨立施工。

不需要先修復既有工具註冊表、AMBP、PDQS、AES 版本綁定及歷史驗收問題，才開始新方案。

## 20.4 是否應採用完整外部引擎？

**採用 Three.js 作為首版主渲染基礎。**

其他引擎保留為替代方案，而不是同時維護多套 Runtime。

## 20.5 是否應直接使用外部素材庫？

**採用。**

純程序化生成器、材質圖、Shader 函式及可重現生成配方，全部列為優先重用對象。

預製素材則依 Strict Code-Native 或 Hybrid 模式分流。

## 20.6 是否能直接利用現成工具建立自主改善閉環？

**能建立具備實際工程用途的閉環。**

Codex、DeepSeek、Playwright、FLIP、OpenCV、FFmpeg、Vitest、Spector.js 及 Git，已覆蓋生產、觀測、缺陷分析、修改、回歸與交付所需的主要工具能力。

需要自行實作的是特定遊戲的整合介面、驗收案例及藝術需求映射，而不是重新建造全部工具。

---

## 二十一、研究完整性與證據限制

(CKRS 研究狀態：LIMITED)

本輪確實讀取並採用了 CKRS 0.6.0 的 Research 與 Technical Investigation Skills，執行了網路研究、外部工具選型、專案文件定位及兩個 GitHub Repository 的直接讀取。

但以下限制必須明確保留：

| 項目 | 實際狀態 |
|--------|--------|
| CKRS Skills 掛載使用 | 已執行 |
| CKRS CLI Runtime | 環境中未找到 `ckrs.py` |
| 正式 CKRS JIT DAG 與 Manifest | 未執行 |
| 2026-11-01 以後網路研究 | 已執行 |
| GitHub、arXiv、技術網站、部落格 | 已取得相關資料 |
| Reddit 社群討論 | 已取得部分近期資料 |
| 近期影片與教學全量研究 | 未完成 |
| 近兩個月全生態工具熱度排名 | 未取得充分統計證據 |
| 七份上傳文件 | 已開啟並進行章節定位，未逐行完整稽核 |
| CNPGP／AES Repository | 已重新讀取 README，未全量審查源碼 |
| 全部候選工具版本與授權 | 尚未逐一核實 |
| 外部工具實際安裝與整合 | 未執行 |
| DeepSeek 實際視覺 API 呼叫 | 未執行 |
| Saltline 級遊戲生產實測 | 未執行 |

此外，EF-PGPS 名稱、Strict／Hybrid 雙模式、22 個 WP、15 日目標排程、四類 Oracle 及品質權重，均為本輪提出的工程設計決策，並非使用者已正式核准的規格。

因此，本報告的高信心裁決適用於**技術方向、重用優先原則與工程範圍縮減**；不能將尚未執行的工具整合與遊戲品質宣稱為已驗證成果。

---

# 二十二、最終建議方案

整合本輪及前輪全部核心研究方向，我建議將 CNPGP 的下一代產品定位重新定義為：

> **以 Codex 為遊戲工程生產主體、DeepSeek V4.1 Flash 為美術設計與視覺監督主體，直接重用外界成熟程序化圖形引擎、素材生成器、材質庫、Shader 函式庫及自動化驗收工具，實現 Saltline 級程序化圖形生產、自主品質改善與完整原創遊戲交付的 AI Code-Native 遊戲生產系統。**

其核心價值不再是擁有多少自行開發的框架、治理模組、能力註冊表或內部算法。

而是：

**能否使用最少的自行開發工程、最成熟的外部技術、最短的生產路徑，持續產出符合使用者要求的專業遊戲成品。**

這才是本輪 External-First 深度重構應採取的最終工程方向。

## Prompt:
2026/12/22 下午10:43:15

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
你必須以完全客觀中立態度，對本篇對話全部規劃、《CNPGP_PGF & AVD_重構升級_討論-1》 & " [https://github.com/shw097-team/CNPGP](https://github.com/shw097-team/CNPGP) "進行深度研究分析+交叉比對+鑑定評估，是否《CNPGP_PGF & AVD_重構升級_討論-1》有高度「價值、必要」性的可用內容，可以抽取+整合，並導入CNPGP進行「**實現 Saltline 級程序化圖形生產、自主品質改善與完整原創遊戲交付** 」的深度重構升級?
"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/22 下午10:43:18 · gpt-6-thinking

我會以《CNPGP\_PGF &amp; AVD\_重構升級\_討論-1》的實際內容為核心，逐項判定哪些能力值得保留、哪些已有外部成熟方案可直接取代，以及哪些不應帶入新 CNPGP；再對照兩個 Repository 的現況與 11 月以後的外部研究，形成可施工的抽取與整合裁決。

目前已找到最關鍵的交叉證據：附件所指出的「驗收語義錯配」不只是抽象疑慮，現行 CNPGP 的 QA 程式確實仍有以截圖存在、顏色數量等代理指標代表美術品質的判斷。這使附件中的「真實畫面驗收、負向案例、獨立美術審查」具有明確的保留價值；我正在把它們與可直接重用的外部工具分開，避免把整份舊架構一併搬入。

另一項重要發現是：附件後段的 PGF 方案已經明確主張「外部工具優先、只在 L3–L5 建立可重用配方」，所以不應把 PGF 整體判定為過時架構。最新外部研究還出現 Kiln 這類直接供 Coding Agent 使用的程序化 3D 生成、渲染審查與 GLB 匯出工具，正好能進一步縮小 CNPGP 必須自行建造的部分。

> **⁨已使用⁩ ⁨Exec⁩、已搜尋網路和⁨已使用⁩ ⁨Github⁩**
>
> 
>
> **列出檔案並搜尋 ckrs.py**
>
>
> **整理 PGF 與 AVD 重構討論標題**
>
>
> **⁨已使用⁩ ⁨Exec⁩和已搜尋網路**
>
> 
>
> **擷取並整理指定討論內容**
>
>
> **檢視 CNPGP 重構文件關鍵段落**
>
> 
>
> **檢視 CNPGP 重構文件關鍵段落**
>
>
> **已執行工作**
>
> 
>
> **檢視 CNPGP 藝術資產與程式碼實作**
>
> 
>
> **檢視 CNPGP 原始碼與資產實作**
>
> 
>
> **檢視並驗證 CNPGP 生成器、原始碼與資產**
>
> 
>
> **檢視 ThreeNative 與 Kiln 原始碼及文件**
>
> 
>
> **解析 Kiln 架構文件與相關程式碼**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨9⁩ 個網站⁩**
>
> 
>
> 處理時間為 2m 12s

# CNPGP × PGF／AVD 深度重構鑑定報告

**研究基準：2026 年 12 月 22 日**
**主要原始資料：《CNPGP\_PGF &amp; AVD\_重構升級\_討論-1》、CNPGP v0.2.2、AES v0.11.0，以及本篇對話前輪研究**
**外部研究期間：2026 年 11 月 1 日至 12 月 22 日**

## 一、核心裁決

**《CNPGP\_PGF &amp; AVD\_重構升級\_討論-1》具有高度工程價值，而且其中一部分內容對達成 Saltline 級程序化圖形生產與自主品質改善具有必要性。**

但裁決並不是整份照搬。

應當採取：

**抽取核心能力與失敗教訓 → 保留有效驗收契約 → 以外部成熟工具實作 → 整合進 CNPGP → 捨棄過度綁定舊架構的施工方式。**

最重要的是，這份文件本身並不完全背離上一輪的 External-First 原則。文件第 9519-9547 行已將 PGF 定義為成熟圖形算法、外部工具與可重用配方的集合，並明確主張：

- L1、L2：以外部成熟圖形技術與函式庫為主。
- L3、L4、L5：集中處理程序化配方、資產家族與完整場景。
- PGF 不應成為另一套自研渲染引擎。

因此，**上一輪「忽略歷史架構、優先外部工具」的主張，與 PGF 文件中最有價值的工程思想並不衝突**。真正需要淘汰的是部分架構耦合與施工負擔，而不是 PGF 與 AVD 的能力原意。

### 最終保留價值總覽

| 內容 | 工程價值 | 必要性 | 裁決 |
|--------|--------|--------|--------|
| Oracle Semantic Mismatch 根因與修補 | 極高 | 必要 | 完整抽取 |
| PGF 五層技術分工 | 極高 | 必要 | 保留並簡化 |
| 60 項程序化圖形能力矩陣 | 高 | 部分必要 | 保留作覆蓋清單 |
| 可執行、可重用的 Visual Recipes | 極高 | 必要 | 核心導入 |
| AVD 獨立美術監督 | 極高 | 必要 | 精簡導入 |
| Reference／Target／Golden 分離 | 極高 | 必要 | 完整導入 |
| 真實畫面與美術負向案例 | 極高 | 必要 | 優先施工 |
| LOOP A／LOOP B | 高 | 必要 | 保留成果責任，簡化流程 |
| Saltline／Windforge／未見遊戲三層驗收 | 極高 | 必要 | 完整保留 |
| AES 特定版本與全套工作流依賴 | 低至中 | 非必要 | 不作圖形生產前置條件 |
| 自建圖形、材質或 AI 評審底層系統 | 低 | 非必要 | 否決 |

這項裁決建立在已重新讀取的附件正文、CNPGP 實際 QA 程式、能力註冊表與公開研究上。工程價值與方向的判斷信心高；實際品質改善幅度仍未有本輪執行數據。

---

## 二、為什麼該文件值得抽取：有直接的程式碼證據

此文件最有價值的部分，並非 PGF 的名稱或 60 項能力分類，而是對**遊戲品質驗收為何會錯誤放行低品質畫面**的技術分析。

文件第 300-438 行指出，過去若干美術品質 Oracle 使用與驗收義務不相符的代理指標。

本輪已透過 GitHub Connector 重新讀取：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/scripts/qa_execution_runner.py?utm_source=chatgpt.com)

Git blob SHA：`26a68296415e74e417796996f8093e27da9a4287`

原始碼中，`no_placeholder` 檢查使用美術報告、資產報告與 Golden Art 數量；`visual_start` 使用渲染報告、影格數與截圖檔存在性。這些檢查能證明部分工程證據存在，**卻無法單獨證明場景沒有 Placeholder，或已具備專業美術品質**。

這是本輪的重要交叉驗證結果。

| 驗收宣稱 | 程式碼檢查內容 | 能否直接證明宣稱？ |
|--------|--------|--------|
| 沒有 Placeholder | 報告 OK、Golden 數量 | 不能 |
| 高品質開場 | 渲染成功、截圖存在 | 不能 |
| 場景可讀性 | HUD 程式碼與截圖證據 | 不能充分證明 |
| 美術無重大缺陷 | 資產狀態與簡單影像指標 | 不能 |
| 完整遊戲流程 | 遊戲狀態、事件與旅程證據 | 能支持流程完成，但不等於美術完成 |

這也解釋了為何單純增加 PDQS 分數、測試數量或驗收收據，不能根治問題。

**必須將「工程有完成」與「視覺真的符合要求」分別驗收。**

此項內容應列為新 CNPGP 第一批實作，而不是放在圖形工具全數整合完成之後。

## 三、逐項抽取裁決：哪些應當帶入新 CNPGP？

### 3.1 P0：必須抽取的八組核心內容

| 原文件內容與位置 | 抽取後的工程責任 | 新 CNPGP 導入方式 |
|--------|--------|--------|
| Oracle Semantic Mismatch，第 300-438 行 | 防止錯誤宣稱美術達標 | 修正既有 QA 判定器、加入反例 |
| AD-VQA 七層，第 1027-1041 行 | 覆蓋技術、語義、美感、場景、動態 | 映射至外部測試工具，不另建框架 |
| 負向案例庫，第 1109-1128 行 | 確保低品質畫面被拒絕 | 建立真實缺陷與合成缺陷測試 |
| PGF 五層架構，第 9517-9571 行 | 外部算法到可玩畫面的責任分工 | 外部 Providers＋生成配方＋遊戲場景 |
| Verified Visual Capability，第 8576-8594 行 | 保存真正能重用的圖形成果 | 生成程式、Seed、渲染、授權、驗收 |
| AVD 審核分工，第 9810-9863 行 | 獨立藝術設計與視覺驗收 | DeepSeek 分離上下文，按需審查 |
| 三層驗收，第 9979-10061 行 | 避免只對 Saltline 過擬合 | Saltline、Windforge、未見遊戲 |
| 雙 LOOP，第 10130-10174 行 | 修好目前作品並改善下一款 | 遊戲缺陷迭代＋跨作品配方沉澱 |

這八組內容彼此互補，合起來才形成完整的生產品質系統。

尤其值得注意：原文件第 10132-10174 行已明確要求 LOOP B 的產物必須是可執行的圖形能力，而不只是更長的提示詞、經驗筆記或 Agent 自評。

這是應完整保留的設計原則。

### 3.2 PGF 五層架構應保留，但不需要五套自研系統

**裁決：保留 L1-L5 作為能力地圖，拒絕為五層分別建立自研 Runtime、Registry、Compiler 或 Agent。**

### 3.3 60 項 PGF 能力矩陣應如何處置？

原文件第 9575-9679 行提出 PG01-PG60：

| 類別 | 能力編號 | 本輪處置 |
|--------|--------|--------|
| 程序化幾何 | PG01-PG10 | 保留全部能力分類 |
| 程序化材質 | PG11-PG20 | 保留全部能力分類 |
| 程序化世界 | PG21-PG30 | 保留分類，按遊戲需求啟用 |
| 光照與渲染 | PG31-PG40 | 保留分類，優先引擎原生 |
| 動畫與動態視覺 | PG41-PG50 | 保留分類，重用成熟動畫工具 |
| 效能、生產與驗收 | PG51-PG60 | 保留分類，直接整合外部工具 |

這 60 項能力的價值，在於避免 CNPGP 將幾個簡單生成器錯認為完整的程序化圖形生產系統。

但文件本身已說明，60 項是候選能力分類，而非 60 套工具或 60 個必須自製的函式庫。因此不能將它轉化為首版全部完成的硬性前置條件。

**保留 60 項能力地圖，首版依三層作品所需選擇實際能力，驗收時只承認真正被遊戲消費且產生可觀察效果的項目。**

---

## 四、新的外部研究對這份文件帶來哪些修正？

本輪找到幾個比原文件單純列出幾何及材質函式庫更直接的外部整合選項。

### 4.1 最重要的新增候選：Kiln

[github.com](https://github.com/instruktlabs/kiln?utm_source=chatgpt.com)

本輪直接讀取其 README 與架構文件。Kiln 已提供 Coding Agent 可直接使用的程式化 3D 資產生產能力：

- JavaScript／TypeScript 可編輯生成程式。
- 幾何、材質與程序化模型 Helper。
- CLI、SDK 及本地 MCP。
- GLB 生成與匯出。
- 多視角渲染預覽。
- 結構驗證與 QA。
- Asset Revision、快取及已知可工作版本保留。
- 配方搜尋與部分成對評估能力。

其架構文件明確列出 `render`、`validation`、`geometry`、`requirements`、`qa`、`arena` 等模組。這些能力高度對應原文件 PGF L2-L4，以及 Verified Visual Capability 的多個欄位。\[[GitHub - instruktlabs/kiln: Build and revise procedural 3D assets with your coding agent. Local MCP server, CLI and TypeScript engine with rendered review, editable source and GLB export.](https://github.com/instruktlabs/kiln?utm_source=chatgpt.com); [kiln/docs/architecture.md at main · instruktlabs/kiln](https://github.com/instruktlabs/kiln/blob/main/docs/architecture.md?utm_source=chatgpt.com); [kiln/docs/install.md at main · instruktlabs/kiln](https://github.com/instruktlabs/kiln/blob/main/docs/install.md?utm_source=chatgpt.com)\]

但最新 README 亦顯示，開發重心正移向後繼專案 Greenware。**Kiln 應列為高優先級技術供體與候選工具，不應未經版本及維護評估就成為唯一核心依賴。**

這項發現進一步支持：CNPGP 不需要先自行設計完整 PGF 資產工作台。

### 4.2 ThreeNative：比單獨堆疊 Runtime 模組更直接

[github.com](https://github.com/ThreeNativeHQ/threenative-engine?utm_source=chatgpt.com)

本輪直接讀取現行 README，其提供 Plain Three.js／TypeScript 的遊戲框架、程序化素材庫、Rapier 物理、遊戲測試及多平台相關能力。

其專案資料聲稱有 200 多項程序化資產及 Agent 可搜尋能力，並提供遊戲 Starter Kits。效能與視覺優勢數據屬開發者自身報告，並非本輪獨立驗證。\[[GitHub - ThreeNativeHQ/threenative-engine: ThreeNative — a small, vanilla-Three.js-first game framework for WebGPU games. Same source on web and native.](https://github.com/ThreeNativeHQ/threenative-engine/?utm_source=chatgpt.com); [@threenative/procedural-environment API](https://threenative.com/docs/api/procedural-environment/?utm_source=chatgpt.com)\]

因此上一輪直接將「裸 Three.js＋多套自行接線」作為唯一預設，仍可進一步改善。

**新裁決：以 Three.js 為技術基準，優先評估現成 Starter／Framework 的直接採用價值；只在不符合 Strict Code-Native 或引入不必要依賴的地方使用底層 Three.js。**

### 4.3 ThreeJS Generator：現成 Visual-to-Code 資產工作台

[github.com](https://github.com/wearywas/threejs-generator?utm_source=chatgpt.com)

此工具已提供可編輯 Three.js 程式、參數控制、視覺預覽、GLB 匯出、版本恢復，以及示範遊戲。其 Codex 連接仍標示為 experimental。\[[GitHub - wearywas/threejs-generator: Generate editable Three.js assets from text, add procedural controls, and export to GLB.](https://github.com/wearywas/threejs-generator?utm_source=chatgpt.com)\]

它與附件 AVD 所要求的「視覺需求 → 程式碼修改 → 真實渲染 → 再修改」高度相符。

但它不能直接取代完整遊戲品質驗收，因為其主要定位仍是資產生成與編輯。

### 4.4 2026 年 12 月的 3D Agent 研究支持多維驗收

**[AgentReconArena](https://arxiv.org/abs/2612.15179)**（2026-12-09）將 3D 重建品質拆分為幾何、物件匹配、布局、視覺保真度及物理穩定性，而不是只看一張圖片。\[[AgentReconArena: Benchmarking VLM Agents on 3D Reconstruction](https://arxiv.org/abs/2612.15179?utm_source=chatgpt.com)\]

**[BlenderArena](https://arxiv.org/abs/2612.19785)**（2026-12-12）進一步把 Topology、UV、材質、Rigging 及下游交付相容性納入專業 Technical Art 驗收。\[[BlenderArena: A Professional-Pipeline Benchmark for 3D Agents](https://arxiv.org/abs/2612.19785?utm_source=chatgpt.com)\]

**[Frontier3DBench](https://arxiv.org/abs/2611.09017)**（2026 年 11 月）評估物件、場景與互動世界的外觀、結構及行為。\[[Frontier3DBench: Benchmarking Coding Agents for 3D Creation across Objects, Scenes, and Interactive Open Worlds](https://arxiv.org/abs/2611.09017?utm_source=chatgpt.com)\]

**[3DSceneBench](https://arxiv.org/abs/2612.25847?utm_source=chatgpt.com)**（2026-12-16）則將完整 3D 場景能否支援多種活動納入評估，而不是只驗證個別物件。\[[3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds?](https://arxiv.org/abs/2612.25847?utm_source=chatgpt.com)\]

這些研究共同支持附件的核心思想：**專業 3D 遊戲品質不能由單一截圖、檔案存在、模型成功匯出或單一 VLM 美術分數代表。**

它們提供的是成熟評估方法與研究依據，不等於已證明目前 CNPGP 擁有同等能力。

## 五、AVD 應保留，但需要進行三項重要修正

### 5.1 保留 DeepSeek V4.1 Flash 視覺監督

附件第 9810-9863 行的最新版方案已取消將 MiMo-Pro 作為必要依賴，並改用 DeepSeek V4.1 Flash 擔任美術設計與獨立視覺監督角色。

這與本篇對話既定的模型選型一致。

但附件使用同一模型負責工程施工、技術美術與視覺審查；本篇前輪則進一步將 Codex 指定為主要工程施工者。

綜合後的分工應為：

| 職責 | 主體 | 裁決 |
|--------|--------|--------|
| 圖形技術搜尋、程式整合、遊戲施工 | Codex | P0 |
| 美術需求轉譯、Art Direction | DeepSeek V4.1 Flash | P0 |
| 圖形配方視覺設計 | Codex＋DeepSeek | P0 |
| 獨立視覺審查 | DeepSeek，隔離上下文 | P0 |
| 幾何、格式、功能、效能 | 確定性工具 | P0 |
| 美術目標及偏好權威 | 使用者已核准的 Art Contract | P0 |

DeepSeek 官方文件確認 `deepseek-flash` 支援圖片輸入；但官方亦顯示舊 Flash 模型名稱目前由更新後端承接。**正式驗收必須記錄實際回傳的模型版本，不能只保存可變動的 API Alias。** \[[Vision](https://api-docs.deepseek.com/guides/vision/?utm_source=chatgpt.com); [Models &amp; Pricing](https://api-docs.deepseek.com/quick_start/pricing/?utm_source=chatgpt.com); [更新日志](https://api-docs.deepseek.com/zh-cn/updates/?utm_source=chatgpt.com)\]

### 5.2 保留獨立審查，但不能把同模型多次評分當成獨立真理

近期研究提出了重要反證。

2026 年 11 月的 EditJudge-Bench 發現 VLM 圖像評審在受控編輯任務上仍存在可靠性問題，提示詞與圖片文字次序也會顯著改變結果。\[[EditJudge-Bench: Auditing VLM Image-Edit Judges with Synthetic Ground Truth](https://arxiv.org/abs/2611.12524?utm_source=chatgpt.com)\]

同月的 Agreement Is Not Fidelity 進一步顯示，模型評審與人類評分表面一致，不代表其能忠實代表人類偏好。\[[Agreement Is Not Fidelity: Auditing VLM Personas as a Synthetic Visual Audience](https://rt.cindy.cat/index.php?q=aHR0cHM6Ly9hcnhpdi5vcmcvaHRtbC8yNjExLjM4MjQ1djE&utm_source=chatgpt.com)\]

因此，附件中 AVD-Design／AVD-Review 分離的設計是值得保留的，但不足以單獨完成自主驗收。

必須加入固定參考、已知缺陷、正負向 Anchor、盲測、A／B 順序交換、無圖像證據拒判與使用者偏好校準。

### 5.3 實際美術審核應採取風險觸發

附件第 9846-9863 行對此已經有正確方向：新配方、新資產家族、首個場景、重大變更與最終成品進行必要審核；已驗收參數範圍內的普通變體不必逐項完整審核。

保留這項規則，並將普通變體交給確定性工具先行檢查。

這樣既能避免重複消耗 DeepSeek API，也不會把「沒有逐項人工審核」誤稱為「所有變體都已驗證美感」。

---

## 六、現行 CNPGP 哪些成果值得保留？

本輪重新取得的 GitHub 證據顯示，現行 CNPGP 並非完全沒有可用成果。

### 6.1 Blender 生成器：保留資料與生成介面，替換造型策略

[github.com](https://github.com/shw097-team/CNPGP/blob/main/generators/blender/aaf3d_generator.py?utm_source=chatgpt.com)
Git blob SHA：`7957d515a3688103460b2c2b3b3072273b2a08cd`

它已具有 Blender Python、可重現參數化生成、GLB 輸出與角色資產產生能力。

但目前 `build_scout`、`build_hound`、`build_sentry`、`build_colossus` 等函數仍主要依賴 Cube、Sphere、Cone、Cylinder 等 Primitive 組裝。這適合原型，但不足以代表成熟、高細節的圖形生產能力。

**裁決：不應刪除既有生成證據與配方資料；應替換主要造型生成策略，優先接入外部成熟模型生成器、Geometry Nodes、程序化材質圖與可重用配方。**

### 6.2 現有 Recipe：保留但擴充

[github.com](https://github.com/shw097-team/CNPGP/blob/main/generators/recipes/windforge-aaf3d-v1.json?utm_source=chatgpt.com)

這份配方已經保存 `recipe_id`、Seed、生成器、模型清單、LOD、Rig、Animation、Collision 與 Palette。

因此無須另起一套完全不同的資產描述語言。

應補充真正影響專業美術品質的語義及驗收資料：

```yaml
recipe_id: industrial_machine_v2
provider:
  name: external_procedural_generator
  version: pinned-version
seed: 12345
visual_identity:
  object_class: industrial_generator
  silhouette: functional_mechanical
  materials:
    - weathered_steel
    - coated_metal
    - rubber
reference_art: reference-id
target_art: approved-target-id
generation:
  phase: build
  source_reproducible: true
quality:
  multiview: required
  semantic_recognition: required
  material_identity: required
  in_game_consumption: required
provenance:
  license: verified-license
  source_commit: pinned-commit
```

這是建議擴充的內容示例，不代表目前 CNPGP 已支援此結構。

### 6.3 現有美術 Shader：保留風格目標，替換簡單實作

[github.com](https://github.com/shw097-team/CNPGP/blob/main/games/windforge-expedition/shaders/painted_frontier.gdshader?utm_source=chatgpt.com)

現行 Shader 主要使用正弦波、色彩分層及基本貼圖紋理，且 Roughness 固定為 0.92、Metallic 為 0。

這是有效的風格化初步嘗試，但不足以構成完整 Painterly 材質體系。

應保留 Painted Frontier、Inked Myth 兩種風格方向，重新使用成熟程序化材質生成、筆觸、輪廓、紋理分層與 NPR 技術，建立真正可調參數的美術配方。

### 6.4 現有 QA 與 Golden Art：保存歷史，改變准入權限

目前的 Golden Art Index 保存截圖路徑、雜湊、尺寸、色彩統計與狀態。

這些資料有技術回歸價值，但不能因為某張截圖已標記為 `GOLDEN_LOCAL_LOCKED`，就視為專業美術品質已合格。

應採用附件第 10116-10126 行提出的三種基線：

| 基線 | 用途 |
|--------|--------|
| Reference Art | 外部作品的品質參考 |
| Target Art | 使用者核准的原創美術方向 |
| Golden Art | 經過品質驗收的實際 Runtime 畫面 |

現有 Golden 可以保留為歷史回歸素材，但須與經獨立審核的品質 Golden 分開。

---

## 七、Repo 導入策略：不全盤推倒，也不讓舊架構阻塞新施工

本輪同時考量兩個目標：

1. 使用者前輪要求無歷史設計包袱、External-First。
2. 本輪要求將有高度價值的 PGF／AVD 內容抽取、整合至 CNPGP。

最有效的方式是**乾淨的新圖形生產分支或獨立模組，與既有 CNPGP 最小介面整合**。

不建議先全面改寫 CNPGP 核心，也不建議將新工具強制包裝成既有所有 Provider、AMBP、AES 契約。

| 現行 Repo 位置 | 導入內容 | 處置 |
|--------|--------|--------|
| `generators/blender/` | Blender Geometry Nodes／進階生成器 | 改造 |
| `generators/recipes/` | 外部配方、Seed、材質、品質資訊 | 擴充 |
| `games/windforge-expedition/` | 真實美術重製 | 保留玩法，更新視覺 |
| `scripts/qa_execution_runner.py` | 真正的語義與美術品質門禁 | P0 修補 |
| `evidence/golden-art/` | Reference／Target／Golden 分離 | 改變准入流程 |
| `evidence/render-capture/` | 完整旅程、診斷影格、視覺比較 | 重用與擴充 |
| `stack/capability-registry.json` | PGF 能力及外部工具追溯 | 最小擴充 |
| `tests/` | 真實負向案例、視覺回歸、Holdout | 擴充 |
| `games/` | 原創 Saltline 級垂直切片及未見作品 | 新增 |
| `AMBP/` | 對正式納入範圍的要求及驗收更新 | 在整合階段處理 |

### 對 AES 的客觀裁決

[github.com](https://github.com/shw097-team/AES?utm_source=chatgpt.com) 現有 FSAR、Oracle Lock、EDL、TRC、LKG 等能力具有工程治理價值。

但這些能力不是高品質程序化圖形的直接生產技術。

**不把 AES 全棧整合列為首張專業遊戲畫面的前置條件；保留其日後用於正式產品交付、證據治理與版本驗收的價值。**

這能同時維持 External-First 的速度，以及 CNPGP 原有已完成工程成果的可追溯性。

# 八、完整落地方案：將 PGF／AVD 真正變成可用能力

## 8.1 工程優先順序

### P0

**先阻止錯誤的美術 PASS**

直接修補 `qa_execution_runner.py` 中的視覺代理指標問題。建立真正的 Placeholder、物件辨識、材質身份、場景完整性及動態視覺負向案例。

\*\*交付標準：\*\*已知低品質案例被正確拒絕，合格案例不因無關的截圖差異遭到誤拒。

---

### P1

**外部程序化資產生產能力**

以 Three.js、Blender、Material Maker 為成熟基礎，採用 Kiln、ThreeNative 等現成 Agent 工具的適用部分，產生真正可編輯的程序化資產與材質。

\*\*交付標準：\*\*高辨識度工業設備、建築、地面及機械道具，可透過配方與 Seed 重建，並具有多視角驗收。

---

### P2

**完成 Saltline 級原創可玩場景**

整合模型、PBR 材質、貼花、光照、雨霧、音訊、UI、動畫及遊戲互動。

\*\*交付標準：\*\*在真實 Runtime 中執行完整遊戲旅程，具備已完成美術，而非只展示獨立素材或高品質靜態圖片。

---

### P3

**AVD 自主驗收與有效迭代**

導入 DeepSeek Flash 視覺評審、Playwright、NVIDIA FLIP、OpenCV、FFmpeg、渲染效能工具，執行缺陷定位、程式修補及同標準回歸。

\*\*交付標準：\*\*修補前後保留真實畫面、可定位缺陷、相同 Oracle、效能與回歸結果。

---

### P4

**Windforge 重製＋未見原創遊戲**

使用已驗收的外部技術與程序化配方，重製 Windforge，並以凍結配方後的未見題材驗證泛化。

\*\*交付標準：\*\*同一套生產能力能服務三種不同的遊戲需求，沒有為每一款遊戲重新建造底層圖形系統。

其中 P0 必須先行，P1-P3 可依工作範圍交錯執行，而 P4 是完整能力驗收，不是首張遊戲畫面的阻塞條件。

## 8.2 最小程序化配方契約

為了讓 LOOP B 真正累積可重用能力，每項成熟圖形配方至少要保存：

```yaml
recipe_id: industrial_generator_v1
source:
  provider: external-library
  version: pinned
  license: verified
generation:
  source_code: path/to/generator
  seed: 1001
  parameters: path/to/params
  phase: build-time
output:
  asset: path/to/output.glb
  preview: path/to/multiview.png
quality:
  target: approved-target
  technical_result: pass
  semantic_result: pass
  visual_result: pass
  performance_result: pass
consumption:
  game: original-industrial-slice
  scene: zone-01
  runtime_verified: true
```

這個契約應映射至既有 CNPGP Recipe 與證據格式，不另外開發通用資料庫。

只有能重建、能修改、能觀察、能驗收，而且實際被遊戲使用的成果，才升格為 Verified Visual Capability。

## 8.3 讓 AVD 能夠真正改善程式碼

附件第 8887-8915 行提出的結構化 Finding 很值得保留。

但應增加渲染物件與配方來源定位，並明確把「推測原因」和「確認原因」分開。

```json
{
  "finding_id": "VIS-001",
  "build_digest": "actual-build-digest",
  "scene_id": "industrial-zone-01",
  "frame_ref": "capture-0007.png",
  "object_id": "generator-03",
  "recipe_id": "industrial_generator_v1",
  "severity": "MAJOR",
  "defect": "Main mechanical object lacks readable structure",
  "root_cause_status": "UNVERIFIED",
  "candidate_causes": [
    "Insufficient geometry detail",
    "Incorrect material separation"
  ],
  "repair_scope": [
    "recipe",
    "material"
  ],
  "oracle_id": "VIS-SEMANTIC-01"
}
```

其改善流程應為：

**實際 Runtime 畫面出現缺陷**

**DeepSeek：視覺缺陷定位**

指出哪個物件、哪個區域、違反哪項美術要求

**Codex：定位外部配方與程式原因**

檢查源碼、參數、材質、Renderer、生成結果

**最小修補＋重新渲染**

**同場景回歸**

FLIP、Playwright、功能及效能

**美術比較**

DeepSeek、Target、缺陷案例

**改善成立 → 保留版本 → 重用配方**

Playwright 官方已有 Screenshot Regression；NVIDIA FLIP 已提供 LDR／HDR 感知影像差異工具。直接整合即可，不需要自行實作圖像差異算法。\[[Visual comparisons](https://playwright.dev/docs/test-snapshots?utm_source=chatgpt.com); [GitHub - NVlabs/flip: A tool for visualizing and communicating the errors in rendered images.](https://github.com/NVlabs/flip?utm_source=chatgpt.com)\]

## 8.4 對照附件的 20 個 WP：哪些需要重組？

原文件第 10178-10209 行提出 WP00-WP19，涵蓋模型、程序化幾何、材質、世界生成、光照、AVD、Saltline、Windforge、LOOP B 及未見遊戲。

核心方向有效，但不應將「先完成 AES 特定版本全棧整合」「先補完全部能力治理」設為圖形生產的前置依賴。

重組後建議保留 10 個成果導向工作包：

| 新 WP | 工作成果 | 來源抽取 |
|--------|--------|--------|
| 01 | 真實美術 Oracle 與負向案例 | 原文件 RCA、AD-VQA、VHG |
| 02 | 外部工具與合法來源清單 | PGF、SBB、外部研究 |
| 03 | 程序化幾何及素材配方 | PG01-PG10、L3-L4 |
| 04 | 程序化材質及 Shader | PG11-PG20 |
| 05 | 世界、光照、動畫、VFX | PG21-PG50 |
| 06 | 真實遊戲捕捉與多維驗收 | PG51-PG60、AVD |
| 07 | Saltline 級原創垂直切片 | 原 WP13-14 |
| 08 | Windforge 美術重製 | 原 WP15-16 |
| 09 | LOOP B 能力沉澱及未見遊戲 | 原 WP17-18 |
| 10 | 跨作品回歸與正式交付 | 原 WP19 |

10 個工作包是簡化後的建議施工結構，不代表已經正式編譯進 CNPGP 的 AMBP。

---

# 九、客觀反證：哪些原文件內容不應直接導入？

為避免只是挑選支持前輪結論的證據，以下保留反面裁決。

| 原文件內容 | 問題 | 最終處置 |
|--------|--------|--------|
| 將所有工程施工預設給 DeepSeek | 與本篇目前 Codex 主施工分工不同 | 採 Codex＋DeepSeek |
| AES 特定舊版本的全棧依賴 | 容易造成版本耦合及施工前置負擔 | 拆除強制依賴 |
| 所有 60 項能力均視為立即施工項目 | 不符合快速產出成果的目標 | 作能力地圖，按需求施工 |
| 固定 PDQS 門檻直接代表專業美術 | 已證明有驗收語義錯配 | 保留既有門檻治理，另修實質驗收 |
| 用單一 Saltline 複刻宣告泛用性 | 容易過擬合工業港區風格 | 三層驗收 |
| 使用同一 VLM 多次評分代表獨立驗證 | 同模型共同偏誤仍存在 | 加入確定性檢查與偏好校準 |
| 大型模型路由與額外 Agent Framework | 外部工具與宿主能力已涵蓋大部分需求 | 不列入首版 |
| 原文件提及的所有工具一律導入 | 新舊工具成熟度、授權及用途不同 | 依實際功能缺口選用 |
| 將 Saltline 第三方鏡像當作可自由複製原始碼 | 公開存取不等於授權 | 僅在權利許可範圍內重用 |

還有一項應明確修正：原文件既有 `85/75/80` 品質門檻屬歷史 CNPGP 的驗收契約，並非經 Saltline 品質研究證實的普遍標準。

**因此，既有交付的評分歷史應保留，但新一代視覺驗收必須依照使用者美術 Target、實際負向案例與已校準的比較結果建立正式門檻。**

---

# 十、最終高信心度裁決

| 鑑定命題 | 裁決 | 信心 |
|--------|--------|--------|
| PGF／AVD 文件存在高度價值內容 | **成立** | 高 |
| Oracle 語義錯配具有實際程式碼證據 | **成立** | 高 |
| 程序化造型與材質生產需要重大升級 | **成立** | 高 |
| PGF 五層分工值得保留 | **成立** | 高 |
| 60 項能力應全部立即實作 | **不成立** | 高 |
| Verified Visual Recipes 值得核心導入 | **成立** | 高 |
| AVD 必須自行訓練新視覺模型 | **不成立** | 高 |
| DeepSeek 可直接替代所有客觀 Oracle | **不成立** | 高 |
| Saltline 複刻足以證明泛用遊戲生產能力 | **不成立** | 高 |
| Saltline＋Windforge＋未見作品更適合泛用驗收 | **成立** | 高 |
| 現有 CNPGP 應全部推倒重建 | **不成立** | 中高 |
| 以外部成熟工具取代大部分底層自研 | **成立** | 高 |
| 新方案已實際達到 Saltline 畫質 | **尚無完成證據** | 不作通過宣稱 |

## 十一、研究邊界

本輪已使用 CKRS 0.6.0 的 Research、Technical Investigation、Knowledge Search Skills，並重新讀取目標附件、直接取得 CNPGP／AES 最新 README 及多個 CNPGP 關鍵原始碼與證據檔，亦搜尋了 2026 年 11 月 1 日以後的公開研究。

本輪主要依據包括：

- 《CNPGP\_PGF &amp; AVD\_重構升級\_討論-1》全文及其多個歷次研究版本。
- [github.com](https://github.com/shw097-team/CNPGP?utm_source=chatgpt.com)、[github.com](https://github.com/shw097-team/AES?utm_source=chatgpt.com)。
- [meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)。
- [arxiv.org](https://arxiv.org/abs/2609.22308?utm_source=chatgpt.com)、[arxiv.org](https://arxiv.org/abs/2611.38800?utm_source=chatgpt.com)。
- [AgentReconArena](https://arxiv.org/abs/2612.15179)、[BlenderArena](https://arxiv.org/abs/2612.19785)、[Frontier3DBench](https://arxiv.org/abs/2611.09017)。
- Kiln、ThreeNative、ThreeJS Generator 的現行專案文件。
- DeepSeek 官方 Vision API、Playwright、NVIDIA FLIP。

CKRS 的完整 CLI JIT DAG、正式 Evidence Verify、Report Audit 與 Manifest 並未執行；本輪也沒有重新建置 CNPGP、實際呼叫 DeepSeek、生成 3D 遊戲或執行 GPU 對照實驗。最新 Repo 內容屬直接讀取的原始碼與專案自述，不應誤認為本輪已重新執行全部工程驗收。

**研究狀態：LIMITED；工程方向裁決明確，但不宣稱實際重構已完成。**

---

## 十二、最終結論

**值得抽取，而且應當優先抽取。**

《CNPGP\_PGF &amp; AVD\_重構升級\_討論-1》最有價值的，不是其舊版 AES 綁定、工作包數量或完整管理架構，而是四項真正能改變 CNPGP 生產結果的能力：

\*\*第一，PGF：\*\*將成熟外部圖形技術轉化為可重用、可調參數、可重建的專業美術配方。

\*\*第二，AVD：\*\*依據真實畫面、固定藝術目標與缺陷證據，判斷作品品質並指導修補，而不是自評通過。

\*\*第三，Verified Visual Capability：\*\*成功的產物不只是一張漂亮圖片，而是能被下一款遊戲再次執行、修改及使用的圖形能力。

\*\*第四，三層驗收與雙 LOOP：\*\*既要完成當前遊戲，也要證明 CNPGP 的能力能跨作品、跨風格重用與持續改善。

因此，我的最終工程裁決是：

> **保留 PGF × AVD 作為 CNPGP 的核心生產與品質能力，保留附件中的真實失敗教訓、可執行配方、獨立驗收及泛化測試；以外部成熟工具和 Codex × DeepSeek V4.1 Flash 重新實現這些能力，而不繼承其不必要的歷史架構包袱。**

這條路線比直接丟棄整份 PGF／AVD 研究更能保留已取得的工程知識，也比照搬舊方案更符合本篇對話所要求的 **Saltline 級程序化圖形生產、自主品質改善與完整原創遊戲交付**。

## Prompt:
2026/12/22 下午11:25:34

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
為了能夠以乾淨、低磨合、低反覆試錯、修補，必且對應全新的架構和主技術選型導向「高品質程序化圖形的直接生產技術」前進，是否適合重新另外建立一套「AI程序化圖形技術遊戲引擎」，並重新以符合外界相關專業「AI遊戲製作技術 & 程序化圖形技術」的「命名、術語、標準化」為基礎錨點，並再另外依性質加註字的方式，對全新「AI程序化圖形技術遊戲引擎」進行重新命名，並且視情況適當分析、提取原CNPGP的內容，但依然保持與AES全棧的最大化搭配和複用其能力?

但你依然要保持用戶原始意圖和需求：「非遊戲專業的用戶，只需要提出對遊戲的創意和想法，AI AGENT就會產出完整可玩的高品質圖像、可玩性、視聽性、操作性的完整遊戲DEMO」。
"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/22 下午11:25:40 · gpt-6-2

> **檢視並整理 CNPGP 與 AES 專案文件內容**
>
> 
>
> **檢視 CNPGP 專案說明文件**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨6⁩ 個網站⁩**
>
> 
>
> **檢視資料檔案與程式碼片段**
>
> 
>
> **檢視資料檔案與程式碼片段**
>
>
> **已執行工作**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨7⁩ 個網站⁩**
>
> 
>
> 處理時間為 1m 14s

# 新世代 AI 程序化圖形遊戲引擎：獨立建構、專業命名與 AES 全棧整合研究報告

## 一、核心架構裁決

**適合另外建立一套全新的獨立專案，而不是繼續以現行 CNPGP 作為主要施工基礎進行深度重構。**

但必須精確區分兩件事：

- **重新建立 AI 遊戲生產引擎：贊成。**
- **重新開發底層遊戲引擎、渲染引擎及程序化圖形函式庫：反對。**

這兩項裁決並不矛盾。

使用者真正需要的是一套能讓 AI Agent 直接運用成熟遊戲技術、程序化圖形技術、美術配方與品質改善工具，自主完成遊戲製作的生產系統，而不是另一個從零開發、與 Three.js、Godot、Unity 或 Unreal Engine 競爭的底層引擎。

因此，新專案的技術定位應從原本的 Code-Native 遊戲生產管線，進一步轉向：

**Agentic Game Development × Procedural Graphics × Autonomous Quality Improvement × End-to-End Game Delivery。**

同時維持兩項原則：

1. 新專案不受 CNPGP 歷史架構、既有資料契約及舊版技術選型約束，只選擇性抽取有價值的能力。
2. AES 不再被視為歷史包袱，而是新引擎可直接複用的通用 Agent 工程執行、研究、品質治理及自主改善基礎設施。

最終產品目標始終不變：

> 非遊戲專業使用者只需要用自然語言提出遊戲創意、玩法、世界觀及美術需求，AI Agent 即能自主完成設計、程式施工、程序化圖形生產、視聽整合、遊戲測試、品質改善，最後交付完整可玩的高品質原創遊戲 DEMO。

這應當是新引擎的最高層產品契約，而不是附屬於任何技術框架的次要功能。

---

## 二、2026 年 11 月以後的外部技術發展，是否支持獨立建構？

### 2.1 AI 遊戲製作已經逐漸形成獨立的專業技術領域

近期研究與實際工具的發展，顯示 AI 遊戲製作已不只是傳統遊戲引擎加入 AI 助手，而是逐漸形成包含完整生產、測試、修補及交付的 Agentic Game Development 技術體系。

| 外部研究或專案 | 技術定位 | 對新引擎的意義 |
|--------|--------|--------|
| Saltline | 程式化圖形與完整遊戲的實際作品 | 圖形生產品質基準 |
| ThreeNative | AI Agent 導向的 3D 遊戲框架 | 現成 Runtime 與 Agent 工具 |
| Kiln | Agentic Procedural 3D Asset Generation | 程序化資產生成與審查 |
| AAAWorld | End-to-End Game Generation Benchmark | 完整遊戲體驗驗收 |
| 3D GameDev Arena | Long-Horizon Agentic Game Development | 長程自主工程與品質改善 |
| 3AGameFactory-GameBench | Full-Cycle Game Development | 全生產週期能力驗收 |
| GameReplica | Visual Game Replication | 參考作品的視覺與玩法比較 |

其中三項最新研究尤其重要。

### 2.2 3D GameDev Arena：2026 年 11 月 18 日

[arxiv.org](https://arxiv.org/abs/2611.24073?utm_source=chatgpt.com)

研究包含 14 種遊戲類型、108 項從零製作的 3D 遊戲任務，採用自動規劃、實作、測試及修補流程。

研究中的任務平均約需 1,000 次 LLM 呼叫，最長任務達 14,407 次呼叫。評估同時包含程式功能、AI 遊戲測試、3D 表現及人類偏好。

其重要發現是：程式功能正確並不代表玩家喜歡該遊戲，長程 3D 遊戲自主製作仍是尚未充分解決的工程問題。\[[3D GameDev Arena: Benchmarking Coding Agents That Plan, Build, and Playtest extreme Long-Horizon Browser Games](https://arxiv.org/abs/2611.24073?utm_source=chatgpt.com)\]

這支持新引擎應直接複用 AES 的長程工程執行能力，但必須建立專屬的遊戲品質驗收。

### 2.3 AAAWorld：2026 年 12 月

[arxiv.org](https://arxiv.org/abs/2611.38800?utm_source=chatgpt.com)

研究涵蓋 1,001 款參考遊戲，包含 15 個主要類型與 42 個次要類型，將實際遊玩、視覺品質、穩定性、可玩性與互動回饋納入評估。

其多輪改善研究發現，人類玩家回饋優於單純依靠自動評分報告的自我改善策略。\[[AAAWorld: How Far Are We From Generating AAA Games With a Single Prompt?](https://arxiv.org/abs/2611.38800?utm_source=chatgpt.com)\]

這是重要的反面證據：**不能將「AI 自主改善」設計成反覆提高 AI 自己給出的分數。**

應以實際遊戲體驗、固定需求、缺陷證據及玩家偏好為改善目標。

### 2.4 3AGameFactory-GameBench：2026 年 12 月

[arxiv.org](https://arxiv.org/abs/2612.01413?utm_source=chatgpt.com)

研究將遊戲製作拆成三個階段：

- White-box Construction：遊戲功能及基礎結構施工。
- Standalone Asset Generation：獨立資產生產。
- Playtesting with Refinement：整合遊戲測試與改善。

研究結果指出，高品質獨立資產並不保證最後能整合成高品質可玩遊戲。\[[3AGameFactory-GameBench: A Benchmark for Evaluating LLMs&amp;\#39; Real-World Game Development Capabilities](https://arcxiv.org/abs/2612.01413?utm_source=chatgpt.com)\]

因此，新引擎不能只成為程序化 3D 資產生成器，也不能只成為 Agent 工程控制面。

它必須負責從創意到完整遊戲成品的領域整合。

### 2.5 ThreeNative：最接近使用者產品意圖的外部參照

ThreeNative Studio 現行產品流程已經採用：

自然語言描述 → Agent 建立遊戲 → 即時遊玩 → 確定性測試 → 獨立評審迭代 → 匯出完整原始碼。

其本地工具亦提供 Codex 整合、程序化資產、遊戲模板、物理及 Playtest 工具。\[[ThreeNative Studio](https://threenative.com/studio/?utm_source=chatgpt.com); [Build with your own AI subscription](https://threenative.com/docs/own-ai-subscription/?utm_source=chatgpt.com); [Find the right API](https://threenative.com/docs/api/?utm_source=chatgpt.com)\]

這證明使用者所要求的產品型態具有明確的外部技術對應，不必再以 CNPGP 自有術語重新定義整個領域。

但 ThreeNative 官方也明確標示其仍為 Alpha、套件為 0.x。最新架構文件指出預設自有 Renderer 需要 WebGPU，與較早文件中的 WebGL2 fallback 說法存在版本差異。\[[How ThreeNative fits together](https://threenative.com/docs/architecture/?utm_source=chatgpt.com); [Build for desktop and Android](https://threenative.com/docs/native-runtime/?utm_source=chatgpt.com); [Rendering](https://www.threenative.com/docs/rendering/?utm_source=chatgpt.com)\]

因此，ThreeNative 適合高優先級重用，卻不應將整個新專案綁死於其仍在變動的 Native Renderer。

---

## 三、CNPGP 與 AES 的現況，是否支持重新獨立建構？

本輪已透過 GitHub Connector 重新取得兩個 Repository 的現行 README。

| 項目 | CNPGP | AES |
|--------|--------|--------|
| 現行產品版本 | 0.2.2 | 0.11.0 |
| AMBP | 2026.12.22-r7 | 2026.12.22-r12 |
| Blueprint Compiler | 0.4.0 | 0.5.0 |
| FDE Stack | 0.2.0 | 0.4.0 |
| CKRS | 0.6.0 | 掛載 0.7.0，產品 pin 0.6.0 |
| 主要責任 | 遊戲生產領域 | 通用 Agent 工程控制面 |
| 證據上限 | 本地 Runtime／Render | 本地工程測試 |

原始來源：[github.com](https://github.com/shw097-team/CNPGP/blob/main/README.md?utm_source=chatgpt.com)、[github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com)。

### 3.1 CNPGP 的問題並非全部技術無效

現行 CNPGP 已有多項值得保存的成果：

- 原創遊戲 Profile 隔離。
- 遊戲需求與設計契約。
- 可重現的程序化資產配方。
- 真實遊戲旅程及效能觀測。
- 遊戲功能回歸測試。
- 已知品質缺陷及驗收失敗教訓。
- 歷史版本與回滾證據。

但同一 README 也公開記錄多項未關閉缺口，包括 33 個升級案例缺少對應 raw evidence、52/83 驗收 Oracle 文字與原始預期不同、Provider Schema 不一致及授權覆蓋不足等問題。

這些既有治理與技術契約會增加大規模主技術遷移的負擔。

前輪已進一步取得 QA 原始碼，證實部分美術驗收存在以截圖、色彩數量及報告狀態代替真正品質判斷的語義錯配。

因此，新專案應保存 CNPGP 的有效知識與程式成果，卻不需要承接全部歷史驗收義務。

### 3.2 AES 則具有直接複用價值

AES v0.11.0 的核心定位是薄工程控制面，透過 Native Codex Goal、Plan、subagent、worktree 與既有三個工程外掛完成閉環。

其設計本身不限定遊戲題材、渲染引擎或圖形技術。

這使 AES 特別適合成為新遊戲生產引擎的上層工程基礎設施。

**新專案的獨立性，應是相對於 CNPGP 的遊戲領域架構獨立，而不是相對於 AES 的通用工程能力獨立。**

---

# 四、獨立新建、Fork 或原地重構：架構選型鑑定

本輪以使用者最重視的六項目標進行比較：乾淨架構、低磨合、低重工、外部技術直接採用、AES 複用及完整遊戲交付。

以下為架構適配度的定性鑑定，並非已執行的工時 Benchmark。

| 評估維度 | CNPGP 原地重構 | Fork CNPGP | 獨立新建＋選擇性抽取 |
|--------|--------|--------|--------|
| 架構乾淨程度 | 低 | 中 | 高 |
| 歷史契約負擔 | 高 | 高 | 低 |
| 外部工具直接採用 | 中 | 中高 | 高 |
| 新技術選型自由度 | 中 | 高 | 高 |
| 既有程式直接重用 | 高 | 高 | 中高 |
| AES 最新版整合 | 需遷移 | 需遷移 | 直接建立新基線 |
| 舊版回歸負擔 | 高 | 中高 | 低 |
| 專業術語重新標準化 | 困難 | 中等 | 容易 |
| 產品目標重新聚焦 | 中 | 中高 | 高 |

**最終裁決：採用 Greenfield Architecture（全新架構建構）＋ Selective Migration（選擇性遷移）＋ External-First Integration（外部技術優先整合）。**

不建議 Fork CNPGP 作為新專案的起點，因為 Fork 雖然取得全部程式碼，卻也會同時繼承歷史資料契約、依賴、目錄結構與架構假設。

也不建議把新專案命名為 CNPGP v3，因為本輪已經不只是版本升級，而是產品定位、主要技術基礎、領域術語及生產架構的重新確立。

需要注意的是，Greenfield 不等於重工所有功能。它的價值在於**重新選擇哪些功能直接複用、哪些需要適配，以及哪些真正需要新建**。

---

# 五、新引擎的專業命名與術語標準化

## 5.1 應採用哪些外部專業術語？

新專案不應再優先創造大量只有內部文件才能解釋的縮寫。

應先使用外部圖形學、遊戲開發、Technical Art、Software Engineering 與 Agentic AI 領域已有明確意義的術語，再依產品性質增加限定詞。

| 專業術語 | 中文 | 新引擎中的定位 |
|--------|--------|--------|
| Agentic Game Development | 代理式自主遊戲開發 | 產品核心領域 |
| Procedural Graphics | 程序化圖形 | 視覺生產核心 |
| Procedural Content Generation（PCG） | 程序化內容生成 | 世界、關卡、內容生成 |
| Procedural Modeling | 程序化建模 | 3D 模型生成 |
| Procedural Texturing | 程序化紋理生成 | 表面紋理生產 |
| Technical Art | 技術美術 | 圖形技術與美術品質整合 |
| Physically Based Rendering（PBR） | 基於物理的渲染 | 材質與光照 |
| Non-Photorealistic Rendering（NPR） | 非寫實渲染 | 手繪、卡通等風格 |
| Parametric Modeling | 參數化建模 | 可調整資產家族 |
| Digital Content Creation（DCC） | 數位內容創作 | Blender 等生產工具 |
| Asset Pipeline | 資產管線 | 生成、驗證、匯入、最佳化 |
| Art Direction | 美術指導 | 使用者藝術目標 |
| Visual Quality Assurance | 視覺品質保證 | 真實畫面驗收 |
| Automated Playtesting | 自動遊戲測試 | 玩法及互動驗收 |
| Visual Regression Testing | 視覺回歸測試 | 防止修補造成退化 |
| Game Feel | 遊戲操作與回饋感 | 操控、音效、動態回饋 |
| Vertical Slice | 垂直切片 | 完整品質的小型可玩作品 |
| End-to-End Game Development | 端到端遊戲開發 | 從創意到成品 |
| Reference Attainment | 參考品質達成度 | 對標作品的品質比較 |

這些是既有專業術語；新專案不應將其宣稱為自行發明的技術。

尤其要區分 PCG 與 Procedural Graphics：

PCG 的範圍更廣，包含地圖、任務、規則、世界及內容；Procedural Graphics 則直接對應使用者最重視的模型、材質、光照、渲染與高品質畫面生產。

因此，**Procedural Graphics 應出現在新專案的主要名稱或正式技術副標題中。**

## 5.2 新專案名稱候選

首選正式名稱

# APGGE

### Agentic Procedural Graphics Game Engine

代理式程序化圖形遊戲引擎

---

Agentic：自主 AI Agent 生產

Procedural Graphics：核心圖形技術方向

Game Engine：面向完整遊戲生產的產品定位

其他候選名稱：

| 縮寫 | 完整名稱 | 評估 |
|--------|--------|--------|
| **APGGE** | Agentic Procedural Graphics Game Engine | 最貼近使用者指定的引擎定位 |
| APGDE | Agentic Procedural Game Development Engine | 完整遊戲開發定位更強，但未突出 Graphics |
| APGPE | Agentic Procedural Game Production Engine | 延續生產引擎概念 |
| APGDS | Agentic Procedural Game Development Stack | 技術定位精確，但產品引擎意象較弱 |
| APGSE | Agentic Procedural Game Synthesis Engine | 強調自動合成，較弱化工程與品質改善 |

### 正式推薦

**APGGE - Agentic Procedural Graphics Game Engine**

建議搭配技術副標題：

*An AES-powered, code-native, end-to-end game development system.*

由 AES 驅動的 Code-Native 端到端遊戲開發系統。

但在 README 必須明確說明，APGGE 的 Engine 指的是 **Game Production Engine（遊戲生產引擎）**，而不是自研 Rendering Engine。

APGGE 是本輪提出的組合命名，不是已存在的業界標準名稱；尚未進行商標、套件名稱及 Repository 名稱的完整撞名查核。

## 5.3 命名治理原則

新專案內部採用以下規則：

- 優先使用標準領域名稱，例如 `procedural-modeling`、`material-generation`、`playtesting`。
- 需要表達 AI Agent 性質時，加註 `agentic`。
- 需要表達程序化性質時，加註 `procedural`。
- 需要表達自主改善時，加註 `autonomous-refinement`。
- 已有 AES 正式術語直接沿用，不在 APGGE 重新命名相同能力。
- 只有真正新增且無既有對應的能力才建立專案特有名稱。

這比延續 PGF、AAF-CN、AD-VQA、AVD、GPCR 等多層內部縮寫，更有利於 Codex 搜尋外部文件、辨識工具 API 與直接複用專業技術。

---

# 六、新 APGGE × AES 全棧架構

## 6.1 最重要的架構邊界

### 使用者

遊戲創意、玩法、風格、世界觀

不需要具備遊戲工程專業

## AES 全棧工程控制面

Native Codex × PA-ASES × CKRS

## APGGE

遊戲領域生產與品質能力

---

可重用配方、資產家族、場景與遊戲模板

### 成熟外部技術

### 完整可玩的高品質原創遊戲 DEMO

原始碼＋可玩成品＋資產配方＋品質證據

AES 負責通用工程如何執行、如何驗證及如何正式交付。

APGGE 負責遊戲領域需要生產什麼、應使用哪些圖形與遊戲技術、如何判斷畫面和遊戲體驗真正符合需求。

外部成熟工具負責實際的渲染、幾何、材質、物理、音訊與測試能力。

三者不應重複建造相同功能。

## 6.2 AES 全棧能力最大化複用方案

新引擎不需要重新建立另一套通用 Agent 工程系統。

| AES 既有能力 | APGGE 使用方式 | 處置 |
|--------|--------|--------|
| Native Goal／Plan | 長程遊戲生產目標及施工計畫 | 直接複用 |
| Native Subagent | 圖形、玩法、音訊等分工 | 直接複用 |
| Native Worktree | 隔離遊戲施工與改善實驗 | 直接複用 |
| PA Blueprint Compiler | 遊戲需求、工程藍圖、驗收契約 | 領域適配 |
| PA FDE Stack | Execute、RCA、Assure、Deliver | 直接複用 |
| CKRS | 遊戲技術研究、工具搜尋、缺陷調查 | 直接複用 |
| SBB-LI | 外部工具選型與重用裁決 | 直接複用 |
| TRC | 工具安裝、版本、授權、實際使用 | 直接複用 |
| JIT | 按任務觸發研究與工程能力 | 直接複用 |
| RCC | 遊戲需求及工作成果閉環 | 直接複用 |
| FSCL／FSOC | 完整遊戲需求覆蓋 | 領域適配 |
| Oracle Lock | 防止降低美術及遊戲驗收標準 | 直接複用 |
| EDL | 真實缺陷修補與同 Oracle 回歸 | 領域適配 |
| FSAR | 獨立全範圍遊戲交付審查 | 領域適配 |
| LKG | 已知合格版本保存與回滾 | 直接複用 |
| Mission Gate | 最終完整遊戲交付裁決 | 直接複用 |

**最大化複用的正確含義，是讓 AES 能力在真實遊戲生產任務中被實際消費，而不是將 AES 的程式碼複製到 APGGE。**

同時必須遵守 AES 自身的架構邊界：

- AES 保持唯一工程控制面。
- Main 保持唯一 canonical writer。
- APGGE 不建立第二套 Scheduler、Mission State Machine 或終態接受機制。
- DeepSeek 視覺評審提供領域證據，不取得最終工程接受權。
- APGGE 的雙 LOOP 使用 AES 既有執行及改善機制。

### 6.3 AES 版本基線

新專案建議以 AES v0.11.0／AMBP r12 為初始整合候選基線，而不是繼承 CNPGP 的 AES v0.9.0。

但現行 AES README 仍明確存在 CKRS 產品 pin 0.6.0 與掛載 0.7.0 的差異。

因此應將**版本與實際工具樹身分對齊**列為新專案的第一項工程義務，由 AES TRC 與既有工具鏈治理完成，而不是在 APGGE 自建版本管理系統。

本輪使用者指定的研究外掛仍為 CKRS 0.6.0，不擅自替換。

---

# 七、APGGE 全新遊戲領域能力架構

建議將 APGGE 劃分為八個標準領域能力，而不是八套獨立 Runtime 或 Agent Framework。

## 7.1 八大核心能力

**01 - Game Design**

遊戲設計、核心玩法循環、關卡、規則、難度、進度、敘事、勝敗條件。將非專業使用者的自然語言轉換成可施工 GDD。

---

**02 - Procedural Graphics**

程序化幾何、建模、材質、紋理、地形、建築、植被、角色、動畫、光照、VFX、渲染及效能最佳化。

---

**03 - Technical Art &amp; Art Direction**

美術方向、風格一致性、視覺語義、材質身份、構圖、攝影機、色彩、資產品質與程序化配方設計。

---

**04 - Gameplay Programming**

遊戲狀態、物理、碰撞、角色控制、NPC 行為、互動、導航、存檔、事件與玩法系統。

---

**05 - Audio, UI/UX &amp; Game Feel**

程序化音效、音樂、環境音、操作回饋、HUD、選單、輸入映射、攝影機動態及遊戲手感。

---

**06 - Asset &amp; Build Pipeline**

資產生成、烘焙、格式轉換、版本、授權、壓縮、Runtime 整合、可重現建置及打包。

---

**07 - Game Quality Assurance**

Automated Playtesting、Visual QA、效能測試、完整旅程、負向案例、視覺回歸及使用者體驗驗收。

---

**08 - Autonomous Refinement &amp; Reuse**

遊戲缺陷定位、修補、品質改善、配方沉澱、跨作品泛化及可重用能力提升。

這八項領域能力應透過 Skills、成熟工具、配方、遊戲模板及 AES 領域契約實現。

不應直接轉化為八套自研 Python 核心框架。

---

# 八、全新的主技術選型

## 8.1 Runtime 選型裁決

以 Saltline 為第一階段圖形技術基準，首版應集中在 3D／2.5D Web Game Production。

| 技術 | 定位 | 優先級 |
|--------|--------|--------|
| Three.js | 主圖形 Runtime | P0 |
| TypeScript | 主遊戲程式語言 | P0 |
| Vite | 開發與建置 | P0 |
| WebGL2 | Saltline 技術對照基線 | P0 |
| ThreeNative | 遊戲框架、模板、資產及 Playtest 技術供體 | P0 候選 |
| WebGPU／TSL | 新一代 GPU 圖形能力 | P1 |
| Godot | 獨立 Native Game Profile | P1 |
| Babylon.js | 替代 Runtime 技術來源 | P2 |
| Unity／Unreal | 高階圖形與遊戲技術參考 | 非首版依賴 |

2026 年 11 月 11 日的 Saltline 技術拆解顯示，其以 Three.js r180、WebGL2 及 JavaScript 實現程式化幾何、GPU 材質生成、動態環境效果及合成音訊。\[[How Saltline, a Three.js FPS, generates every asset in code](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)\]

因此，Three.js 作為首版基準具有直接的技術對標依據。

**不需要先導入多引擎抽象層，也不需要首版同時支援 WebGL2、WebGPU、Godot、Unity 和 Unreal。**

## 8.2 程序化圖形與技術美術工具鏈

| 生產領域 | 優先重用工具 |
|--------|--------|
| 幾何建模 | Three.js Geometry、Blender Geometry Nodes、Blender Python |
| Agent 資產生成 | Kiln、Greenware 候選 |
| 程序化資產家族 | ThreeNative Procedural Environment |
| 網格運算 | Manifold、three-bvh-csg |
| 空間查詢 | three-mesh-bvh |
| 程序化材質 | Material Maker、Blender Shader Nodes |
| Shader 函式 | LYGIA、webgl-noise、FastNoiseLite |
| PBR | Three.js MeshStandardMaterial／MeshPhysicalMaterial |
| NPR | 成熟 Toon、Outline、Painterly 技術 |
| 世界生成 | ThreeNative Terrain、程序化 Scatter |
| 光照 | Three.js PMREM、Sky、Shadow Maps |
| 後處理 | Three.js EffectComposer |
| 動畫 | Blender Rigging、Three.js AnimationMixer |
| 網格最佳化 | meshoptimizer、glTF Transform |
| 資產驗證 | Khronos glTF Validator |

本輪重新確認 Kiln 已具有 JavaScript 程序化資產生成、MCP、CLI、SDK、渲染審查及 GLB 匯出能力；其 2026 年 12 月 15 日 Roadmap 亦指出主要開發重心已移向 Greenware。\[[GitHub - instruktlabs/kiln: Build and revise procedural 3D assets with your coding agent. Local MCP server, CLI and TypeScript engine with rendered review, editable source and GLB export.](https://github.com/instruktlabs/kiln?utm_source=chatgpt.com); [kiln/ROADMAP.md at main · instruktlabs/kiln](https://github.com/instruktlabs/kiln/blob/main/ROADMAP.md?utm_source=chatgpt.com)\]

因此，APGGE 應直接複用這類現成資產工作台的有效能力，而非先自建完整程序化建模 SDK。Greenware 尚未完成本輪原始碼級比較，不直接指定為已選定的正式依賴。

## 8.3 遊戲功能、視聽及操作性

| 領域 | 建議技術 |
|--------|--------|
| Physics | Rapier |
| Navigation | recast-navigation-js |
| Game AI | Yuka、Behavior Tree、FSM |
| Input | Browser Gamepad API、成熟 Input Mapping |
| Audio | Web Audio API、ZzFX、Tone.js |
| UI／HUD | HTML／CSS、React（按需求） |
| 動態效果 | Three.js AnimationMixer、GSAP |
| Save／Load | IndexedDB、JSON |
| Game State | TypeScript 狀態模型 |
| 單元測試 | Vitest |
| 完整遊戲測試 | Playwright、ThreeNative Playtest |

其中遊戲音訊、Game Feel、操作回饋及 UI/UX 必須是首版正式需求，而非圖形技術完成後才考慮的附加功能。

## 8.4 專業格式與標準

| 項目 | 建議標準或慣例 |
|--------|--------|
| 3D 資產交換 | glTF 2.0／GLB |
| 材質 | Metallic-Roughness PBR |
| 色彩 | sRGB 與 Linear Color Space 正確轉換 |
| 世界尺度 | 公尺、明確座標軸約定 |
| 紋理壓縮 | KTX2／Basis Universal |
| 網格壓縮 | Meshopt |
| 音訊 | WAV／Opus 等適用格式 |
| Shader | GLSL ES；後續 WGSL／TSL |
| 工具介面 | CLI／SDK／MCP |
| 資料契約 | JSON Schema |
| 授權識別 | SPDX |
| 版本與重現 | Git、Lockfile、SHA-256 |
| 工程規格 | 直接複用 AES／OpenSpec |

Khronos 的 glTF 2.0 已是正式的 Runtime 3D 資產交換標準，並提供標準化 Metallic-Roughness PBR 表達方式。\[[PBR](https://www.khronos.org/gltf/pbr/?utm_source=chatgpt.com); [glTF™ 2.0 Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html?utm_source=chatgpt.com)\]

這些成熟標準應成為 APGGE 的資料交換錨點，避免另創專有 Mesh Format、Material Format 或資產封裝格式。

上述標準部分早於 2026 年 11 月發布，列入是因為其成熟度及互通價值，而不是將它們誤稱為近兩個月的新技術。

---

# 九、原 CNPGP 應如何抽取？

本輪已重新讀取《CNPGP\_PGF &amp; AVD\_重構升級\_討論-1》的關鍵原文。

其中第 9519-9547 行明確指出，PGF 不應是自製渲染引擎，工程價值應集中於程序化配方、參數化資產家族與完整遊戲場景。

第 9979-10007 行則提出 Saltline 技術對標、Windforge 美術重製及未見原創遊戲的三層驗收。

這些原則應保留，但不必保留原本的系統名稱與架構。

## 9.1 專業術語重新映射

| CNPGP 原有概念 | APGGE 對應名稱 | 處置 |
|--------|--------|--------|
| PGF | Procedural Graphics | 抽取核心能力 |
| PGF L3 | Procedural Recipes | 保留 |
| PGF L4 | Parametric Asset Library | 保留 |
| PGF L5 | Scene Composition | 保留 |
| AAF-CN | Procedural Asset Pipeline | 重新實現 |
| AVD-Design | AI Art Direction | 保留責任 |
| AVD-Review | Independent Visual QA | 保留責任 |
| AD-VQA | Game Visual Quality Assurance | 抽取驗收方法 |
| Game Observatory | Automated Playtesting &amp; Telemetry | 重用有效程式 |
| Verified Visual Capability | Validated Procedural Recipe | 保留准入條件 |
| PDQS | Game Quality Assessment | 重新建立品質語義 |
| LOOP A | Game Production &amp; Refinement | 映射 AES |
| LOOP B | Production Capability Improvement | 映射 AES EDL |
| GPCR | Capability Catalog | 優先複用 AES 與工具原生目錄 |
| Multi-Oracle | Multi-dimensional Acceptance Tests | 保留方法 |

AES 已有正式名稱的 OIRP、AMBP、TRC、RCC、FSAR、EDL 等能力則維持原名，不再創造 APGGE 專屬同義詞。

## 9.2 程式碼遷移裁決

| 原 CNPGP 內容 | 遷移方式 |
|--------|--------|
| 原創遊戲意圖與 GDD 契約 | 抽取有效欄位 |
| Recipe／Seed／LOD／Rig／Collision 資料 | 適配標準格式 |
| Blender Python 生成器 | 選擇性重用，替換低階造型策略 |
| 遊戲功能測試 | 優先重用 |
| Runtime Capture | 選擇性適配 |
| Audio／Input Telemetry | 優先抽取 |
| Golden Art Index | 保留歷史回歸資料 |
| Windforge 遊戲 | 作為重製與對照基準 |
| 歷史 PDQS 分數 | 僅作歷史紀錄 |
| 舊 Provider Registry | 不整體遷移 |
| 舊 AMBP DAG／收據 | 不整體遷移 |
| 舊 AES 版本 Adapter | 不遷移 |
| 已證明語義錯配的 QA | 作為負向回歸案例 |

### 關鍵原則

**抽取經驗，不繼承缺陷；抽取能力，不繼承不必要的架構。**

原 CNPGP 保持可獨立運作、可追溯的歷史產品，不需要為了建立 APGGE 而立即停止維護、刪除或改寫其歷史版本。

---

# 十、非遊戲專業使用者的完整產品體驗

這是 APGGE 最重要的設計部分。

不應要求使用者理解 Three.js、PBR、Shader、NavMesh、AES、Oracle 或 CKRS 才能製作遊戲。

例如，使用者只需要提出：

> 我想做一款第三人稱奇幻探索遊戲。玩家在被冰雪覆蓋的古代遺跡尋找能源核心，能探索、解謎、戰鬥。畫面希望有高品質手繪奇幻風格，操作流暢，遊戲時間約 20 分鐘。

APGGE 應自主完成下列生產流程。

1. **理解遊戲創意**
   
   提取題材、玩法、畫風、體驗與作品規模。
2. **形成遊戲設計與美術目標**
   
   自動補充合理的技術及設計預設，只將真正影響使用者原意的決策交給使用者。
3. **AES 規劃與外部技術研究**
   
   選用成熟模板、算法、圖形工具及可重用配方。
4. **建立可玩 White-box**
   
   先完成核心玩法、角色控制、碰撞、關卡與遊戲循環。
5. **程序化圖形與完整視聽生產**
   
   自主生成模型、材質、環境、角色、動畫、音效、UI 及光照。
6. **實際 Runtime 遊戲測試**
   
   從標題畫面進入遊戲，執行完整遊戲旅程及負向案例。
7. **自主品質改善**
   
   DeepSeek 定位視覺缺陷，Codex 修補程式，AES 執行同標準回歸。
8. **完整遊戲交付**
   
   交付可直接遊玩的 DEMO、完整原始碼、操作說明及品質證據。

使用者不需要參與日常工程決策，也不應被反覆詢問技術工具選型。

但對於無法從原始創意客觀推導的個人美術偏好，系統應保存已表達的偏好與核准的美術方向，而不是自行宣稱完全符合使用者尚未表達的主觀喜好。

---

# 十一、自主品質改善：雙 LOOP 與 AES EDL 的整合

## 11.1 LOOP A：改善目前遊戲

標準化名稱：

**Game Production &amp; Autonomous Refinement**

未達標的作品進入缺陷改善；達標作品經 AES 正式接受後交付。

改善不是單純重新生成整個遊戲，而是以真實缺陷為單位：

1. 找到畫面或玩法問題。
2. 定位場景、資產、配方及程式碼。
3. 研究成熟解法。
4. 最小範圍修補。
5. 使用相同 Oracle 重新驗收。
6. 保留真正改善的版本。

## 11.2 LOOP B：改善遊戲生產能力

標準化名稱：

**Production Capability Improvement**

當多款遊戲重複出現同類問題，才將缺陷升格為共用生產能力改善。

例如：

| 重複缺陷 | LOOP B 應產出的成果 |
|--------|--------|
| 工業設備看起來像方塊組合 | 成熟機械建模配方 |
| 不同材質缺乏辨識度 | 可重用 PBR 材質家族 |
| 場景過於平坦 | 光照及場景構圖模板 |
| NPC 動畫生硬 | 可重用動畫與狀態轉換模組 |
| 操作缺乏重量感 | Game Feel 配方 |
| 遊戲測試未發現重大缺陷 | 新增可重現的負向案例 |
| 效能反覆退化 | 經驗證的最佳化策略 |

LOOP B 不建立獨立於 AES 的演化引擎。

應使用 CKRS 研究、SBB 選型、EDL 改善、Oracle Lock、FSAR 與 LKG，讓經驗真正轉化為下一款遊戲可以使用的程式碼、配方及測試。

---

# 十二、完整遊戲品質驗收

APGGE 不應只以 Saltline 的畫面品質作為唯一驗收。

建議建立六個正式品質領域。

| 品質領域 | 驗收內容 | 建議權重 |
|--------|--------|--------|
| Visual Quality | 模型、材質、光照、構圖、動態畫面 | 30% |
| Gameplay &amp; Playability | 核心玩法、挑戰、進度、完整遊戲循環 | 25% |
| Controls &amp; Game Feel | 操作、攝影機、輸入及互動回饋 | 15% |
| Audio &amp; Presentation | 音訊、音樂、UI、視聽一致性 | 10% |
| Stability &amp; Performance | 穩定性、FPS、延遲、資源 | 10% |
| Completeness &amp; Delivery | 完整旅程、建置、可重現及交付 | 10% |

#### 建議品質評估權重

本輪建議的初始權重，並非經外部研究校準的正式標準。

權重不能取代硬性品質門禁。

遊戲無法完成、核心操作失效、重大畫面缺陷、必要功能缺失、資產授權不合格、嚴重效能退化或驗收證據不可信，都不得依靠其他領域的高分抵銷。

DeepSeek V4.1 Flash 負責視覺與藝術方向評估，Codex 負責工程施工及缺陷修補，確定性工具負責功能、結構、效能與回歸證據，AES 負責最終工程接受。

---

# 十三、建議的全新 Repository 結構

新專案建議名稱：

`shw097-team/APGGE`

以下為候選工程目錄，而非已建立的 Repository。

```text
APGGE/
├── README.md
├── AGENTS.md
├── LICENSE
├── package.json
├── pnpm-lock.yaml
│
├── docs/
│   ├── architecture/
│   ├── terminology/
│   ├── game-design/
│   └── technical-art/
│
├── skills/
│   ├── game-design/
│   ├── procedural-graphics/
│   ├── technical-art/
│   ├── gameplay-programming/
│   ├── audio-ui-game-feel/
│   ├── asset-pipeline/
│   ├── game-qa/
│   └── autonomous-refinement/
│
├── integrations/
│   ├── aes/
│   ├── threejs/
│   ├── blender/
│   ├── material-maker/
│   └── deepseek/
│
├── recipes/
│   ├── geometry/
│   ├── materials/
│   ├── textures/
│   ├── environments/
│   ├── lighting/
│   ├── animation/
│   ├── effects/
│   └── audio/
│
├── asset-library/
├── game-templates/
├── games/
│
├── benchmarks/
│   ├── saltline-reference/
│   ├── windforge-remake/
│   ├── visual-calibration/
│   └── unseen-games/
│
├── tests/
│   ├── gameplay/
│   ├── visual/
│   ├── performance/
│   └── regression/
│
├── scripts/
├── evidence/
└── AMBP/
```

其中 `integrations/aes/` 只保存領域整合所需的契約、配置及必要 Adapter，不複製 AES Runtime。

`AMBP/` 則由正式 AES Blueprint Compiler 工作流程生成及治理，不手工建立一套平行藍圖編譯器。

首版只建立實際需要的目錄，不為了架構外觀完整而大量建立空模組。

---

# 十四、完整工程施工方案

建議以六個里程碑、18 個 Work Packages 建立新專案。

## M1 - Greenfield Foundation

| WP | 施工成果 |
|--------|--------|
| WP01 | 新專案產品契約、命名與術語 |
| WP02 | AES 最新基線整合、版本與工具身分對齊 |
| WP03 | 外部工具選型、授權與可重現建置 |

完成標準：新專案具備乾淨的 AES 工程執行入口，沒有 CNPGP 舊 Runtime 強制依賴。

## M2 - Procedural Graphics Production

| WP | 施工成果 |
|--------|--------|
| WP04 | Three.js 遊戲 Runtime 與現成模板 |
| WP05 | 程序化幾何及資產家族 |
| WP06 | PBR／NPR 材質、紋理、貼花 |
| WP07 | 世界、光照、動畫、VFX |

完成標準：直接產出可辨識、具有細節、材質一致且實際被遊戲使用的高品質程序化場景。

## M3 - Complete Game Production

| WP | 施工成果 |
|--------|--------|
| WP08 | 自然語言創意至 GDD |
| WP09 | 核心玩法、物理、NPC、關卡 |
| WP10 | 音訊、UI/UX、Game Feel |

完成標準：非專業使用者的遊戲創意已轉換為具備完整核心循環的可玩遊戲。

## M4 - Autonomous Game QA

| WP | 施工成果 |
|--------|--------|
| WP11 | Automated Playtesting 與真實 Runtime Capture |
| WP12 | DeepSeek 視覺監督與評審校準 |
| WP13 | 多維 Oracle、負向案例及回歸 |
| WP14 | AES EDL 自主改善與配方沉澱 |

完成標準：能從實際遊戲畫面與遊玩結果找出缺陷、修補並證明改善。

## M5 - Reference Attainment &amp; Generalization

| WP | 施工成果 |
|--------|--------|
| WP15 | Saltline 級原創技術對標遊戲 |
| WP16 | Windforge 高品質美術重製 |
| WP17 | 未見題材完整原創遊戲 |

完成標準：三種不同驗收任務均具備真實執行及品質證據，證明生產能力不是針對單一作品硬編碼。

## M6 - End-to-End Delivery

| WP | 施工成果 |
|--------|--------|
| WP18 | 完整交付、FSAR、Mission Gate、版本與 LKG |

完成標準：使用者僅提供遊戲創意，APGGE × AES 即可完成正式生產及交付流程。

#### 工程依賴與並行關係

M4 的驗收工具應從 M2 初期同步建立；圖中 M4 表示完整閉環整合完成，而非延後品質測試。

不建議在本輪沒有實際工時及 Token 消耗資料的情況下，承諾固定 7 天、15 天或特定成本完成全部引擎。

---

# 十五、最重要的非目標：避免 APGGE 再次累積架構負擔

| 不應自建的系統 | 正確處置 |
|--------|--------|
| 自研 Rendering Engine | Three.js |
| 自研 Physics Engine | Rapier |
| 自研通用 Geometry Kernel | Blender、Manifold |
| 自研通用 Material Editor | Material Maker |
| 自研 Shader Compiler | 成熟圖形工具鏈 |
| 自研 Agent Orchestrator | AES |
| 自研研究搜尋系統 | CKRS |
| 自研 Blueprint Compiler | PA-ASES |
| 自研工程 RCA Framework | FDE Stack |
| 自研版本與回滾系統 | Git＋AES LKG |
| 自研通用 AI 美術模型 | DeepSeek V4.1 Flash |
| 自研影像差異算法 | FLIP、OpenCV |
| 自研瀏覽器測試框架 | Playwright |
| 自研資產交換格式 | glTF／GLB |

APGGE 的真正自主研發價值，應集中於：

**將這些成熟技術轉換為 AI Agent 能夠自主選用、實際執行、產生專業畫面、完成遊戲並持續改善的領域生產能力。**

這才是新引擎應具有的核心競爭力。

---

# 十六、最終客觀裁決

| 鑑定命題 | 最終裁決 | 信心 |
|--------|--------|--------|
| 另建全新獨立專案 | **採納** | 高 |
| 以 CNPGP Fork 為主要基礎 | 不採納 | 中高 |
| 從零自研底層遊戲引擎 | 否決 | 高 |
| 使用外部專業術語重新命名 | **採納** | 高 |
| APGGE 作為正式名稱候選 | 推薦 | 中高 |
| External-First 主技術路線 | **採納** | 高 |
| Three.js 作為首版圖形基準 | **採納** | 高 |
| 選擇性抽取 CNPGP | **採納** | 高 |
| AES 全棧最大化複用 | **採納** | 高 |
| APGGE 建立第二工程控制面 | 否決 | 高 |
| Codex＋DeepSeek 分工 | **採納** | 高 |
| 程序化圖形與完整遊戲體驗並重 | **採納** | 高 |
| 三層品質驗收及雙 LOOP | **採納** | 高 |
| 使用者只需提出自然語言創意 | **最高產品要求** | 高 |

這裡的信心是架構選型與工程方向的判斷信心，不是已測得的成功率，也不是實際完成 Saltline 級品質的證明。

## 十七、研究執行與證據邊界

本輪已使用 CKRS 0.6.0 的 Research、Technical Investigation、Knowledge Search Skills，透過 GitHub Connector 重新取得 CNPGP 與 AES 現行 README，並重新讀取 PGF／AVD 附件的核心技術分層、模型分工、三層驗收及雙 LOOP 原文。

本輪外部研究納入 2026 年 11 月 1 日以後的 Saltline 技術拆解、3D GameDev Arena、AAAWorld、3AGameFactory-GameBench、GameReplica 更新及 Kiln 最新發展，並對照 ThreeNative 現行架構與 Khronos 成熟標準。

仍存在以下研究限制：

- 本地未取得可執行的 CKRS CLI，未完成正式 JIT DAG、Evidence Verify、Report Audit 及 Manifest 流程。
- 未重新執行兩個 Repository 的完整測試與建置。
- 未進行全部七份附件的逐行完整語義審計。
- 未完成 APGGE 名稱的全球商標與套件撞名查核。
- 未實際執行新引擎的 Codex、DeepSeek、GPU 及外部工具整合。
- APGGE 名稱、八大能力、18 個 WP、品質權重與 Repository 結構均為本輪提出的候選方案，尚未取得使用者正式核准。

**CKRS 研究狀態：LIMITED。** 本輪提供架構研究及選型裁決，不宣稱已完成正式工程驗收，亦未修改或建立任何 Repository。

---

# 十八、最終推薦的新產品定位

新世代產品架構提案

# APGGE × AES

### Agentic Procedural Graphics Game Engine

代理式程序化圖形遊戲引擎

---

工程控制面

**AES 全棧**

主要施工 Agent

**Codex**

AI 美術監督

**DeepSeek V4.1 Flash**

主圖形基礎

**Three.js**

生產策略

**External-First**

品質策略

**Autonomous Refinement**

---

**最高產品目標**

Natural Language to Complete Playable Game

使用者只需提供遊戲創意，AI Agent 自主交付具備高品質程序化圖形、完整玩法、視聽表現、流暢操作及真實品質證據的原創遊戲 DEMO。

我的最終裁決是，**新建 APGGE、保留 CNPGP 作為知識與技術供體、最大化複用 AES 全棧，應成為下一階段的主要工程路線。**

這不是放棄 CNPGP 已取得的研究成果，而是將其最有價值的部分從歷史架構中解耦，結合外界成熟遊戲技術、程序化圖形技術及標準化工程方法，重新集中於使用者從一開始就真正想要的成果：

**不需要懂遊戲開發，只需要有遊戲創意，就能讓 AI Agent 製作出真正完整、好看、好玩、好操作的遊戲。**

## Prompt:
2026/12/22 下午11:40:03

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合本篇對話全部的「 鑑定、分析、評估、規劃 」，再進行「新世代產品架構提案 **APGGE × AES**  **Agentic Procedural Graphics Game Engine**   代理式程序化圖形遊戲引擎」的「研究分析 + 交叉比對 + 鑑定評估」，最後你必須提出完整展開、可執行的「**APGGE × AES**  代理式程序化圖形遊戲引擎」方案。\
任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索"AI AGENT 代理式程序化圖形遊戲引擎"相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」、「本篇對話上傳的全部相關資料」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的"AI AGENT 代理式程序化圖形遊戲引擎"工程評估 / 鑑定 / 規劃。

最後你必須直接以文字提出完整「**APGGE × AES**  代理式程序化圖形遊戲引擎」方案。\

## Response:
2026/12/22 下午11:40:15 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨11⁩ 個網站⁩**
>
> 
>
> **檢查文件標題與相關工具**
>
> 
>
> **檢查文件標題與相關工具**
>
>
> **已執行工作**
>
> 
>
> **查閱 CNPGP 專案說明文件**
>
> 
>
> **整理 AES 專案 README 內容**
>
> 
>
> **整理 CNPGP、AES 與 Greenware 專案文件瞭解**
>
> 
>
> **擷取多份文件指定段落內容**
>
> 
>
> **擷取多份文件指定段落內容**
>
>
> **已執行工作**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨11⁩ 個網站⁩**
>
> 
>
> 處理時間為 1m 21s

# APGGE × AES 全域工程整合與執行方案

**Agentic Procedural Graphics Game Engine**
代理式程序化圖形遊戲引擎

研究基準日期：2026 年 12 月 22 日
方案性質：Greenfield Architecture × External-First Integration × AES Full-Stack Engineering × Autonomous Game Production

---

# 第一篇｜產品定位與最高工程目標

## 1.1 最高產品目標

APGGE × AES 的最高目標不是建立一套擁有大量工具、Skills、技術規格與驗收文件的工程框架，而是建立一套真正具備自主遊戲生產能力的 AI Agent 系統。

**非遊戲專業使用者只需要提出遊戲創意、想法、玩法及美術偏好，AI Agent 就能自主完成高品質程序化圖形、遊戲玩法、視聽表現、操作體驗及完整可玩遊戲 DEMO 的生產與交付。**

整套架構必須以這個實際產出目標反向設計，而不是先建立龐大的基礎設施，再尋找能夠證明其價值的遊戲案例。

## 1.2 延續前輪的核心架構裁決

APGGE 採用全新獨立專案，不以 CNPGP Fork 或原地重構作為施工起點。

新建的是 **AI Agent 遊戲生產引擎**，不是重新開發底層 Rendering Engine、Physics Engine、Geometry Kernel 或 Agent Orchestrator。

| 架構原則 | 正式方案方向 |
|--------|--------|
| 產品架構 | Greenfield Architecture |
| 技術採用 | External-First |
| CNPGP | 選擇性知識、程式與證據抽取 |
| 工程控制面 | AES 全棧最大化複用 |
| 主要施工 Agent | Codex |
| 美術視覺監督 | DeepSeek V4.1 Flash |
| 圖形生產 | Code-Native Procedural Graphics |
| 首版技術對標 | Saltline |
| 品質改善 | Autonomous Refinement |
| 泛化驗收 | 多款不同題材原創遊戲 |
| 最終交付 | Complete Playable Game DEMO |

這些是整合前輪研究後的方案基線。接下來的工程選型必須進一步區分成熟技術、近期高價值開源專案、實驗性工具，以及尚未具備實際執行證據的候選能力。

---

# 第二篇｜外部最新研究、成熟技術與工程選型

## 2.1 最新研究帶來的四項重要修正

本輪重新研究外部資料後，有四項值得納入 APGGE 的重要技術發現。其中 Greenware 尤其值得提升優先級。

### 發現 A：完整遊戲生產不能只依靠一次生成

2026 年 11 月 18 日發表的 [arxiv.org](https://arxiv.org/abs/2611.24073?utm_source=chatgpt.com)，涵蓋 14 種遊戲類型、108 項長程 3D 遊戲製作任務。

研究採用自主規劃、施工、測試與修補流程，並分別評估功能、3D 表現、可玩性及玩家偏好。其結果顯示，程式正確性與玩家偏好不能畫上等號。\[[3D GameDev Arena: Benchmarking Coding Agents That Plan, Build, and Playtest extreme Long-Horizon Browser Games](https://arxiv.org/abs/2611.24073?utm_source=chatgpt.com)\]

\*\*APGGE 工程裁決：\*\*直接利用 AES 長程工程能力，但將實際遊玩與視覺品質設為獨立驗收義務。

### 發現 B：高品質資產不等於高品質遊戲

2026 年 12 月 1 日的 [arxiv.org](https://arxiv.org/abs/2612.01413?utm_source=chatgpt.com)，將完整遊戲生產拆解為 White-box Construction、Standalone Asset Generation、Playtesting with Refinement。

研究發現，即使獨立資產品質優良，仍不能保證成功整合成完整遊戲。\[[3AGameFactory-GameBench: A Benchmark for Evaluating LLMs' Real-World Game Development Capabilities](https://arxiv.org/abs/2612.01413?utm_source=chatgpt.com)\]

\*\*APGGE 工程裁決：\*\*資產驗收必須包含 Runtime Consumption，即資產確實進入遊戲、正確渲染、正常互動及符合效能要求。

### 發現 C：程序化圖形需要可執行的精確驗收

2026 年 11 月 26 日的 [arxiv.org](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)，將專業遊戲開發拆分為八個階段、91 項可獨立驗證的任務。

研究透過可執行條件檢查視覺與空間限制，而非完全依靠 LLM 評審。表現最佳的模型由初次提交的 55.95 分提升至 69.10 分，但仍未能全面滿足專業要求。\[[GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)\]

\*\*APGGE 工程裁決：\*\*程序化配方必須具備可執行的幾何、空間、材質、效能與視覺驗收，而不是僅保存一張好看的示範圖。

### 發現 D：過度自建 Agent 基礎設施具有快速過時風險

Wharton Generative AI Labs 於 2026 年 12 月 7 日發布的 [gail.wharton.upenn.edu](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/?utm_source=chatgpt.com)，回顧其六個月 AI 遊戲生產研究。

團隊建立 Unity 整合、3D 建模、UV、紋理及自主遊戲測試管線，卻發現數月內模型及平台的更新已追上許多自行建立的能力。\[[Pre-Obsoleted Report 1](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/?utm_source=chatgpt.com)\]

這與使用者要求「不自己重複造外部現有可用輪子」高度一致。

\*\*APGGE 工程裁決：\*\*只開發無法直接取得的遊戲領域整合能力。通用工程、模型、工具、測試及底層圖形技術一律優先複用。

---

## 2.2 近期高價值外部專案：Greenware

[![Procedural Spaceship Generator | BlendAtlas](https://images.openai.com/static-rsc-4/Fstg0sHwu8vWRrePX_OY5mMOGcyPBzyneG95re3htPpkgkLYJIJANKKnKMz8CVXWcX8PnT8nT1BjrJnADDVy54lTHSO0HX5F4tYlkX0KNRo_VA87gp2xXY4Cbs8GoEOpNvzVdTQ5s_djoUqhP_eFPN-RDx9nY_EP5m3xn5ssCQSD6D-Zm-HTbE9AsUweFAzi?purpose=fullsize)](https://blendatlas.com/products/spaceship-generator)

**[github.com](https://github.com/instruktlabs/greenware?utm_source=chatgpt.com)**

Agent-oriented Procedural 3D Asset Production

Python SDK／CLI／MCP／Codex Skills／GLB Export／Visual Review／Asset Revision

本輪透過 GitHub Connector 直接取得 Greenware 原始 README，而非只沿用前輪 Kiln 的研究結論。

原始碼定位：README blob `645e02d8cf4c13792a981d95d91a14905cec7211`。

Greenware 已經提供多項 APGGE 原先規劃自行整合的能力。

| APGGE 所需能力 | Greenware 現有能力 |
|--------|--------|
| Code-Native 資產生成 | Python 程序化模型 |
| 參數化資產家族 | 參數與幾何關係 |
| 模型多視角驗收 | 固定攝影機、Clay Render、Contact Sheet |
| 幾何結構檢查 | 尺寸、接觸、間距與附件點 |
| LOD | 多距離模型與網格縮減 |
| 碰撞資料 | 獨立 Collision Geometry |
| 角色與動畫 | Rigging、Named Actions |
| 資產修訂 | 同視角、同模型前後比較 |
| 回滾 | 保留最後合格 Bundle |
| 遊戲匯入 | Three.js、Godot 等 Importer |
| AI Agent 操作 | 原生 Codex Skills、MCP、CLI |
| 可重現生產 | Python Source＋參數＋Git |

[![Procedural Spaceship Generator | BlendAtlas](https://images.openai.com/static-rsc-4/Fstg0sHwu8vWRrePX_OY5mMOGcyPBzyneG95re3htPpkgkLYJIJANKKnKMz8CVXWcX8PnT8nT1BjrJnADDVy54lTHSO0HX5F4tYlkX0KNRo_VA87gp2xXY4Cbs8GoEOpNvzVdTQ5s_djoUqhP_eFPN-RDx9nY_EP5m3xn5ssCQSD6D-Zm-HTbE9AsUweFAzi?purpose=fullsize)](https://blendatlas.com/products/spaceship-generator)

官方展示亦包含大型太空船、建築、角色、植被、地形及交通工具等可編輯程序化範例。

這些展示屬開發者提供的成果，不能直接當成 APGGE 已取得同等品質的證明。官方也明確區分模型生成與展示場景中的水面、光照及大氣效果。

### Greenware 的直接工程價值

其官方提供以下真實 CLI 操作：

```bash
python -m pip install greenware
greenware discover --capabilities
greenware init --path workshop --harness codex
greenware workspace --path workshop
```

資產生成及驗證：

```bash
greenware examples --query bench

greenware examples --copy example:trailstop/bench --out programs

greenware build --program programs/trailstop/bench.gw.py --out out

greenware measure --bundle out/bench --contacts

greenware check --bundle out/bench
```

這代表 APGGE 不需要先開發自己的通用程序化資產 SDK、多視角模型預覽器及幾何檢查框架。

### Greenware 選型裁決

**提升至 P0 優先整合候選，取代原先以自行封裝 Blender 為主要程序化資產工作台的方案。**

Blender 仍保留為成熟 DCC、Geometry Nodes、複雜模型與動畫生產工具；Greenware 則優先承擔 Agent 可直接操作的參數化資產生產工作。

其 Python Core 為 Apache 2.0，Blender Add-on 為 GPL 3 或後續版本；範例與第三方角色仍需分別處理授權。

原始來源：[github.com](https://github.com/instruktlabs/greenware/blob/main/README.md?utm_source=chatgpt.com)、[greenware.dev](https://greenware.dev/?utm_source=chatgpt.com)。

---

## 2.3 ThreeNative：遊戲 Runtime 與 Agentic Game Development 技術供體

[![3D Game Rendering 101 Photo Gallery - TechSpot](https://images.openai.com/static-rsc-4/vhie4-P-EfUnqmJZCjiuiOd_9_DkV2qLJDb-vLLmzlFl5PtwBImotsT6YHX1qqpoAodo0UYfaSyU1TpGMzFw5vOGuso5xHKrH6JhIUGxMfvxXsHlj6o5LrUGg9r0Kv32nTlFP2eR7lc02EUWsxSuLC1fnqd9xC4Njct6q6KD3MDlsGVLcc0zzlBbizRnCjdB?purpose=fullsize)](https://www.techspot.com/photos/article/1851-3d-game-rendering-explained/)

**[threenative.com](https://threenative.com/?utm_source=chatgpt.com)**

Three.js × TypeScript × AI Agent Game Development

本輪官方資料顯示，ThreeNative Studio 已提供 35 個可玩 Starter Kits、自然語言遊戲製作、即時遊玩、確定性 Playtest、獨立評審及原始碼匯出。\[[ThreeNative Studio](https://threenative.com/studio/?utm_source=chatgpt.com)\]

其本地工具提供六個 MCP Server、可搜尋的 Engine API、Agent 指南及遊戲測試能力。\[[ThreeNative docs](https://threenative.com/docs/?utm_source=chatgpt.com)\]

### APGGE 應優先抽取的能力

| ThreeNative 能力 | APGGE 使用方式 |
|--------|--------|
| Starter Kits | 直接建立 White-box |
| Scene／Game Loop | 避免自建通用遊戲循環 |
| Input Mapping | 鍵盤、滑鼠、手把操作 |
| Physics Integration | Rapier 物理整合 |
| Terrain Tools | 世界與地形生成 |
| Asset MCP | 資產搜尋及匯入 |
| Animation MCP | 動畫、骨架及附件處理 |
| Browser DevTools | GPU、記憶體、Console 觀測 |
| Playtesting | 真實遊戲操作及畫面檢查 |
| AGENTS.md | 複用工具使用指引 |

ThreeNative 與 APGGE 的產品目標高度接近。

因此，APGGE 不應重新實現 ThreeNative 已具備的成熟功能，而應透過 AES 將其可用能力接入更完整的遊戲生產及品質改善閉環。

但首版保留 Stock Three.js 作為穩定技術基準，不將 ThreeNative 持續變動的自有 Renderer 設為強制依賴。

---

## 2.4 Saltline：圖形生產技術標竿
[![A new backend service for Mob Entertainment](https://images.openai.com/static-rsc-4/UtZng7_pedsZ42sk2EBGFw_6jXm4e0ztzMVsUvlCM-XL0w0mCqADmSacvnOwgu80-D8j53uxyiP3vBFaUyKYPpBY7M0J0T9WQOwpUMsaxsCXY5FrKGHRE-vRffqqc0MsbllYMOHUWPcdmL4JoBRziJMBq-POsmvsgA2td5yXGUb2UfUd8teTV150FXUSxxQk?purpose=fullsize)](https://softwaremill.com/case-study/a-game-service-development/)

Saltline 的價值不在於提供另一套 Agent Framework，而在於證明 Code-Native 程序化圖形能夠產生具有專業美術觀感的完整遊戲作品。

前輪研究取得的主要技術來源包括：

- [meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)
- [github.com](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)

APGGE 應學習其程序化幾何組合、GPU 紋理生成、PBR 材質、環境構圖、動態光照、貼花、合成音效及效能策略。

不直接複製原作品的受保護內容，也不將未確認授權的程式碼納入產品依賴。

---

## 2.5 外部工具的正式選型矩陣

以下將外部工具分為四種處置：

- \*\*REUSE：\*\*直接使用成熟原生能力。
- \*\*ADAPT：\*\*只建立必要的領域接合。
- \*\*CANDIDATE：\*\*優先進入實際資格驗證，尚未正式鎖定。
- \*\*DEFER：\*\*不進入首版關鍵施工路徑。

### A. Runtime、幾何與程序化資產

| 外部技術 | 用途 | 優先級 | 處置 |
|--------|--------|--------|--------|
| [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | 主圖形 Runtime | P0 | REUSE |
| [github.com](https://github.com/ThreeNativeHQ/threenative-engine?utm_source=chatgpt.com) | 遊戲模板、Agent 工具 | P0 | CANDIDATE |
| TypeScript＋Vite | 遊戲施工與建置 | P0 | REUSE |
| [github.com](https://github.com/instruktlabs/greenware?utm_source=chatgpt.com) | 程序化資產生產與驗證 | P0 | CANDIDATE |
| [blender.org](https://www.blender.org/?utm_source=chatgpt.com) | DCC、Geometry Nodes、Rig | P0 | REUSE |
| [github.com](https://github.com/instruktlabs/kiln?utm_source=chatgpt.com) | JS 程序化資產技術供體 | P1 | ADAPT |
| [github.com](https://github.com/wearywas/threejs-generator?utm_source=chatgpt.com) | AI 資產編輯與預覽 | P1 | CANDIDATE |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 幾何布林運算 | P1 | REUSE |
| [github.com](https://github.com/gkjohnson/three-bvh-csg?utm_source=chatgpt.com) | Runtime CSG | P1 | REUSE |
| [github.com](https://github.com/gkjohnson/three-mesh-bvh?utm_source=chatgpt.com) | 空間查詢與加速 | P1 | REUSE |
| [github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com) | 程序化幾何替代工具 | P2 | DEFER |
| [github.com](https://github.com/godotengine/godot?utm_source=chatgpt.com) | Windforge 與 Native Profile | P1 | REUSE |

### B. 材質、紋理、Shader 與渲染

| 外部技術 | 用途 | 優先級 |
|--------|--------|--------|
| [github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com) | 程序化 PBR 材質圖 | P0 |
| [github.com](https://github.com/patriciogonzalezvivo/lygia?utm_source=chatgpt.com) | 成熟 Shader 函式庫 | P0 |
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | Noise、地形、分布 | P0 |
| [github.com](https://github.com/stegu/webgl-noise?utm_source=chatgpt.com) | GPU Noise | P0 |
| Three.js PBR Materials | 材質與光照 | P0 |
| Three.js PMREM／Sky | 環境光照 | P0 |
| Three.js EffectComposer | 後處理 | P0 |
| [github.com](https://github.com/danielsobrado/drusniel-procedural-textures?utm_source=chatgpt.com) | 參數化 PBR 紋理工作台 | P1 |
| [github.com](https://github.com/donmccurdy/glTF-Transform?utm_source=chatgpt.com) | 資產處理與最佳化 | P0 |
| [github.com](https://github.com/zeux/meshoptimizer?utm_source=chatgpt.com) | 網格壓縮與最佳化 | P0 |
| WebGPU／TSL | 進階 GPU 生產 | P1 |

### C. 玩法、物理、AI、動畫與音訊

| 外部技術 | 用途 | 優先級 |
|--------|--------|--------|
| [github.com](https://github.com/dimforge/rapier?utm_source=chatgpt.com) | 物理與碰撞 | P0 |
| Three.js AnimationMixer | 動畫播放 | P0 |
| Web Audio API | 音訊 Runtime | P0 |
| [github.com](https://github.com/KilledByAPixel/ZzFX?utm_source=chatgpt.com) | 程序化音效 | P0 |
| [github.com](https://github.com/Tonejs/Tone.js?utm_source=chatgpt.com) | 程序化音樂 | P1 |
| [github.com](https://github.com/Mugen87/yuka?utm_source=chatgpt.com) | NPC 行為與遊戲 AI | P1 |
| [github.com](https://github.com/isaac-mason/recast-navigation-js?utm_source=chatgpt.com) | 尋路與導航 | P1 |
| [github.com](https://github.com/greensock/GSAP?utm_source=chatgpt.com) | UI 與動態回饋 | P1 |

### D. 視覺驗收、自動測試與自主改善

| 外部技術 | 用途 | 優先級 |
|--------|--------|--------|
| [playwright.dev](https://playwright.dev/?utm_source=chatgpt.com) | 真實遊戲操作、Trace、Screenshot | P0 |
| [vitest.dev](https://vitest.dev/?utm_source=chatgpt.com) | 規則及程式回歸 | P0 |
| [github.com](https://github.com/dubzzz/fast-check?utm_source=chatgpt.com) | Property-based Testing | P0 |
| [github.com](https://github.com/NVlabs/flip?utm_source=chatgpt.com) | 感知影像差異 | P0 |
| [github.com](https://github.com/opencv/opencv?utm_source=chatgpt.com) | 影像結構與區域檢查 | P0 |
| [github.com](https://github.com/BabylonJS/Spector.js?utm_source=chatgpt.com) | WebGL 診斷 | P0 |
| [ffmpeg.org](https://ffmpeg.org/?utm_source=chatgpt.com) | 動態畫面與音訊分析 | P0 |
| [github.com](https://github.com/KhronosGroup/glTF-Validator?utm_source=chatgpt.com) | 資產格式驗證 | P0 |
| DeepSeek V4.1 Flash | 視覺語義與美術評估 | P0 |
| [github.com](https://github.com/richzhang/PerceptualSimilarity?utm_source=chatgpt.com) | 感知距離 | P1 |
| [github.com](https://github.com/optuna/optuna?utm_source=chatgpt.com) | 有界參數最佳化 | P1 |
| [github.com](https://github.com/anyoptimization/pymoo?utm_source=chatgpt.com) | 多目標最佳化 | P1 |
| DINOv2／OpenCLIP | 語義輔助評估 | P2 |

上述清單是工程採用候選，不代表所有工具都應同時安裝。每個 P0 領域先選擇一條可用主路徑；替代工具只在主路徑存在具體缺口時介入。

這些成熟工具與近期新興專案也應分開看待：Three.js、Blender、Playwright 等屬長期成熟技術基礎；Greenware、ThreeNative 等屬值得優先研究的近期 Agentic 工具。不能將所有工具都宣稱為近兩個月新發布或高熱度專案。

## 2.6 專業知識、教學與可重用配方來源

APGGE 的 CKRS 知識研究應優先使用以下既有技術資料，而不是要求 Codex 從空白重新推導全部圖形學算法。

| 來源 | 應抽取的技術 |
|--------|--------|
| [threejs.org](https://threejs.org/examples/?utm_source=chatgpt.com) | 光照、Shader、動畫、粒子、後處理 |
| [threejs-journey.com](https://threejs-journey.com/?utm_source=chatgpt.com) | 完整 Web 3D 技術教學 |
| [thebookofshaders.com](https://thebookofshaders.com/?utm_source=chatgpt.com) | Noise、圖樣、程序化 Shader |
| [developer.nvidia.com](https://developer.nvidia.com/gpugems/gpugems/contributors?utm_source=chatgpt.com) | GPU 渲染與圖形最佳化 |
| [learnopengl.com](https://learnopengl.com/?utm_source=chatgpt.com) | PBR、陰影、光照及後處理 |
| [scratchapixel.com](https://www.scratchapixel.com/?utm_source=chatgpt.com) | 幾何、攝影機、渲染數學 |
| [docs.blender.org](https://docs.blender.org/manual/en/latest/?utm_source=chatgpt.com) | Geometry Nodes、Rig、材質 |
| [shadertoy.com](https://www.shadertoy.com/?utm_source=chatgpt.com) | 程序化視覺效果與算法參考 |
| Greenware Example Library | 可直接執行的參數化資產範例 |
| Saltline 技術拆解 | 工業場景的完整程序化生產策略 |

CKRS 應將研究結果沉澱為具原始定位、授權、版本、使用方式與實際驗收證據的技術知識，而不是單純保存大量 URL。

---

# 第三篇｜全部歷史資料的整合與架構裁決

## 3.1 七份上傳資料的承接方式

本輪重新定位並讀取全部七份上傳文件中與新架構直接相關的章節，將歷史規劃中的有效能力與新 APGGE 方案交叉比對。

| 原始資料及定位 | 應保留的核心成果 | APGGE 落點 |
|--------|--------|--------|
| 《CNPGP\_藍圖》L106-130、L222-246 | 不造輪子、工具准入、領域隔離 | External-First、TRC |
| 《CNPGP\_討論》L6606-6631、L7167-7200 | AES 能力映射、能力導向工具選型 | AES Domain Integration |
| 《CNPGP 藍圖外部工具整合\_討論》L1768-1791、L1864-1894 | REUSE／ADAPT／BUILD、專屬驗收 | SBB-LI、Provider Qualification |
| 《CNPGP x AES\_全域升級藍圖》L133-156 | 唯一控制面、四個工程接面 | AES 全棧整合 |
| 《AES × CNPGP\_E2E＋DOGFOOD+雙LOOP\_討論》L1047-1098、L1698 起 | 雙 LOOP、DOGFOOD 能力累積 | Autonomous Refinement |
| 《AES × CNPGP\_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案》L321-400 | 阻斷分類、RCA、Checkpoint、原子版本切換 | AES EDL、LKG、Resume |
| 《CNPGP\_PGF &amp; AVD\_重構升級\_討論-1》L9517-9571、L9810-9863、L9979-10075、L10130-10174 | 圖形分層、視覺監督、三層驗收、配方演化 | APGGE 核心生產能力 |

## 3.2 CNPGP 與 AES 現行實作比對

本輪重新取得兩個 Repository 的現行 README，確認前輪版本基線未改變。

| 維度 | CNPGP | AES |
|--------|--------|--------|
| 產品版本 | 0.2.2 | 0.11.0 |
| AMBP | 2026.12.22-r7 | 2026.12.22-r12 |
| Compiler | 0.4.0 | 0.5.0 |
| FDE | 0.2.0 | 0.4.0 |
| CKRS | 0.6.0 | 掛載 0.7.0／產品 pin 0.6.0 |
| 證據上限 | Local Render／Runtime | TEST\_ENV\_ONLY |

來源：[github.com](https://github.com/shw097-team/CNPGP/blob/main/README.md?utm_source=chatgpt.com)、[github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com)。

CNPGP 已具備原創遊戲、真實 Runtime 測試、資產配方及工程閉環，但現行 Repository 仍記錄 Oracle 語義、Provider Schema、證據覆蓋及授權缺口。

AES 則已具備 FSOC v2、FSAR、TRC、JIT、SBB-LI、EDL、RCC、Oracle Lock 等通用工程能力。

**新 APGGE 不應再承接 CNPGP 的全部歷史治理契約，而應直接建立在 AES 現行工程能力之上。**

## 3.3 歷史方案衝突的正式處置

| 歷史規劃 | 新方案裁決 |
|--------|--------|
| CNPGP 原地升級 | 改為 APGGE 獨立新建 |
| Godot 作為主要 3D Runtime | Three.js 為首版主基準；Godot 保留 Windforge |
| 大型 Provider Registry | AES TRC＋原生工具能力目錄 |
| 自建 AAF-CN 資產工作台 | Greenware／Blender／Material Maker 優先 |
| PGF 60 項能力全部先實作 | 保留能力地圖，按遊戲需求 JIT 導入 |
| DeepSeek 承擔全部 Agent 角色 | 延續前輪最新 APGGE 裁決：Codex 施工、DeepSeek 視覺監督 |
| PDQS 高分即品質合格 | 改為真實多維品質驗收 |
| 雙 LOOP 自建狀態機 | 映射 AES 既有控制面 |
| 全部資產 Runtime 即時生成 | Code-Native＋Hybrid Generation Timing |
| 先完成全部框架再製作遊戲 | 優先建立專業品質 Vertical Slice |

這裡尤其需要說明：原 PGF／AVD 文件曾提出 DeepSeek 同時擔任 Main、施工及美術角色；本方案依照本篇對話後續 APGGE 架構裁決，採用 Codex 作為工程施工 Agent、DeepSeek 作為美術視覺監督。這是整合歷史方案時採取的明確版本優先順序，而不是將兩種模型配置混為一談。

## 3.4 近期社群熱度與成熟度的補充鑑定

最新搜尋進一步取得 Greenware 的正式版本公告與 ThreeNative 的社群討論資料。

| 專案 | 近期可確認活動 | 工程鑑定 |
|--------|--------|--------|
| Greenware | 12 月 15 日首版；12 月 21 日發布 0.1.5，提供 70 個程序化範例 | 高技術適配度，但版本非常新 |
| ThreeNative | 11 月 30 日 r/threejs 發布討論取得約 125 票 | 具有明確社群關注與實際產品方向 |
| Kiln | 11 月 29 日發布 1.10.1；12 月 15 日宣布 Greenware 為後繼專案 | 保留既有技術價值，不作長期唯一依賴 |
| DeepSeek | 11 月 13 日開放完整應用 API 能力 | 支持現行視覺模型整合方向 |

\[[Greenware 0.1.5: 3D game assets as Python programs](https://instruktlabs.com/press/greenware-0-1-5/?utm_source=chatgpt.com); [ThreeNative (free, MIT): Vibe-code 3D games on "Three.js on steroids" - C\+\+ WASM/Rust engine, native desktop &amp; Android, built-in MCPs &amp; playtests](https://www.reddit.com/r/threejs/comments/1y9gz0g/threenative_free_mit_vibecode_3d_games_on_threejs/?utm_source=chatgpt.com); [kiln/ROADMAP.md at main · instruktlabs/kiln](https://github.com/instruktlabs/kiln/blob/main/ROADMAP.md?utm_source=chatgpt.com); [Change Log](https://api-docs.deepseek.com/updates/?utm_source=chatgpt.com)\]

Greenware 開發者亦於近期 AI 遊戲開發社群分享從 Kiln 轉向 Greenware 的理由，核心是讓 Agent 能以零件、資產、場景的層次進行程序化生產，而不是受限於過度封裝的工具操作。\[[I started wondering whether my own tools were holding back the AI agents using them. So I rebuilt everything.](https://www.reddit.com/r/aigamedev/comments/1ylikbz/i_started_wondering_whether_my_own_tools_were/?utm_source=chatgpt.com)\]

這與 APGGE 的程序化圖形分層高度一致。

不過，社群投票、開發者展示及短期發布頻率並不等於成熟技術者已形成一致共識。因此本方案將其用於**候選優先排序**，而不是直接當成正式技術資格證明。

### 最終工具路線裁決

APGGE 首版採取：

**成熟 Runtime＋新興 Agentic Asset Production＋成熟 Technical Art 工具＋AES 工程控制面。**

具體組合為：

- Three.js／TypeScript：穩定主圖形基礎。
- ThreeNative：優先複用遊戲框架及 Agent 工具。
- Greenware 0.1.5：優先驗證的程序化資產工作台。
- Blender＋Material Maker：成熟圖形生產保障。
- DeepSeek V4.1 Flash：美術視覺監督。
- Codex＋AES：自主工程施工、改善及交付。

Greenware 的預覽功能需要 WebGPU 驅動，因此應將其 Build-time Asset Production 與 Three.js WebGL2 Runtime 分開驗證。不能因為兩者都是程序化圖形工具，就假設所有 GPU、Shader 及匯入能力天然相容。

---

# 第四篇｜APGGE × AES 正式產品架構

## 4.1 產品身分

| 欄位 | 候選正式定義 |
|--------|--------|
| Product Name | APGGE |
| Full Name | Agentic Procedural Graphics Game Engine |
| 中文名稱 | 代理式程序化圖形遊戲引擎 |
| Repository | `shw097-team/APGGE` |
| Product Type | Agentic Game Production Engine |
| Technical Subtitle | AES-powered Code-Native Game Development System |
| Initial Release Target | v0.1.0 |
| Primary Host | Native Codex |
| Engineering Stack | AES |
| Primary Runtime | Three.js |
| Primary Art Supervisor | DeepSeek V4.1 Flash |

v0.1.0 為建議首版產品目標，不代表目前已存在該版本。

## 4.2 完整架構分層

### Owner／非遊戲專業使用者

自然語言創意、玩法、美術偏好

## Native Codex × AES

唯一工程控制面

## APGGE Game Domain

遊戲領域生產能力

**Authoring Toolchain**

Greenware

Blender

Material Maker

Procedural Recipes

**Game Runtime**

Three.js／ThreeNative

Rapier／Navigation

Web Audio

TypeScript／Vite

**Observation &amp; Evaluation**

DeepSeek Flash × Playwright × FLIP × OpenCV × FFmpeg × GPU Profiler

### 完整可玩高品質遊戲 DEMO

遊戲成品＋原始碼＋配方＋品質證據＋可重現建置

APGGE 不需要永久運行的中央服務、額外資料庫或另一個 Agent Scheduler。

它本質上是由遊戲專業 Skills、領域契約、工具接合、可執行配方、遊戲模板及驗收能力所組成的生產引擎。

## 4.3 三層權威與資料邊界

| 層級 | 權威責任 | 不應承擔 |
|--------|--------|--------|
| Owner | 產品原意、重大偏好、授權 | 日常工程施工 |
| AES | Goal、Plan、Grant、Lease、正式接受 | 自行發明遊戲美術技術 |
| APGGE | 遊戲設計、圖形生產、玩法及領域驗收 | 第二套工程控制面 |

DeepSeek 視覺監督與確定性測試工具均屬證據提供者，不是最終 Mission Acceptance 權威。

---

# 第五篇｜八大遊戲專業能力與 Skills 完整規格

## 5.1 Skills 配置

新專案採用一個啟動入口加八個專業 Skills。

| Skill | 核心責任 | 必須產出 |
|--------|--------|--------|
| `apgge` | 啟動、AES 綁定、領域路由 | Mission 與能力需求 |
| `game-design` | 原意、玩法、關卡、設計 | GDD |
| `procedural-graphics` | 幾何、材質、世界、Shader | 可執行圖形配方 |
| `technical-art` | 美術方向、風格、構圖 | Art Direction Contract |
| `gameplay-programming` | 玩法、物理、NPC、互動 | Playable Runtime |
| `audio-ui-game-feel` | 視聽、操作、介面 | 完整玩家體驗 |
| `asset-pipeline` | 資產生成、驗證、匯入 | 可重現資產 Bundle |
| `game-qa` | Playtest、視覺及效能驗收 | Raw Evidence＋Findings |
| `autonomous-refinement` | 修補、配方改善、泛化 | Validated Reusable Capability |

這九個 Skills 不需要對應九個永久 Agent。AES 根據實際任務依 JIT 方式啟用必要能力。

## 5.2 各 Skill 的輸入、執行及停止條件

| Skill | 輸入 | 主要工具 | 停止條件 |
|--------|--------|--------|--------|
| Game Design | 使用者原意 | CKRS、OIRP、Codex | 重大原意矛盾未解決 |
| Procedural Graphics | 美術目標、資產需求 | Greenware、Blender、Three.js | 生成失敗、結構不合格 |
| Technical Art | 參考、風格、場景 | DeepSeek、Material Maker | 視覺重大缺陷 |
| Gameplay | GDD、規則、模板 | ThreeNative、Rapier | 核心循環失效 |
| Audio/UI | 互動事件、體驗需求 | Web Audio、ZzFX | 重要操作或視聽回饋缺失 |
| Asset Pipeline | Recipe、Seed、參數 | GLB、Validator、Meshopt | 授權、來源或匯入失敗 |
| Game QA | 實際 Build | Playwright、FLIP、FFmpeg | 缺少必要證據 |
| Refinement | 可重現缺陷 | CKRS、FDE、EDL | 預算耗盡、回歸或無進展 |

各 Skill 只負責其領域工作，不自行持有 AES 任務終態。

## 5.3 外部 Skills 的複用策略

Greenware、ThreeNative 已經提供自身的 Agent Skills 與工具使用指引。

APGGE 應直接複用這些原生 Skills 的有效內容，並讓自身 Skills 負責：

1. 何時使用外部工具。
2. 使用者的遊戲需求如何轉換成工具輸入。
3. 工具輸出如何被遊戲實際消費。
4. 如何驗證工具結果真正達標。
5. 如何將改善成果沉澱為下一款遊戲的可重用能力。

不應把所有外部 Skills 重新抄寫一遍，也不應直接將第三方 instructions 全域安裝而未檢查權限、授權及衝突。

---

# 第六篇｜程序化圖形直接生產技術

這是 APGGE 最核心的專業技術基礎，也是相較於原 CNPGP 最需要實質提升的部分。

## 6.1 五層程序化圖形架構

APGGE 主要能力累積區域：L3-L5

成熟外部技術直接複用：L1-L2

APGGE 的研發價值集中於 L3、L4、L5。

不是重新實作 Noise、Bevel、CSG 或 PBR，而是讓 AI Agent 能直接將成熟算法組合成專業資產、完整場景與遊戲作品。

## 6.2 完整 60 項程序化圖形能力地圖

保留原 PGF 研究的六大技術領域，但以外部專業術語重新整理。

以下為能力覆蓋目錄，不代表首版必須建立 60 個自研模組。

### A. Procedural Geometry &amp; Modeling

| ID | 能力 | 優先技術來源 |
|--------|--------|--------|
| PG01 | Parametric Primitive Modeling | Three.js／Greenware |
| PG02 | Bevel &amp; Chamfer | Greenware／Blender |
| PG03 | Extrusion &amp; Inset | Three.js／Blender |
| PG04 | Lathe &amp; Revolve | Three.js／Greenware |
| PG05 | Sweep &amp; Loft | Greenware／Blender |
| PG06 | Boolean &amp; CSG | Manifold |
| PG07 | SDF &amp; Implicit Modeling | 成熟 SDF 函式 |
| PG08 | Surface Deformation | Blender／Greenware |
| PG09 | UV Generation &amp; Projection | Blender／Greenware |
| PG10 | Topology &amp; Mesh Optimization | Meshopt／Blender |

### B. Procedural Materials &amp; Textures

| ID | 能力 | 優先技術來源 |
|--------|--------|--------|
| PG11 | PBR Material Construction | Material Maker |
| PG12 | Noise &amp; Fractal Patterns | LYGIA／FastNoiseLite |
| PG13 | Albedo Generation | Material Maker |
| PG14 | Normal &amp; Height Generation | Material Maker |
| PG15 | Roughness／Metallic／AO | PBR Maps |
| PG16 | Wear &amp; Weathering | Procedural Masks |
| PG17 | Rust／Dirt／Wetness | Shader Graphs |
| PG18 | Decal &amp; Label Generation | Canvas／SVG |
| PG19 | Texture Atlas &amp; Tiling | glTF Transform／Shader |
| PG20 | NPR &amp; Painterly Materials | Blender／GLSL |

### C. Procedural World &amp; Environment

| ID | 能力 | 優先技術來源 |
|--------|--------|--------|
| PG21 | Terrain Generation | ThreeNative／Noise |
| PG22 | Biome Generation | Seeded PCG |
| PG23 | Modular Architecture | Greenware |
| PG24 | Industrial Asset Families | Greenware／Blender |
| PG25 | Vegetation Generation | Greenware／Geometry Nodes |
| PG26 | Scatter &amp; Distribution | Geometry Nodes／Instancing |
| PG27 | Road &amp; Path Generation | Spline Tools |
| PG28 | Level Layout | Graph／Grid／WFC |
| PG29 | Environmental Storytelling | Scene Recipes |
| PG30 | Collision &amp; Navigation Geometry | Rapier／Recast |

### D. Lighting, Rendering &amp; Composition

| ID | 能力 | 優先技術來源 |
|--------|--------|--------|
| PG31 | Direct &amp; Indirect Lighting | Three.js |
| PG32 | Environment Lighting | PMREM |
| PG33 | Shadow Rendering | Native Shadow Maps |
| PG34 | Ambient Occlusion | GTAO／SSAO |
| PG35 | Atmospheric Sky | Three.js Sky |
| PG36 | Fog &amp; Volumetric Effects | Shader／Post-processing |
| PG37 | Water &amp; Reflections | Three.js Water |
| PG38 | Tone Mapping &amp; Color Grading | Three.js |
| PG39 | Bloom &amp; Post-processing | EffectComposer |
| PG40 | Camera &amp; Visual Composition | Scene Recipes |

### E. Characters, Animation &amp; Dynamic Effects

| ID | 能力 | 優先技術來源 |
|--------|--------|--------|
| PG41 | Parametric Character Modeling | Greenware／Blender |
| PG42 | Skeleton &amp; Rigging | Blender |
| PG43 | Skinning &amp; Weighting | Blender／glTF |
| PG44 | Animation Clips | Blender／AnimationMixer |
| PG45 | Animation Blending | AnimationMixer |
| PG46 | IK &amp; Attachment | Blender／成熟 IK |
| PG47 | Procedural Motion | Code Recipes |
| PG48 | Particle Effects | Three.js |
| PG49 | Dynamic Weather | GPU Shader |
| PG50 | Interaction Feedback VFX | Game Event Recipes |

### F. Optimization, Production &amp; Verification

| ID | 能力 | 優先技術來源 |
|--------|--------|--------|
| PG51 | Instancing &amp; Batching | Three.js |
| PG52 | Level of Detail | Greenware／Three.js |
| PG53 | Culling &amp; Spatial Queries | BVH |
| PG54 | Texture Compression | KTX2／Basis |
| PG55 | Asset Caching | Build Cache |
| PG56 | Deterministic Generation | Seed／Lockfile |
| PG57 | Multi-view Asset Review | Greenware |
| PG58 | Runtime Visual Capture | Playwright |
| PG59 | Visual Regression | FLIP／OpenCV |
| PG60 | GPU Performance Profiling | Spector.js／CDP |

首版依 Saltline 對標作品的實際需求，優先完成相關能力的直接消費，而不是將能力數量當作開發 KPI。

## 6.3 Saltline 級圖形生產的核心配方

第一批最具價值的配方應集中在以下技術。

| 配方家族 | 直接生產能力 |
|--------|--------|
| Industrial Machinery | 機械外殼、接縫、螺栓、支架、管路 |
| Modular Architecture | 工業建築、門窗、樓梯、欄杆 |
| Surface Weathering | 磨損、鏽蝕、污漬、潮濕 |
| Industrial PBR | 鋼材、混凝土、橡膠、玻璃 |
| Environmental Props | 容器、工具、設備、標示 |
| Procedural Decals | 原創警示標籤、文字、編號 |
| Atmospheric Lighting | 陰影、霧、光源、空間層次 |
| Dynamic Environment | 水面、雨、粒子、動態表面 |
| Character &amp; Mechanism | 可辨識機械角色與動畫 |
| Game Presentation | 攝影機、HUD、視聽回饋 |

高品質程序化圖形不是大量隨機 Noise 的堆疊，而是將**具有語義的幾何結構、材質物理特徵、細節層次、構圖與動態表現**組合起來。

## 6.4 Code-Native 的正式定義

APGGE 採用：

**Code-Native Production × Hybrid Generation Timing**

| 生成階段 | 適合的工作 |
|--------|--------|
| Build-time | 高細節 Mesh、UV、Rig、PBR 烘焙 |
| Load-time | 場景配置、物件變體、關卡初始化 |
| Runtime | 動態動畫、天氣、粒子、互動 |
| GPU | Noise、材質細節、光照、VFX |
| Cached | 高成本且重複使用的資產 |

資產即使輸出為 GLB 或烘焙紋理，只要保留完整可重建的程式來源，仍屬 Code-Native 生產。

### 首版生產模式

| 模式 | 定義 | 使用範圍 |
|--------|--------|--------|
| Strict Code-Native | 主要圖形與音訊由程式、配方及參數生成 | 正式對標驗收 |
| Accelerated Hybrid | 允許合法現成 Mesh、Texture、Audio | 使用者另外授權後使用 |

兩種模式不得混淆。Hybrid 模式的作品不能用來證明 Strict Code-Native 程序化生產能力。

---

# 第七篇｜程序化資產生產與 Greenware 整合

## 7.1 Asset Production Pipeline

新引擎的資產生產流程採用：

Asset Specification → Existing Recipe Search → Procedural Authoring → Multi-view Review → Structural Validation → Runtime Export → In-game Verification → Validated Asset Library。

其中 Greenware 已具備的操作，應直接透過其 CLI、SDK 或 MCP 完成。

### 首個外部工具資格驗證範例

以下為施工階段可使用的候選命令。安裝需在 AES 授權的隔離環境執行。

```powershell
python -m venv .venv-assets

.\.venv-assets\Scripts\python.exe -m pip install greenware==0.1.5

.\.venv-assets\Scripts\greenware.exe discover --capabilities
```

進入隔離的資產工作目錄後：

```powershell
greenware examples --query bench

greenware examples --copy example:trailstop/bench --out programs

greenware build --program programs/trailstop/bench.gw.py --out out

greenware measure --bundle out/bench --contacts

greenware check --bundle out/bench
```

建立同一資產的變體：

```powershell
greenware build --program programs/trailstop/bench.gw.py --params '{"width":1.8}' --out studies

greenware check --bundle studies/bench --against out/bench
```

輸出 Runtime 資產：

```powershell
greenware export --bundle studies/bench --out delivery/bench --runtime
```

這些操作來源於 Greenware 官方文件；本輪未在實際環境執行。正式施工應將版本、套件 Hash、執行環境、生成結果及匯入證據納入 AES TRC。

## 7.2 資產工作台的正式准入條件

Greenware 不因為展示畫面漂亮而自動成為正式主依賴。

必須完成以下工程驗收：

| Case | 驗收義務 |
|--------|--------|
| GW01 | 安裝及版本身分 |
| GW02 | 原生 CLI／MCP 正常運作 |
| GW03 | 固定參數重建 |
| GW04 | 不同參數的有效幾何變體 |
| GW05 | 固定攝影機多視角比較 |
| GW06 | 材質與紋理正確輸出 |
| GW07 | Rig／Animation 正常輸出 |
| GW08 | GLB 格式驗證 |
| GW09 | Three.js 實際匯入及渲染 |
| GW10 | Collision／LOD 實際使用 |
| GW11 | 不合格資產拒絕及 LKG |
| GW12 | 原始碼、範例及衍生作品授權 |

Greenware 遇到特定能力缺口時，優先採用 Blender、Material Maker 或 Three.js 原生能力補足，不立即修補 Greenware 上游或建立 APGGE 自研替代框架。

## 7.3 Procedural Recipe Contract

每個經過驗收的程序化配方，應保存最小必要資訊。

以下為 APGGE 候選領域資料契約，不是 Greenware 或 AES 已存在的原生 Schema。

```yaml
recipe_id: industrial.pump.v1
category: procedural-modeling

provider:
  name: greenware
  version: "0.1.5"
  source_digest: "<actual-digest>"

source:
  entrypoint: recipes/geometry/pump.gw.py
  license: "<verified-license>"

generation:
  phase: build-time
  seed: 71041

parameters:
  width_m:
    min: 0.8
    max: 2.4
  height_m:
    min: 1.0
    max: 3.0

outputs:
  geometry: GLB
  materials: metallic-roughness
  collision: required
  lod: required

acceptance:
  structural_case_ids:
    - ASSET-GEOMETRY-01
  visual_case_ids:
    - ASSET-VISUAL-01
  runtime_case_ids:
    - GAME-ASSET-01

evidence:
  status: NOT_RUN
  references: []
```

原生 Greenware Bundle 已提供的資料應直接引用，不重新建立一套平行 Asset Database。

APGGE 只補充遊戲領域需要的美術目標、來源映射、Runtime Consumption 及 AES 驗收關聯。

---

# 第八篇｜AI 美術指導與獨立視覺監督

## 8.1 模型配置

| Lane | 主要模型或工具 | 責任 |
|--------|--------|--------|
| Main Engineering | Codex | 工程目標、施工及整合 |
| Technical Art Implementation | Codex | 程序化圖形程式與配方 |
| AI Art Direction | DeepSeek V4.1 Flash | 美術目標與視覺設計建議 |
| Independent Visual QA | DeepSeek V4.1 Flash | 獨立畫面缺陷評估 |
| Research | CKRS | 技術研究與 RCA |
| Deterministic QA | 原生測試工具 | 結構、功能、效能 |
| Final Acceptance | AES | 正式工程接受 |

DeepSeek 官方現行模型名稱為 `deepseek-flash`，支援原生視覺理解。\[[DeepSeek \| Introducing DeepSeek-V4.1-Flash: smarter, faster, more efficient.](https://deepseek.com/en/news/deepseek-v4-1-flash/?utm_source=chatgpt.com)\]

但正式模型驗收應記錄 API 實際回傳的模型身分，而不只記錄 Alias。

## 8.2 Art Direction Contract

每款遊戲開始時建立一份固定美術目標，內容包含：

| 領域 | 契約內容 |
|--------|--------|
| Visual Identity | 世界觀與視覺識別 |
| Art Style | 寫實、手繪、卡通、NPR 等 |
| Shape Language | 造型、輪廓及比例 |
| Material Language | 材質種類與物理特徵 |
| Color Palette | 主色、輔色、強調色 |
| Lighting | 光照氛圍及層次 |
| Composition | 視角、焦點、空間構圖 |
| Motion | 動畫節奏與動態風格 |
| UI Direction | 字體、資訊層次、介面風格 |
| Positive References | 符合目標的參考 |
| Negative References | 明確禁止的視覺表現 |

使用者不需要親自填寫這份技術文件。APGGE 應從自然語言創意與參考資料自動建立，只有重大主觀偏好無法判定時才請使用者裁決。

## 8.3 視覺評審的實際輸入

[![Myles Griffen - Evil Factory Environment](https://images.openai.com/static-rsc-4/L5j7qjKtY0YF8g1zEjmEuWggzAl5pYzEFTZapS9vTtBOhComRLjoc3o8Dd48Ol_TIeGj8zC3HDAm6Wusrg5gmeJfKYZzqe_j_U0XgOQM4tA6WFv_in5X5CZjuPamKtVSI9zi8Vf06alshpvGAqNiAXGWaN5tkPZYEVlIhGEEZXH0KQZlzebiKbKblLp8nMVp?purpose=fullsize)](https://mylesgriffen.com/evil-factory-environment)

Beauty Render

[![Heart Machine :: Behance](https://images.openai.com/static-rsc-4/BRR9iVXNfTeic1gqZgD3NzGj5m0U_Syriv1ZCuSgcig-8vy5lvuM--MfRxiorQsMRGhjiS5yXXQts6_14DsMgBl1_sTBVgTef3kS0FrZo-vq5uF6M5Vl8nBkez_kUP44pI-01NY5rwPgW1fjWytYjxrcK06AhCYEQAtWGQ_3PlmGFu8L50PExjugB8bcYmm2?purpose=fullsize)](https://www.behance.net/gallery/85597769/Heart-Machine)

Clay Render

[![Post processing - Wawa Sensei](https://images.openai.com/static-rsc-4/XDtiQs586wiB9ccSfpY9IueTxZibAtBGk2ecF5hck04CbLHOumV1alg4PQojDL8aZbF3Q3g34KYDC_pifvr1HMZFMi9_KmDmIn3sSUhkxHUeu8WPbORP18W7eLOB_fqgX0u4reuLttYqMEll0JAqlvfB8zNsH_5W3bEHc_w0RLsJNt4rv3bda6gD9Uzl5e1U?purpose=fullsize)](https://wawasensei.dev/courses/react-three-fiber/lessons/post-processing)

Normal Pass

[![depth-pass (9) | Images :: Behance](https://images.openai.com/static-rsc-4/vqPQo71QAps_sGHb4lahVmCXwUAaI9NTT61ondDU_ehkaUiBuTbz76t5h9bwfeFZtaZabg6CNZOY8M3npA0ZsuUWBvS3NgAwZyzzOOZmuSeOSqdVvCoZTf40uW7urets_Gp_3NmCfiZ4D_5NoiHtv5wJS2RvSvmZO6B5GX3ZyIGvpyzXt3_Sukt17J5HqyoJ?purpose=fullsize)](https://www.behance.net/gallery/41710825/Scifi-City/modules/251595489)

Depth Pass

[![AOV Object ID tutorial](https://images.openai.com/static-rsc-4/ZXN4CMoM9_UUilSyiDgT5Sxfp-OeFYoDIapIvH5eTv1_QGJ4okhFu4GrqaverzGWSHzkMpfseuZN6Unv5knU-_KnzXxX6J0_f4Flxsjww-aQa2HuxnBTYUZsNbbIw_wIUUc7i2MR6JpjMbHQ7-PnKkwlvkvZYs6-EdTyx3FZO5pjEF5DWfgh4jhKbV4OgBTX?purpose=fullsize)](https://help.autodesk.com/cloudhelp/ENU/AR-3DSMax/files/arnold-3dsmax/ax-tutorials/ax-aov-tutorials/arnold_for_3ds_max_ax_aov_tutorials_ax_aov_objectid_html.html)

Object ID Pass

[![Example of a dungeon I can use for reference on the wireframe. | Game level design, Environment concept art, Concept art tutorial](https://images.openai.com/static-rsc-4/mchLYuaun8ueh0iLzl7owSpr3Q6HLjQZf8Xmi1D75Q9C5XNUrKSGri4V_0kpnrJFowM60aIP3yf6SFbHidM9Tog27oETqvTOZxs6UaTdckzzNzGnsKq1EuZ8VKfChm51FoZu_cBjY7rgTgFF6u8Mu4m4VIZt6Y8ASK6hVvXjzSRHf60RbsEqGvkM8PX5zgRQ?purpose=fullsize)](https://in.pinterest.com/pin/example-of-a-dungeon-i-can-use-for-reference-on-the-wireframe--2885187253364707/)

Geometry Diagnostic

各種診斷畫面的概念示例，非 APGGE 實際生成結果。

美術評審不應只看單張精選截圖。

應結合完整遊戲旅程、固定多視角、材質特寫及必要診斷畫面，才能區分：

- 模型造型問題。
- 材質問題。
- 光照問題。
- 攝影機與構圖問題。
- 動態及動畫問題。
- Shader 或 Runtime 整合問題。

## 8.4 Visual Defect Record

DeepSeek 應輸出結構化缺陷，而不是只給「畫面不夠漂亮」等模糊評語。

```json
{
  "finding_id": "VIS-0042",
  "scene_id": "industrial-yard",
  "asset_id": "pump-07",
  "recipe_id": "industrial.pump.v1",
  "severity": "major",
  "category": "geometry",
  "observation": "Mechanical housing lacks structural detail.",
  "evidence_refs": [],
  "root_cause_status": "UNVERIFIED",
  "candidate_causes": [
    "insufficient geometry decomposition",
    "missing edge treatment"
  ],
  "repair_scope": "asset_recipe",
  "acceptance_case_ids": [
    "ASSET-VISUAL-01"
  ]
}
```

視覺評審發現的問題不直接等同根因。

Codex 應依據診斷資料、原始碼與 CKRS RCA 找出實際原因，再進行修補。

## 8.5 JIT 視覺監督觸發策略

| 生產節點 | 是否觸發 |
|--------|--------|
| 新遊戲 Art Direction | 必須 |
| 首個新資產家族 | 必須 |
| 首個新材質家族 | 必須 |
| 首個整合場景 | 必須 |
| Vertical Slice | 必須 |
| 超出已驗收參數範圍 | 必須 |
| 已合格範圍內普通變體 | 抽樣 |
| 視覺回歸異常 | 必須 |
| 最終交付 Build | 必須 |

這樣可以降低重複模型呼叫與不必要的 Token 消耗。

## 8.6 評審校準

正式使用 DeepSeek 作為美術驗收證據之前，建立獨立校準集。

建議初始規模為 240 個案例，六個領域各 40 個：

| 領域 | 案例內容 |
|--------|--------|
| Geometry | 輪廓、比例、結構、接縫 |
| Materials | 材質辨識、PBR、表面細節 |
| Lighting | 光照、陰影、空間層次 |
| Composition | 焦點、可讀性、畫面配置 |
| Motion | 動畫、動態效果、時間一致性 |
| Art Preference | 使用者已表達的美術偏好 |

建議准入目標：

| 指標 | 候選門檻 |
|--------|--------|
| 缺陷辨識率 | ≥90% |
| 嚴重缺陷召回率 | ≥95% |
| A/B 順序交換一致性 | ≥90% |
| A/A 相同畫面判定一致性 | ≥90% |
| 已標註偏好一致性 | ≥85% |
| 重複評審一致性 | ≥85% |
| 結構化輸出有效率 | 100% |

上述數值是建議工程驗收門檻，尚未經實際 DeepSeek 校準，不是已測得的模型表現。

校準失敗時，DeepSeek 仍可提供改善建議，但不能單獨承擔正式美術品質接受。

---

# 第九篇｜完整遊戲生產與使用者體驗

## 9.1 Natural Language to Playable Game

APGGE 的使用方式應盡量接近：

```text
/apgge

我想製作一款第三人稱奇幻探索遊戲，
玩家在古代遺跡探索、解謎及戰鬥，
希望畫面是高品質手繪奇幻風格，
遊戲時間約20分鐘，操作流暢。
```

`/apgge` 是建議的產品啟動方式，實際入口須依 Codex 支援的 Plugin／Skill Schema 實作。

AI Agent 自主完成需求理解、遊戲設計、技術選型、資產生成、玩法、視聽、測試與交付。

## 9.2 完整生產階段

| Stage | 主要工作 | 產出 |
|--------|--------|--------|
| S01 Intent | 理解使用者創意 | Game Brief |
| S02 Design | 玩法、規則、風格、規模 | GDD＋Art Contract |
| S03 Research | 搜尋成熟技術及配方 | CKRS Research |
| S04 Planning | 編譯工程義務 | AES AMBP |
| S05 White-box | 核心玩法及關卡 | 可玩原型 |
| S06 Asset Production | 程序化資產 | Validated Assets |
| S07 Visual Integration | 材質、光照、場景 | 專業視覺場景 |
| S08 Experience | 音訊、UI、操作 | 完整遊戲體驗 |
| S09 Playtesting | 實際完整遊玩 | Raw Runtime Evidence |
| S10 Refinement | 缺陷修補及改善 | 改善版本 |
| S11 Acceptance | 獨立驗收 | AES Acceptance |
| S12 Delivery | 打包、說明、回滾 | Playable DEMO |

## 9.3 完整遊戲的最低產品範圍

首版 APGGE 交付的遊戲不應只是可移動的 3D 場景。

每款正式 DEMO 至少具備：

| 產品能力 | 最低交付要求 |
|--------|--------|
| Launch | 可直接啟動 |
| Main Menu | 開始、設定、操作說明 |
| Onboarding | 玩家理解目標與操作 |
| Core Loop | 完整核心玩法循環 |
| Progression | 具有明確遊戲進度 |
| Challenge | 具有實際挑戰及決策 |
| Feedback | 操作與事件具有視聽回饋 |
| End State | 明確成功／失敗／結局 |
| Restart | 能重新遊玩 |
| Pause | 適用於該遊戲的暫停能力 |
| Save／Load | 依作品需求提供 |
| Settings | 音量、畫質及必要操作設定 |
| Delivery | 不需遊戲開發專業即可遊玩 |

## 9.4 NPC 與動態角色能力

NPC 生產應直接採用成熟遊戲 AI 方法，包括 FSM、Behavior Tree、Utility AI、Navigation、Animation State Machine 及事件驅動反應。

APGGE 應將角色行為與情緒表現拆分為可重用領域能力：

感知事件 → 內部狀態 → 行為選擇 → 動畫與姿態 → 視聽回饋。

例如驚嚇、警戒、疲勞、受挫、恐懼及恢復等遊戲角色表現，應透過明確的狀態與動畫控制產生，而不是每個遊戲 Frame 都呼叫 LLM。

這亦能為使用者後續不同類型的 AI 角色遊戲建立通用基礎。

---

# 第十篇｜AES 全棧最大化整合規格

## 10.1 AES 版本基線

正式施工候選：

| 元件 | 版本基線 |
|--------|--------|
| AES | 0.11.0 |
| AES AMBP | 2026.12.22-r12 |
| PA Blueprint Compiler | 0.5.0 |
| PA FDE Stack | 0.4.0 |
| CKRS | 依 AES 正式相容性與 Owner 核准鎖定 |
| Node.js | 優先複用 AES 已驗證基線 |
| Python | 優先複用 AES 已驗證基線 |
| Git | 優先複用 AES 已驗證基線 |
| OpenSpec | 直接複用 AES |
| mise | 直接複用 AES |

目前 AES 產品 pin 與掛載 CKRS 版本存在差異，應由 WP00 完成實際身分核對，不得直接假設 0.6.0 與 0.7.0 完全相容。

## 10.2 AES 能力消費矩陣

| AES 能力 | APGGE 真實消費方式 | 必須證明 |
|--------|--------|--------|
| Goal | 遊戲完整交付目標 | 實際 Mission |
| Plan | 遊戲施工任務 | 真實依賴與進度 |
| Subagent | 圖形、玩法、QA 分工 | Native Receipt |
| Worktree | 隔離施工及修補 | 實際 Commit |
| OIRP | 原意及需求 | Outcome Mapping |
| AIKD | 已驗證技術知識 | 下一任務實際消費 |
| Blueprint Compiler | 遊戲工程藍圖 | 真編譯 Bundle |
| SBB-LI | 外部工具選型 | Candidate Fit-gap |
| TRC | 工具資格與使用 | Probe＋Consumption |
| FDE Execute | 遊戲工程施工 | Raw Execution |
| FDE RCA | 真實缺陷調查 | 可重現根因證據 |
| FDE Assure | 遊戲驗收 | Exact-case Evidence |
| FDE Deliver | 可玩成品交付 | Delivery Receipt |
| JIT | 依任務啟用能力 | 真實觸發依據 |
| RCC | 完整義務閉環 | Closure Ledger |
| FSOC | 全範圍遊戲要求 | 無未解釋遺漏 |
| Oracle Lock | 固定驗收標準 | 同 Oracle 比較 |
| EDL | 缺陷修補與能力改善 | Red→Green |
| FSAR | 獨立完整審查 | Immutable Snapshot |
| LKG | 合格版本保存 | Rollback Evidence |
| Mission Gate | 最終交付接受 | Trusted Binding |

**AES 全棧複用不等於每一個任務都無條件啟動全部能力。**

正確做法是每個任務考慮適用能力，依 AES JIT 的正式機制記錄 `INVOKED`、`NOT_TRIGGERED`、`BLOCKED` 或 `SKIPPED_BY_POLICY`。

## 10.3 四個工程接面

**Interface A - Intent &amp; Blueprint**

APGGE Game Brief／GDD → AES OIRP／Compiler／AMBP。

---

**Interface B - Research &amp; Acquisition**

APGGE 技術需求 → CKRS Research → SBB-LI → TRC。

---

**Interface C - Execution**

AES Grant／Lease → FDE Execute → APGGE 外部工具及遊戲施工。

---

**Interface D - Assurance &amp; Delivery**

APGGE Runtime Evidence → FDE Assure／FSAR → AES Mission Gate → Deliver。

所有接面以 AES 實際存在的 CLI、SDK、Schema 與授權機制為準。

APGGE 不得自行虛構 AES API，或以本地模擬收據代替真正的 AES 能力消費。

## 10.4 AES 啟動前置檢查

根據現行 AES README，可在其正式安裝環境執行：

```powershell
python -B -m aes version

python -B -m aes loop status

python -B -m aes loop audit --out evidence/apgge-preflight/aes-loop-audit.json
```

重要的是，AES 的 `loop audit` 即使成功，也只是 `STRUCTURAL_PASS_ONLY`，不能直接作為 APGGE 遊戲 Mission 已經合格的證明。

---

# 第十一篇｜自主品質改善與雙 LOOP 工程

## 11.1 整體雙 LOOP 架構

雙 LOOP 共用 AES 的 Goal、Plan、Grant、Evidence、EDL 與 Acceptance，不建立第二套 Scheduler。

## 11.2 LOOP A：遊戲作品改善

每輪改善應保存：

| 欄位 | 用途 |
|--------|--------|
| Baseline Build | 改善前版本 |
| Oracle Digest | 固定驗收標準 |
| Finding | 實際缺陷 |
| Candidate Patch | 最小修補 |
| After Build | 改善後版本 |
| Before／After Evidence | 同條件比較 |
| Regression Results | 防止其他能力退化 |
| Disposition | 保留、回滾、阻斷 |

改善結果分為：

`IMPROVED`、`REGRESSED`、`PLATEAU`、`BLOCKED`、`ACCEPTED`。

這些是領域改善結果，不是另一套 AES Mission State。

## 11.3 LOOP B：共用生產能力改善

只有缺陷涉及共用配方、工具接合、Skills 或生產技術時，才升格進入 LOOP B。

| 缺陷 | 修補層級 |
|--------|--------|
| 單一遊戲門無法打開 | 遊戲本身 |
| 多款遊戲的門碰撞皆失效 | 共用互動配方 |
| 單一模型材質錯誤 | 資產配方 |
| 多款遊戲材質皆缺乏層次 | 共用材質技術 |
| Shader 匯入反覆失敗 | Provider Integration |
| 美術 Oracle 錯誤 PASS | QA 能力 |
| AES Grant／Plan 本身缺陷 | AES 上游工程，另行授權 |

## 11.4 低反覆試錯的核心機制

APGGE 應將改善分成兩種。

\*\*參數型改善：\*\*對既有合格配方調整光照、材質、密度、尺寸、色彩及效能參數。必要時使用 Optuna 或 pymoo 進行有界搜尋。

\*\*結構型改善：\*\*涉及模型結構、玩法、Shader 架構或配方設計時，由 Codex 與 CKRS 進行缺陷分析和最小修補。

不應將所有美術問題都轉化為隨機參數搜尋。

## 11.5 停止與回滾策略

建議初始政策：

- 每次改善前固定驗收標準。
- 不接受重大品質退化。
- 保留最後合格版本。
- 連續三輪沒有實質改善時，轉入 RCA，而非繼續重複生成。
- 超過使用者授權的時間、Token 或成本預算時，保留可恢復狀態。
- 不因為預算耗盡而降低品質門檻或宣稱 PASS。

三輪為建議初始控制參數，正式值應在 AES 工程契約中核准。

---

# 第十二篇｜專業遊戲品質驗收體系

## 12.1 六大品質領域

#### Game Quality Assessment - 初始權重

候選權重用於診斷與改善排序，不得抵銷硬性驗收失敗。

## 12.2 六種互補 Oracle

| Oracle | 驗收責任 | 工具 |
|--------|--------|--------|
| Structural | Mesh、Rig、Material、資產結構 | Greenware、glTF Validator |
| Functional | 規則、玩法、互動、存檔 | Vitest、Playwright |
| Semantic | 物件、材質、場景語義 | DeepSeek |
| Visual | 美術品質、風格、構圖 | DeepSeek、固定參考 |
| Temporal | 動畫、動態、視聽同步 | FFmpeg、Runtime Trace |
| Performance | Frame Time、GPU、記憶體 | CDP、Spector.js |

FLIP、SSIM、LPIPS 等影像比較技術主要用於同場景、同攝影機、同條件的視覺回歸。

不能用不同題材作品之間的像素相似度，直接判斷哪一款遊戲美術更專業。

## 12.3 十五道不可被平均分抵銷的 Hard Gates

| Gate | 正式驗收要求 |
|--------|--------|
| HG01 | 使用者必要需求完整覆蓋 |
| HG02 | 遊戲可正常啟動 |
| HG03 | 核心玩法可完整完成 |
| HG04 | 必要操作與輸入正常 |
| HG05 | 主要資產實際進入 Runtime |
| HG06 | Strict Code-Native 可重建 |
| HG07 | 資產與依賴授權合格 |
| HG08 | 無未解決的 Placeholder |
| HG09 | 無未解決重大視覺缺陷 |
| HG10 | 美術方向符合已核准契約 |
| HG11 | 動畫及必要視聽回饋正常 |
| HG12 | 目標硬體效能達標 |
| HG13 | 無重大功能或品質回歸 |
| HG14 | 原始證據、Build、Oracle Digest 一致 |
| HG15 | AES 獨立審查與正式接受完成 |

其中 HG08、HG09 不得只以色彩數量、截圖存在、圖片 SHA 或模型自評判定。

這是前輪 CNPGP 研究所發現的 Oracle Semantic Mismatch，必須從新引擎第一版就排除。

## 12.4 負向驗收案例

APGGE 必須建立故意有缺陷的遊戲與資產，確認 QA 真的能拒絕不合格成果。

| 負向案例 | 應被拒絕的原因 |
|--------|--------|
| 大量顏色但模型是簡單方塊 | Placeholder／造型不足 |
| 精美截圖但無法遊玩 | Functional Failure |
| 模型獨立預覽正常但遊戲內消失 | Runtime Consumption Failure |
| 角色靜態好看但動畫穿模 | Temporal Failure |
| HUD 遮擋主要操作區 | UI／UX Failure |
| 高畫質但嚴重掉幀 | Performance Failure |
| 只有成功路徑，失敗後無法恢復 | Gameplay Failure |
| 偷換攝影機掩蓋缺陷 | Evidence Integrity Failure |
| 修改 Oracle 降低品質要求 | Oracle Lock Failure |
| 使用未授權外部資產 | License Failure |
| 用舊版截圖驗收新版 | Build Digest Mismatch |
| 評審沒有實際看到畫面 | Visual Evidence Missing |

這些負向案例應透過 AES Oracle Lock、EDL 與回歸測試持續保存。

---

# 第十三篇｜三層 E2E＋DOGFOOD 正式驗收作品

APGGE 必須使用真實完整遊戲作為生產引擎的工程驗收載體。

不能只交付 Skills、CLI、工具安裝紀錄及大量單元測試。

## 13.1 驗收 A：Saltline 級程序化圖形原創作品

建議作品代號：**Breakwater Protocol**

[![Image](https://images.openai.com/static-rsc-4/c7_kvnHYSXOpfvLWlVQATo5Hxb7pbmsAGyE75Y2ArJmUGXS4DeWpd8t3k8ym8bA-gl--I5KVt0AHsD0qiy6Efu7n8u6rfM9fgMYNnT_Eme3sR1upQlNo-Rg7jx-Qha_MSUX8pORRIpDpzF2PZhFcH8CqT3whOnS6DJjr7BuOIZT6PujJSxlZ0KBcxH-Dt_S5?purpose=fullsize)](https://www.redbull.com/za-en/ghost-recon-breakpoint-pvp-hands-on)

[![Modular Pumping Station for Unity - 3D Model by Abandoned World](https://images.openai.com/static-rsc-4/D2fjFUt9Srj_JOpEHrl1oULt9eg6wGYmJExPZg9fX23dFOWXmbZdiV-yRfLDScmlAIYZbwc92o3FO0gu1OZCYZa_QYaapIHL-u6mXjZhcnGYfrSfzN88LdpR-xmuEaGiF_fSDZr9XBvZbrpvq8I9Rb_Yd3wS5Je8gxr8_NR79tm6fTZybVxX3svita_1ONLH?purpose=fullsize)](https://www.renderhub.com/abandoned-world/modular-pumping-station-for-unity)

[![Steam Community :: Monstrum 2](https://images.openai.com/static-rsc-4/TWfy5G--cdueemqjTbgUK4I1iS-C47mnBx3zfzzUObGaWYaiLaWUF3c2_H8gENV6COBpmASe7ot3TBvQy5EPrHm1nOYWnsPthAOiCLuh7xpclKuqkiv1NrPT0cjmEVaH8mnqIBojE1gp2kvn0u5hj1boviV86SAiId57D7u8eY50SMImB_gZ6plusgetZhS-?purpose=fullsize)](https://steamcommunity.com/app/1093170)

[![LEAKED GAME ASSETS - Container Yard Environment Set](https://images.openai.com/static-rsc-4/ckiEEAakI8PDVzLKqcc4a9whKEH-UWwVmGw_16ld3Inllli9XDEnGSVTDPyrYIdnp3S8YNBncByfgxYUDEf74jJMgb1BBJ-ddlz1D2ctIVUWj985kQ_UliZmP1y8QYPLDftPUwUIdLY8oBwJ3NA0SO0vRKHzXhr1SwaQUrJFHr-otegNEJ7Ha63_JUua1m-e?purpose=fullsize)](https://leakedgameassets.com/game-assets-leak/environments/container-yard-environment-set)

[![Pumping station image - INFRA - IndieDB](https://images.openai.com/static-rsc-4/nfIu71S80xYPIeOJDq-bLutydnOvapCfvSo2Bla-MbiRP9nF-1OYexc3a8_v3pLEfZSR6ktsg4_LafzcyM_FvU5YQ4XiuaGrBHaC5AFsjDedqBxwfD_U698QJoiOISpDjQ-nHgHCU77jM-ofxv-6Sm5PmXD3Jrf3fUK6uUNsQUxyAaJXPsXBJ2xtA98U88uK?purpose=fullsize)](https://www.indiedb.com/games/infra/images/pumping-station)

[![Singularity (2010) — дата выхода, картинки и обои, отзывы и рецензии об игре](https://images.openai.com/static-rsc-4/xRPaXTRvUu-kRtuYBy-Qpze82SSbOjGV4GwU00c2IoF0evA4CepVPBb_elJ5k_zAkiIyQhCQLnMwHIz3DGEqlRSqqdlAEvVDivvvL4lPobzn0S7xngi6csO68gFkJBOOSxeNSlsfqxZwo-qvlRvtfAktv8qzU5gawK2HZTyNK_3HcSVhwSJf0I21ePJ0wg_0?purpose=fullsize)](https://kritikanstvo.ru/games/singularity/)

[![Industrial pump station 3D model | CGTrader](https://images.openai.com/static-rsc-4/rQX7PA0Dg-DQkz_HwIm9IGCAzbgGUIX2HYoFwv54kt0MpLi6Rn3PzfrIpqmVIKWdEHnBbVcPzaEYrKNjngpDxfT60UYqkC-v_1nwAkBfyegHnLMwGDBXsXicZVGYT8qKTyC4vMWd-coF6n8gOGAMrJWD5VThfHowRXNDeIMNWIHJMCFYgqCQqTRTL8-6mqqo?purpose=fullsize)](https://www.cgtrader.com/3d-models/industrial/industrial-part/industrial-pump-station)

[![SAND : Raiders of Sophie : images du jeu sur PC, PlayStation 5, Xbox Series X|S et GeForce NOW - Gamekult](https://images.openai.com/static-rsc-4/vNSi5e_i6sCuGn0jVJvX804oTUVVJHSJxXHqyiwO_cl4bLK9UdQtELGPoiJNBNdiBP13QuVG-cgO95KtdbDAh6xraOMtwbNLkmGoaqIiP_FYNc5aOc3XPkAOQfJagZV88KUfEgNKMHzXw7gdJJuOVK7e92FC1HmRDcWdmnxTJFJ2_AJNL5t_GJpN61Fcx5VO?purpose=fullsize)](https://www.gamekult.com/jeux/sand-3050887640/images.html)

[![Steam Community :: Guide :: Black Mesa Map List (With pictures)](https://images.openai.com/static-rsc-4/WqlAPzY84RQ1EnopMZbWQcEPz4uQU9CuH-TMmGMj97KJuMPrjzRCOIKC124p1hRSxacgDaRwu1CX_Ny177HmuFyWVrY4rJs2rQdSFZCUlJsnXUuxzG99Fo3V8sY75QnXbGdWNhTza_qiR7VXPs7IMWT1ulTptHjQKmAkQV4GRLGYqABTiJFv8Pc9cXfcFB6H?purpose=fullsize)](https://steamcommunity.com/sharedfiles/filedetails/?id=1920599249)

[![Docked - Game Database - gamepressure.com](https://images.openai.com/static-rsc-4/yAbdDruskOfuMeaB92UsOLgdFWmc35oSqdaqHqrXLoUYwegxREymjYlQOfNOOWO2SPyCmcnUHsTMNXezrTcZJGNUmnK_4UH2Wzyl5__yq75oUeO6cWjzdwlVfw-ao0v_agxuRy_ylROczkJDPQn511dM1ntcHGJ5931mQKYG3IN4_fw_noWER-aMkbP55c1n?purpose=fullsize)](https://www.gamepressure.com/games/docked/z36eec)

[![INFRA/Locations - Stalburg Wiki](https://images.openai.com/static-rsc-4/X36EHbcMAzakNvu4ph_hohYEUJ_D8KmElHnu7El4HVY8HrZsKWjcEviMlIL_QGhW82856ZF1QRcRgJUu6SDvujHjw6Uskm4QDHE6KEmuxoRpR-2izzCIDdRuLUFVK9rNvgcMU4Bhk7z6291JruO_ntaKiAQjQAzkSR8UbaGDTpt11-0uzhab3MjtQgbooBoH?purpose=fullsize)](https://stalburg.net/INFRA/Locations)

[![Still Wakes the Deep, Xbox series S|X - Linksquest - Product reviews -  Tweakers](https://images.openai.com/static-rsc-4/VkzQelHZt_z9peXrG4WuV6xiDxZ5n8pDJIOg8izMLW3ER5xVsJ0_0QjBV8k4dGSJJLc2M4sdgzIM1-xQ3W7gQpE5UBOGDwP5TBe1udYNJXzwGBelAf6-jKZdhNEvKzjLYbg6Dq58LDkhL0b4Fgy72zc0VvmxGKwJz19QMZg-ew4jIUrdgL_OsP2DZFDn8oLj?purpose=fullsize)](https://tweakers.net/productreview/325746/still-wakes-the-deep-xbox-series-sx.html)

[![Modular Pumping Station for UE & Unity by Abandoned World](https://images.openai.com/static-rsc-4/0tCtB94Y2bRAvUGei_MG4_Jgt0jg76qQLHumlFIe_Kmf2zN4ZaYlMP4X23jJeJ3o8coOqNfLyR1gsriw1FuPakBa87pGvNNc9UbcKRJ4awHfcbgYJielgzZN6Lu37cdYWHTvPatfOtnf06MmDMohMHHsg-lYKd2b_CMaM6hAmCDmg00NM8Q23rc9wwViFafH?purpose=fullsize)](https://www.renderhub.com/abandoned-world/modular-pumping-station-for-ue-unity)

[![BioShock-Like 'Close To The Sun' Is Available Today With Xbox Game Pass (January 3) | Pure Xbox](https://images.openai.com/static-rsc-4/GUpYMuHltuIZkXkiUqrVT4lgLDm5ZFjtC2jGgElKUoWmoK70cB84-613aH6ptkj89RXqEysYTYiyGy9owBObkTsKBqAHJdbU7h4rAhGtInBWQkuV-tU4SU-5WaORXUbSoGGziucXFrLvrNEIJs1qjHp5gSVzHPtDIeTc5pS17QKLsXdG15DRPXvl-pJ-0-O_?purpose=fullsize)](https://www.purexbox.com/news/2024/01/bioshock-like-close-to-the-sun-is-available-today-with-xbox-game-pass-january-3)

[![Final Sanctuary on Steam](https://images.openai.com/static-rsc-4/BOHzgwFuHRmUFRqko4kODu9DocYXibvGNWCdaK0M3PTFDxHUCwLPBDmXN3J_VYE-wN7ySASB4MfhAi7v3cT9dFZ_nrYGpLXeXT-PicPnUEvY-exgIq-zW_MWLV0j79cy4Q3krt9LjVLCdx8_FOvcVcjYM1I1iUXRGHlddnaDpt9DYHqFPkRCbhlO_g5NiDRe?purpose=fullsize)](https://store.steampowered.com/app/3391370/Final_Sanctuary/)

候選美術方向參考，並非已生成的 Breakwater Protocol 遊戲畫面。

| 產品項目 | 候選範圍 |
|--------|--------|
| 類型 | 第一人稱探索行動 |
| Runtime | Three.js |
| 風格 | 高細節工業環境 |
| 場景 | 港區、設備區、室內設施 |
| 遊戲時間 | 約 10-20 分鐘 |
| 玩法 | 探索、設備互動、任務、挑戰 |
| 資產家族 | 初始目標 30 種以上 |
| PBR 材質 | 初始目標 16 種以上 |
| 貼花及標示 | 初始目標 40 種以上 |
| 生產模式 | Strict Code-Native |

其驗收重點是能否達到 Saltline 所代表的程序化圖形技術與整體作品品質，而非複製 Saltline 的受保護內容、遊戲名稱、場景配置或原始碼。

## 13.2 驗收 B：Windforge Expedition 美術重製
[![Check Out How Hand-Painted Environments Were Created for DuneCrawl](https://images.openai.com/static-rsc-4/1EJEY9yEgzBNHG0jLZZF3Xcvcf6myBLy9jk7t2qUpSR4XdBYGyhlu1O1Ooa53eGJxIPKRu5ijP9_LYMhyiC-0NiphfELylR1f6e0p9wqlh6ScVnlx5O_jNzI5PUw5Y80x98SWJNQy75sXTLypYIIHI4V9y1Ldvtxs_7ttpQ1eb8_qoud3XoNk3bL3IiWgm0c?purpose=fullsize)](https://80.lv/articles/check-out-how-hand-painted-environments-were-created-in-this-unity-game)

[![My Time At Sandrock Lands Enhanced Visuals And New Content In Latest Update | Nintendo Life](https://images.openai.com/static-rsc-4/4O1fjVYMetsibmhG3NnN2vvm7pU-oaBGhLQT3HVU_RB72F_-zbOVJvYoZXdkJWoNYUAXyK7oIGDCbgjDliowOp46efiarSsiDloHSMy7KAaLLNF16AaeE5rVZ2cgP_VZKMvVCaN0wXOanV3LJ8l9hUglEL-zrWmDE5z_SNkCmCejlB0zuant0XeeizdhURGw?purpose=fullsize)](https://www.nintendolife.com/news/2024/03/my-time-at-sandrock-lands-enhanced-visuals-and-new-content-in-latest-update)

[![Golem on Steam](https://images.openai.com/static-rsc-4/nsRxNe3oQn48BL7lrTLI8r952uzeWZFnYGJ5vmVs8dypGPBO4LSHGXCkJ_JqH1Ha0ayuSVrbPdV3OyFeVrJsqd3r0g9UxAxKO2Z7Znm2hFTB5zs2V61MdUcnZkM_262ftdlbIWoE9-4DoSI3dQHVMgiXaLJW-TtRTbl3hRI81MnfnwPbvxTRc5QMFxWV22pl?purpose=fullsize)](https://store.steampowered.com/app/646010/Golem/)

[![Laika: Aged Through Blood Review | A Tragic Motorvania](https://images.openai.com/static-rsc-4/SJxeMSrEWPUWUYmTZFPIIFm7c6aan5Amr-TfCsauNHw7boLArMi9NACoX3GTa33Bm-Kuf1cJ8FOk7_1brY-DfKUsraNQ6enBX6bF_yOjvFSh8FdPH0p30KKucZCyizCaxtka45bFkFta_k1Dolaa0KriiI1MouO2fDSl8VrnB24lnr500bkyY2oiZYIycjse?purpose=fullsize)](https://www.idreamofindie.com/post/laika-aged-through-blood-review-a-tragic-motorvania)

[![Annapurna Interactive marks its Tokyo Game Show debut by announcing three new games | VGC](https://images.openai.com/static-rsc-4/kOWArlDUIYAjKe_1bYUP5WJZpzd3_SceiB4eoHZ2aRGSByBadvcWY81xx-tzEH0u6Fwqejk9oys5v0Ri7W_5bHfFyYfZ4NKu4v-I1o4-93xmOrm7MowA0g9nmv5WE9tRPQW_IB0l4N9MDHHUeKcwsyJvEgjdy5a_dX7o5J59yznExvQWcpbzvdRrL4-cs3EI?purpose=fullsize)](https://www.videogameschronicle.com/news/annapurna-interactive-marks-its-tokyo-game-show-debut-by-announcing-three-new-games/)

[![Nathan Jones](https://images.openai.com/static-rsc-4/y3MfOM-GuoiqVq3S4kOFpwi52V_KCmqLA74OYnj6zUZHsCY2JcfgA4NX-iRBkahvXAtLBn9up7QQKlniHE1CzY3x6Niq72xrdRBkvdRzZF_dQbMa0k5XRzl7SEcGTkbTBGvYP3zMHNzUZ_oIfx9PDMNOXz1ub6yA5ntOs1irehGi30zc4gidMYyPECUw7fqR?purpose=fullsize)](https://www.nathanjones.studio/)

[![Save 45% on Glyph☀️ on Steam](https://images.openai.com/static-rsc-4/wLmzAivxaXeURWOSV7bu0A3JOZKz-h_3zGB4_QZrzns-AdNaVCl11dVp_VlUf_WbvgHV2uCS0bgdHIKLhvGqgkLRk5Q4G94wly2CkYOS4yMIG_fUYVEr-u7Uz3SggLKtTr5wMwQOlm7LH5hpMRbYUj5adMYMDFMEVJjUK40bW_35648n-IMA7yJleXcZQPQi?purpose=fullsize)](https://store.steampowered.com/app/1569150/Glyph/)

[![Planet of Lana](https://images.openai.com/static-rsc-4/163zkv7-HTjSklI7W9TiGuRkN8IjrLUpnK4jMQufikRY5FA3WDc_dp0sbEiDmzOpIRWA3jV7MhXSQ8ORzDvHuz3xAcdBsm0NKncW8rFIceoP5-gbKjPnd1JtwPSVptzIXeYiDK5CxbiENyPfIvImCtRFITauYnCnSWVBBTGbAXanqeQcGmbNbTXGjVPsHFfF?purpose=fullsize)](https://wishfullystudios.com/pol1/index.html)

[![Aery - A Journey Beyond Time](https://images.openai.com/static-rsc-4/tebvH7ZOiANb3SnDjIL_RMTwRujDsBaD62tX7FgC_tBu-_eN2iTQAoUkWS8_rQRqe7wUu3tA4wfaBCwvqszpZuzmp5BStwpTQSfHyxBUo5PwgNgW0cAPn8JR-GGalzHn5yBWxDz2ih6-4oY10B6WW59kykVHhSo6NyxhbPmMXyRZCxQpMu2Xya4zZDnkbTuU?purpose=fullsize)](https://store.playstation.com/en-us/product/UP6557-CUSA26716_00-1566988209501540)

[![My Time at Sandrock on Steam](https://images.openai.com/static-rsc-4/cBWBG6ukZAqDW2jsvTqdLMYqxpzAVfODm-F9xNoTKCb5BXGU6_N_nH-JcyHJ-pTAjWyX5cKqB3j5BPmEIR4odVhCayU_M5h2nqm-QZoxmv0WOOoEOojXtsQSMLF_IKkzhLECjQ1NLQftDXesI_4P004NKYmw7ocD_JVj2Ff323KrDLOBttyjjZ04Yr-dpDP1?purpose=fullsize)](https://store.steampowered.com/app/1084600/My_Time_at_Sandrock/)

[![Where to find Sable hoverbike parts for the Ships of Old quest | GamesRadar+](https://images.openai.com/static-rsc-4/i-luDyxfoW-dPCZ-JrE8sFUu_4hmFHBdEtcX_WmjvBPXp1P6-ZWs6X6cgEwRro5oxiFjENSmw-VOyg20zwf5ZKLEpJb5-k1Ldq3dvwTutPQ_98FpnpDcZflwvSh2AXMUXsbl6NoiFPHsl3PVuYRa2imfAIr90lR5dmIkzZqU2uyYF9_qkB4Y3Qy-OVIA8_4z?purpose=fullsize)](https://www.gamesradar.com/sable-hoverbike-parts-ships-of-old-where/)

[![Beyond Extent │ Game studio interviews](https://images.openai.com/static-rsc-4/0cHNQbaND5WCSi7gjtm4gkkHc3TFN1APCbza5vs-AfqZTdBrNpNr9EjQT0H5bIc5HTrturTEnfD9kWm2Z278e-Nlxp7JLdktDfdvt-PjlPo2qhcQvwl4qZyd37K-gIQsmAzmvDS--ND944jZunGfZUzTItLvv906FGoxGLHSsCyEEERfkRMitQ3MA57_TF_L?purpose=fullsize)](https://www.beyondextent.com/articles/how-do-interviews-normally-go)

[![Miyazaki's wonderful mix of sci-fi and magic: a review of the 2D platformer Planet of Lana | Gagadget.com](https://images.openai.com/static-rsc-4/71Jc4jqn8KBNvX8j7agw5PnNOG57nYAkFMoHj3UUgcRezs0bWup01CPaTrhggDNciXBwsYM0eI6nIMzzYkJIOaAV0eLKCKi2dn5S9yj33xac1R2pq-ZakqRQ2PXfOfpvaE3hMblYvdYit4XjUFk9feaLJOWRL9G2dtt3zcIxKX1hz4QPS0Y1S0QfQAwfUg1z?purpose=fullsize)](https://gagadget.com/en/248541-miyazakis-wonderful-mix-of-sci-fi-and-magic-a-review-of-the-2d-platformer-planet-of-lana/)

[![LUNA The Shadow Dust - Screenshots](https://images.openai.com/static-rsc-4/Q_ZunrnWOt1nYAe5_wpnMSBSkRz5Ky_PrPIbtBHvO81b0FV47i8kWUzEbXGjsXFfbNkGTQ3JObf2WEXiUdkNSId4_KaB5gf-2Uvzwo1UL-wn4sdI25vVyhisc-RTqEY0K06LJzaSgdru1d2oYmj9n6HIoPRXe3NovcNljPUhBHVPvuBg79WEDrk55ToybPdR?purpose=fullsize)](https://www.gamestar.de/galerien/luna_the_shadow_dust%2C134574.html)

[![Winds of Arcana: Ruination | 1312 Interactive](https://images.openai.com/static-rsc-4/rDIZrvRyA6jdIqDilnyEx-TzS29XHdwjT2zvYmnhhN9u4VJyRgZAYoqp8C8sar-7a0IPxkxinqwkylcu29S_3387x7QV9Zq_J2l-nOKNGkG6k1P2RssPYkJjJuUBTe8avmWLR9wvhsZOJSubRL-eVeoPHJ4GS_L-tcjRQEP1mTEvGH-uyl5TWB9eJLdvfd_3?purpose=fullsize)](https://1312interactive.com/games/winds-of-arcana-ruination)

[![DuneCrawl on Steam](https://images.openai.com/static-rsc-4/A1u0XFGSdWdA38pQ2ixX0tu4tdvScDrg-EQVbV5F8405p0DsQN-wuVe-OwfWle5WBa72vVBuI0Z4RweQenK5aX9lWGcH7WtK9CfFo-kOPuJRnD1acsM-KcXR6lgUSCzuB9VxvzwP-yytkBd8Q5eSYCds6vEDnxcn9AfgOsCZ_NfflYP40aN9yRKJkHHiUVXY?purpose=fullsize)](https://store.steampowered.com/app/1833200/DuneCrawl/)

Painterly／Inked Myth 候選美術方向參考。

保留 CNPGP 已完成的遊戲功能，集中改善：

| 保留 | 重製 |
|--------|--------|
| 原有遊戲規則 | 角色造型 |
| 探索與資源循環 | 敵人及 Boss |
| 升級及修復系統 | 機械工坊 |
| 戰鬥與結局 | 地形及場景 |
| Save／Load | PBR／NPR 材質 |
| 功能回歸案例 | UI、動畫、VFX |
| 兩種 Art Profile 概念 | 真正獨立的美術風格 |

Windforge 保留 Godot Runtime，避免為了統一引擎而重寫所有已完成玩法。

此案例的主要價值是證明 APGGE 的程序化資產及美術生產能力可以服務既有遊戲，並修補原 CNPGP 的真實品質缺口。

## 13.3 驗收 C：未見原創遊戲
[![Unannounced Ape MMORPG - Environment :: Behance](https://images.openai.com/static-rsc-4/on-5ekd_UEiFCF2zeR0C3T6eo_DJ_Z6xQ_cqZjDXv9GjhbXJOnYWqk5GnYxgP9HWEoY8R0dSwg3RIymbW1xeeOEGsll7Kqd_6kepbIoiOv4_exW8K7FzfquBAmx16jtU-FOC0ZmEbiWJRA-Melm-5ieRNRU9NBhybsClQgf4lmt3jS9GgyiFsHcW0MAWvCJX?purpose=fullsize)](https://www.behance.net/gallery/246409661/Unannounced-Ape-MMORPG-Environment)

[![The Last Flame di Steam](https://images.openai.com/static-rsc-4/ate204VI4j19bwtrE6xR9ABU-Ll-OLrsSGH3FNXIfBGFhA_nxBKFSeMCJsGXRdeTdliIjQY__tOAWvPGKHNwj07PRYgWovJgYp6PGjBZARzJEWwYo8N-fXwXIqFXx_CqLBItxtFgf-SWZdyLDUWENI5dgpKHe5dLohz5KwDW0zmyMfsWK_0CGfzmpHSWDXVD?purpose=fullsize)](https://store.steampowered.com/app/1830970/Sisters_of_Sodomorrah/?l=indonesian)

[![Kainga: Seeds of Civilization | Letöltés és vásárlás ma – Epic Games Store](https://images.openai.com/static-rsc-4/FuJmlsHo1UNis3SdB29LhYByyuVkutAX_m1STUZ42bAMRValREbDI0m-O6-bI2hLwzr3USJ7XjHbgGR8nGUFA_VWbg5a-lVIyVun-sCXMN0_zyrugEBStrGUl_eoyx_I0y4lz46Kx-yVg_yhnkxaUjK2i7-fPSBEtkaejDAqss-wq0j01EU5JX1IWQMi_srb?purpose=fullsize)](https://store.epicgames.com/hu/p/kainga-seeds-of-civilization-7314ee)

[![Steam甲殼騎士冒險刷寶《DuneCrawl》支援４人合作等角射擊新作2026年1月發售 | 4Gamers](https://images.openai.com/static-rsc-4/Ld9qs124cDI3p2cqcCaLpgtX53D_dn46xPxGjT8M1_uH_NHyPrtalcpp8qN-qbk2_oLHvAElahuh5ZM0j_PuzMSy7SBl1l6Jacp2F5FrJgGwd78aP-9WrqmZp34C93XI9_Z2V2QL-6G1w9WDfOuGUJlayiOuuNM6RdJY8AqKv9-XzXTPiBDjm_vVWHsWxxi2?purpose=fullsize)](https://www.4gamers.com.tw/news/detail/75478/dunecrawl-out-january-5th-on-steam)

[![Análise: Ancestory (PC) traz união entre a clássica estratégia em turnos e card games - GameBlast](https://images.openai.com/static-rsc-4/gYGJoNFmzyoVNx5qcVxR-pjG5KEK4yuTGQvCExJQPmaMk6SL4Y5XyksRVbBVKz-WTLGXdV624AjFPzqyWcXqk5HLcm4Ur5zf2yQIKeqPSCPw92T2ih9ZsbmvgCRY0xQtt3YkvcCcaMSY1echsrR6Xj94Hqg2rzz_6xXNMuSkTjRyjuk9Ok3UGbXNMRoYgdDH?purpose=fullsize)](https://www.gameblast.com.br/2015/10/analise-ancestory-pc.html)

[![Earth of Oryn - Fantasy city/kingdom builder with strategy and a deep lore. - Indie Showcase - GameDev.net](https://images.openai.com/static-rsc-4/eHhpjH4l9_mpKBNrYKIbgLjmKQ6EVW8H3Jy4BdqR9On5SYipessB8bFLaD97KVErr6bhbnPy6t40YBXfO11npcQHgLRj6rs4r-yqfJF6pUzgfoVtmeouXsnRnIxq-mC1uls8k7UguAmBOxijfJ-USStA8nzyMqR6liKYUr94prQNg9bsNbTsDmDg36JqECVq?purpose=fullsize)](https://www.gamedev.net/forums/topic/713331-earth-of-oryn-fantasy-citykingdom-builder-with-strategy-and-a-deep-lore/)

[![Moonbreaker on Steam](https://images.openai.com/static-rsc-4/XIz_srx8UQ_uHFrEPNrvgMeutE4HBv6xyJQ_AJeUVASLnp9ZEYDcqFRd735po25s7LtGUsTXeI0quoZ2upIprjbmcQrpW0JHE3L54QxheVqsjdH0yoY_siUiuhHtl4cNRUe7j6CGGAAqkMK-b-7RkNmS8tB8atYaNor2Flrp2alQZ1jVKykW_JFkn8-KuHy6?purpose=fullsize)](https://store.steampowered.com/app/845890/Moonbreaker/)

[![Mythos: Build & Survive on Steam](https://images.openai.com/static-rsc-4/lI8QzbYBWcTwc_qtv26a3kG1QbvdDg9PY9Vy5ozoVt_R9zXxVY8Ft_Ks_tRdFOEpB5yCC6JYS74e4nJW51ext10MMFMy6nuae1MDVt2abehxlN0pvKctUKF7X21YmWrbObXLTmJtzHZQOpq7t_vA0nXTtjIfDHmO2wM1aG8yx3H6CMnqRrAMPRDA0VLDA78R?purpose=fullsize)](https://store.steampowered.com/app/1570220/Mythos_Build__Survive/)

[![For The King II on Steam](https://images.openai.com/static-rsc-4/lhAhywVlgag0hwUEOwQflk-h1ecQNZBHYycp14HRYw-kl6FEhQzcCz4d1HYKMqB1bIK0D6e0t6EZ5sTreUdbXYsqUbWoXrudWKjgAFSl9DMmaWryTIbapiJyP7iFNz_nWP8GRjF8FW_po0zXXJmIBMP5zr7MZrB_6rvF-5hju_MALAZw3iwiVM06XJjpq_ev?purpose=fullsize)](https://store.steampowered.com/app/1676840/For_The_King_II/)

[![荒廃した世界で基地建設や防衛、自動化を進めるRTS×サバイバルACT『Machine Mind』3月6日リリース！ | Game*Spark - 国内・海外ゲーム情報サイト](https://images.openai.com/static-rsc-4/DqRIzL2wtSoRq10WZ9joXRVmu57HquQnE5rZTENJmRFy6E9MtBS9OMf3F29QdjFDZ9TEjbmTq2BOJ9Lsef0rkwTFx4_6R3e01hFogjXh9dWwCkJEQA5CcB854OlpZmp6ZwkEgxPynU_iwDodBBIs37R2Tkpv3jMxljbvoSRIUbh3LHraWGC_MQLFvJDf_dgs?purpose=fullsize)](https://www.gamespark.jp/article/2026/02/16/162849.html)

[![Eternal Mist on Steam](https://images.openai.com/static-rsc-4/b8iVFbhOwOImmVeenySj1WIKFMcgPY1TXe4Cr1-3qojvJ9hSQrJJ9oTvsziH0CgctBzKUM8BRuKnPjIYmedsnid_cXNgahycwUyaoWRdcS2kk-ZjSnwCfiCZKrTUtyqRoiNSR1VhvKlRkyWUAqQUoM6uYhkhZwKJZKZsgrx4a9w_3WrJ51lwOC_ABBr-h75j?purpose=fullsize)](https://store.steampowered.com/app/2102300/Eternal_Mist/)

[![Kup Thronefall - PC (Steam)](https://images.openai.com/static-rsc-4/xHjavoAF00BEGQjPE6MaWhlVNSIyiCVDjDJXwKkK2ma-qJvMSOi2JUkQ1RZjiiZi2pbQPfH5cFJB6dKSVwO7s53Lez6Yx_ujc-tlYQd9raulE2wygeuLqKp3kR2lnU4SA8WS52kR0begXMVWO5ND-1k4MWZuzfv8PbwhX9ZrCjT_r1JxGxMJO0BsZbIH4ttI?purpose=fullsize)](https://www.instant-gaming.com/pl/14775-kup-thronefall-pc-steam/)

[![Sunderfolk, Co-op Tabletop RPG is Out Now - Steam Deck HQ](https://images.openai.com/static-rsc-4/mJ4niqD6LegKHj2sS37ENcudedBUFuCtnQLDcIKxkzlcSVe_PnSDEEpoLlnXfa2WbGgTgTofhbc2vu2891ASVpPHWHVwAataUOYd3MZxt3lmG6TBBl_74zbhczZOVsfFUY0fMOmri2RMefJzVLvhKops4tyGnYEOqhaX73kpWb1XxF2af49WiDyLTTpUA8V-?purpose=fullsize)](https://steamdeckhq.com/news/sunderfolk-tabletop-co-op-out-now/)

[![Empires Apart - Arab Civilization Pack on Steam](https://images.openai.com/static-rsc-4/5YMYLpTyZRw1DBm_ijWl7EpqUOAfBHJ8j3e_O0ZnAfswcwChg-wErtJzdAiNuGtJnB0RinkR7mGMqhHe3E6eO-uDjW5PaAfieH3uH9OeJNtrpcbsBBWo4pHCkixHPbPTaBeh_-B56NNnQQrJUk9rftDwY_YcTOVMGOdBzwYMdoolRqtvkpADbM-h8UzoFRJ_?purpose=fullsize)](https://store.steampowered.com/app/912830/Empires_Apart__Arab_Civilization_Pack/)

[![DuneCrawl Official Release Date Trailer - video Dailymotion](https://images.openai.com/static-rsc-4/S3LS-RHwILlyEj_QwvjpdJAhIOFQoXpYoN-VJRb61IFziafKzlbAt1AGkWeR0E4VC1CI8JrURbGslzwRiG59X6-RfA6fPSQ4fUxF0O5G_nUES3WNxx3BFcP_cMkwLoBMiIq8zQ-ghd4HR01LufYAt1zVxlkI5Mu990Vl4k0Abp1-8p3o5w0GaIBFxmT71ckW?purpose=fullsize)](https://www.dailymotion.com/video/x9uff6m)

[![Save 50% on Skygard Arena on Steam](https://images.openai.com/static-rsc-4/pRLwazBWDrukI2v9dv2aPldwPJTzTlT6bg9cNpV8ooxCIq3uqJ_l14vm_FMLBrvBRwZDKeELrevdZa9pFLIXMix9clC3zBdnL_Qqp606qFHR0gcrQ_N-1L4XhozAzEkOqpmKwNNL1BUVZvVsZcfcHVdZ-BTg4GQvvhfRHNVzBoQERIabiRAjdwNeOvqFjRwT?purpose=fullsize)](https://store.steampowered.com/app/2148970/Skygard_Arena/)

[![Longsword - Tabletop Tactics on Steam](https://images.openai.com/static-rsc-4/fOoSMMU8s-EJNpypeCl9mN_GWGWD68R45qsf14NpiwNtPujqNZfsLrbU5SGvvHVMzhR0Gm5dav3K8BvPZ-Gy7wvJFot6ZIFzYlcahjWX_SpzaWpGFDhrWm-j6bWsHWjiPNyvNYUYmZ6ddxgazvby-jMMOwat21jzx361yeVmE5zS7F96UOgtKYZWurVgtpt1?purpose=fullsize)](https://store.steampowered.com/app/428610/Longsword__Tabletop_Tactics/)

[![Machine Mind on Steam](https://images.openai.com/static-rsc-4/qZHg-JvOOryRmgTDbeQO25zZtS-F-YObFiMPX2b_6w1-BWkc6l3Sle6W6KUIJrmFOOVT8bBdo_QIpt_n25SKO5f7S1ficL1fouygtklpvwCPE3lUn-V_78pldqysrkaS7qym0sqSh_d0gSD43NAp10V1ZPpGnqfKGaEhKezZqjjAKqx2qWNnDiWmFivDbtTO?purpose=fullsize)](https://store.steampowered.com/app/2861590/Machine_Mind/)

[![Dominus - Multiplayer Sim Turn Based Strategy on Steam](https://images.openai.com/static-rsc-4/PXBsHYFtt-JBE1ovC3mswH9HILoWeu-Qv5n2H1C98wxagsCsIH2738AKUINLuJGB7r8DwM9XsvTBs8nsFXSVLqbfFtwUiajCvWoCrrftiQzF9Npov4zGgsTBdbOHJp8qJRD3aR5KTKnrD2QUShXRYBi1teg73UkppSUgZe5wbbTAM2nGdenfN9BfqA902jcx?purpose=fullsize)](https://store.steampowered.com/app/1333480/Dominus__Multiplayer_Sim_Turn_Based_Strategy/)

[![Steam Community :: For The King II](https://images.openai.com/static-rsc-4/3C0fSKHfipcL-JbqSY8dohZyj0aSyFKX_qY0P0pZgopl6B4HinoYRSqhGnz7oztGPDG6x-fJhdm1d47n1QZB4eaFq49m9vadk1cYmqvdmaqXBibJnHBjWDUbobjp2WRiNKi60JthVUiV3ugp6OhlDaw10FKtd5F711H5lzDXl64s3CRSWA4aolLiZPYKY6c_?purpose=fullsize)](https://steamcommunity.com/app/1676840/)

不同視角及玩法類型的候選參考；正式 Holdout 題目尚未指定。

第三款遊戲應在 APGGE 的配方、工具及 Skills 基線凍結後，才由使用者提供全新遊戲創意。

建議驗收範圍為小型 2.5D／3D 策略、自動戰鬥或探索類遊戲，與前兩款具有明顯不同的美術及玩法需求。

正式 Holdout 不應提前將完整題目交給施工 Agent。

## 13.4 三款作品的工程證明

| 驗收作品 | 技術證明 |
|--------|--------|
| Breakwater Protocol | 高品質程序化圖形直接生產 |
| Windforge Remake | 既有遊戲美術修補與跨 Runtime 資產生產 |
| Unseen Original Game | 泛化能力及非專業使用者端到端生產 |

三者共同構成 APGGE 的產品級驗收，不以單一成功展示替代泛用能力。

---

# 第十四篇｜Repository 與產品封裝

## 14.1 正式候選目錄

```text
APGGE/
├── README.md
├── AGENTS.md
├── LICENSE
├── .codex-plugin/
│   └── plugin.json
│
├── skills/
│   ├── apgge/
│   ├── game-design/
│   ├── procedural-graphics/
│   ├── technical-art/
│   ├── gameplay-programming/
│   ├── audio-ui-game-feel/
│   ├── asset-pipeline/
│   ├── game-qa/
│   └── autonomous-refinement/
│
├── integrations/
│   ├── aes/
│   ├── greenware/
│   ├── blender/
│   ├── material-maker/
│   ├── threejs/
│   └── deepseek/
│
├── contracts/
│   ├── game-brief.schema.json
│   ├── art-direction.schema.json
│   ├── recipe.schema.json
│   └── visual-finding.schema.json
│
├── recipes/
│   ├── geometry/
│   ├── materials/
│   ├── environments/
│   ├── characters/
│   ├── animation/
│   ├── lighting/
│   ├── effects/
│   └── audio/
│
├── asset-library/
├── game-templates/
├── games/
│   ├── breakwater-protocol/
│   └── windforge-remake/
│
├── benchmarks/
│   ├── saltline-reference/
│   ├── visual-calibration/
│   └── sealed-holdout/
│
├── tests/
│   ├── unit/
│   ├── assets/
│   ├── gameplay/
│   ├── visual/
│   ├── performance/
│   └── negative/
│
├── scripts/
├── evidence/
├── docs/
├── AMBP/
├── package.json
├── pnpm-lock.yaml
└── DELIVERY-MANIFEST.json
```

原生工具提供的資料格式、資產目錄及配置直接保留。

以上為目標結構，不要求第一天建立所有空目錄。

## 14.2 封裝原則

APGGE 建議交付為 Codex 可使用的遊戲領域 Plugin／Skills 套件，搭配獨立 Git Repository。

AES 本體不打包複製進 APGGE，而是以正式依賴及版本鎖定方式整合。

遊戲成品與生產引擎亦應分離：

| 交付物 | 內容 |
|--------|--------|
| APGGE Plugin | 遊戲領域 Skills 與必要接合 |
| Production Workspace | 配方、模板、工具設定 |
| Game Source | 個別遊戲完整原始碼 |
| Playable Build | 可直接遊玩的成品 |
| Evidence Bundle | 真實驗收證據 |
| Reproduction Guide | 可重建及可回滾說明 |

遊戲成品在正常遊玩時，不應依賴 Codex、AES、CKRS 或 DeepSeek API 持續運作，除非使用者明確要求遊戲本身具有線上 AI 功能。

---

# 第十五篇｜完整可執行工程 Work Packages

本輪將前次 18 個 WP 展開為 24 個可分別驗收的 Work Packages，加入 Greenware、AES 版本對齊、Oracle 負測及實際模型校準。

## M0 - Clean Foundation

| WP | 工作 | 交付物 | 完成條件 |
|--------|--------|--------|--------|
| WP00 | AES 與工具身分核對 | Preflight Evidence | 版本、Hash、授權對齊 |
| WP01 | 建立獨立 APGGE Repo | README／AGENTS | 無 CNPGP 強制依賴 |
| WP02 | 產品契約及 AMBP | 真編譯 Bundle | 使用者原意完整映射 |
| WP03 | External-First 選型 | SBB-LI／TRC | 首批工具准入 |

## M1 - First Professional Scene

| WP | 工作 | 交付物 | 完成條件 |
|--------|--------|--------|--------|
| WP04 | Three.js／ThreeNative 基線 | 可運作 Starter | 真實操作與渲染 |
| WP05 | Greenware 資產生產 | 可重建 GLB | 幾何、材質、匯入合格 |
| WP06 | Material Maker／Shader | PBR 材質家族 | 多材質辨識與一致性 |
| WP07 | 工業場景組合 | Professional Scene | 達成首個美術目標 |

**M1 是最重要的早期止損里程碑。**

APGGE 應在這個階段就產出一個具備專業圖形品質的真實可運作場景，而不是等全部框架、60 項能力及所有 Skills 完成後才首次觀察畫面。

## M2 - Complete Vertical Slice

| WP | 工作 | 交付物 | 完成條件 |
|--------|--------|--------|--------|
| WP08 | Game Design／Art Direction | GDD／Art Contract | 使用者原意覆蓋 |
| WP09 | 核心玩法與關卡 | White-box | 完整核心循環 |
| WP10 | 角色、動畫、互動 | Runtime Systems | 正常操作 |
| WP11 | 音訊、UI、Game Feel | Vertical Slice | 完整視聽體驗 |

## M3 - Autonomous QA &amp; Refinement

| WP | 工作 | 交付物 | 完成條件 |
|--------|--------|--------|--------|
| WP12 | Playwright 真實遊玩 | Journey Tests | 可完成遊戲旅程 |
| WP13 | 多視角及診斷 Capture | Runtime Evidence | Build 一致 |
| WP14 | DeepSeek 評審校準 | Calibration Report | 評審准入 |
| WP15 | Oracle 與負向案例 | Acceptance Suite | 真缺陷可被拒絕 |
| WP16 | AES EDL 修補閉環 | Red→Green Evidence | 同 Oracle 無回歸 |

## M4 - Full Game &amp; Cross-game Production

| WP | 工作 | 交付物 | 完成條件 |
|--------|--------|--------|--------|
| WP17 | Breakwater Protocol | 完整原創遊戲 | Saltline 技術對標 |
| WP18 | Windforge Remake | 高品質重製 | 原玩法保留、畫面改善 |
| WP19 | LOOP B 配方沉澱 | Validated Recipes | 跨作品實際消費 |
| WP20 | Sealed Holdout | 未見原創遊戲 | 無專案特化作弊 |

## M5 - Formal Delivery

| WP | 工作 | 交付物 | 完成條件 |
|--------|--------|--------|--------|
| WP21 | 全範圍回歸 | Regression Evidence | 無必要能力退化 |
| WP22 | AES FSAR／Mission Gate | Acceptance Binding | 真實正式接受 |
| WP23 | APGGE v0.1.0 封裝 | Plugin／Source／Build | 可重建、可安裝、可回滾 |

## 15.1 工程依賴與並行關係

正式依賴由 AES Compiler 產生；圖示為工程邏輯。QA 從 M1 起同步介入，Holdout 必須在能力凍結後才執行。

---

# 第十六篇｜首輪施工命令與 Agent 執行契約

## 16.1 Greenfield 初始化

在使用者正式授權後建立獨立工作區：

```powershell
mkdir APGGE
cd APGGE
git init
```

初始化 TypeScript／Three.js 基線可採用 Vite 官方模板：

```powershell
pnpm create vite games/breakwater-protocol --template vanilla-ts
```

ThreeNative 則在另一個隔離候選工作區執行其官方 Scaffolder：

```powershell
pnpm create threenative candidate-game
```

兩者先比較同一小型遊戲任務的圖形能力、施工成本、Playtest 能力及維護負擔，再由 AES SBB-LI 選定主用方式。

不在正式專案同時維護兩套重複 Runtime。

## 16.2 APGGE AGENTS.md 核心施工規則

建議正式入口包含以下規則：

```markdown
# APGGE Engineering Rules

## Product Goal

Convert non-technical user game ideas into complete,
playable, high-quality original game demos.

## Engineering Authority

AES is the sole engineering control plane.
Use native Codex Goal, Plan, subagents and worktrees.
Do not introduce another scheduler or mission state machine.

## External-First

Search and reuse existing mature capabilities before
implementing new infrastructure.

Prefer native provider APIs, SDKs, CLI and MCP tools.
Build only missing game-domain integration.

## Code-Native Production

Keep procedural source, parameters, seeds and provenance.
Build-time generation is allowed.
Do not claim imported finished assets are code-native.

## Visual Quality

Inspect actual rendered game output.
A screenshot existing is not proof of visual quality.
Use independent visual review and deterministic tests.

## Autonomous Refinement

Reproduce defects before claiming root causes.
Repair the smallest relevant scope.
Keep acceptance criteria unchanged.
Retain the last known good build.

## Delivery

Deliver a playable game, source, reproduction instructions
and actual acceptance evidence.

Never claim PASS for unexecuted or missing tests.
```

正式 AGENTS.md 應由 AES 施工流程與 Codex 實際支援的入口規格共同確認。

---

# 第十七篇｜成本、效能與低磨合策略

## 17.1 避免重複研究

CKRS／AIKD 應保存已研究的工具與配方資訊，包括來源、版本、使用限制、適用場景、已知缺陷及實際使用證據。

新遊戲優先查詢已驗證能力，只有存在新需求或版本漂移時才重新研究。

## 17.2 避免重複生成

採用 Content-addressed Cache：

$$
K=H(S,V,P,R,E)
$$

其中：

| 變數 | 定義 |
|--------|--------|
| S | 程序化原始碼 Digest |
| V | Provider 版本 |
| P | 生成參數 |
| R | Random Seed |
| E | 影響生成結果的環境 |

相同生成條件應優先複用已驗收產物。

Greenware、Blender 或其他工具已有原生 Cache 時，直接使用其能力，不再自建一套通用 Cache Server。

## 17.3 降低模型呼叫成本

| 工作 | 成本策略 |
|--------|--------|
| 玩法規則 | 確定性測試優先 |
| 普通資產變體 | 使用合格配方 |
| 材質參數調整 | 有界參數搜尋 |
| 新美術方向 | DeepSeek 介入 |
| 重大視覺缺陷 | DeepSeek＋Codex |
| 結構型缺陷 | CKRS RCA |
| 全作品驗收 | 獨立 FSAR |

每個遊戲應記錄實際 Token、模型呼叫次數、工具時間、GPU 時間、修補輪數、成功交付成本及配方複用率。

不能只以 API 單價推論整體生產成本。

## 17.4 初始效能目標

以下是 Web DEMO 的建議工程目標，正式數值須綁定使用者實際硬體及遊戲規模。

| 指標 | 建議初始目標 |
|--------|--------|
| 解析度 | 1920×1080 |
| 目標幀率 | 60 FPS |
| 最低可接受效能 | 依目標硬體及作品契約 |
| 畫質模式 | Low／Medium／High |
| Frame Time | 記錄 p50／p95／p99 |
| 輸入延遲 | 實際量測 |
| 初始載入 | 記錄冷／熱啟動 |
| GPU／CPU Memory | 實際量測 |
| 完整旅程穩定性 | 無崩潰及重大阻斷 |

Saltline 的檔案大小、三角面數、Draw Calls 及生成時間只作對標資料，不直接複製為 APGGE 的硬性門檻。

---

# 第十八篇｜風險、阻斷與正式治理

| 風險 | 優先級 | 工程處置 |
|--------|--------|--------|
| Greenware 版本過新 | P0 | Pin、隔離驗證、Blender 替代路徑 |
| ThreeNative Renderer 變動 | P0 | Stock Three.js 基準 |
| AES／CKRS 版本差異 | P0 | WP00 身分及相容性核對 |
| 視覺模型錯誤 PASS | P0 | 校準、負測、獨立證據 |
| 資產授權不明 | P0 | TRC、SPDX、拒絕未授權內容 |
| 高品質資產無法整合 | P0 | Runtime Consumption |
| 只對單一作品最佳化 | P0 | Sealed Holdout |
| 自主改善無法收斂 | P1 | 有界預算、RCA、LKG |
| 過度自建框架 | P0 | External-First Gate |
| 美術與玩法相互退化 | P0 | 多維 Oracle |
| 第三方工具執行不可信程式 | P0 | Sandbox、權限隔離、來源審查 |
| 工具更新造成品質漂移 | P1 | 隔離升級、同 Oracle 回歸 |

## 18.1 不能由 APGGE 自行決定的事項

涉及使用者原意重大變更、第三方付費、作品公開發布、授權條件、外部 Repository 修改或驗收門檻降低，均應遵循 Owner 與 AES 正式授權。

## 18.2 不應成為首版阻斷的非必要工作

不需要先完成商業平台上架、雲端 SaaS、多人遊戲後端、自研遊戲編輯器、通用 AI 模型訓練或所有平台輸出。

首版集中於高品質原創遊戲 DEMO 的實際自主生產。

---

# 第十九篇｜最終交付驗收契約

## 19.1 APGGE v0.1.0 Definition of Done

工程驗收檢查表

# /

[重設]

供正式施工時人工追蹤使用；勾選不等同 AES 真實驗收收據。

[複製驗收檢查表]

## 19.2 使用者最終應取得的遊戲交付物

```text
Game Delivery/
├── Playable Game/
├── Complete Source/
├── Procedural Recipes/
├── Asset Provenance/
├── Game Design Document/
├── Art Direction/
├── Controls and User Guide/
├── Quality Evidence/
├── Reproduction Instructions/
└── Last Known Good Version/
```

其中最重要的不是文件數量，而是使用者能夠直接啟動遊戲、正常操作、完成完整遊戲循環，並實際感受到高品質視覺、玩法及視聽體驗。

---

# 第二十篇｜最終研究裁決與證據邊界

## 20.1 全域工程裁決

| 鑑定項目 | 裁決 | 信心 |
|--------|--------|--------|
| APGGE 獨立 Greenfield 建構 | 採納 | 高 |
| AES 唯一工程控制面 | 採納 | 高 |
| CNPGP 選擇性抽取 | 採納 | 高 |
| 自研底層圖形引擎 | 否決 | 高 |
| Three.js 首版主圖形基準 | 採納 | 高 |
| ThreeNative 優先複用 | 優先候選 | 中高 |
| Greenware 程序化資產工作台 | P0 優先候選 | 中高 |
| Blender／Material Maker | 採納 | 高 |
| Codex 工程施工 | 採納 | 高 |
| DeepSeek V4.1 Flash 視覺監督 | 採納，評審資格待取得 | 高 |
| 程序化圖形五層架構 | 採納 | 高 |
| 60 項能力地圖 | 採納，JIT 實現 | 高 |
| Strict Code-Native | 正式對標模式 | 高 |
| 多維 Oracle | 採納 | 高 |
| AES EDL 雙 LOOP | 採納 | 高 |
| 三層 E2E＋DOGFOOD | 採納 | 高 |
| 固定工期或成本保證 | 不採納 | 高 |

## 20.2 CKRS 本輪研究執行狀態

**研究狀態**

(LIMITED)

---

本輪已實際使用 CKRS 0.6.0 外掛的三項相關 Skills，並進行外部搜尋、GitHub Connector 原始資料讀取及附件交叉比對。

但目前環境未找到可執行的 `ckrs.py`，因此不能宣稱已完整執行 CKRS 原生工具鏈。

此外：

- 七份附件均已納入相關章節研究，但未完成全部約 28,000 行內容的逐行完整語義審計。
- 已取得近期技術社群討論、專業研究、官方網站、部落格及工具教學資料，但未完成獨立影片來源的完整觀看與驗證。
- 未建立全部候選工具近兩個月的 GitHub Star 增長、下載量及社群熱度排行榜，因此不宣稱所有候選皆為近期最熱門工具。
- 未實際安裝 Greenware、ThreeNative 或執行 DeepSeek API、GPU 渲染及 AES 完整 E2E。
- 本方案中的 24 個 WP、品質權重、校準門檻、首款作品代號、Repository 結構及首版範圍，均為本輪提出的工程決策候選。
- 未建立或修改 APGGE、CNPGP、AES 的任何 Repository。

因此，本文是**完整展開的候選工程執行方案**，尚不是由 PA-ASES Compiler 正式編譯、經 Owner 核准且完成工程接受的 AMBP Bundle。

---

# 第二十一篇｜APGGE × AES 最終整合藍圖

Next-Generation Agentic Game Production

# APGGE × AES

### Agentic Procedural Graphics Game Engine

代理式程序化圖形遊戲引擎

---

---

#### 核心生產流程

使用者自然語言創意

AES 自主研究、規劃與工程施工

APGGE 高品質程序化圖形與完整遊戲生產

真實遊戲測試與自主品質改善

### Complete Playable Game DEMO

高品質圖像 × 可玩性 × 視聽性 × 操作性

## 最終結論

APGGE 的最佳發展路線，不是將 CNPGP 的全部歷史架構重新命名，也不是自行開發另一個龐大的 AI 遊戲引擎框架。

而是建立一套**以成熟外部技術為生產基礎、以 AES 為唯一工程控制面、以程序化配方及專業遊戲品質為核心價值的全新 Agentic Game Production Engine**。

尤其本輪發現 Greenware 已開始提供相當完整的 Agentic Procedural Asset Production 能力，更加支持 External-First 路線。APGGE 應集中於外部工具尚未完整解決的遊戲領域整合、自主品質改善及端到端交付，而非重複建立這些工具已提供的功能。

最終衡量 APGGE 是否成功的標準，不是擁有多少 Skills、Provider、工程契約或程序化函數，而是：

**使用者完全不需要具備遊戲開發專業，只需要提出遊戲創意，AI Agent 就能利用成熟程序化圖形技術及 AES 全棧工程能力，自主製作、測試、改善並交付真正完整、好看、好玩、好操作的高品質原創遊戲。**



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)