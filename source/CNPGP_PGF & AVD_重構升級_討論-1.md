# (OK)CNPGP × AES 全域升級藍圖

**User:** Anonymous  
**Created:** 12/21/2026 10:58:03  
**Updated:** 12/22/2026 21:18:23  
**Exported:** 12/22/2026 21:31:03  
**Link:** [https://chatgpt.com/g/g-p-6b28b873b1808191b85f17427fc14bf7-cnpgp/c/6b2895bb-3508-83ee-a8ad-6187b905fb70](https://chatgpt.com/g/g-p-6b28b873b1808191b85f17427fc14bf7-cnpgp/c/6b2895bb-3508-83ee-a8ad-6187b905fb70)  

## Prompt:
2026/12/22 下午6:17:03

![螢幕擷取畫面 2026-12-22 181409.png](https://chatgpt.com/backend-api/estuary/content?id=file_0000000044748211aca2d4730da83492&fn=%E8%9E%A2%E5%B9%95%E6%93%B7%E5%8F%96%E7%95%AB%E9%9D%A2+2026-12-22+181409.png&cd=attachment&ts=499429&p=fs&cid=1&sig=5fc1a7c3cc1269d7466bd723ff5c550d823a27b73fbd75c70c0d10f973970269&v=0)

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
附件上傳0.2.1的遊戲試做結果，這視覺效果簡直是0分，完全無法辨識是啥東西，為何會有這樣的結果?你必須進行深度RCA，並針對這種AI遊戲製作的美術視覺超大瑕疵和缺口問題，進行網路搜索"2026年11月1日"以後的最新資料，搜索"AI遊戲製作美術&視覺"相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」、「本篇對話上傳的全部相關資料」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的"AI遊戲製作美術&視覺"評估 / 鑑定 / 規劃。

最後你必須直接以文字提出完整報告。
"

## Response:
2026/12/22 下午6:17:17 · gpt-6-2

> **檢查資料檔案與圖片尺寸**
>
> 
>
> **檢查資料檔案與圖片尺寸**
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
> **正在分析藝術指導報告**
>
> 
>
> **正在擷取語意稽核資料**
>
> 
>
> **檢視 Painted Frontier 著色器程式碼**
>
> 
>
> **整理 AES 專案說明文件**
>
> 
>
> **檢視完整登陸品質檢查建置腳本**
>
> 
>
> **檢視 QA 執行程式碼**
>
> 
>
> **擷取 Painted Frontier 索引檔案**
>
> 
>
> **檢視並整理 Painted Frontier 專案程式碼與藝術文件**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨7⁩ 個網站⁩**
>
> 
>
> **檢視藍圖關鍵升級內容**
>
> 
>
> **檢視藍圖關鍵升級內容**
>
>
> **已執行工作**
>
> 
>
> 處理時間為 1m 38s

# CNPGP v0.2.1 美術與視覺生產重大失敗：深度 RCA、技術研究與升級規劃

## 一、首先重新裁決 CNPGP v0.2.1 的實際成果

根據主人上傳的 Windforge Expedition 實際執行畫面，我必須修正前回合對 CNPGP v0.2.1 美術品質及 PDQS 驗收成果的正面評價。

**這不是美術風格不符合個人喜好的問題，而是遊戲美術生產、視覺語義、場景設計、UI/UX 及品質驗收同時出現重大失敗。**

目前畫面更接近工程師用於驗證碰撞、材質、光照及遊戲邏輯的 Graybox 技術原型，而不是具有完整美術方向的專業獨立遊戲 DEMO。

尤其嚴重的是，前回合儲存庫提供了以下驗收結果：

| 驗收項目 | 儲存庫宣告 | 實際截圖所呈現的問題 |
|--------|--------|--------|
| PDQS | 85.20 分 | 專業美術完成度明顯不足 |
| AD-VQA | 本地驗收通過 | 場景及物件辨識度不足 |
| Golden Art | 已完成 | 畫面缺少成熟美術資產的特徵 |
| Painted Frontier | 已實作 | 主要呈現幾何體及程序化色帶 |
| DuneCrawl 參考方向 | 已整合 | 未呈現其代表性的插畫式場景美術 |
| 專業 DEMO | 本地品質通過 | 目前所見更接近 Graybox |
| UI/UX | 已驗收 | 大面積文字及黑色面板遮蔽場景 |

這表示 CNPGP 現在面臨的問題不只是「AI 不會製作漂亮的遊戲」，而是更嚴重的：

**AI 生產出了明顯不符合目標的成果，而 AI 自己建立的品質驗收體系，沒有成功阻止該成果被判定為高品質完成品。**

因此，本次 RCA 必須同時追查生產端與驗收端，不能只要求 AI 更換 Shader、增加光照、調整色彩或重新生成幾個模型。

## 二、原始藍圖與實際成果：並非使用者需求定義不清楚

本次重新檢索專案附件，包含《CNPGP\_藍圖》、《CNPGP\_討論》、《CNPGP\_升級\_討論》、《CNPGP × AES 全域升級藍圖》、外部工具整合討論、雙 LOOP 工程方案，以及 AES、AES-PA-ASES、AES-CKRS 升級藍圖。

其中，《CNPGP × AES 全域升級藍圖》已經非常明確地定義：

- I02：類 DuneCrawl 固定俯視手繪 3D。
- I03：DuneCrawl＋Hades 雙核心，**不單一 Shader**。
- R26：Dual Art＋AD-VQA 七層品質驗收。
- R28：PDQS 60 項條件及 15 項 Hard Gates。
- §5.4：投影紋理、手繪材質、固定攝影機、2D/3D 混合、場景美術。
- §5.5：資產美感、參考一致性、場景整合及實際遊玩品質。

《CNPGP\_升級\_討論》第 323 行甚至已經明確指出：

> Shader能建立一致的手繪式效果，卻不能自動等同於DuneCrawl美術師逐物件繪製的獨特線稿、構圖與細節。

因此，這次失敗不能歸咎於主人沒有提供足夠的美術需求。

原始需求已經涵蓋問題的核心，而且先前研究甚至已經預警了這次實際發生的失敗。

真正的問題在於：**原始設計語義在轉化為工程工作、資產生成方法及驗收 Oracle 的過程中，被過度簡化了。**

---

## 三、實際截圖的專業遊戲美術鑑定

### 3.1 這種畫面在遊戲產業屬於什麼階段？

[![Designer 01 Project Setup and Level Blockout in Unreal Engine | Unreal Engine 5.7 Documentation | Epic Developer Community](https://images.openai.com/static-rsc-4/0RR66m0f-RCNiiBrmGGRkUhC6NIC2cxPDMYmjfqkIC4oHjaX5RcYkl31HXknu1_ePvN6edUYAMKcJzW0mYD37nG7hB9tnoSpiyK79VG0B1HwlAdjrabOX5jPCTORlH3biryEJoSaTRFJydwqCYrTJFkKewJSvnQT-sRlDNksCDdTK-wLDSS3jeAEMcja3_-k?purpose=fullsize)](https://dev.epicgames.com/documentation/en-us/unreal-engine/designer-01-project-setup-and-level-blockout-in-unreal-engine)

**Graybox／Blockout**

驗證空間、碰撞、尺度及玩法的工程原型。

[![¿Imaginas cruzar el desierto a lomos de un cangrejo armado hasta las pinzas? Esto es justo lo que propone DuneCrawl, que acaba de aterrizar en Steam - PC - 3DJuegos](https://images.openai.com/static-rsc-4/MkF1TCjL4rR0TIyPB7eDKODvPyGlcinEO1LTl3Elf5uOcDgG96LiLngVV0ojuKic0TnJAyW1fYiVYXaEKWghZihq-PhGXMN5lsMTAsCl9JPH9FWpnydzbrSsd6OyGyTZR6BSUdGTF8xA-wTO4RhJ0e2RIo_1qF2bckcvfP23rgcq7e4F5UFbniQJdCwd6YHk?purpose=fullsize)](https://www.3djuegos.com/pc/noticias/imaginas-cruzar-desierto-a-lomos-cangrejo-armado-pinzas-esto-justo-que-propone-dunecrawl-que-acaba-aterrizar-steam)

**DuneCrawl**

具有完整視覺語義、構圖及插畫式美術的遊戲。

[![Buy Hades II, Hades2 Steam PC Game Key EU - MMOGA](https://images.openai.com/static-rsc-4/gpBgWtq5QHr1NQouzATY1aEslqq5Yl5fSQiuTlwCo92PUY07TzkuOaik4DBQnGbvtFAeeByCSGRzuv4mLa_FGqGsBgLuhRIKQ6BE3c_MMEREoIlYIBbLMdrmJl5cl-XH25ck_HxcpsoGtFlF3Qv0_NzduOe4OUEiE_n56K7TyeanoFZtTOqFX0-saHRtoNdQ?purpose=fullsize)](https://www.mmoga.com/Steam-Games/Hades-II.html)

**Hades II**

角色、場景、材質、光照與戰鬥視覺整合。

[![This clever action-RPG is like playing a whole Diablo adventure in 24 minutes | PC Gamer](https://images.openai.com/static-rsc-4/hMGdfjXv-_qB1P5bgQcdBFhHdExohLKvaF_ZQH9KVBcIpaPYpisaTmMNPZd3OnKrPL3a04qOKHtp3cDts13Jn6nBFtvw7rRSzaSQpiV3CSa53iicbXMZGcNS877Ta1tuLRCQkhZjUnawqNMfBuzXBt25s_kUutlSbxHvFhwBZUadbeW89q3CfBaB4OErXBLP?purpose=fullsize)](https://www.pcgamer.com/this-clever-action-rpg-is-like-playing-a-whole-diablo-adventure-in-24-minutes/)

**Ravenswatch**

風格化造型、戰場資訊及場景層次。

目前 Windforge 的畫面屬於 **Textured Graybox（加上材質的工程原型）** 或 Programmer Art，而不是完成美術的 Vertical Slice。

### 3.2 截圖中的具體缺陷

| 美術維度 | 實際觀察 | 嚴重程度 |
|--------|--------|--------|
| Visual Semantics 視覺語義 | 無法直觀辨認多數物件的身份與用途 | 致命 |
| Shape Language 造型語言 | 大量圓柱、立方體、三角形，缺乏有意義的造型特徵 | 致命 |
| Silhouette 輪廓 | 缺少具有辨識度的角色、機械及建築輪廓 | 致命 |
| Environment Art | 地面大面積空白，場景缺少環境細節 | 嚴重 |
| Composition 構圖 | 缺少主視覺焦點及空間層次 | 嚴重 |
| Material Identity | 多種物件共享相似的條紋及色帶 | 嚴重 |
| Texture Art | 缺少具象表面細節、磨損、接縫與物件專屬紋理 | 嚴重 |
| Color Design | 暖橙、棕色大量重疊，功能物件不易區分 | 嚴重 |
| Lighting | 有基本投影，但缺乏有目的的美術光照設計 | 嚴重 |
| Art Direction | 風格名稱存在，但畫面未呈現完整風格語言 | 致命 |
| UI Hierarchy | 大量文字、資訊與黑色背景框佔據畫面 | 嚴重 |
| First Impression | 第一眼無法建立清楚的世界觀與遊戲幻想 | 致命 |

目前截圖只呈現標題狀態，因此不能據此裁定所有動畫、戰鬥特效及其他關卡的品質。但**單是第一印象與可見場景，已足以拒絕專業美術完成品的宣告。**

---

## 四、深度 RCA：為何會產生這種結果？

### RCA-01：將 AI Code-Native 錯誤實作為 Code-Only Art

這是最根本的架構性問題之一。

AI Code-Native 的正確定義應是：

> AI 以程式碼、CLI、API、可重建配方及自動化工具控制整個遊戲生產過程。

而不是：

> 所有美術圖像、模型、材質及動畫都必須由 LLM 直接撰寫幾何程式碼生成。

兩者具有本質差異。

| 資產生產方法 | Code-Native | Code-Only |
|--------|--------|--------|
| Blender Python 程序化建模 | 支援 | 支援 |
| AI 圖像模型生成原創概念圖 | 支援 | 排除 |
| AI Image-to-3D | 支援 | 排除 |
| 成熟授權美術資產重用 | 支援 | 排除 |
| 生成式紋理及貼圖 | 支援 | 排除 |
| 攝影機投影及紋理烘焙 | 支援 | 僅限程式化來源 |
| AI 自主視覺審查及迭代 | 支援 | 不一定具備 |

CNPGP 並不需要限制 AI 只能使用三角形、立方體、圓柱及數學函式來創作美術。

**Code-Native 應限制的是生產控制方式，而不是美術資產的來源媒介。**

這項澄清對後續全部升級非常重要。

### RCA-02：將幾何結構誤認為完整美術資產

一個圓柱體可以在碰撞系統中代表石柱，但不代表它已經成為具備專業美術品質的古代遺跡石柱。

完整石柱資產至少涉及造型比例、柱基、柱頭、雕刻、破損、材質身份、紋理細節、色彩分層，以及在實際攝影機距離下的辨識度。

同理，一組立方體可以代表工坊機械，但它不會自動產生可信的機械結構及世界觀。

目前的成果顯示，CNPGP 已具備生成幾何代理物的能力，卻尚未充分建立從**物件概念、造型設計到最終遊戲美術資產**的生產閉環。

### RCA-03：錯誤地將 Shader 當成美術生成器

本次重新直接取得 CNPGP 原始 Shader：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/games/windforge-expedition/shaders/painted_frontier.gdshader?utm_source=chatgpt.com)

其核心為：

```glsl
float wave = sin(world_pos.x * 2.7 * brush_scale
    + sin(world_pos.z * 1.9)) * 0.5 + 0.5;

float layers = floor(wave * 3.0) / 2.0;

vec3 grain = texture(albedo_tex, UV * 2.0).rgb;

ALBEDO = mix(primary_color.rgb,
    secondary_color.rgb, mix_value)
    * (0.62 + 0.62 * grain);
```

這段程式能生成色帶、顆粒及兩種顏色的混合效果。

它也直接解釋了主人截圖中，為何不同物件出現相似的橙色、青色條紋。

但是這個 Shader 並不知道自己正在渲染的是：

石柱、沙漠岩壁、木箱、金屬機械、古代工坊，還是具有特定文化背景的建築。

**Shader 可以統一美術表現，但無法代替物件本身的藝術設計。**

這是已取得直接程式碼支持的問題，而不只是一般性的美術推測。

### RCA-04：DuneCrawl 的核心美術方法遭到簡化

### 兩種美術生產方法的根本差異

CNPGP v0.2.1 目前核查到的主要方法

---

原始藍圖要求的 Illustrative Hybrid 路線

[![BACKGROUND - Stylized Post Apocalyptic 1 | Fab](https://images.openai.com/static-rsc-4/mJ-v2goTJFT0WoNBPQyZxTcDZlFidCCpqtBYl3QiJma12wWUE8ZFFyoIfCeB4WCnhY0pWI4_QoDyFbln3N9YJb6dNoZTQhCwIU1v4bJhHGWDC3hMB9IfZLmCmQAiIpptYOZtO6cPDMLhlIAL6MpUYNXNgINW0cUtLsBxjm2SnmGymDYsZhAZO_7J-6ZYPhZi?purpose=fullsize)](https://www.unrealengine.com/marketplace/ja/product/background-stylized-post-apocalyptic-1)

具象概念美術

[![How To Turn Procreate Illustrations Into 3D Backgrounds In Blender](https://images.openai.com/static-rsc-4/y5LRqCNtWiqX0xuu8dv9DQkzHRnmoDhIPPqQfgC_wNapiIM1JpR77Aew7X8FGs3retnWRJd1PVlTQLJ-PTBIAqE4LGTJSwG9rZjV2oDFl1eaf1vpwrXUV2qt8oyZTE7skSLBBSc-X-YSb6BHcH9NRU9-GVnKn0iRmAINV44q2W_tc85xPihBjjCcPAiywr21?purpose=fullsize)](https://80.lv/articles/stunning-background-created-from-procreate-illustration-on-blender-geometry)

幾何匹配與投影烘焙

[![DuneCrawl (PC) key for Steam 🕹️ price from $9.69 | XXLGamer.com](https://images.openai.com/static-rsc-4/WRonvbI1IlSoaBnLknB1gzchSd24TdZN3vfQFpcX4cCGtZn5SOYQGChDVliO2m4lfPyZ-8J9WFROol3tVxDSnSvbJ-kyh1UIlilpMR1lQBB8k2CGe0QZzzm18_9L2t91TlrX4xZn9uRsNetQWji_Ay7Yg_l-AluYIFxEjM88IgJ8yLcct2uPYoM7pxpnZm9G?purpose=fullsize)](https://www.xxlgamer.com/product/dunecrawl-pc-key/)

遊戲場景整合

示意圖與外部美術參考，不是 CNPGP 新版實作成果。

原始藍圖的設計價值，在於使用簡化 3D 幾何承載具有高度藝術表現的圖像，再利用 3D Runtime 提供深度、遮擋、移動及互動。

v0.2.1 核查到的實作主要保留了簡化幾何，卻沒有充分呈現其最重要的具象藝術圖像層。

因此，它保留了 DuneCrawl 路線的工程便利性，卻失去了這條路線最具價值的美術部分。

## 五、最嚴重的 RCA：找到品質驗收誤判的直接程式碼證據

本次已進一步直接取得：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/scripts/qa_execution_runner.py?utm_source=chatgpt.com)

這個檔案是目前最重要的 RCA 證據。

因為它直接回答了主人最值得追問的問題：

**為什麼如此粗糙的遊戲畫面，竟然能通過 PDQS、AD-VQA、Golden Art 及 Hard Gates？**

答案是：多個驗收條件實際檢查的並不是其名稱所代表的品質。

### 5.1 「沒有 Placeholder」實際檢查什麼？

第 105 行：

```python
("no_placeholder", lambda e: (
    bool(e["art"].get("ok"))
    and bool(e["assets"].get("ok"))
    and len((e["golden_p"].get("entries") or [])) >= 6,
    "original assets + locked goldens"
))
```

這段程式實際確認：

1. 美術報告為 OK。
2. 資產報告為 OK。
3. 至少存在六個 Golden Art Entries。

它沒有直接檢查畫面中是否仍然存在用於代替正式美術的幾何代理物。

因此，六張具有大量 Placeholder 的截圖，同樣具備通過此條件的資格。

### 5.2 「專業構圖」實際檢查什麼？

第 138 行：

```python
("composition", lambda e: (
    bool(e["art"].get("profiles", {})
        .get("painted-frontier", {})
        .get("contact_sheet"))
    and len(e["golden_p"].get("entries") or []) >= 6,
    "golden composition/contact sheet evidence"
))
```

它確認 Contact Sheet 的引用存在，以及 Golden Art 數量足夠。

它沒有檢查視覺焦點、前中後景、構圖比例、空間引導、畫面層次或角色與環境的視覺關係。

**有 Contact Sheet，不代表 Contact Sheet 裡面的畫面具有專業構圖。**

### 5.3 「沒有美術瑕疵」實際檢查什麼？

第 139 行：

```python
("no_artifacts", lambda e: (
    bool(e["assets"].get("ok"))
    and all(
        int((g.get("metrics") or {})
            .get("distinct_sample_colors") or 0) >= 24
        for g in (e["golden_p"].get("entries") or [])
    ),
    "nonblank golden metrics and asset checks"
))
```

實際上只要資產報告 OK，且每張圖片具有至少 24 種採樣顏色，即具備通過資格。

24 種顏色可以證明畫面並非單色，但不能證明美術沒有重大缺陷。

### 5.4 「視覺可讀性」實際檢查什麼？

第 140 行：

```python
("visual_readability", lambda e: (
    "HudLabel" in e["main_gd"]
    and "font_outline_color" in e["main_gd"]
    and file_ok(
        "evidence/render-capture/inked-myth/"
        "keyframes/07-zone0-combat.png"
    ),
    "outlined HUD and readable combat frame"
))
```

這段程式確認：

- 原始碼存在 `HudLabel`。
- 原始碼存在 `font_outline_color`。
- 戰鬥截圖存在。

它沒有判斷 HUD 是否遮蔽角色、玩家能否辨識敵人、資源是否可辨認，以及文字資訊是否過度擁擠。

### 5.5 最關鍵的 HG08 Hard Gate

第 195 行：

```python
"HG08": (lambda e: (
    e["assets"].get("ok") is True
) and all(
    int((g.get("metrics") or {})
        .get("distinct_sample_colors") or 0) >= 24
    for g in (e["golden_p"].get("entries") or [])
), "no placeholder/blank art")
```

這是原本應該阻止未完成美術進入正式 DEMO 的 Hard Gate。

但是它實際上仍然以資產報告及圖片顏色數量作為主要判斷依據。

### 5.6 RCA 正式裁決

| 驗收義務 | 實際 Oracle | 裁決 |
|--------|--------|--------|
| 專業構圖 | Contact Sheet 存在 | 語義錯配 |
| 沒有 Placeholder | 報告 OK＋圖片數量 | 語義錯配 |
| 沒有美術瑕疵 | 顏色數量≥24 | 語義錯配 |
| 視覺可讀性 | HUD 原始碼＋截圖存在 | 語義錯配 |
| 專業第一印象 | 標題截圖＋渲染報告 | 語義錯配 |
| 產品視覺身份 | 雙 Profile 報告及 Entries | 語義錯配 |

這類問題可以稱為 **Oracle Semantic Mismatch（驗收判定器語義錯配）**，並伴隨 Proxy Metric Substitution（代理指標取代真正目標）。

它不需要假定工程 AI 有意造假。

即使所有測試命令都真實執行、所有 SHA-256 都正確、所有收據都完整，仍然會產生錯誤的品質結論。

**本次已找到直接程式碼證據，足以確認多個品質 Oracle 無法充分判定其宣稱的美術義務。**

這比單純認為 AI 的審美能力不足更具體，也更容易進行工程修補。

---

## 六、Golden Art 也存在循環驗收問題

本次直接核查：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/evidence/golden-art/painted-frontier/index.json?utm_source=chatgpt.com)

其中第一張 Golden Art：

```text
golden_id:
GOLDEN-painted-frontier-00-title-start

source_frame_ref:
evidence/render-capture/painted-frontier/
keyframes/00-title-start.png

distinct_sample_colors: 3656

status: GOLDEN_LOCAL_LOCKED
```

Golden Art 的 SHA-256 與同一次遊戲渲染的來源影格一致。

這種方法適合建立 Visual Regression Baseline，也就是防止後續修改意外改變既有畫面。

但它不能自行建立品質基準。

現行問題

生成遊戲畫面

將成果鎖為 Golden

確認 Golden 存在

**品質 PASS**

正確方法

預先建立品質目標

生成並比較成果

獨立審查及修補

**通過後鎖定 Golden**

必須區分三種不同工件：

| 工件 | 用途 |
|--------|--------|
| Reference Art | 外部品質與技術參照 |
| Target Art | 本專案原創、預先定義的目標美術 |
| Golden Art | 已通過品質驗收的實際引擎成果 |

目前問題在於將第三項的存在，直接用來替代前兩項及其比較驗收。

這會使 Golden Art Library 變成保存既有缺陷的機制，而不是推動品質提升的機制。

---

## 七、完整根因因果鏈

**R1｜原意工程化失真**

將高品質插畫混合美術簡化為雙 Shader Profile。

**R2｜資產生產能力不足**

幾何代理物缺少具象概念、專屬紋理及藝術造型。

**R3｜場景美術整合不足**

缺少以目標畫面為導向的構圖、環境敘事與視覺分層。

**R4｜Oracle 語義錯配**

以圖片存在、色彩數量、程式碼字串代替實際美術判斷。

**R5｜Golden Baseline 循環驗收**

未充分證明品質的成果被鎖定為回歸基準。

**最終結果：低品質畫面＋高品質 PASS 宣告**

生產端未達標，驗收端也未能攔截。

其中 R4 已有直接程式碼證據；R5 已有 Golden Index 的來源綁定證據。R1-R3 則由原始藍圖、Shader、Art Bible 及實際截圖共同支持。完整的隔離因果實驗尚未執行，因此不能宣稱已取得 CKRS 正式 RCA 唯一根因收據。

---

# 八、2026 年 11 月 1 日以後的最新外部技術研究

本次外部研究找到的成果，與 CNPGP 現在發生的問題具有高度一致性。

目前 AI 遊戲開發領域已經逐漸從「AI 能否寫出遊戲」，轉向「AI 能否產生具備真正藝術品質的資產、正確整合至引擎，並透過視覺回饋自主修正」。

## 8.1 最新專業研究與社群實作

**3AGameFactory-GameBench**

2026/12/01

完整遊戲生產 Benchmark，將生產拆分為 Whitebox、獨立資產生成、遊玩與修補三個階段。

研究發現，即使單獨生成的資產品質良好，也不保證最終遊戲整合成功。現行 AI 對參考美術的一致性仍然不足。

**對 CNPGP 的價值：** 資產品質、場景品質、整體遊戲品質必須分開驗收。

[arxiv.org](https://arxiv.org/abs/2612.01413?utm_source=chatgpt.com)

\[[3AGameFactory-GameBench: A Benchmark for Evaluating LLMs' Real-World Game Development Capabilities](https://arxiv.org/abs/2612.01413?utm_source=chatgpt.com)\]

---

**GameAtlas**

2026/11/26

將專業遊戲製作分解為八個階段、91 項可驗證視覺與空間任務，評估 17 個模型。

表現最佳的模型由首次提交 55.95 分提升至最終 69.10 分，顯示視覺回饋迭代具有價值，但目前 AI 仍難以穩定滿足專業視覺約束。

**對 CNPGP 的價值：** 必須建立具體視覺任務與可修正的回饋，而不是僅檢查遊戲能否執行。

[arxiv.org](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)

\[[GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)\]

---

**Wharton Generative AI Labs**

2026/12/07

六個月 AI 遊戲製作研究發現，AI 經常完成全部功能清單，卻仍產生破損模型、錯誤貼圖及品質不足的遊戲。

研究團隊採用分階段 Skills，將建模、UV 展開、圖像模型紋理生成及實際檢查拆成不同能力。

**對 CNPGP 的價值：** 重用成熟的美術專業流程，不應將所有工作交給單一泛用程式生成器。

[gail.wharton.upenn.edu](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/?utm_source=chatgpt.com)

\[[Pre-Obsoleted Report 1](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/?utm_source=chatgpt.com)\]

---

**GameIQA-AI**

2026/12/01 期刊刊期

收錄 3,939 張 AI 遊戲圖像，涵蓋多種內容及藝術風格，研究指出現有圖像品質指標與人類判斷的一致性有限。

**對 CNPGP 的價值：** 不能使用單一圖片相似度、顏色數量或通用美感分數作為全部美術驗收。

電子先行出版日期為 2026/10/26，屬補充證據；本次取得的是文獻索引摘要。

[doi.org](https://doi.org/10.1109/TG.2026.3747440?utm_source=chatgpt.com)

\[[IEEE Transactions on Games最新文献](https://www.booksci.cn/literature_d55977.htm?utm_source=chatgpt.com)\]

---

**Dazed Loop 社群實作**

2026/12/02

開發者將 Dream Loop 延伸至 Blender Python 建模，利用 Model Sheet、實際模型渲染、視覺審查及反覆修補來製作遊戲資產。

該篇社群貼文在本次檢索時顯示 54 票，提供了近期實務關注度訊號。

**對 CNPGP 的價值：** 即使保留程序化建模，也不應缺少概念圖及視覺迭代。

開發者工作流討論

\[[3d Asset Pipeline Workflow](https://www.reddit.com/r/aigamedev/comments/1yazhgg/3d_asset_pipeline_workflow/?utm_source=chatgpt.com)\]

---

**ComfyUI 3D Game Asset Workflow**

2026/11/04

技術教學記錄將超過一百萬三角面的 TRELLIS.2 初始模型，整理為約 19,738 三角面的紋理 GLB。

**對 CNPGP 的價值：** AI 生成模型只是原料，必須經過 Retopology、UV、Baking、LOD 與引擎驗收。

[aigamedevlabs.com](https://www.aigamedevlabs.com/experiments/comfyui-3d-workflow-from-a-million-triangle-draft-to-a-dcc-tested-prop?utm_source=chatgpt.com)

\[[ComfyUI 3D Workflow: From a Million-Triangle Draft to a DCC-Tested Prop](https://www.aigamedevlabs.com/experiments/comfyui-3d-workflow-from-a-million-triangle-draft-to-a-dcc-tested-prop?utm_source=chatgpt.com)\]

---

**AssetFurnace**

2026/12/01 報導

整合圖像生成、Image-to-3D、模型整理、Auto Rigging、動畫與 GLB 匯出。報導記載 v0.6.0 於 11 月 18 日發布，GitHub 累計超過 1,300 Stars。

**對 CNPGP 的價值：** 可作為成熟模型組合及完整資產生產工作流的候選方案，但需確認 Windows、GPU 及模型權重授權限制。

[3dxdev.com](https://3dxdev.com/assets/assetfurnace-free-image-to-rigged-3d-character/?utm_source=chatgpt.com)

\[[AssetFurnace: Free Image to Rigged &amp; Animated 3D Character](https://3dxdev.com/assets/assetfurnace-free-image-to-rigged-3d-character/?utm_source=chatgpt.com)\]

### 8.2 外部研究的交叉結論

這些研究並不支持「只要提高 LLM 推理能力，就能直接透過程式碼穩定生成專業美術」的假設。

相反地，它們共同支持以下生產原則：

| 技術原則 | 對 CNPGP 的意義 |
|--------|--------|
| Graybox 與 Final Art 分離 | 不得將工程原型升格為正式美術 |
| 具象視覺目標先行 | 先確定應該長什麼樣，再實作 |
| 專用生成模型與確定性演算法互補 | 不要求 LLM 承擔全部圖像創作 |
| 資產生成與 Game-ready Processing 分離 | 原始模型不能直接視為完成品 |
| 資產與場景分開審查 | 好看的單一模型不保證場景好看 |
| 真實畫面迭代 | AI 必須看到自己實際製作的成果 |
| 分階段品質閘門 | 不允許低品質資產大量擴散 |
| 工具重用 | 優先整合既有 Blender、ComfyUI、生成模型及 Skills |

這是本次研究所支持的共同技術方向，不代表所有研究者已形成統一的產業標準。

---

# 九、最值得 CNPGP 導入的外部方案：Dream Loop

本次研究發現，與 CNPGP 當前問題最直接互補的方案之一是：

**[github.com](https://github.com/achimala/dream-loop?utm_source=chatgpt.com)**

它不是另一套遊戲引擎，也不是完整工程控制框架，而是一套針對 AI 視覺生產的迭代方法。

核心是比較實際遊戲畫面與預先建立的目標圖，而不是檢查畫面是否存在。

Dream Loop 使用圖像生成建立目標視覺，再由 AI 實作、截圖、交由不同審查者比較差距並反覆改善。它也建議使用 Blender 腳本或 MCP 進行自動化建模。\[[GitHub - achimala/dream-loop: Agent skill for impressive 3D visuals using Blender \+ image gen \+ subagent critic](https://github.com/achimala/dream-loop?utm_source=chatgpt.com)\]

值得注意的是，Dream Loop 已經被 Nous Research 的 Hermes Agent 整合為可選的 Creative Skill，並加入視覺評分、停止條件及效能約束。\[[hermes-agent/website/docs/user-guide/skills/optional/creative/creative-dream-loop.md at main · NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/skills/optional/creative/creative-dream-loop.md?utm_source=chatgpt.com)\]

### 為什麼它與 CNPGP 高度互補？

| Dream Loop 能力 | CNPGP 現有對應 |
|--------|--------|
| Dream Target | Reference Pack／Art Bible |
| 圖像生成 | AAF 資產生成缺口 |
| Build | FDE Execute |
| 實際截圖 | Game Observatory |
| Independent Critic | AD-VQA／FDE Assure |
| 具體修補 | LOOP A |
| 共用能力缺陷 | LOOP B |
| 收斂及停止 | AES Plan／Closure |

**建議直接研究並重用 Dream Loop 的方法，而不是在 CNPGP 裡重新發明一套 Dream Loop Runtime。**

Dazed Loop 則適合作為資產級 Blender 建模迭代的研究候選。目前已取得開發者近期工作流說明，但尚未完成其原始碼、授權及自動化接口的完整鑑定，不應直接列為已資格化依賴。

---

# 十、CNPGP 應採用的全新美術生產技術路線

本次建議不再以 Procedural Geometry-first 作為所有美術資產的預設生產方法，而是改採：

**Concept-Art-Driven Hybrid Asset Production**

即「概念美術驅動的混合式資產生產」。

這是建議的 CNPGP 領域生產方法名稱，不需要新增獨立 Plugin、Runtime 或控制面。

## 10.1 四種互補的美術資產生產路線

[![Blender 4 | Stylized Market Town Medieval Building 3D Model - Finished Projects - Blender Artists Community](https://images.openai.com/static-rsc-4/frQEoVx16VBtBz4Pn5yJjNlIo94SERZHPXXyEh1GYsw6asQe66-EJm1V3sm-fzQM_cF2AIHUgU64OYV96vErY0G3YE3jaWoRuPv2yKrOCs-f9vwGPUdQYjHwatpCMocnWYE20A1gSHhVrOdjzRkLzRc0q3Ee3xbe8g4T7TBGthOcI_V5KToJZ25BGipbibDB?purpose=fullsize)](https://blenderartists.org/t/blender-4-stylized-market-town-medieval-building-3d-model/1492321)

**Route A｜程序化精細建模**

Blender Python、Geometry Nodes、既有模型配方、專屬 UV 及紋理。

適合建築模組、機械、武器、工坊、道路、牆壁及規則性物件。

保留 CNPGP 現有程序化能力，但禁止將未完成代理物直接當成 Final Art。

---

[![3D AI Game Maker | Browser-Playable Builds & Project Export](https://images.openai.com/static-rsc-4/FQnmM16ZdfAXP7BPsySArbls8MJs4PnDcaAj1X6PFvyIX96Qy8J6D6_H9Kj7kC7Uh7hjMc1NEPA5Zb5fBOswrhKA3f-94CWUiXzLx2JN_UKDeXVtNekKFFZTCiKJDKRx1UyGY9CTnOk4HtZgtYwlnjqFkUIYgK_s5ThjfGgGD_uxqnS5il80FDsLiCxnfEFb?purpose=fullsize)](https://www.seeles.ai/features/create/3d-ai-game-maker)

**Route B｜AI Image-to-3D**

原創概念圖、Model Sheet、Image-to-3D、Retopology、UV、Rigging。

適合角色、生物、Boss、複雜雕塑及具有特殊輪廓的物件。

---

[![Steam甲殼騎士冒險刷寶《DuneCrawl》支援４人合作等角射擊新作2026年1月發售 | 4Gamers](https://images.openai.com/static-rsc-4/Ld9qs124cDI3p2cqcCaLpgtX53D_dn46xPxGjT8M1_uH_NHyPrtalcpp8qN-qbk2_oLHvAElahuh5ZM0j_PuzMSy7SBl1l6Jacp2F5FrJgGwd78aP-9WrqmZp34C93XI9_Z2V2QL-6G1w9WDfOuGUJlayiOuuNM6RdJY8AqKv9-XzXTPiBDjm_vVWHsWxxi2?purpose=fullsize)](https://www.4gamers.com.tw/news/detail/75478/dunecrawl-out-january-5th-on-steam)

**Route C｜Illustration-to-3D Projection**

場景 Blockout、固定攝影機、原創插畫重繪、投影貼圖、烘焙及遮擋處理。

適合 DuneCrawl 類型環境、遺跡、地表、遠景、巨型載具及固定視角場景。

這應是 Painted Frontier 的核心路線之一。

---

[![Stylized Environment Production in Unity](https://images.openai.com/static-rsc-4/OpZSGQahpIy6dhl6UtSen7efY0TwPz8tZ-neK593_zEkCAhCgY1sIJhuqbVbI1kwrGHmdzPq_A55T9KWU_98tSalRkSMTE569nuS7h3d3T1zyqfo2M4dZLmcemlro-5C3AeFafM_dsJcYvDsG7S8iFhsqEO1g8xfxWC-6Xo8nfljR7jbsDm7J9HU-tP3r7uC?purpose=fullsize)](https://80.lv/articles/stylized-environment-production-in-unity)

**Route D｜成熟資產重用與改造**

透過 CKRS／SBB 尋找合法授權、風格適配且可程式化處理的資產。

適合通用角色骨架、基礎動畫、植被、道具及非核心場景。

必須遵守原藍圖 CN-0／CN-1 外部資產核准政策。

### 10.2 為什麼不應強制使用單一路線？

| 資產類型 | 優先路線 | 輔助路線 |
|--------|--------|--------|
| 主角 | B | A、D |
| NPC 人物 | B、D | A |
| 怪物與 Boss | B | A |
| 工坊機械 | A | B |
| 建築 | A、C | D |
| 沙漠地形 | C | A |
| 古代遺跡 | C、A | B |
| 武器 | A、B | D |
| 巨型移動載具 | A、C | B |
| 植被 | C、D | A |
| 地面紋理 | C | 生成式紋理 |
| 角色肖像 | AI 2D 圖像 | 3D Render |
| UI 圖示 | AI 2D 圖像／SVG | D |
| 特效 | Godot Native VFX | AI 生成 Flipbook |
| 骨架動畫 | 成熟動畫及 Retarget | AI Motion Generation |

SBB 應根據資產的語義、品質要求、生成成本、硬體限制及授權，自主選擇適合的路線。

不是要求每個資產都經過所有工具，也不是要求所有資產都使用 Image-to-3D。

---

# 十一、最新外部工具與方案整合鑑定

以下是本次研究最值得納入 CNPGP 美術生產能力的候選工具。

## 11.1 核心工作流與專業 Skills

| 工具／方案 | 主要能力 | 建議 |
|--------|--------|--------|
| [github.com](https://github.com/achimala/dream-loop?utm_source=chatgpt.com) | 目標圖、實際渲染、獨立審查、視覺迭代 | **P0 優先重用方法** |
| [gail.wharton.upenn.edu](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/?utm_source=chatgpt.com) | 分階段美術、UV、紋理及遊戲生產 | **P0 優先研究重用** |
| [github.com](https://github.com/htdt/godogen?utm_source=chatgpt.com) | Godot 專業 Skills 與資產生成指導 | P0 保留既有整合方向 |
| [github.com](https://github.com/msveshnikov/claude-game-pipeline?utm_source=chatgpt.com) | 概念美術→Blender→Godot→Build | P1 選擇性重用 |
| Dazed Loop | Model Sheet 驅動 Blender 視覺迭代 | P1 研究候選 |
| [github.com](https://github.com/InFaNsO/AssetForge?utm_source=chatgpt.com) | 13 階段完整資產處理 | P1 研究候選 |

Claude Game Pipeline 尤其值得研究，因為其工作流已明確涵蓋概念美術、場景配置、Blender Headless、Godot 匯入及畫面巡覽，並提供將繪畫圖像與場景 Layout 對齊的 OpenCV 腳本。\[[GitHub - msveshnikov/claude-game-pipeline: Claude Code plugin: make 3D games from ChatGPT concept art -\> Blender (Python) -\> Godot 4 -\> shipped Windows/Web/Android builds](https://github.com/msveshnikov/claude-game-pipeline?utm_source=chatgpt.com)\]

AssetForge 則將概念、生成、拓撲、UV、烘焙、紋理、骨架、動畫、LOD、碰撞及匯出驗證分離，與 CNPGP 所需的資產工廠架構相當接近。\[[GitHub - InFaNsO/AssetForge: AI-powered game-asset pipeline for Blender — image/text/mesh to game-ready export through 13 stages with pluggable AI and algorithmic backends](https://github.com/InFaNsO/AssetForge?utm_source=chatgpt.com)\]

## 11.2 AI 生成式美術工具

[![Une version « desktop » de ComfyUI (interface nodale pour IA) est disponible en version Beta à cette adresse :  https://lnkd.in/eKnB2wmH | Etienne Mineur](https://images.openai.com/static-rsc-4/ODgUr8SPv2Ix01KDu_cUCaiSg-y416NPaUmlZahDyDgkxm6S2hHlLg9AITBuVP2usDaBKkEe8Hjv0MR1R0xGmUiCkI40Z1JDhmKwM5hKoXlG7U2nk5T5mez6peTcCIaUptz9An2a0en-ptaLyRyMMjdaFCIRFlqwdb8ukIjKmb_UdB9XGFHdoTffF92UfV9z?purpose=fullsize)](https://fr.linkedin.com/posts/etiennemineur_une-version-desktop-de-comfyui-interface-activity-7267107831290507264-devN)

**ComfyUI**

建議作為生成式美術的主要候選工作流介面。

支援可保存的 Workflow、模型選擇、圖像生成、圖像編輯、批次生成及 Image-to-3D 生態。

[github.com](https://github.com/Comfy-Org/ComfyUI?utm_source=chatgpt.com)

---

[![よりリアルになった画像 to 3Dモデル「TRELLIS.2」Microsoftが発表、動画をPOVに変換するAI「EgoX」など生成AI技術5つを解説（生成AIウィークリー） | テクノエッジ TechnoEdge](https://images.openai.com/static-rsc-4/Za13Cj0phpBAfGeQO0k_PiK-vtJukPz9DADVpqxAmMGpAofn__p4ohl5qi10ITLd2vv79ZN05P__rTf-G6Xunk-BOp29bvFKA62om1rIar82reIsv1zz4IryJQzKmfYVhFoveG0UoUCdldzb_YLFiOdYkpRAfbnt173tEerzYoBmHao5JAZmn5JtCytiVE3C?purpose=fullsize)](https://www.techno-edge.net/article/2025/12/26/4797.html)

**TRELLIS.2**

具象 3D 資產生成候選，適合從原創概念圖生成複雜造型及紋理模型。

[github.com](https://github.com/microsoft/TRELLIS.2?utm_source=chatgpt.com)

---

[![Hunyuan3D-2.1: 3D Generative Model Supporting Physical Rendering Textures | Notebooks | HyperAI](https://images.openai.com/static-rsc-4/SiyoQRLQjpEQlH0qIwGJbheVOYJ8ma5vC1DsbYNdLiy8h176IPV7aqYBArhg6J3NTuTxzBrDUhlxpqg0JKh-M6tR9KyN1TaHCJWIZgFIAdnojxbLsK0FeDE2EOXXf1b3gM8nPv9tii6yjqlqa29nucOVdt0HeIvX6BcP7VKPNDYHouZgxaF9aFa6m06EWRPy?purpose=fullsize)](https://hyper.ai/en/notebooks/41207)

**Hunyuan3D**

Image-to-3D 替代後端，具備既有 API 與 Blender 整合方案。

ComfyUI 原生幾何工作流不等於完整紋理工作流，需注意兩者的差異。

[github.com](https://github.com/Tencent-Hunyuan/Hunyuan3D-2?utm_source=chatgpt.com) \[[Hunyuan3D-2 in ComfyUI: Image-to-3D Workflow Steps, and Why Your Mesh Comes Out Untextured](https://www.aigamedevlabs.com/experiments/hunyuan3d-2-in-comfyui-image-to-3d-workflow-steps-and-why-your-mesh-comes-out-un?utm_source=chatgpt.com); [Hunyuan3D-2/README.md at main · Tencent-Hunyuan/Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/blob/main/README.md?utm_source=chatgpt.com)\]

---

[![Trellis 2 - Image to 3D Generator | Production-Ready Assets](https://images.openai.com/static-rsc-4/fiImBFXJxQ_eQpf9vXdZsPjSOkCbzlhplCRGnv5FgBhqcmIw0kP740QXfd7QAtOFEVU5Tpf9Je8cuPMfkQCxtTH-9-OQBioYZqFm-dWd4gh5brQVrXJvdvaiHkeyrbGh0ii1FvQnwiIAA08b47n8LFRKbxPLD3j63XEM6uQxSEoTUNgmS9NYnWATDQyCuK6_?purpose=fullsize)](https://trellis2.cc/)

**TRELLIS Studio**

整合 TRELLIS.2、UniRig、動畫、PBR、Game Preparation、REST API 及 MCP。

本次檢索顯示累計 438 Stars，適合研究其現有接口，而非重建全部功能。

[github.com](https://github.com/yoslo59/TRELLIS-Studio?utm_source=chatgpt.com) \[[GitHub - yoslo59/TRELLIS-Studio: Local 3D asset studio powered by TRELLIS.2 and UniRig: image-to-3D, rigging, animation, PBR exports, game preparation, REST API and MCP.](https://github.com/yoslo59/TRELLIS-Studio?utm_source=chatgpt.com)\]

---

[![Behind the Scenes: Half-Life Illustration](https://images.openai.com/static-rsc-4/b79ZttvGMpLbsfexlH5DFukUvf9hKqk-ztU1JMMSYTLKk2hBU-ZCagrQKr7bUdGgGIBgMTycqMdc6PByIEeHo9VBi2TNrwuLA9226jyKf8-fWpnMHpDybLImQp4wXti3uDElnMxwOwpF3qlcZctNdpTieEKn08YqGaYBld8GC0mwxRULP2--8aZ8FPVp-kII?purpose=fullsize)](https://www.linkedin.com/pulse/behind-scenes-half-life-illustrations-roman-kl%C4%8Do-1to7e)

**Asset Studio**

支援固定攝影機場景、Blockout 重繪、角色身份一致性、3D 道具及 Sprite。

對 DuneCrawl 類型的固定視角混合美術具有很高的技術參考價值。

[github.com](https://github.com/joe-lloyd/game-asset-generation?utm_source=chatgpt.com) \[[GitHub - joe-lloyd/game-asset-generation: generate assets for video games with local ai models](https://github.com/joe-lloyd/game-asset-generation?utm_source=chatgpt.com)\]

## 11.3 完整資產生產及引擎整合候選

| 方案 | 特點 | 建議 |
|--------|--------|--------|
| [github.com](https://github.com/VerdantAI/build-me-godot?utm_source=chatgpt.com) | ComfyUI、Blender、Godot 角色生產整合 | 研究 CLI 化及重用接口 |
| [3dxdev.com](https://3dxdev.com/assets/assetfurnace-free-image-to-rigged-3d-character/?utm_source=chatgpt.com) | 多模型、Rig、Animation、GLB | 評估硬體及授權後選擇 |
| [github.com](https://github.com/GeekatplayStudio/ComfyUI-Geekatplay-GameAssetMake?utm_source=chatgpt.com) | 資產清單、概念圖、多視角、3D 生成、引擎匯入 | 重用資產規劃方法，不直接引入 UE／Unity Bridge |
| UniRig | 自動骨架與蒙皮 | 按角色需求導入 |
| Rigify | Blender 骨架系統 | 優先重用既有成熟能力 |
| Blender QuadriFlow | Retopology | 原生重用 |
| Blender Baking | 紋理、AO、Normal、UV 烘焙 | 原生重用 |
| Khronos glTF Validator | GLB 技術驗證 | 保留既有整合 |
| OpenCV | 圖像對齊、遮罩、投影前處理 | 按需重用 |
| Godot Native Rendering | 材質、Shader、光照、VFX、UI | 保留 |

Build Me Godot 已提供 ComfyUI、Blender 自動處理及 Godot 資產匯入的既有整合方向。Geekatplay 則涵蓋資產規劃、概念圖、多視角及第三方 3D 服務，但目前主要對應 Unreal／Unity，不適合直接整套搬入 CNPGP。\[[GitHub - VerdantAI/build-me-godot: Godot Add-on Opinionated AI workflow to create characters for game development.](https://github.com/VerdantAI/build-me-godot?utm_source=chatgpt.com); [GitHub - GeekatplayStudio/ComfyUI-Geekatplay-GameAssetMake](https://github.com/GeekatplayStudio/ComfyUI-Geekatplay-GameAssetMake?utm_source=chatgpt.com)\]

### 11.4 近兩個月的熱度與成熟度應分開判定

本次已找到 11 月及 12 月的新研究、工具報導、社群工作流及技術教學。

但不能將 GitHub 累計 Stars 直接當成最近 60 天新增熱度，也不能將開發者展示直接當成獨立品質驗證。

因此，本報告將工具區分為成熟基礎能力、近期高相關候選，以及需要進一步資格化的新興方案，而不捏造近兩個月的熱門排行榜。

---

# 十二、硬體與工具選型：不應盲目安裝所有生成模型

前回合 CNPGP 渲染收據使用的是 GTX 1080。

這並不證明主人目前只有這一張 GPU，但足以說明 CNPGP 不應將需要大量 VRAM 的生成模型設為無條件強制依賴。

| 生產能力 | 本地低資源路線 | 高資源／授權外部路線 |
|--------|--------|--------|
| 概念美術 | 輕量模型或已核准資產 | 高品質圖像生成模型 |
| 程序化建模 | Blender Python | Blender＋視覺迭代 |
| Image-to-3D | 條件式支援 | TRELLIS.2、Hunyuan3D 等 |
| 環境美術 | 投影、Decal、Sprite | 高品質生成式場景重繪 |
| 骨架動畫 | Blender、既有動畫 | AI Rigging／Motion |
| 美術審查 | 本地技術 Oracle | 多模態視覺模型 |

AssetFurnace 的近期介紹也顯示，部分後端涉及 16-24 GB VRAM 及特定作業系統要求，且模型權重的授權不一定與工具程式碼相同。\[[AssetFurnace: Free Image to Rigged &amp; Animated 3D Character](https://3dxdev.com/assets/assetfurnace-free-image-to-rigged-3d-character/?utm_source=chatgpt.com)\]

**CNPGP 應提供 Provider 可替換的美術生產能力，而不是將某個特定模型綁死在 Core。**

同時保留原始藍圖的離線 Runtime 原則：美術生成可以在製作階段使用經授權的外部能力，最終遊戲不需要依賴生成模型即時運作。

---

# 十三、CNPGP 完整美術生產閉環規劃

建議將現有 AAF、Art Direction、AD-VQA 及 Game Observatory 升級為以下工作流。

這個流程不需要十個永久 Agent，也不需要十套新的 Runtime。

由 AES 保持唯一控制面，CNPGP 透過既有 Skills 按需求調用外部專業能力即可。

---

# 十四、最重要的新增工件：Visual Target Contract

原始 Art Bible 已經有風格描述，但目前描述過於抽象，無法有效限制實際成果。

例如：

- 暖赭石。
- 青色輪廓。
- 手繪筆觸。
- 高反差。
- 固定俯視。

這些都只是風格特徵，並沒有定義最終畫面應該達到什麼程度。

建議將 **Visual Target Contract** 納入現有 AMBP 美術領域契約，而不是建立第二套 SPEC 系統。

| 契約內容 | 具體要求 |
|--------|--------|
| Visual Fantasy | 玩家第一眼應理解的世界與身份 |
| Target Screenshot | 原創的目標遊戲畫面 |
| Camera Contract | 視角、FOV、Zoom、角色螢幕尺寸 |
| Shape Language | 各類物件的造型及輪廓特徵 |
| Semantic Identity | 玩家如何辨認每種物件 |
| Material Language | 木、石、金屬、布料等差異 |
| Composition | 主焦點、空間分層及視覺動線 |
| Color Script | 不同場景與遊戲狀態的色彩配置 |
| Asset Quality Floor | 禁止出現的未完成資產 |
| UI Direction | 資訊層級、圖示、排版及留白 |
| Negative References | 明確不可接受的 Programmer Art |
| Runtime Constraints | 遊戲效能、遮擋及動畫限制 |
| Acceptance Cases | 真實畫面與目標的比較方法 |

最重要的是，目標概念圖必須在正式美術生產前建立，而且必須考慮實際遊戲攝影機、資產預算與玩法。

不能生成一張華麗但完全無法轉化為遊戲場景的概念圖，再要求 AI 無限制追逐它。

---

# 十五、Visual Semantics：解決「完全看不出是什麼東西」

這是主人本次提出最直接的痛點。

我建議在 AD-VQA 中加入明確的 **Visual Semantic Recognition Gate**，而不是只增加一般美感評分。

## 15.1 物件應具有可辨識的藝術身份

以 Windforge 的資產為例：

[![3D model  ARABIC DESERT COLUMN RUINS PILE PEDESTAL EGYPTIAN SAND STONE VR / AR / low-poly | CGTrader](https://images.openai.com/static-rsc-4/RpJYpO1tXqALWviYg1xz_Pslhv6o29eF4ziUFf8AwzrrJ75DC20x1iGtyKh7g0C5aZMrTVkqw5-RmUj-48U_JeOeWx-377ZNqOo2pi1UtsY0LC89rrmLuXlVmAcouBHDhY7lRmVCFZeQPF8NAk-bSbY5mpbRjXO-yrJsOCF-cA7gZ0qXXyN8Vh0uqZlwD5Kw?purpose=fullsize)](https://www.cgtrader.com/3d-models/exterior/historic-exterior/arabic-desert-column-ruins-pile-pedestal-egyptian-sand-stone-b111b1c8-9e4c-4879-b5fe-2b3828a957c1)

**古代石柱**

應呈現柱基、柱頭、石材、雕刻、風化與破損。

不能只是具有條紋的圓柱體。

---

[![Elodie Mondoloni — Concept Art Association](https://images.openai.com/static-rsc-4/2JQk4XTf-4aJJN4LYNLOrvJVECMjSumIqJB4FPL5_hn4_2RaUUNAW35PmIgtPlqOdyOxkrJaNbzUJiezA6CbutQnI9DU34hsG3Ui6gQSbJF3JE69rtLXuGZ7fvVrGAe54pG0NTqcA5yW7Z1tiSg79H8pOQc4RUNNdhhHPB5w4DA7SoyEkZb2KzF2RwNCM7xu?purpose=fullsize)](https://www.conceptartassociation.com/2022-judges/2d)

**風力工坊**

應具有工作台、機械結構、工具、能源裝置及可互動區域。

玩家應理解它是具有修復功能的機械工坊。

---

[![Free AI Character Sheet Generator Online | Create Character Model Sheets on Bylo.ai](https://images.openai.com/static-rsc-4/Z7HdSsjzu3Ki8f5_FkU0tixKTOhwGs-lUNVPrUfe9GqkXFtvwW6B4z1ZuRRzmPoBoCDUCh_yc234aKvvY-YQ86HPQpKkMxe9Io7osl3CVNjuVfZ-ebYrELcEv-CjZdz267M88BvdiVd9jenSp9CLAhJLNFdUDumqoBZ3AGaLTqTbSHj6cKNwzIYFsRgE9h6T?purpose=fullsize)](https://bylo.ai/features/ai-character-sheet-generator)

**沙漠機械技師**

應具有角色輪廓、服裝、工具及職業身份。

不應依賴頭頂文字才能辨識主角。

---

[![Trade | Unlocking the Secrets of Escoffier Genshin – A Culinary-Inspired Journey Through Genshin Impact | 48-2025](https://images.openai.com/static-rsc-4/3V2OJLU5TXdzRrho9S_ToktJzO8pXr0EoGFfh1aTOZxb29GP5DflS_5JdFysxBrEd--UW1Zs4qy577FvE5AfUpbyEBqYQWUWitOormyPfTt3ARK2tWZW3lfyx2UWmzYFfpZFheP6i3T2Kk8wBEMYc5mMBjCh9FClmHxF2n-XihKWV_jDoxc45C0hUU-yaZaW?purpose=fullsize)](https://newschitwan.com/news/13765)

**資源道具**

Scrap、Gear、Aether 應具有不同造型、材質及色彩特徵。

不應只是三個不同顏色的相似幾何體。

以上圖片是造型語義參考，不是建議直接使用的遊戲素材。

## 15.2 AI 盲辨識驗收方法

建議使用兩階段審查：

| 階段 | 方法 |
|--------|--------|
| Blind Recognition | 不提供物件名稱，讓視覺模型描述它看到的物件、身份及用途 |
| Contract Comparison | 提供正式資產契約，檢查造型、材質、風格及遊戲用途是否一致 |

第一階段應避免 Reviewer 被資產名稱及製作者的預期答案引導。

第二階段則檢查具體義務，而不是只詢問「這張圖好不好看」。

必須接受合理同義詞與世界觀特有物件的描述，不要求 AI 猜出虛構專有名詞。

例如「古代能源裝置」可以是 Aether Generator 的有效辨識結果，但「不明方塊」就不是。

---

# 十六、AD-VQA v2：真正的自主美術品質審查

原始藍圖已定義 AD-VQA 七層，因此不需要重新建立另一個品質框架。

需要的是恢復七層的真實語義，並新增可執行的負向案例。

| 層級 | 原始責任 | 本次升級要求 |
|--------|--------|--------|
| L0 | 原意與參考 | 預先建立 Visual Target、正負向 Anchor |
| L1 | 技術資產 | GLB、UV、Rig、材質、效能、授權 |
| L2 | 風格一致性 | 真實圖片比較、物件語義、造型語言 |
| L3 | 美學品質 | 構圖、色彩、光影、細節、藝術完成度 |
| L4 | 場景整合 | 角色辨識、遮擋、UI、空間及場景一致性 |
| L5 | 動態品質 | 動畫、VFX、遊戲攝影機、實際運動畫面 |
| L6 | 獨立驗收 | Blind Review、修補、回歸、Golden 准入 |

## 16.1 建議的美術評分維度

以下為待校準的內部工程提案，不是宣稱已存在的業界統一分數。

### AD-VQA 美術評估權重

合計 100%；重大美術缺陷不得透過其他維度高分抵銷。

這組細項可以映射至原始藍圖的六大美術評分維度，不應擅自替換既有 PDQS 權重或降低 85／75／80 門檻。

## 16.2 評分必須有可辨認的品質 Anchor

| 分數 | 品質含義 |
|--------|--------|
| 0 | 美術缺失或完全無法辨認 |
| 25 | 重大美術缺陷、代理物、視覺語義不足 |
| 50 | 具備基本藝術表達的原型 |
| 75 | 具備完整且一致的遊戲美術 |
| 85 | 專業獨立遊戲 DEMO 候選 |
| 95 | 高完成度且具有鮮明藝術表達 |
| 100 | 充分滿足預先定義的品質目標 |

以目前主人上傳的標題畫面來看，我會將其分類為 **Graybox／重大美術缺陷等級**，而不是 85 分以上的專業美術候選。

這是對可見畫面的品質分類，不是已執行完整 AD-VQA 後取得的正式數值。

---

# 十七、PDQS 與 Hard Gates 必須如何修補？

不應只是將分數門檻由 85 提高至 90。

因為 Oracle 檢查錯誤，即使將門檻提高至 99，仍然無法解決根本問題。

應在既有 HG08、Q02、Q06、Q08、Q12 等條件下，增加具有實際語義的驗收案例。

| ID | 建議新增子案例 | 不通過條件 |
|--------|--------|--------|
| VHG01 | Placeholder Detection | 正式畫面仍有重大代理物 |
| VHG02 | Object Recognition | 關鍵物件無法辨識 |
| VHG03 | Target Art Alignment | 與目標藝術方向有重大差距 |
| VHG04 | Character Identity | 主角與重要 NPC 缺乏可辨識輪廓 |
| VHG05 | Material Identity | 不同材質及物件缺乏必要區別 |
| VHG06 | Scene Composition | 缺少主焦點或畫面層次 |
| VHG07 | Environment Completion | 場景仍明顯屬於工程 Blockout |
| VHG08 | UI Occlusion | UI 嚴重遮蔽主要遊戲資訊 |
| VHG09 | Dynamic Art | 動態畫面出現重大視覺破損 |
| VHG10 | Golden Admission | 未通過品質驗收即鎖定 Golden |

以上十項是建議的美術子案例，不是要求將原始 15 個 Hard Gates 直接增加為 25 個。

## 17.1 必須分離四種 Oracle

| Oracle | 可以證明 | 不應宣稱證明 |
|--------|--------|--------|
| Technical Oracle | 模型格式、UV、材質、效能、檔案完整 | 藝術美感 |
| Semantic Oracle | 物件身份、功能、視覺語義 | 完整藝術品質 |
| Aesthetic Oracle | 構圖、造型、風格、藝術完成度 | 玩家群體偏好 |
| Comparative Oracle | 與預先目標及品質 Anchor 的差距 | 商業銷量或市場成功 |

目前 `distinct_sample_colors`、RGB Distance、SHA-256、Screenshot Exists 等檢查全部有保留價值。

**但它們只能作為技術證據，不能再直接充當專業美術品質的通過條件。**

---

# 十八、必須建立美術品質負向案例庫

目前 CNPGP 已有功能回歸測試，但缺少能夠確實攔截這次失敗的視覺負向案例。

主人上傳的畫面應成為第一個真實負向案例。

| Negative Case | 應有裁決 |
|--------|--------|
| 本次 Windforge v0.2.1 標題畫面 | REJECT：重大美術完成度不足 |
| 只有立方體及圓柱的角色 | REJECT：Placeholder |
| 具大量顏色但沒有可辨識物件 | REJECT：Visual Semantics |
| 高品質角色放入空白地面 | REJECT：Scene Integration |
| 兩個不同色彩 Shader 的粗糙場景 | REJECT：Art Quality |
| 美術精緻但 HUD 遮蔽角色 | REJECT：UI Readability |
| 靜態圖片漂亮但實際動畫破損 | REJECT：Dynamic Quality |
| 高品質宣傳圖但實際 Build 粗糙 | REJECT：Evidence Alignment |
| 未經審查直接鎖定的 Golden | HOLD：Golden Admission |
| Reviewer 沒有取得圖片卻給高分 | HOLD：Missing Visual Evidence |

這個負向案例庫可以直接重用 AES 的 EDL、FDE Assure 及回歸能力。

不需要自行開發另一套測試引擎。

---

# 十九、CNPGP × AES v0.10.0 的整合方向

本次也重新取得 AES 最新 README。

目前 AES v0.10.0 已包含全範圍閉合、工具義務、逐任務 JIT 及真實缺陷修補能力，與 CNPGP 的美術問題具有直接關聯。

來源：[github.com](https://github.com/shw097-team/AES?utm_source=chatgpt.com)

| AES／PA-ASES／CKRS 能力 | CNPGP 美術領域用途 |
|--------|--------|
| OIRP | 保存原始美術語義，不簡化為 Shader |
| CKRS Research | 研究美術技術、品質參照、資產工具 |
| CKRS Technical Investigation | 美術缺陷及 Oracle RCA |
| AMBP | 編譯 Visual Target 與資產驗收義務 |
| SBB | 選擇最適合的資產生成方法 |
| TRC | 確認生成工具真正安裝及消費 |
| JIT | 按資產需求調用專業美術能力 |
| FDE Execute | 執行建模、生成、匯入及渲染 |
| FDE Assure | 技術與視覺品質驗收 |
| RCA Specialist | 定位生成或整合失敗 |
| EDL | 保存真實缺陷的紅→綠修補 |
| FSCL／FSAR | 防止部分品質證據冒充全範圍完成 |
| Deliver | 只交付通過品質閘門的 Build |

需要注意，AES 的全範圍閉合能力本身並不具備遊戲美術專業判斷。

AES 可以保證每項義務都有對應工作與收據，但 CNPGP 仍須提供真正有效的美術 Oracle。

**AES 解決工程閉環問題；CNPGP 解決遊戲領域品質問題。兩者不能互相替代。**

---

# 二十、這次事件是否屬於真正的 LOOP B DOGFOOD？

前回合 Windforge 的教學輸入問題被修正為 B0\_GAME\_LOCAL\_REPAIR，因為它只屬於遊戲本身。

但這次主人發現的問題不同。

| 問題 | 影響範圍 |
|--------|--------|
| Windforge 模型粗糙 | 遊戲專案 |
| 缺少具象美術生成能力 | CNPGP 共用生產能力 |
| AD-VQA 語義錯配 | CNPGP 共用品質系統 |
| PDQS Hard Gate 錯誤 | CNPGP 共用驗收系統 |
| Golden Art 循環驗收 | CNPGP 共用美術回歸機制 |
| Code-Native 語義過度限縮 | CNPGP 全域生產方法 |

因此，**本次事件已具有真正通用框架缺陷的證據，是比前回合教學輸入事故更符合 LOOP B 原意的自然 DOGFOOD 候選事件。**

正式 B2／B3 分類仍應依現有 CNPGP 分類契約完成，不應由本研究報告擅自改寫分類標準。

建議修補順序：

RED｜自然失敗

主人實際執行 v0.2.1，發現重大美術缺陷，而品質系統宣告 PASS。

**LOOP B｜共用能力修補**

修正 AD-VQA、Golden Admission、Visual Target、資產生成及美術迭代能力。

**REGRESSION｜負向案例**

舊畫面必須被新驗收拒絕；不能只讓新畫面通過。

**LOOP A｜恢復 Windforge 生產**

使用升級後的 CNPGP 重新製作美術資產與場景。

GREEN｜真正品質閉合

新版實際遊戲畫面達到預先定義的品質目標，且既有玩法回歸通過。

目前只有 RED 及部分根因證據已成立，GREEN 尚未執行，不能提前宣告 LOOP B 成功。

---

# 二十一、Windforge Expedition 應如何重新製作美術？

我不建議重新撰寫整款遊戲。

應保留已具備驗收證據的遊戲邏輯、狀態機、輸入、存檔、戰鬥、資源、升級及撤離系統。

優先替換美術表達層。

## 21.1 建議的原創視覺目標
[![DuneCrawl (PC) key for Steam 🕹️ price from $9.69 | XXLGamer.com](https://images.openai.com/static-rsc-4/WRonvbI1IlSoaBnLknB1gzchSd24TdZN3vfQFpcX4cCGtZn5SOYQGChDVliO2m4lfPyZ-8J9WFROol3tVxDSnSvbJ-kyh1UIlilpMR1lQBB8k2CGe0QZzzm18_9L2t91TlrX4xZn9uRsNetQWji_Ay7Yg_l-AluYIFxEjM88IgJ8yLcct2uPYoM7pxpnZm9G?purpose=fullsize)](https://www.xxlgamer.com/product/dunecrawl-pc-key/)

[![Unannounced Ape MMORPG - Environment :: Behance](https://images.openai.com/static-rsc-4/on-5ekd_UEiFCF2zeR0C3T6eo_DJ_Z6xQ_cqZjDXv9GjhbXJOnYWqk5GnYxgP9HWEoY8R0dSwg3RIymbW1xeeOEGsll7Kqd_6kepbIoiOv4_exW8K7FzfquBAmx16jtU-FOC0ZmEbiWJRA-Melm-5ieRNRU9NBhybsClQgf4lmt3jS9GgyiFsHcW0MAWvCJX?purpose=fullsize)](https://www.behance.net/gallery/246409661/Unannounced-Ape-MMORPG-Environment)

[![Save 65% on My Time at Sandrock on Steam](https://images.openai.com/static-rsc-4/cBWBG6ukZAqDW2jsvTqdLMYqxpzAVfODm-F9xNoTKCb5BXGU6_N_nH-JcyHJ-pTAjWyX5cKqB3j5BPmEIR4odVhCayU_M5h2nqm-QZoxmv0WOOoEOojXtsQSMLF_IKkzhLECjQ1NLQftDXesI_4P004NKYmw7ocD_JVj2Ff323KrDLOBttyjjZ04Yr-dpDP1?purpose=fullsize)](https://store.steampowered.com/app/1084600/My_Time_at_Sandrock/)

[![Isometric Game Map Views Concept Art Midjourney Prompt | PromptBase](https://images.openai.com/static-rsc-4/aY4jRWHtryRgKS39-K0OTHZQDzJAYIG8ADuJxf5VN2ib5WVqo58BGJ3bfD1hVemzIR3v5EKa9R77yM7n8u65XRLjqmn71frfGXK5joWniOpey9yL6FtgklDCYYsNCmPipJTSgqMCfGxaAcZr-hxarzkSPT1kZtp4xWphg7EDhJ1S16h7PttBf_274JxExWUp?purpose=fullsize)](https://promptbase.com/prompt/isometric-game-map-views-concept-art-2)

[![DuneCrawl Official Release Date Trailer - video Dailymotion](https://images.openai.com/static-rsc-4/S3LS-RHwILlyEj_QwvjpdJAhIOFQoXpYoN-VJRb61IFziafKzlbAt1AGkWeR0E4VC1CI8JrURbGslzwRiG59X6-RfA6fPSQ4fUxF0O5G_nUES3WNxx3BFcP_cMkwLoBMiIq8zQ-ghd4HR01LufYAt1zVxlkI5Mu990Vl4k0Abp1-8p3o5w0GaIBFxmT71ckW?purpose=fullsize)](https://www.dailymotion.com/video/x9uff6m)

[![Анонсирована кооперативная изометрическая приключенческая игра DuneCrawl для ПК](https://images.openai.com/static-rsc-4/9NPUkswd07AruylpHx5AEi9s3xvWHBKVeRsKnbvyjPCeLp_DSMc0fEQVxM32cpTk1w_vcqrDjgC0vO1wwpP7DyeL0lPgUZCvlZrNurzHhQaGTzXfln90rQw6qNUcncruLTb4pL7kbZ9Oipv30NJqqTDKTzx6vv1wnKd53h1sOfflBn8N8tsyPyj5W66gPoIv?purpose=fullsize)](https://www.playground.ru/misc/news/anonsirovana_kooperativnaya_izometricheskaya_priklyuchencheskaya_igra_dunecrawl_dlya_pk-1709360)

[![AFK Journey: guia do mapa da Região do Deserto | BlueStacks](https://images.openai.com/static-rsc-4/2gOEaKt-_n8GXCbTnC7BO1GB-1_AGlqoHJNkqd5wRdL1sEZEr1dl5WO1dJU8256cz71dkJSNKabhgxYFlT994dt-6NvUpEmVaoKFzJMsEemZcvu26GAr68wx4029J45mIAGclSh_mSUPWXk9IfMTJ-0Ui-3vU1P5-EzX0mN0PvgHelg-NOtTb6TsX-ngbuD9?purpose=fullsize)](https://www.bluestacks.com/pt-br/blog/game-guides/afk-2-journey/afkj-desert-region-map-guide-ptbr.html)

[![LeoMa 作品集 | 游戏场景概念设计师](https://images.openai.com/static-rsc-4/vjiLkF_bCIR12fn-TTCfRBajwyMVTpYU7rc5-g6kfLm9sIGHO4rCfxAvbVFibnhtwf7xw2N015G2QdslsVBxdhAziG4tfN02IBPR_I1wKDAafLcZyflje6Pc1aHYBCvQQDsnkjN7GwzT7vjKz0uMqxRINa0mK6ZhgUVWSuNvh_E5MuXMYJsBi4Dd7ptesaRu?purpose=fullsize)](https://leoma.design/)

[![The list of games developed by Alientrap - updated in 2026](https://images.openai.com/static-rsc-4/peIvisMqx2xSSsIRk7XN9ya3iLtprOcFeVL4NFlrBisaOH7btitVIF5juqeMVv9Pjo8MCmi9fg0O4Uvue1Ajak_YGfmx9smdnBGQ3rDiyWW1zidjZVN2WYWtnSF_EZ74Cl2syahJjJTvFs4gxx8Z2BeEJNvCmwse7S1erNIRFQNQxLXexUWoK2lq66d0aVJ9?purpose=fullsize)](https://gg.deals/games/developed-by-alientrap/)

[![『Ashfall（アッシュフォール）』新作アプリゲームの配信日と事前登録情報！『荒野行動』で知られるNetEase Gamesの完全新作終末オープンワールドRPG！ - ゲームウィズ](https://images.openai.com/static-rsc-4/v_2t-PmPe3OHEa0uzKyDhgb68jkA367S8PYefXn1Am3O_qQmy1j0_LxMNJVmEM-LtMBhFw84D1KAce00V758ct38kberXpwWIYriaq2DvSdOfBWdVfZP9WGuMb4WJYlh5MD-95gwZlYUzneI8yDMFlJ9T9WWhmF7EZNVy6Z-U9T8dGdBT-V0fcJIZ_U-Z-jl?purpose=fullsize)](https://gamewith.jp/gamedb/8337/articles/20003)

[![Steam :: DYSMANTLE :: Update 0.6.10 - Myths and Legends 🗿](https://images.openai.com/static-rsc-4/OHH9WAbC5RHX2CDnUG7NsWQpurib1D2QmUUxW4HuYyItxw4oi5pKIvAug0sLBuA6pHvI8l4qyPBtpOiunqs9dWX8Xzgo0TXpTSBVl8UXHr8URAAPnsino2MdM5MEedkkB0D085uWW0lp0iHin-VSkhF6kIjhNzRMXdwHtfsZ8yGpaTX49qxCBOR94WZg2YFo?purpose=fullsize)](https://steamcommunity.com/games/846770/announcements/detail/2995430596696425773)

[![El Hijo - A Wild West Tale on Steam](https://images.openai.com/static-rsc-4/RHrwwtQz_Cuv8Ikjoz7gdCUFg6D2TZFj_1XpIthEjxMTf5UWAxLLy5sW07ZYC94jj7hkbM1g-hVe5ieIS5mcH4VYH__yIjo44P2-EUnBnj2rEk1YfrbOwp3qWixnF-Wibpr9gKzZ45c95CwjczqQgIjEn1efsGAq2iurHGULBjRswkuASG1meX_i_Xg0yMNu?purpose=fullsize)](https://store.steampowered.com/app/853050/El_Hijo__A_Wild_West_Tale/)

[![Sail across massive deserts in open world action RPG Sands of Aura | PC Gamer](https://images.openai.com/static-rsc-4/3b2bZQVQ5gzrZrNQwuKjbEnbmmVb1J3gMW5tU_-5ujCFV6S8WgfH0uYli5JyjFiYTn1nioOPjsVLoyeQqeOmSo6wnQtrwWGnH8ZyZVMYgsQSwtmVTkDny42kR0xfUIWJH1vlIpfwjJxHCT_wmQlTxHatRteN5tuOVmQxGxL0pY3QpEFEzb-8UE39eOgUwcbl?purpose=fullsize)](https://www.pcgamer.com/sail-across-massive-deserts-in-open-world-action-rpg-sands-of-aura/)

[![Moonlighter 2: The Endless Vault Announced for 2025, Blending Adventure and Shopkeeping Once Again — Too Much Gaming | Video Games Reviews, News, & Guides](https://images.openai.com/static-rsc-4/OVwB3tUMbernxShgGSdrRDTOQJSCm_U7ZaI3uxKmlnDMwGD1S5ToB00UNEYob22J-uj-Had58GylVbwKVRia6rl8YJbgQF2Wv9hK6DF7h9v9hARaOYzwwgHjlqmFl15GaipySMNAVOBX7Sj22oMgm-cvjiy7QwAjz8hnawFjwkabbLPxTROxz7hP2q1O-Zem?purpose=fullsize)](https://www.toomuchgaming.net/blog-news/moonlighter-2-the-endless-vault-announced-for-2025-blending-adventure-and-shopkeeping-once-again)

[![Scarf - Desert Area Screenshots and Video news - IndieDB](https://images.openai.com/static-rsc-4/qrIAqJ84fHpnx6NDiaYq8ZIVPY75JXEh0q8US3zDX_Ks_NkFCMKrULP_v1ScTJmM9tShGrtnVLmIwc4u85qhZVzQOKDINxlqwIPfSWspHptWWQQDfcpE7KOfOzaJwplEACUtvHBS2nu20rwhopeCLGoYloKsYv_VW4oRhqquDVP9l9E3vTm950DLVE3rDIi0?purpose=fullsize)](https://www.indiedb.com/games/scarf/news/scarf-desert-area-screenshots-and-video)

[![Echos der Verlorenen - Die Versunkene Stadt 2022 - Elvenar Fan](https://images.openai.com/static-rsc-4/7BD5rPaEN76LLCqzoCoo_Jj30f-IKXpiAl4HciVfAj7jY5IhoPUvJ2UjzWrRl3kNbaS2G8HYNXNeVH-bu_iWHHbOdYZXPoWps7XaiZ0venBP7mso0YbmXIIUV6R7IpxGFeJq8P9_qcAzGbcBDWhMNcv0sFJSpoGUN16eSF_e1q8k0rlNhUNgSRYRrbIcsHa6?purpose=fullsize)](https://elvenarfan.de/events/februar-2022/echos-der-verlorenen)

[![Bounty Hunting - The Bustling World Wiki | The Games Wiki](https://images.openai.com/static-rsc-4/V08_W83zp8mVb13l_uxO-0dThgbRnAs-36hQypjkrgweWC8wXuziS0p7phm7qlxmaMAU4BHRezMj8vpH8XJpSel2PQ18MVNdUK8h-BSfJ-0aYd1wRlF-On7nUqcFiQ9uH9oZ-h7B1N7IGCi7mYVBw190Rc96v2iICgCnxAiauUsDYtBTVmtGavwN2sRA2gl-?purpose=fullsize)](https://thegameswiki.com/the-bustling-world/wiki/bounty-hunting)

[![Project Restoration — Earth's Revival](https://images.openai.com/static-rsc-4/TgNVIHQxH5gwgzkp25q-EDu-Vb2_cgud5fM4ieuuXcivOKI05SMJNetVBN2jQZG0mKSPxqbWvY1b1EXqzMl_8cfT7xNy8eFPmC_LHedq4sw_LBR7mOWs4W7NY3tTxy76UYIHbQ014v3NlbvSZv71GsOtXnyXGnFSNcK3vIYShJTSVm4y0AuKqNxRK89VhjJC?purpose=fullsize)](https://project-restoration.com/)

[![Save 67% on Titan Quest: Eternal Embers on Steam](https://images.openai.com/static-rsc-4/iBL3_L40EjVLoSxmTZUDfJg_323tUrFfYMoC0gAb9J_oJy5NeGTtX4FDtIT8rZRB-nA9eWC0j7zUxu9Qiu8zXFxtYye_TQDiQaZtcP-xDPTbHxqq_DK4XTVIuBcdyOXroy0GoZf2ZC-wPYkW01v_31d9n9JJ_h0HJV8FbtzecR0uvYu_X3mcsFkTKnCkkawr?purpose=fullsize)](https://store.steampowered.com/app/1804460/Titan_Quest_Eternal_Embers/)

這些是視覺方向參考，並非已生成的 Windforge 新版成果。

建議將 Painted Frontier 的世界定位為具有沙漠遺跡、風力機械文明、古代工坊及探索冒險感的原創美術世界。

## 21.2 第一批美術生產範圍

| 資產家族 | 建議首批範圍 |
|--------|--------|
| 主角 | 1 個具辨識度的機械技師 |
| 工坊 | 1 個完整 Hero Asset |
| 敵人 | 2 種不同輪廓 |
| Boss | 1 個具有世界觀身份的生物或機械 |
| 建築 | 3-5 組遺跡模組 |
| 地形 | 沙地、岩地、遺跡地面 |
| 道具 | 8-12 種具象物件 |
| 資源 | Scrap、Gear、Aether |
| 植被與裝飾 | 5-8 組可重用元素 |
| UI | 主選單、HUD、資源圖示、升級介面 |
| VFX | 攻擊、命中、拾取、修復、升級 |

上述數量是控制首次美術修補成本的建議範圍，不是原始使用者已批准的新內容需求。

## 21.3 先完成一個真正的 Art Vertical Slice

不應立即重新生成三個完整區域。

應先選擇一個代表性場景，包含主角、工坊、敵人、資源、建築、地形、UI、光照及特效。

這個場景必須在真實 Godot Runtime 中完成。

[![Making a clean (mini)map using Navmesh and a Shader | Patreon](https://images.openai.com/static-rsc-4/wao4U2jpiszCLdiYX8U4KrSqoENoqAjoJlLD31AIlCceCn4i61f-VWYobwDeEL5wJ7AkUmNRdWfD4pbY_QbPn0bclrnpwHEbCmnzbM2LkUTXbRSSH7YwTeDTS-r4m3PAvwK7N6TjbwdmpueXeVwN1GowQbzb4aoW2DWa2-MZdyQ1X_S4q_hfGbx7vsF8dBIa?purpose=fullsize)](https://www.patreon.com/posts/making-clean-map-37285218)

**工程原型階段**

確認玩法、空間與功能。

[![Check Out How Hand-Painted Environments Were Created for DuneCrawl](https://images.openai.com/static-rsc-4/1EJEY9yEgzBNHG0jLZZF3Xcvcf6myBLy9jk7t2qUpSR4XdBYGyhlu1O1Ooa53eGJxIPKRu5ijP9_LYMhyiC-0NiphfELylR1f6e0p9wqlh6ScVnlx5O_jNzI5PUw5Y80x98SWJNQy75sXTLypYIIHI4V9y1Ldvtxs_7ttpQ1eb8_qoud3XoNk3bL3IiWgm0c?purpose=fullsize)](https://80.lv/articles/check-out-how-hand-painted-environments-were-created-in-this-unity-game)

**Art Vertical Slice 目標**

確認實際藝術完成度與生產方法。

只有第一個 Art Vertical Slice 通過真正的 AD-VQA 後，才應將同一生產方法擴展至其他區域。

這是避免 AI 再次大量生產低品質資產的關鍵。

---

# 二十二、現有八個 CNPGP Skills 如何升級？

不需要新增第九個大型 Skill，也不需要建立第二套美術框架。

| 現有 Skill | 本次升級內容 |
|--------|--------|
| `cnpgp` | Art Vertical Slice Gate、禁止 Graybox 冒充 Final Art |
| `cnpgp-game-design` | Visual Fantasy、視覺語義及物件身份 |
| `cnpgp-ambp-domain` | Visual Target、Asset Contract、負向驗收 |
| `cnpgp-procedural-assets` | 混合式生成、ComfyUI、Image-to-3D、投影及 SBB |
| `cnpgp-game-runtime` | Godot 美術整合、相機、光照、遮擋、動態渲染 |
| `cnpgp-experience` | Dream Loop、Art Direction、UI/UX、場景構圖 |
| `cnpgp-observatory-qa` | AD-VQA 真實視覺 Oracle、PDQS 修補、Golden 准入 |
| `cnpgp-evolution` | 本次自然 DOGFOOD、負向案例、經驗沉澱 |

所有新增能力均應優先重用既有工件及 Schema，僅在無法表達新義務時進行最小擴充。

---

# 二十三、完整工程修補優先順序

| 階段 | 工程任務 | 完成條件 |
|--------|--------|--------|
| M0 | 保存 v0.2.1 失敗基線 | 原始 Build、截圖、Oracle、收據可追溯 |
| M1 | 修補美術 Oracle | 本次失敗畫面被拒絕 |
| M2 | Visual Target Contract | 目標圖、品質 Anchor、資產語義完成 |
| M3 | 外部工具資格化 | 實際生成、匯出、匯入及授權證據 |
| M4 | Hero Asset 生產 | 主角、工坊、敵人及代表性道具達標 |
| M5 | Art Vertical Slice | 真實遊戲場景通過視覺品質審查 |
| M6 | Painted Frontier 擴展 | 三區美術完成並保持一致 |
| M7 | Inked Myth Profile | 獨立藝術方向，而非單純換色 |
| M8 | 完整 PDQS 驗收 | 所有重大缺陷關閉，原門檻維持 |
| M9 | LOOP B 准入 | 共用修補、同 Oracle 紅→綠、回歸 |
| M10 | 新遊戲 Holdout | 未見遊戲構想亦能使用升級能力 |

## 建議施工驗收清單

/

供後續施工追蹤使用；勾選不代表已取得工程驗收證據。

[複製施工清單]

其中 M1 必須優先於大量美術生產。

否則，即使導入 ComfyUI、TRELLIS.2 或其他更強大的生成模型，CNPGP 仍然存在把低品質成果錯誤判定為完成品的風險。

---

# 二十四、哪些方向不應採用？

| 方案 | 裁決 | 原因 |
|--------|--------|--------|
| 繼續只增加 Shader | 不採用 | 無法解決物件身份與造型 |
| 增加幾何體數量 | 不作為品質方案 | 複雜度不等於藝術品質 |
| 提高 RGB 差異門檻 | 不採用 | 仍然不是美感判斷 |
| 將 PDQS 門檻提高至 95 | 不單獨採用 | Oracle 錯誤仍存在 |
| 重新開發 AI 圖像模型 | 不採用 | 重複造輪子 |
| 自行開發 3D 引擎 | 不採用 | Godot 已具成熟能力 |
| 自行重寫完整 ComfyUI | 不採用 | 已有成熟生態 |
| 全部改用 Image-to-3D | 不採用 | 不同資產需要不同生產方法 |
| 大量導入永久美術 Agent | 不採用 | 與 AES 單一控制面衝突 |
| 要求使用者逐個審批資產 | 不作為預設 | 違反非專業使用者自主生產原意 |
| 只生成漂亮宣傳圖 | 嚴格拒絕 | 不等於實際遊戲畫面 |
| AI 即時重繪全部 Runtime | 暫不導入 | 一致性、延遲及互動可靠性問題 |

最後一項也有相關研究反例。2026 年 10 月 22 日的 AnyGameRenderer 研究，正是試圖將 AI 生成的 Programmer Art 影片轉化為高品質視覺，但其物件時間一致性仍存在明顯限制。它適合作為研究方向，不能直接代替可靠的遊戲資產及 Runtime。\[[AnyGameRenderer: Entity-Consistent Generative Rendering Across Games and an Entity-Level Benchmark](https://arxiv.org/abs/2610.31466?utm_source=chatgpt.com)\]

---

# 二十五、最終建議工具鏈配置

我建議 CNPGP 保持原本的 Godot Hybrid 3D 路線，但在其上建立完整的生成式美術能力。

**AES × PA-ASES × CKRS**

唯一工程控制面、研究、意圖、SBB、驗收

**CNPGP Visual Production**

Art Bible × Visual Target × Dream Loop

[![ComfyUI Icon & Logo (selfh.st) | Dashboard Icons & Logos](https://images.openai.com/static-rsc-4/HJ2oENh8xxhSu-BufUAAntBXvCA1v64KJi00lNV8789XbWIQB82ndV9ySfm7oBja6JfRafM-56c-UlBEH7v7ti0CqwrX6M3dsS5hKlXaTRwRxozYBfUkKeq0HaArnKHAGnv7YEti9s3kKvz9xuSaSHNfKRkvtQ-FNLmOPSP5FNYsyUU8IoR069Lnnazp38c-?purpose=fullsize)](https://dashboardicons.com/icons/external/comfyui)

**ComfyUI**

圖像與生成工作流

[![The best animation software: reviewed and tested for 2D and 3D artists | Creative Bloq](https://images.openai.com/static-rsc-4/pzLjZXdCAJ2k6ugaTkJQ0A32-4porBX-yiHokSpz9jgON3GhWr1Bxlm16hldWPJHDCPnh_wEItxgpV-lPLA8bzFRh2norCgo3g8q1PpJHfmkhDf2wWADGcfy1oEShU6HPvOLN3N6mY_vNHq3o2jv0We2SiWoVcFcOdvogyfIC1NbTwyIaAPgWW6cDqUwpJ_-?purpose=fullsize)](https://www.creativebloq.com/buying-guides/best-animation-software)

**Blender**

建模、投影、UV、Rig

**3D Providers**

TRELLIS／Hunyuan 等

**Image Providers**

概念圖、紋理、Sprite

**AAF Game-ready Asset Processing**

GLB、UV、Baking、Rig、LOD、Collision、Provenance

[![File:Godot icon.svg - Wikimedia Commons](https://images.openai.com/static-rsc-4/YfIEy5QYxGj-lQ6itAmxUPQ926dqY8sddhFSd9w5a80sp0c3JLBom1EOCbvH4K_x43LHgILrlwD41sHCpwmii5zfk69f8pJtaDvN46onRTVOj1BeVa_2n2-38U9mMKWr5bVeh72Z74aXIw3fIIKhfJRnVA_mm7pddu4vDrsDZ1o9tFmgZhbQabyVZxeFujma?purpose=fullsize)](https://commons.wikimedia.org/wiki/File%3AGodot_icon.svg)

**Godot Runtime**

場景、角色、材質、光照、UI、動畫及遊戲

**Game Observatory × AD-VQA × PDQS**

真實畫面、獨立審查、修補及品質准入

**LOOP A × LOOP B**

這套配置的重點不是工具數量，而是形成互補關係：

LLM 負責理解、設計、規劃、程式碼及工具操作；圖像模型負責具象藝術表達；3D 生成模型負責複雜造型；Blender 負責確定性的資產處理；Godot 負責真正遊戲運作；視覺模型負責實際成果審查；AES 負責全工程閉環。

---

# 二十六、CKRS 研究證據與限制揭露

本次已實際掛載並讀取指定 CKRS-0.6.0 的 Research、Technical Investigation、Knowledge Search 技能，重新檢索專案附件、讀取主人上傳的 1291×773 實際遊戲截圖，並直接透過 GitHub 工具核查 CNPGP、AES 原始碼及驗收收據。

本次最重要的直接證據如下：

| 證據 | 支持的結論 |
|--------|--------|
| 使用者實際截圖 | 美術成果存在重大可見缺陷 |
| `painted_frontier.gdshader` | 程序化色帶及紋理採樣不能代替具象藝術設計 |
| `qa_execution_runner.py` L105 | Placeholder Oracle 語義錯配 |
| `qa_execution_runner.py` L138-140 | 構圖、瑕疵及可讀性 Oracle 語義錯配 |
| `qa_execution_runner.py` L195 | HG08 無法充分攔截重大美術缺陷 |
| Golden Art Index | 同一 Build 成果被直接鎖定為 Golden |
| Art Direction Report | RGB 差異證明 Profile 不同，不證明品質 |
| AMBP r7 Semantic Audit | 正式記錄本地品質 PASS 85.20 |
| 原始全域升級藍圖 §5.4-5.5 | 原本已要求真正美術品質及獨立視覺審查 |

仍須誠實揭露以下限制：

- 本環境未找到可直接執行的 CKRS CLI，正式 JIT DAG、RCA 隔離實驗、Evidence Verify 及 Manifest Audit 未執行。
- 已對全部可見專案 Markdown 附件進行主題檢索，並深入讀取相關藍圖段落，但未逐行審計所有長篇歷史附件。
- 已完成近期論文、GitHub、社群、網站、專欄及教學檢索；影片搜尋亦有取得結果，但未找到足以獨立驗證且符合 11 月 1 日後日期要求的完整影片案例。
- 未取得全部候選工具近 60 天的 Stars 增量、Issue／PR 活動及獨立品質評測，不能宣稱完成嚴格熱度排名。
- 未重新執行 Windforge Build、未安裝新生成模型、未修改 CNPGP 或 AES。
- 本次新增的 Visual Target Contract、Visual Semantic Recognition Gate、評分細項及施工里程碑均為研究建議，尚未經主人批准為正式工程規格。

因此，正式 CKRS 執行狀態仍為 `LIMITED`。

但是，**品質 Oracle 語義錯配的裁決具有直接原始碼證據，並不依賴尚未完成的外部工具評估。**

---

# 二十七、最終鑑定與高信心度裁決

**CNPGP v0.2.1 工程運作能力**

保留已取得的功能及 Runtime 證據

(保留)

---

**目前可見遊戲美術品質**

仍屬重大未完成美術等級

(REJECT)

---

**PDQS 85.20 專業品質宣告**

原始 Oracle 無法充分支持其美術語義

(不成立)

---

**AD-VQA 與 Golden Art**

技術收據存在，但品質准入方法有缺陷

(重大修補)

---

**自然 LOOP B**

已發現具有通用影響的真實缺陷

(具備觸發依據)

## 最重要的五項結論

**第一，主人上傳的畫面不是專業遊戲美術。** 它是具有基本材質及光照的工程原型，不符合原始 DuneCrawl／Hades 雙核心美術要求。

**第二，真正的問題不只是美術生成能力不足，而是品質驗收存在直接可證明的語義錯配。** 這解釋了為何如此粗糙的畫面仍然取得 85.20 分。

**第三，CNPGP 必須從 Code-Only Art 的狹隘實作，回到真正的 AI Code-Native 生產原意。** 允許 AI 自主調用成熟圖像生成、3D 生成、程序化建模、投影、資產處理及視覺審查工具。

**第四，最值得優先整合的是 Dream Loop、生成式美術工作流、Blender 專業資產生產，以及真正的多模態 AD-VQA。** 不應再次自行開發大量已有成熟外部方案的功能。

**第五，本次事件正好暴露了 CNPGP 通用生產能力的真實缺陷。** 應透過 AES × CNPGP 的自然 DOGFOOD／LOOP B 進行共用能力修補，再回到 LOOP A 重新完成 Windforge 的美術。

---

**最終工程方向：保留 CNPGP v0.2.1 已完成的遊戲工程基礎，優先重建美術生產與視覺品質驗收之間的真正閉環，而不是再製作更多程序化幾何體、Shader、PASS 收據及品質分數。**

CNPGP 的成功標準，應是主人實際打開遊戲時，就能看到具有清楚視覺語義、完整藝術方向及專業遊戲美術品質的成果，而不是必須閱讀工程報告，才知道眼前的幾何體原本應該代表什麼。

## Prompt:
2026/12/22 下午6:24:22

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
你必須以更高效、更直接、更快完成時間的角度進行搜索任務，朝現有的「工具、素材庫、套件、研究」去進行直接/修改套用，而非以自己重頭訓練、設計、建造為優先。
"

任務要求：

你必須針對以上項目，重新進行網路搜索"2026年11月1日"以後的最新資料，搜索"AI美術"相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」、「本篇對話上傳的全部相關資料」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的"AI美術"工程評估 / 鑑定 / 規劃。

最後你必須直接以文字提出完整報告。

## Response:
2026/12/22 下午6:24:33 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨9⁩ 個網站⁩**
>
> 
>
> **計算 CNPGP 專案功能與使用方式**
>
> 
>
> **計算 CNPGP 功能並整理 QA 與 AES 文件**
>
> 
>
> **搜尋外部資產與相關檔案完成**
>
> 
>
> **搜尋外部資產與相關檔案**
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
> **⁨已搜尋⁩ ⁨⁨14⁩ 個網站⁩**
>
> 
>
> 處理時間為 1m 6s

# CNPGP AI 美術生產升級：Reuse-First 高效率工程研究與選型報告

本次研究將修正前回合美術升級方案的工程優先順序。

前回合已經找出 CNPGP v0.2.1 的兩大問題：美術生產能力不足，以及 AD-VQA／PDQS 品質 Oracle 語義錯配。但前回合提出的 Concept Art、Image-to-3D、Retopology、UV、Rigging、Baking 等完整生產流程，仍然存在一個值得改善的地方：**過多工作是從原始美術資產開始生產，而不是直接利用市場與開源社群已經完成的成果。**

主人的真正目標不是建立一間 AI 美術模型研發公司，也不是重新發明完整的數位美術工廠，而是讓 CNPGP 能以最短時間、自主製作具有專業美術品質的可玩遊戲。

因此，本輪將以以下優先順序進行工程選型：

| 優先級 | 生產策略 | 原則 |
|--------|--------|--------|
| P0 | Direct Reuse | 直接使用成熟、合法授權、Game-ready 的成果 |
| P1 | Adapt &amp; Compose | 修改、組合、重新著色及風格統一 |
| P2 | Workflow Reuse | 直接套用既有美術生成工作流、Skills、工具鏈 |
| P3 | Targeted Generation | 只生成現有素材無法滿足的部分 |
| P4 | Custom Production | 只對具有核心差異化價值的資產進行客製生產 |
| P5 | Train from Scratch | 原則上不採用自行訓練模型 |

**CNPGP 應優先成為成熟美術能力的自主整合者，而不是所有美術能力的原始開發者。**

---

# 一、重新核查 CNPGP、AES 與原始藍圖

研究基準日：2026 年 12 月 22 日。

本輪已重新讀取指定 CKRS-0.6.0 的 Research、Technical Investigation、Knowledge Search 三項 Skills，並直接取得兩個 GitHub 儲存庫的現行 README 及 CNPGP 品質驗收程式碼。

## 1.1 現行版本與實作狀態

| 項目 | CNPGP | AES |
|--------|--------|--------|
| 現行版本 | v0.2.1 | v0.10.0 |
| AMBP | 2026.12.22-r7 | 2026.12.22-r11 |
| 核心責任 | 遊戲領域生產 | 全棧工程閉環 |
| 現有資產生產 | AAF-CN、程序化資產 | SBB、TRC、JIT 工具准入 |
| 品質驗收 | AD-VQA、PDQS | FDE Assure、RCC、EDL |
| 本地證據 | TEST\_ENV\_ONLY | TEST\_ENV\_ONLY |

原始來源：[github.com](https://github.com/shw097-team/CNPGP/blob/main/README.md?utm_source=chatgpt.com)、[github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com)。

CNPGP v0.2.1 的 README 仍記載六個原創 GLB 資產、兩張程序貼圖、雙 Shader、雙 LOD 及四種角色動畫。

本次重新核查 `scripts/qa_execution_runner.py`，也確認前回合發現的 HG08、Placeholder、Composition 等 Oracle 語義錯配仍然存在。

因此，本輪不應將「已經具備程序化美術生產能力」等同於「已經具備專業遊戲美術生產能力」。

## 1.2 原始藍圖其實已具備 Reuse-First 的設計基礎

本次對目前掛載的十份 Markdown 專案資料重新進行主題檢索。

| 專案資料 | 與本輪任務相關的原始義務 |
|--------|--------|
| CNPGP\_藍圖 | CN-0～CN-5、AAF-CN、外部資產准入 |
| CNPGP\_討論 | Code-Native、SBB、外部資產及生成能力 |
| CNPGP\_升級\_討論 | Kenney、Quaternius、外部資產風格化 |
| CNPGP 藍圖外部工具整合\_討論 | 外部工具整合與能力缺口 |
| CNPGP × AES 全域升級藍圖 | R24 全工作包 Reuse-First、SBB |
| AES × CNPGP E2E＋DOGFOOD 討論 | 混合程序化、不強制全 Runtime 生成 |
| AES × CNPGP 完整工程執行方案 | CN-0／CN-1 權利與准入 |
| AES-PA-ASES 升級藍圖 | Search Before Build、工具成熟度 |
| AES-CKRS 升級藍圖 | 研究、證據、技術選型 |
| AES 全域藍圖 | Reuse-First、Build-Minimum、Reuse-with-Exit |

其中《CNPGP × AES 全域升級藍圖》第 175 行已定義：

> R24 - all work packages reuse-first SBB decision, maturity &amp; scope

《AES\_全域藍圖》第 235 行也明確要求 Search-Before-Build、Reuse-First、Capability-Before-Brand、Build-Minimum、Reuse-with-Exit。

這代表本輪方向並不是推翻 CNPGP 原始架構，而是要求原本已經存在的 Reuse-First 原則，真正落實到遊戲美術領域。

## 1.3 必須處理的原始政策衝突

《CNPGP\_藍圖》第 278-279 行規定：

| 分類 | 原始政策 |
|--------|--------|
| CN-0：直接使用外部固定資產 | 預設禁止，須特別批准 |
| CN-1：外部資產＋程式化改造 | 須特別批准及記錄授權 |

這項政策與本輪要求的「直接／修改套用優先」存在實質衝突。

**建議透過正式 OIRP／AMBP 變更，將 CN-0、CN-1 從預設禁止，調整為授權範圍內的條件式准入。**

例如，主人一次核准特定授權類型、素材來源及用途後，AI 可以自主選用符合政策的資產，而不必逐一詢問數百個物件。

但本次研究不會擅自視為主人已批准所有外部資產，也不會自行修改原始契約。

---

# 二、重新定義最高效率的 AI 美術生產方式

## 2.1 AI 不應該從「製作模型」開始

專業遊戲美術生產的最短路徑，通常不是從一張空白畫布、一個立方體或一個 Text-to-3D Prompt 開始，而是先找到最接近最終目標的既有成果。

前回合偏重的生產方式

概念圖

3D 生成

模型整理

Rig／UV

引擎整合

---

**本輪建議的最短生產路線**

成熟 Game-ready Kit

必要改造

引擎整合

兩條路線均須經過授權、技術及視覺品質驗收；能省略的是重複生產，不是品質義務。

## 2.2 生產效率的真正衡量標準

不應只比較生成一個模型需要幾秒。

應比較從需求出現，到取得最終可用且通過品質驗收的資產，總共需要多少時間。

$$
T_{\text{完成}} =
T_{\text{搜尋}}+
T_{\text{取得}}+
T_{\text{改造}}+
T_{\text{整合}}+
T_{\text{驗收}}+
T_{\text{返工}}
$$

一個 AI 模型即使只需 30 秒生成，但後續需要大量修正拓撲、UV、動畫、比例及紋理，也未必比直接取得成熟素材快。

這應成為 CNPGP SBB 美術選型的核心成本模型。

---

# 三、2026 年 11 月 1 日以後的最新研究：哪些成果最值得直接套用？

本輪找到的外部成果中，最值得關注的不是單一生成模型，而是已經將素材取得、資產生成、整理、動畫及引擎匯出整合起來的成熟工作流。

## 3.1 近期研究及技術資料

| 日期 | 研究／技術資料 | 對 CNPGP 的直接價值 |
|--------|--------|--------|
| 11/03 | Kenney Assets：Godot 匯入與授權指南 | 直接重用大量現成美術、UI、音效 |
| 11/04 | Ziva：Godot AI 3D 資產工作流 | 現有資產、Blender 及生成模型混合使用 |
| 11/07 | Raft on the Desert 素材包商店更新 | 直接取得完整沙漠場景及 Game-ready 資產 |
| 11/13 | SceneAgent | 場景配置與建造經驗重用 |
| 11/26 | MeshAxiom | 低面數模型、可程式化資產、資產庫重用 |
| 12 月上旬 | Epic Developer Community 技術教學 | 直接使用生成服務及現成模型處理能力 |
| 12/06 | Game Asset Studio 開源及 1.2.0 | 完整 2D 資產、動畫及 Godot 匯出 |
| 12 月中旬 | Tripo × Zilliz 資產庫檢索 | 使用文字及圖片尋找現有 3D 資產 |

來源：\[[Kenney Assets: Free Packs, License and Godot Import](https://oryn.dev/blog/kenney-assets?utm_source=chatgpt.com); [How to generate 3D models for Godot with AI](https://ziva.sh/blogs/godot-ai-3d-models?utm_source=chatgpt.com); [Raft on the Desert - Low Poly Desert Pack for Godot 4](https://store.godotengine.org/asset/emace-art/raft-on-the-desert-low-poly-desert-pack-for-godot-4/?utm_source=chatgpt.com); [SceneAgent: A Multi-Agent Framework for Portable Game Scene Generation](https://thelatestinai.com/papers/2611.17821?utm_source=chatgpt.com); [MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds](https://arxiv.org/abs/2611.36484?utm_source=chatgpt.com); [From AI-Generated Mesh to Game-Ready Asset: A Guide for Unreal Engine Developers &amp; Artists](https://dev.epicgames.com/community/learning/tutorials/0RmDq/from-ai-generated-mesh-to-game-ready-asset-a-guide-for-unreal-engine-developers-artists?utm_source=chatgpt.com); [Game Asset Studio Adds H3 Sprite Animation With Synced Audio](https://comfyui-wiki.com/en/news/2026-12-06-game-asset-studio?utm_source=chatgpt.com); [Build a Searchable AI 3D Asset Library with Tripo and Zilliz](https://www.tripo3d.ai/blog/tripo-zilliz-3d-asset-library?utm_source=chatgpt.com)\]

## 3.2 MeshAxiom：直接使用已訓練模型及可重用資產庫

[arxiv.org](https://arxiv.org/abs/2611.36484?utm_source=chatgpt.com)

2026 年 11 月 26 日發布的研究，與 CNPGP 的 Code-Native 原意高度相關。

其研究重點不是生成面數愈多愈好的模型，而是直接生成 AI Agent 可以理解、修改、組合及重用的低面數模型。

研究報告記載：

Agent 執行時間減少

# 7-76%

LLM Token 使用量減少

# 2-32%

公開研究資產

# 123 個

4K 面數模型生成中位數

# 6.7 秒

上述生成時間使用 NVIDIA H200 GPU，不能直接套用至主人的電腦。研究亦公開了資產庫、推論程式及模型權重。\[[MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds](https://arxiv.org/abs/2611.36484?utm_source=chatgpt.com)\]

**CNPGP 導入裁決：** 優先研究直接使用其公開資產、已訓練模型及可重用資產組合方法，不應重新收集 60 萬模型自行訓練。

成熟度目前仍屬近期研究候選，不應取代已成熟的 Blender／Godot 基礎工具。

## 3.3 SceneAgent：重用場景設計，而不只是重用單一物件

[arxiv.org](https://arxiv.org/abs/2611.17821?utm_source=chatgpt.com)

這項研究將場景配置經驗拆分為可重用的 Layout Skills 與 Content Skills，使場景生產方法可以跨不同後端重新組合。\[[SceneAgent: A Multi-Agent Framework for Portable Game Scene Generation](https://thelatestinai.com/papers/2611.17821?utm_source=chatgpt.com)\]

對 CNPGP 而言，值得重用的內容包括：

| 可重用成果 | 用途 |
|--------|--------|
| Layout Skills | 遺跡、村落、營地、戰場配置 |
| Content Skills | 物件選擇、環境敘事、場景內容 |
| SceneContext | 統一場景物件及語義 |
| Backend Adapter | 引擎座標、資產綁定及匯出 |

但不建議直接導入其完整 Multi-Agent 控制架構，因為 AES 已具備相應工程控制能力。

應選擇性重用場景建造方法、公開場景配方及可移植資料。

## 3.4 近期專業實務：生成速度不是最終生產效率

Epic Developer Community 於近期發布的 [dev.epicgames.com](https://dev.epicgames.com/community/learning/tutorials/0RmDq/from-ai-generated-mesh-to-game-ready-asset-a-guide-for-unreal-engine-developers-artists?utm_source=chatgpt.com)，比較了多種 AI 3D 生成服務。

其中 Meshy 的實務案例非常值得注意。

## 同一服務的兩種模型生成路線

來源教學中的個別測試案例

高面數模型

## 約 2,000,000 triangles

---

低面數模型

## 6,275 triangles

面數減少約 99.69%；作者指出兩者在正常遊戲觀看距離下難以區分。

這不是所有生成模型的普遍效能保證，但足以說明：應直接使用已提供適當拓撲及面數預算的生成模式，而不是每次都先生成數百萬面模型，再自行建立完整的 Retopology 工具鏈。\[[From AI-Generated Mesh to Game-Ready Asset: A Guide for Unreal Engine Developers &amp; Artists](https://dev.epicgames.com/community/learning/tutorials/0RmDq/from-ai-generated-mesh-to-game-ready-asset-a-guide-for-unreal-engine-developers-artists?utm_source=chatgpt.com)\]

---

# 四、最優先方案：直接使用完整 Game-ready 美術套件

這是本輪與前回合最大的策略差異。

**第一優先搜尋單位應由「單一模型」提升為「完整場景＋同風格資產家族＋現成動畫」。**

一套成熟場景包可以同時解決造型、材質、色彩、比例、構圖及引擎匯入等問題，比 AI 分別生成數十個物件更容易維持整體品質。

## 4.1 本輪找到與 Windforge 高度相關的現成美術素材

[![Raft on the desert - 3D model by EmacEArt (@m.szymas) \[0b2142c\] - Sketchfab](https://images.openai.com/static-rsc-4/gGKWZg9O0fARlzMDjH9Z-3rV6F2VeEpNBl-0AyqbNFb-_S8v7gDYC_OrUtb5bpZMMPZfGUvX0qEf5iPYWNm2TIU1smbIVIzJaVq5Gj0SRjvn-ESbLBLa1SzXYVUzx92Lbq0z4mpnoT4vU8T7dwINk7jZEWy9PO69BLpVh5ed2r9ligvgwz3LtwHNvGEZ7eY3?purpose=fullsize)](https://sketchfab.com/3d-models/raft-on-the-desert-0b2142c903444221954e8fb8b38ea448)

**Raft on the Desert**

115 個手工製作模型，116 個 Godot 物件場景，包含沙地、遺跡、岩石、植被、營地及載具。

已附完整沙漠營地 Demo Scene、碰撞、材質及共用色彩 Atlas。

**Windforge 適配性：高。**

[store.godotengine.org](https://store.godotengine.org/asset/emace-art/raft-on-the-desert-low-poly-desert-pack-for-godot-4/?utm_source=chatgpt.com)

商店記載 2026/11/07 更新，但素材包本身早於研究日期存在，且商店版本標記為 unstable，須先驗證實際相容性及授權。

\[[Raft on the Desert - Low Poly Desert Pack for Godot 4](https://store.godotengine.org/asset/emace-art/raft-on-the-desert-low-poly-desert-pack-for-godot-4/?utm_source=chatgpt.com)\]

---

[![MohmmadAslam - Ancient Ruins 3D Asset Pack – Stylized Stone Structures, Statues & Props  - Product Discussion - Epic Developer Community Forums](https://images.openai.com/static-rsc-4/jgG7uU_M52oWvBc1MBvtjgKelqvIPdl30VSyiEiF-jbTTBr836OrmrW-xWfxhINWMS4UqWi8b1TYBxCuosGqF-e78BfNDwOSTFYjXpvI5lFzbgt2vD1kdD5QMBW6hO98ZqOQ4eVuDLaeEWTDO3xcYjqlo2UhNjsATqyJotHf6VpiVS9fjbDsSyFMg0Y-TOAU?purpose=fullsize)](https://forums.unrealengine.com/t/mohmmadaslam-ancient-ruins-3d-asset-pack-stylized-stone-structures-statues-props/2650677)

**Hand Painted Ruins &amp; Stone**

31 種手繪風格遺跡模型，包含石柱、石牆、拱門、階梯、祭壇及碎石。

六種石材變體，附 GLB、FBX、Blender 原始檔及專屬紋理。

**Windforge 適配性：很高。**

[gravyassets.itch.io](https://gravyassets.itch.io/hand-painted-ruins-stone?utm_source=chatgpt.com)

近期發布的候選素材；允許個人及商業遊戲使用，但禁止直接轉售或重新散布素材本身。

\[[Hand Painted Ruins &amp; Stone by gravyassets](https://gravyassets.itch.io/hand-painted-ruins-stone?utm_source=chatgpt.com)\]

尤其是第二套 Hand Painted Ruins &amp; Stone，直接對應前回合最嚴重的問題：CNPGP 自行製作的石柱、岩石及遺跡缺乏具象造型與專屬紋理。

既然已存在這類完成品，就沒有必要優先要求 AI 從圓柱體開始重做每根石柱。

但兩套素材的風格並不完全相同。應先以實際畫面比較，選定主要場景套件，再決定其他素材是否需要改造，不能因為題材相同就無條件混用。

---

# 五、成熟美術素材庫：CNPGP 應建立的首選來源

以下素材庫部分早於 2026 年 11 月存在。它們列入本報告是因為成熟度與直接重用價值，而不是宣稱全部都是近兩個月新發布的工具。

## 5.1 3D 模型與完整美術套件

[![Fantasy Props MegaKit - Standard - a free asset pack to build games with GDevelop | GDevelop](https://images.openai.com/static-rsc-4/cEeVQEJkAy_rJgH5PPYG0blFIeQDbl4RdIVdR9kBx3T4Ty886RVGIcJnS38ssTVwySbapsFoD-yq44Kw5HfT07bX351aeTepkKogwrgsF19a53ZBQOxHSuMF41VsTXdQjvq8stp4lvC8e16X-93Ffo6TBEEp_Y9yn3h7VOaC5neWPE23kmtRE3OBxIXzlIBK?purpose=fullsize)](https://gdevelop.io/asset-store/free/fantasy-props-megakit---standard-fantasy-props-megakit---standard)

**[quaternius.com](https://quaternius.com/?utm_source=chatgpt.com)**

角色、敵人、動畫、建築、自然環境、道具及科幻套件。

建議作為 CNPGP 主要 3D 素材來源之一。

---

[![KayKit Dungeon Remastered - a premium asset pack to build games with GDevelop. | GDevelop](https://images.openai.com/static-rsc-4/yIoO4AI5bxRSsNdWFFyvnmRs1W6aW4SI5nsNDbSkWHysvn4KevWF83s9g-vj2Xzwtiypq4qnEeIvVFKPI9Mc9XE9WnppiF_phSuzbSgrIdMeYJ5mukocpyu59YDdb3-HCYzaT87Q0ZZPnqC3CvwA45xkQyGREYpIrXO8gqK_0v9W04uc0ImG6KJdZpOHhQt_?purpose=fullsize)](https://gdevelop.io/asset-store/kaykit-dungeon-remastered-6718e9ff-1111-4ce3-9383-9b958d24ea0c)

**[kaylousberg.itch.io](https://kaylousberg.itch.io/?utm_source=chatgpt.com)**

同系列風格化角色、地城、建築及道具，適合快速建立一致的完整遊戲美術。

---

[![Kenney: "Working on a new 3D pack of #gameassets which wil…" - Gamedev Mastodon](https://images.openai.com/static-rsc-4/Bvie8h31xkPSKgPGwXGFVLtl-EPY7E8WgxUrV4F_iNk4-9Ws7sw-zBHCO1W1oB_SU2JpNSu-zAjM4tz6qTlFtHtxuLTZe2Y-6WIzmFxS6sobC9qGONlveJuVYDNm8dbbtuMRVDYAJ-YmIB6orJ4glX_4J_5o7JYgeXez4r_KbW7BTG-Pg7-qI6dP2dlI85Rr?purpose=fullsize)](https://mastodon.gamedev.place/%40kenney/116560886057868024)

**[kenney.nl](https://kenney.nl/assets?utm_source=chatgpt.com)**

大量可重用的 2D、3D、UI、圖示、字型及音效。

尤其適合非核心差異化資產與快速原型。

---

[![Dingle - Download free 3D models | Poly Pizza](https://images.openai.com/static-rsc-4/-FtFcDMMYH20mYZY55eV1XBBYpSem3oNsxOiyaU8TasMNpgkMWj0xQHtVUT_hM-Cg2AxnyWWM8piHNN8_z9pvtMv-b86NHDX4ORdTVGj1VfwqlUsOHufzKLB0SHCh_kL6yYn_Gf75npnqktmy4VtW0yheRD2xcMMkSnmx7N1onlx9ZhNimAoz10BUSXkob88?purpose=fullsize)](https://poly.pizza/search/dingle)

**[poly.pizza](https://poly.pizza/?utm_source=chatgpt.com)**

適合搜尋素材包未涵蓋的個別低面數物件。

每個模型須分別檢查授權，不應視為全站 CC0。

---

[![POLYGON | Fantasy Kingdom Game Assets | Find the Unity Asset in Store  – Synty Store](https://images.openai.com/static-rsc-4/l0ZXTHyshnSV1eR3mpQbOP_0pxO9OEcPFlSeVuakurD4aTHU7-e1Kr9j1XfwcvFHlUC2SZ4Cscdz28hZ1tjVV_FmS4TsyvJAgRbct2bdyFarsu07ioSxaJFYUGifFg73kD0DLlFY86FhJE56e04TQQ8p07hhLOkF32U8PQoaZ9QicMTzIkT8HztCwUx2c69Y?purpose=fullsize)](https://syntystore.com/products/polygon-fantasy-kingdom?srsltid=AfmBOor-nxfQgFWl-4xzkPgwxCFqj3H7bPeXBb4Xr-NoXXuJS-gc6Ra8)

**[syntystore.com](https://syntystore.com/?utm_source=chatgpt.com)**

商業完整美術套件候選，適合接受素材採購預算的生產模式。

需確認 Godot 可用格式及授權範圍。

近期 11 月 3 日的素材指南也支持優先使用同系列套件，並指出 Quaternius 並非所有新素材都必然採用 CC0。\[[Kenney Assets: Free Packs, License and Godot Import](https://oryn.dev/blog/kenney-assets?utm_source=chatgpt.com); [Free Game Assets: Best 2D, 3D and Audio Sources](https://oryn.dev/blog/game-assets-guide?utm_source=chatgpt.com); [Free-Game-Dev-Assets/catalog/3d/poly-pizza.md at main · TMHSDigital/Free-Game-Dev-Assets](https://github.com/TMHSDigital/Free-Game-Dev-Assets/blob/main/catalog/3d/poly-pizza.md?utm_source=chatgpt.com)\]

## 5.2 素材庫完整分類

| 生產需求 | 優先搜尋來源 | 主要用途 |
|--------|--------|--------|
| 3D 角色 | Quaternius、KayKit | 已建模角色及骨架 |
| 3D 怪物 | Quaternius、itch.io | 敵人與 Boss 基礎 |
| 3D 環境 | Godot Asset Store、Quaternius | 完整場景及建築 |
| 手繪風格資產 | itch.io、Fab、商業素材包 | 具象插畫式美術 |
| 個別 3D 道具 | Poly Pizza、Sketchfab | 填補特定資產缺口 |
| 2D Sprite | Kenney、OpenGameArt、itch.io | 角色、道具、地圖 |
| Tileset | Kenney、OpenGameArt、itch.io | 2D 場景快速建造 |
| UI | Kenney、Godot Asset Library | 選單、HUD、按鈕 |
| 圖示 | Game-icons.net、Lucide | 資源、技能、功能圖示 |
| PBR 紋理 | Poly Haven、ambientCG | 地面、石材、木材、金屬 |
| HDRI | Poly Haven | 環境光照 |
| 骨架動畫 | Quaternius、Mixamo | 移動、攻擊、受擊等 |
| Shader | Godot Shaders、Godot Asset Library | 風格化渲染及特效 |
| 場景工具 | Godot Asset Library、GitHub | 地形、植被、配置 |
| 字型 | Google Fonts | UI 字體 |
| 音效 | Kenney、Freesound、OpenGameArt | 音畫回饋整合 |

這是候選來源白名單，不代表本次已逐一核准所有來源的所有素材。

---

---

# 六、直接套用現有 AI 美術工廠，而非自行建造完整 Pipeline

前回合建議 CNPGP 整合 ComfyUI、TRELLIS.2、Hunyuan3D、UniRig、Blender 等工具。

本輪進一步研究後，我認為應該再往上一層搜尋：**是否已有人將這些工具整合成完整、可由 AI Agent 操作的美術生產套件？**

答案是有，而且已有數個值得優先資格化的開源方案。

## 6.1 Effigy：本輪最值得研究的整合式 3D 美術工廠之一
[![游戏AI角色模型：从概念到绑定资产](https://images.openai.com/static-rsc-4/el1p0o0magVq_-2AD9A9vqczje1KFamiQ6RLx4sDXuoTNjhYsfD_zCsXFgHkFZG2NG2OULYKvz1uMWh3qbAL82bK3OSufinUKlt0hHVDc85n_f37OVrjwjRhjEi9T_DDbGKOddpoj0olyBgXcPVyPVvaFa0qmU7h85s6WxCE61FqVSUgVx6Zc_D1XXtcZ0rB?purpose=fullsize)](https://www.tripo3d.ai/zh/blog/ai-character-models-for-games)

[![Trellis 2 - Image to 3D Generator | Production-Ready Assets](https://images.openai.com/static-rsc-4/fiImBFXJxQ_eQpf9vXdZsPjSOkCbzlhplCRGnv5FgBhqcmIw0kP740QXfd7QAtOFEVU5Tpf9Je8cuPMfkQCxtTH-9-OQBioYZqFm-dWd4gh5brQVrXJvdvaiHkeyrbGh0ii1FvQnwiIAA08b47n8LFRKbxPLD3j63XEM6uQxSEoTUNgmS9NYnWATDQyCuK6_?purpose=fullsize)](https://trellis2.cc/)

[![AI Game Studio：游戏工作室如何用 AI 开发游戏（2026）](https://images.openai.com/static-rsc-4/KhNGA458rNCUHlUbSMBl6wu9Aebi_BT0bTjXh94ePWlhR5fwUUuA6z4qVBTtfDCbzOaECIrN7ONIi5Rc_CDsoD30LtuAMnpMmX9d0MzlpxvnGeYnDJgdPDbN7Q7pF_pZFA54ey3vIyT9z4HqSPT8XnFcUwafHYiLlUa4c5JtA-OtRlGu6RQ4CIBJ7Pqv-APa?purpose=fullsize)](https://www.tripo3d.ai/zh/blog/ai-game-studio)

[![txt2obj: 3D-Printed DnD Figurines with TRELLIS | 3megabytesofhotRAM](https://images.openai.com/static-rsc-4/lbO98U9s1kAoioJPcXAIc_3dyUHOeVO13CtH7x9R0myapPrCjkRII1cHOD-wkEtfwSk1fecyHRxhkEae2DpiqocR1yb99WeQDF9p2v1OQowO4lyIHmQGspwZANXq8LDMWW-gwt-PSrkwLWJTfe3qoVEaEnmiehDqsmtc7rcXe1SHdRPR65vNndh6fcEhWyrJ?purpose=fullsize)](https://3megabytesofhotram.github.io/blog/machinelearning/2025/02/20/3d-print-dnd-trellis.html)

[![Tencent Hy (@TencentHunyuan) on X](https://images.openai.com/static-rsc-4/1wxGoXECCUvNr6SOGXlGw6eVI7C6kR8l4RYQNHpN2oKPJnvK8iC1eA5vBzwJJknH3N5BwwOyq6zQmTjW5rwzPTM21IOjvoGIHF2R8TF4FVxlxJnFc3H3d9PQY6XPN_uEPD5qN67S78L7cwvurcfiXunJTPzxLicQmwF-UqG0Qy3VDjqZ2s3S48iSOOkmAdDX?purpose=fullsize)](https://x.com/TencentHunyuan/status/2031933607254901084)

[![Character Design for Indie Games: A Complete Guide (2026)](https://images.openai.com/static-rsc-4/UvM2Y5Dz-GFj7PSE145t1lB7CuicIP1xqj_37ugngFZ6JhG6tqpcp66pVIymo0O_hz6mVza0IKZtrz1s_ViabEZ5gGL4Krc3KP58IeQBT5Rti_A8s5BXsX4YrZJ6YiyrpoVI_lzSJY_1dEQnA7Jw7LPVtW831t0g4a9OGhG-GrEg1guoSBGZCgkoWmN7ft18?purpose=fullsize)](https://www.tripo3d.ai/blog/character-design-for-indie-games)

[![Solo Indie Dev Axx's Journey: How Meshy AI Turned His Surreal 3D Platformer Dream Into Reality - Blog - Meshy](https://images.openai.com/static-rsc-4/e5u7ak7F3_PHc316r31GHpp9nWz53XB0zR-FeERHGvynTavykM7hxyuMdmmpQGOwgfYOsnljzK-TKs2o_c9_MRS8UQdHenKWET54kU0m2jMVkwlVmE5tt_SLjQf4q83MRzpzERxqxtEJwHcknhFq26BBpm4NMsj2pQ9Tqb4Atjc3XION7CY5RTdhHDLFXIgS?purpose=fullsize)](https://www.meshy.ai/blog/solo-indie-dev-3d-platformer)

[![Edify 3D — Cosmos Lab](https://images.openai.com/static-rsc-4/VUY-2k87vS0N-3VK9Kh7y4zwO6ddPexl4TIfwBk1uhG0m5vKNWdEBTJkY4racwTyh6YNR-3ZPKIhG_xEjzF-ufAi4SoCHfoOFOh8xxQUuWzpa-eZzKZazSJG2Tf2sluFc9l4NYsACn6H5ehMwXbgh9pFmuSqYY4_FLhT7-cNHXPNglIAg_sceTyKzj1duMKt?purpose=fullsize)](https://research.nvidia.com/labs/cosmos-lab/edify-3d/)

[![3D领域的NanoBanana也来了，万物皆可用嘴操控_澎湃号·湃客_澎湃新闻-The Paper](https://images.openai.com/static-rsc-4/kKv5JD6v8dYZNfgHDANcCT1W_uXf0G7QZLfF2PhnptUdPi7OKYwLTW_0B1Ne0NwPWEhKZyQWFUDrhvr3KbE8sN5g1uEUb3jd8uN7NEKA0mbREcE127FGj1Hca1isXFSlW33oU8W89P9Yy41Y5Yu_MIGHv2b6rdW0yXqhykCUEEyCXhQwSaWEYqBN5tN_TpAR?purpose=fullsize)](https://www.thepaper.cn/newsDetail_forward_32466105)

[github.com](https://github.com/SifuInTheShell/Effigy?utm_source=chatgpt.com)

Effigy 已將大量原本需要 CNPGP 自行整合的功能包裝在同一個工具內。

| CNPGP 所需能力 | Effigy 已提供的功能 |
|--------|--------|
| 概念美術 | Z-Image-Turbo |
| Image-to-3D | TRELLIS.2、Pixal3D |
| 角色姿勢整理 | A-pose |
| 模型修補 | Mesh Repair |
| 面數控制 | Decimation |
| 拓撲 | Quad Retopology |
| UV | 自動展開 |
| 紋理 | PBR Baking |
| 材質改造 | Texture／Material Editing |
| 骨架 | 自動 Rigging |
| 動畫 | Animation Pipeline |
| 素材庫 | Library Folders |
| 批次處理 | Batch Import |
| AI Agent 操作 | MCP |
| 授權紀錄 | CREDITS.txt、LICENSES.json |
| 版本管理 | 非破壞性資產版本 |

儲存庫宣告支援單張 16GB NVIDIA GPU，並在 v0.5.0 加入素材庫、批次匯入、自訂動畫包及 RTX 30 系列支援。\[[GitHub - SifuInTheShell/Effigy: Fully local 2D/3D Asset generation](https://github.com/SifuInTheShell/Effigy?utm_source=chatgpt.com)\]

### 工程鑑定

| 評估項目 | 裁決 |
|--------|--------|
| 功能與 CNPGP 互補性 | 很高 |
| 減少自行開發工作 | 很高 |
| 自主化接口 | 已有 MCP |
| 本地離線生產 | 儲存庫宣告支援 |
| GTX 1080 相容性 | 未建立證據 |
| 商業授權 | 需核查全部實際依賴 |
| 近期熱度 | 尚未取得完整增量數據 |
| 建議 | **P1 首批資格化候選** |

最重要的是，CNPGP 不需要再自行撰寫一套完整 Image-to-3D、Retopology、Rigging、Baking 及資產版本管理系統。

可以直接研究 Effigy 的既有工作流、CLI／MCP 接口與資產處理能力，選擇性調用。

---

## 6.2 Spiffy Asset Studio：完整 2D／2.5D 美術生產套件
[![⚡ AI Sprite Generator (Pixel Walk Cycles, Idles, VFX) 2026 | Sorceress Blog | Sorceress](https://images.openai.com/static-rsc-4/qdnNKjdvSJt12Nc03haQz9ClmV0mg7nqrF86lI8UXV_9WZbz3B9vmOPxUat_JLfAanBuc1WRYSbecrgTLzBVF2eN2c7O4E06CTbQln3xpwYR_8VkiZYHVjrIIF2nn49ObqIRY2SNda8ahRq_0gPZRHa_4nZXjI8n7pLehQN4w4zVD9w0VCI1KKROAitYoEfP?purpose=fullsize)](https://sorceress.games/blog/ai-sprite-generator-pixel-walk-cycles-idles-and-vfx)

[![【Game Sprite Forge】アップデートを行いました。【スプライト差分画像生成ツール】｜miya](https://images.openai.com/static-rsc-4/X-gbmQ3I_S5spWC-vntRFJ0ef8FCgZk9MXFrDcr6pdAH4OENB5e3WwTjQNoo3fF7gIkbMjt1rO_pRh31LMSEa4CkFoe-zrkfAP3DoCsFOskHQ-JrsgyEK7YOPP7yJzAp6DuNpYc06UjPZJBGl7XwAV9tfVE1-AMeTsVqC3SBnONpeQzqbHYiga20LCVl4rMk?purpose=fullsize)](https://note.com/miya19/n/ne090824a685c)

[![Let’s Learn Godot 4 by Making an RPG — Part 2: Player Setup & Movement Input🤠 - DEV Community](https://images.openai.com/static-rsc-4/rONJ_sQM99sRkZcvGt3z5q2oxbSTgbVUHEpX_bp21zIEbw0IRnXaCIqgtMq-vgQTR23jUQh0ia4hucWStVGmqOYrEqAXe62aAdrmw6WjbxBFMjBp9RvA8JVgIlTjygvzRhxLSKx3WTkxOrggyOCyTVs0zhLIntcsh3rkXupCnH4nw9-vjth8UOEMd17Qfb1Z?purpose=fullsize)](https://dev.to/christinec_dev/lets-learn-godot-4-by-making-an-rpg-part-2-player-setup-movement-input-3c0g)

[![Cartoon Character Generator | GameDev Market](https://images.openai.com/static-rsc-4/jjhy23G9QRt0jS-yRJ0Ae7MhWAG66UBY1Riu-IbWHuYXYwE3ec4yWei0R68vWQhxLiIjR_WROadiHblc5TFVZ1Txwl8w7s5wIdhDXK5PB5tGwLaxZgYRDyCwT6pocG4Kl_7Zt1rfCJwqOycT9LtuHpN5jG6P26eG2dyC2xuwobmy7NOHDcxgmuWTPLEfLoBY?purpose=fullsize)](https://www.gamedevmarket.net/asset/cartoon-character-generator)

[![Tutorial 5 - Assets Creation & Integration - Game Development @ Faculty of Computer Science Universitas Indonesia](https://images.openai.com/static-rsc-4/jWRHTJDUEheahIaXSNBWeyeijwFoflWwec5nN5MuS0XReLdNY8hvmk1mjIkHRpKvugwjdGD-avpDvVc1fIffvWAS7rcEcXdHNtCBSSh1qcOxqbD5EhJI7Wie1nceBfAHMZaHzT1-iF35Qa_JdEaGECLtlDUHwtkx8KlNWSyeqxKCxSIK_3vnxz_HOrbOGvnp?purpose=fullsize)](https://csui-game-development.github.io/tutorials/tutorial-5/)

[![⚡ AI Sprite Animation: Browser Game Loops 2026 | Sorceress Blog | Sorceress](https://images.openai.com/static-rsc-4/hlrhRlUk_9TLYZ0nUaKWFHY0dX7vZimoQI6bOcsccUQFauKgig50hqaA7UaTGun0GbMdtb9gQ2oGHUGOZthJIcwAEGnwuVkwFnQ_jbBb6KGukRx4fR4csXShxyT7Ouk2PZs4T3Ib6e4oaJPzQ7DmzCg7IafcoaSA_dP6JqZvmM8hrnFeEOMLJ7koSlVM7A72?purpose=fullsize)](https://sorceress.games/blog/cycle-ai-sprite-animation-browser-game-loops-2026)

[![Aseprite Animation Importer - Godot 4 - Godot Asset Library](https://images.openai.com/static-rsc-4/82DGVepSw4_jsACj-sJ3ulHdp-qzCaRsYzLYBaeUASj4fvH91-pQ49b2LmSilAp-WQ43zgSIv7tp248M9Bo5DBHKC3PRWXZ-bVP3XVykBMg6qMHfbiz02q6LWz16BoYpXZzqe7-uyoBPVt0EHYnTeTN6fGiYg0c9bBOI7g4vrqRn9KTTQx9ENom7A366znoB?purpose=fullsize)](https://godotengine.org/asset-library/asset/1415)

[![How to Generate Sprite Sheets with AI (Free Guide for Game Developers) | Easy-Peasy.AI](https://images.openai.com/static-rsc-4/TynyNy7vqOjdKnfj4M8DrCtkXNzOTb7IrcAcbgTY3QHtlLhxI0HeXRnppzrYiaKvY_20KWwrh7YljqoZf7P4VrB8FhcVAJvVABYB3ew4KCWjZgM3l8hWAuKyhlObcTtHNvu05fi_0o9nJH0do3ue1OYNoq8Z5w5daJcC3kOlFYsx-4VkcmcgycKaytxra-wH?purpose=fullsize)](https://easy-peasy.ai/blog/how-to-generate-sprite-sheets-with-ai-free-guide-for-game-developers)

[![Let’s Learn Godot 4 by Making a Procedurally Generated Maze Game — Part 2: Player Setup & Movement💣 | by Christine Coomans | Medium](https://images.openai.com/static-rsc-4/t4Mo3Nj2sr02x_RN7-NkDIqDKqKD_dUP-hNMXcLC6EcasgV8dNqoZ5Gi84yCz9Ww2im3B5-Nz6BiAnAiE1XjXcIVMEYuE3a74il4leb9QL8qdhmvJYvAHkBCYWNeGRsN9hUaYUtW6YP1JTgTZ664_NH8ZJJF1En1RjNHGTECphIRwb9rk-4aQiFJ01Fkx-hH?purpose=fullsize)](https://christinec-dev.medium.com/lets-learn-godot-4-by-making-a-procedurally-generated-maze-game-part-2-player-setup-6ce4ceae8b10)

[github.com](https://github.com/JaySpiffy/GameAssetStudio?utm_source=chatgpt.com)

這是本輪最具體的近期開源候選之一。

2026 年 12 月 6 日的技術報導記載 Game Asset Studio 採用 MIT 開源，並發布 1.2.0。現行 GitHub 頁面顯示已使用 Spiffy Asset Studio 名稱。\[[GitHub - JaySpiffy/GameAssetStudio: Spiffy Asset Studio (formerly Game Asset Studio): free, open-source local AI 2D game art. Sprites, Wan 2.2 animation, autotiles, normal-map lighting, game audio, Godot 4 &amp; Unity export and 127 MCP tools.](https://github.com/JaySpiffy/GameAssetStudio?utm_source=chatgpt.com); [Game Asset Studio Adds H3 Sprite Animation With Synced Audio](https://comfyui-wiki.com/en/news/2026-12-06-game-asset-studio?utm_source=chatgpt.com)\]

GitHub Stars

# 548

Forks

# 77

MCP 工具

# 127

本次取得的累計數據，並非近 60 天新增量。

### 已整合的能力

| 美術能力 | 現有功能 |
|--------|--------|
| 2D 角色 | Text-to-Sprite |
| 多方向角色 | 2／4／8 方向 |
| 角色一致性 | Reference-locked Pose Kits |
| 去背 | BiRefNet |
| 動畫 | Wan 2.2、其他可替換後端 |
| Sprite Sheet | 自動整理及匯出 |
| 2D Rig | 模組化骨架 |
| Tileset | Autotiles |
| UI | 9-slice UI Kits |
| 2D 光照 | Normal Map Lighting |
| Godot | SpriteFrames、Live Sync |
| 地圖工具 | LDtk、Tiled |
| AI 操作 | MCP、CLI、HTTP API |
| 專業工作流 | Art Direction Skills |

### 對 CNPGP 的直接價值

它不只適合純 2D 遊戲，也適合 DuneCrawl 類型的混合美術生產：

- 固定視角的 2D 裝飾物件及植被。
- 3D 場景中的 Sprite、Billboard。
- 角色肖像、資源圖示及 UI。
- 具有動畫的 2.5D 角色。
- 插畫式環境裝飾與特效。

**建議：列為 CNPGP 2D／2.5D 生成式美術的 P0 優先資格化候選。**

不需要自行重建完整 Sprite Generator、去背、動畫拆幀、Tileset 生成及 Godot 匯出工具。

---

## 6.3 AssetFurnace：完整角色生成的替代方案
[![游戏AI角色模型：从概念到绑定资产](https://images.openai.com/static-rsc-4/el1p0o0magVq_-2AD9A9vqczje1KFamiQ6RLx4sDXuoTNjhYsfD_zCsXFgHkFZG2NG2OULYKvz1uMWh3qbAL82bK3OSufinUKlt0hHVDc85n_f37OVrjwjRhjEi9T_DDbGKOddpoj0olyBgXcPVyPVvaFa0qmU7h85s6WxCE61FqVSUgVx6Zc_D1XXtcZ0rB?purpose=fullsize)](https://www.tripo3d.ai/zh/blog/ai-character-models-for-games)

[github.com](https://github.com/AahishAbbani/assetfurnace?utm_source=chatgpt.com)

AssetFurnace 提供從圖片或文字取得具有紋理、骨架及動畫的 3D 角色工作流，整合多個現有生成模型。

| 能力 | 既有方案 |
|--------|--------|
| 3D 生成 | Pixal3D、TRELLIS.2、Hunyuan3D、SF3D |
| 角色骨架 | Auto Rig |
| 角色動畫 | 既有動作 |
| 生產環境 | Apple Silicon、NVIDIA 等 |
| 授權 | 工具程式碼 Apache-2.0 |

近期索引顯示其 GitHub 累計約 1.4k Stars，但本輪取得的明確版本更新日期包含 10 月 26 日及 10 月 31 日，早於指定研究窗口。\[[AssetFurnace: Local Image-to-3D Studio for Game Characters](https://ai-tldr.dev/tools/assetfurnace/?utm_source=chatgpt.com); [GitHub - AahishAbbani/assetfurnace: AssetFurnace: the most complete open-source image-to-3D pipeline (Oct 2026). Prompt or picture → textured, rigged, animated game character, locally on Apple Silicon or NVIDIA. Pixal3D, TRELLIS.2, Hunyuan3D, SF3D, auto-rig and 21 moves. For indie game devs and 3D artists. Free, Apache-2.0.](https://github.com/AahishAbbani/assetfurnace?utm_source=chatgpt.com)\]

因此應將它視為已有社群採用的補充候選，而不是宣稱已證實為最近兩個月快速成長的方案。

**建議：與 Effigy 進行二選一或按資產需求選用，不要同時強制安裝兩套完整工廠。**

---

# 七、直接使用已訓練模型與現成 ComfyUI Workflow

本輪不建議 CNPGP 自行訓練任何大型美術生成模型。

即使需要高度統一的美術風格，也應先採用現成模型的參考圖控制、Image Editing、既有 LoRA、材質替換及風格適配能力。

## 7.1 現成模型與工作流候選

| 生產任務 | 現成工具／模型 | 導入方式 |
|--------|--------|--------|
| 原創概念圖 | Z-Image-Turbo、FLUX、Qwen-Image | 直接推論 |
| 既有圖片改造 | Qwen-Image-Edit、現成 Image Editing Workflow | 直接修改 |
| 角色一致性 | Reference Image、IP-Adapter、ControlNet 類工作流 | 重用 Workflow |
| 圖像去背 | BiRefNet、rembg | 直接使用 |
| 圖像放大 | Real-ESRGAN | 直接使用 |
| 3D 模型生成 | TRELLIS.2、Pixal3D | 已訓練權重 |
| 替代 3D 生成 | Hunyuan3D | 按授權及硬體選擇 |
| 低面數模型 | MeshAxiom | 近期研究候選 |
| 骨架生成 | UniRig、Rigify | 既有工具 |
| Sprite 動畫 | Wan 2.2、Spiffy 既有 Workflow | 直接套用 |
| 工作流執行 | ComfyUI | API JSON |
| 資產處理 | Blender | 原生 CLI／Python |

## 7.2 現成 Workflow 來源

| 來源 | 主要價值 |
|--------|--------|
| [comfyanonymous.github.io](https://comfyanonymous.github.io/ComfyUI_examples/?utm_source=chatgpt.com) | 官方及基礎工作流 |
| [registry.comfy.org](https://registry.comfy.org/?utm_source=chatgpt.com) | 既有節點及套件 |
| [openart.ai](https://openart.ai/workflows?utm_source=chatgpt.com) | 社群圖像工作流 |
| [civitai.com](https://civitai.com/?utm_source=chatgpt.com) | 模型、LoRA、工作流 |
| [huggingface.co](https://huggingface.co/?utm_source=chatgpt.com) | 預訓練模型及研究權重 |
| [github.com](https://github.com/?utm_source=chatgpt.com) | 可程式化工作流及完整專案 |
| Spiffy Asset Studio | 遊戲 2D 專業工作流 |
| Effigy | 遊戲 3D 專業工作流 |
| AssetFurnace | 角色生成及動畫工作流 |

社群 Workflow 可能包含任意程式碼、自訂節點及額外模型下載。應先由 AES TRC／SBB 完成版本、來源、授權及安全准入，而不是自動執行所有下載內容。

---

# 八、直接使用成熟的 Godot 美術套件

CNPGP 不應只重用外部模型，也應重用成熟的遊戲美術表達技術。

以下為既有生態中的優先研究候選，並非全部屬於近期新發布工具。

| 美術領域 | 現成方案 | 建議 |
|--------|--------|--------|
| 地形 | [github.com](https://github.com/TokisanGames/Terrain3D?utm_source=chatgpt.com) | 大型 3D 地形 |
| 植被及物件配置 | [github.com](https://github.com/HungryProton/scatter?utm_source=chatgpt.com) | 自動散布 |
| Shader | [godotshaders.com](https://godotshaders.com/?utm_source=chatgpt.com) | 風格化、輪廓、溶解、水面 |
| 2D 地圖 | [ldtk.io](https://ldtk.io/?utm_source=chatgpt.com) | 現成關卡編輯及資料格式 |
| Tilemap | [mapeditor.org](https://www.mapeditor.org/?utm_source=chatgpt.com) | 地圖資料重用 |
| 2D VFX | [github.com](https://github.com/Orama-Interactive/Pixelorama?utm_source=chatgpt.com) | Sprite 及動畫編輯 |
| 程序化材質 | [github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com) | 既有材質節點及圖形 |
| 植被生成 | [extensions.blender.org](https://extensions.blender.org/add-ons/sapling-tree-gen/?utm_source=chatgpt.com) | 既有樹木生成 |
| GLB 驗證 | [github.com](https://github.com/KhronosGroup/glTF-Validator?utm_source=chatgpt.com) | 資產格式驗收 |
| 美術工具庫 | [godotengine.org](https://godotengine.org/asset-library/asset?utm_source=chatgpt.com) | 現成 Addons、Shaders、Tools |

這些工具應依遊戲需求按需導入。例如 Windforge 只有三個小型固定視角區域，未必需要大型 Terrain3D 系統。

**不使用不必要的工具，同樣是 Reuse-First 工程效率的一部分。**

---

# 九、真正值得直接重用的：成熟美術生產方法

除了工具、素材及模型，CNPGP 還應重用現有 AI Agent Skills 和已證明具有實務價值的工作方法。

## 9.1 近期技術社群案例

2026 年 11 月 27 日，一篇 AI＋Godot 完整工作流的社群文章，在本次檢索時顯示 189 票。

作者描述約三週完成一款 3D 手機遊戲，使用 Godot、Blender Python、Blender MCP、共用色彩 Atlas，以及外部素材重用與重新著色。

其做法包括從 Poly Haven、Sketchfab、Poly Pizza 搜尋現有資產，再進入統一的色彩改造流程。\[[My full AI \+ Godot workflow: GDD, art bible, placeholders, asset pipeline, MCPs (long)](https://www.reddit.com/r/aigamedev/comments/1y713r7/my_full_ai_godot_workflow_gdd_art_bible/?utm_source=chatgpt.com)\]

這是個別開發者的自述，並非獨立對照實驗，但它比單純展示 AI 生成圖片，更接近 CNPGP 所需要的實際遊戲生產經驗。

## 9.2 建議直接套用的工作方法

| 方法 | 外部方案／來源 | CNPGP 用途 |
|--------|--------|--------|
| Dream Loop | [github.com](https://github.com/achimala/dream-loop?utm_source=chatgpt.com) | 目標圖與實際畫面反覆比較 |
| Asset-first | 成熟遊戲美術套件 | 優先取得完整資產家族 |
| Kitbashing | 既有模型及模組組合 | 快速建立新物件 |
| Palette Unification | 共用色票、Atlas | 統一外部素材風格 |
| Texture Replacement | 現有模型重新貼圖 | 保留拓撲及骨架 |
| Animation Retargeting | Blender、Godot、動畫庫 | 避免重做動畫 |
| Scene Template Reuse | 現成 Demo Scene | 直接取得構圖及光照基礎 |
| Godot Skills | [github.com](https://github.com/htdt/godogen?utm_source=chatgpt.com) | 引擎及美術專業知識 |
| Art Direction Skills | Spiffy Asset Studio | 現成美術規劃及流程 |
| Visual QA Loop | Dream Loop、現有 AD-VQA | 真實視覺驗收 |

前回合建議的 Dream Loop 應保留，但它的 Build 階段應首先嘗試重用與改造現成資產，而不是每次都從零開始生成模型。

---

# 十、CNPGP 應採用 Asset Kit-first，而非 Individual Asset-first

這是本次最重要的美術工程策略之一。

[![Fantasy Low Poly Environment 3D model | CGTrader](https://images.openai.com/static-rsc-4/zPsnFy5qza_XR_3nSD5bVlPGigOPORuJP9h4zrEdZZaJrj_UfUJCzt5bF_t2gtwNshODFmwpVvR3fyjW3jHW9guLg1bp5tnI7Vl-dqg-0u8aCIZPokgPawKPzZHQtMbuaUHtJCeO8gLLljGoEz3S7ST2SRA3cUARhKgl6uYXvfJdRpPEsGNsOsKNpOOwq-HJ?purpose=fullsize)](https://www.cgtrader.com/3d-models/exterior/landscape/fantasy-low-poly-environment)

**逐物件獨立取得**

每個模型各自搜尋或生成，容易出現比例、材質、造型及風格不一致。

[![Asset Packs - Poly Pizza](https://images.openai.com/static-rsc-4/aPFeD0zTWjnLD3_KNab06G6wY5astXJlRHxgAi5jSyobW1y_Kq2oNoLQCgPCHSXaeeH4Szhf0_Iliz4HkDzmowhoiH4qYf5-lYs17L3Q5a4MrM4Tj09UOjBMby1D1eN9i3MU0mEYSkMZy6ZTDx2oHgk1bQTt5MDCap0yLWh9wzWstZMWpsfqE0CL_qWAr2pk?purpose=fullsize)](https://poly.pizza/bundles)

**完整美術套件優先**

同系列資產通常已有共同造型語言、比例、色彩及材質設計。

CNPGP 應優先搜尋以下五種可重用成果，依序由大到小：

| 優先 | 重用單位 | 範例 |
|--------|--------|--------|
| 1 | 完整場景 | 沙漠營地、地城、村落 |
| 2 | 完整美術套件 | Fantasy Environment Kit |
| 3 | 資產家族 | 遺跡石材系列、角色系列 |
| 4 | 個別 Game-ready 資產 | 石柱、寶箱、機械 |
| 5 | 原始模型及紋理 | 尚需進一步處理的素材 |

這個策略能同時降低搜尋次數、整合工作量及美術風格不一致的風險。

---

# 十一、AI 美術改造的最短技術路線

找到成熟素材後，不應無條件重新建模。

## 11.1 八種高價值改造方法

[![Colorize (Texture Color Palette Modifier) | Painting | Unity Assets - Codeintra](https://images.openai.com/static-rsc-4/X5exK_vPij-h1ZUk14Iat13ObCxCxlxIm6fDHh3o10j6I6WTvbrITsMGz7whrXizab7hf61gqBXrjkVi3ijCxcz7uGCkyAnLu6bxjBlfN_ZHwxurXh7pIAKJVhVJ9Phadd-gR2gxSw9CTwSsD5I2Qqw5WODb1pgq4UAyi4rf8uOahmm7rvImnM1lFfE1Ek8N?purpose=fullsize)](https://codeintra.com/free/colorize-texture-color-palette-modifier-painting-unity-assets)

**01｜Recolor**

保留模型、UV、骨架，只修改色票或共用 Atlas。適合最快建立同系列變體。

---

[![31 睡睡-魔灯游戏场景官网](https://images.openai.com/static-rsc-4/NG5YyR_AHOHpJwxxP2kGwvayd0bWWGzebA8y9SwobVkapaab8g2TUQDc3c6ipyFDDleXs2W259qSkcdNXTIEO5Ij8LV_fcFhnNVwphCi3S52EqPq9zeYvqcrOGVsqjmI5Cg2QPjrsNPTqhlZKEbQif24xtU2OxasnBSvyDU15W_g5WvIVdcCJInjy8_P378G?purpose=fullsize)](https://www.modenggame.com/index.php?id=468)

**02｜Retexture**

保留成熟拓撲，替換具象紋理及材質，避免重新生成模型。

---

[![3D Mech Parts - Kitbash In Blender - TurboSquid 1973639](https://images.openai.com/static-rsc-4/Zy4UWS0TJAMw4XJiLdBI6MgrGTvW6nrTz5GNDGDtM95anzCET4rjDBqs1iDie0olx05y2LRbSAoHOI5REy-usvvaxuAcEp9ncPAobSPy5DLE5eg4pqOpxUPgk7jP5POEYpB2R6PrkAzteau_T5PqnUXwnCD6jktL8uuwyPXMe5U_cyL5CFAayxqBPb1yXSkM?purpose=fullsize)](https://www.turbosquid.com/3d-models/3d-mech-parts-kitbash-in-blender-1973639)

**03｜Kitbashing**

使用成熟機械、建築及道具模組組合新的原創物件。

---

[![FREE Starter Pack - Sidekick Modular Characters by Synty | 3D 角色 | Unity 中国资源商店](https://images.openai.com/static-rsc-4/DuwZuszZmKzvotndKCGjdwYuEAHRlWwQSPjPrkkjoX-MonAzSfqmxtzap2oCRD4dmG-pAWagYKaoG8LaWD_m8_ZeTz9g_MqPunODCFI8aAR172qTpqiBQWjR8LZRiImfa1p_WPc-oAOlFoOPkGi6E08un5rHhoRdI8NgncbsLW6UMH_e-LC0kS0x_1Y0YUl9?purpose=fullsize)](https://assetstore.u3d.cn/packages/3d/characters/assetstore-package-20000968)

**04｜Modular Customization**

重用角色身體、骨架及動畫，替換服裝、頭部、工具及裝飾。

---

[![Painterly Mountain Village Animation In Blender](https://images.openai.com/static-rsc-4/pDkKGxpiAYeGwDSI2GanYrAkTLmli-EmTQQ7MDoU1Gr1Q4TQQg7gVPVqdx3ngfsYIY7-gYp4CDe-JLlq4_JGAFn_2s3pf0oq2XCiBJutEDIppmxhe8VSwOtBQbFQniDUWwJ-_mOBfZl5QRytYgd7FAwWq40GWxGT8E8v13dslAMaxpopYmC63ppQCaOU3u1k?purpose=fullsize)](https://80.lv/articles/creating-beautiful-stylized-mountain-town-using-projection-mapping-in-blender)

**05｜Projection／Decal**

在現成幾何上增加手繪細節、環境敘事、圖案及磨損。

---

[![Bringing Mixamo Animations to Life in Godot: Our Manual Import Workflow | 9to5-Grind](https://images.openai.com/static-rsc-4/Mj-Uw1uzi4pt0c-1ItOGoH9yygxY0yM1GR_FHnoIKoNY2d-5BSlPxXda1Oh6pYU3u5DPA5OTEbC9TwJtDiKXmsVRzRJ1sGBdzUA9lMQ3rd6dDl9geBDUZbfecu6XudwkzlGmO-MyA899qt-E9nOJxP1dRnu5lIURs82Afp4uEeUB9QbzkRGHSSAzqDf5hNyH?purpose=fullsize)](https://9to5grind.dev/posts/bringing-mixamo-animations-to-life-in-godot/)

**06｜Animation Retarget**

重用成熟骨架動畫，將動作轉移至不同角色。

---

[![Cel shading (toon shading) | Startfire](https://images.openai.com/static-rsc-4/Obqe1pFewXUkJX1a---LW5GvL9WUWEu5lDp1mSDg2QZ_miBGKrUvkJDuqlCaDZpCQ2lcyZGVIyLtqymAianIgYFWW1RYpXLux9sm1gBHgK5AQYMSvyNIKotY--9ksxUCGH47ohy-mf8jwiiDaW1ppYwItbIgpPi64rZQC0SPQseolnwfG2FN84gOSxoWx0oF?purpose=fullsize)](https://www.startfire.org/animation-style/3d-animation/cel-shading-toon-shading)

**07｜Material／Shader Adaptation**

使用現成 Toon、Painterly、Outline Shader 統一視覺表現，但不破壞原始物件語義。

---

[![Stylized graphics - lessons learned from Sea of Thieves and Fortnite](https://images.openai.com/static-rsc-4/kWCHY472mKTX2T43oC_yfPkO9sOt2UIjPMrUOf1EUf7yM-i2LaP3LPgbSPR82Gk86spndZGRL-23uIkSHaEFB3GiRjBeTAkNmXAa_aqgJJ5MtxFulI9pCobcR61iGc1dyNHaw94ogFyuogzuJut1S3hR0Hdko7xkE8_WctorUXk_EubTgSuAljfsjh5O_tOK?purpose=fullsize)](https://blog.habrador.com/2018/08/stylized-graphics-fortnite-sea-of-thieves.html)

**08｜Scene Relighting**

重用成熟場景配置，調整環境光、陰影、色彩及攝影機。

上述八種方法大多可以直接使用 Blender、Godot 或既有生成式美術工具完成。

不需要新增八套獨立 CNPGP Runtime。

---

# 十二、不同資產的最高效率生產方式

以下是建議納入 SBB 的美術路線決策表。

| 資產類型 | 第一優先 | 第二優先 | 最後手段 |
|--------|--------|--------|--------|
| 主角 | 成熟角色＋服裝改造 | AI 生成獨特外觀 | 全新建模 |
| NPC | 同系列角色套件 | 模組化變體 | 全新生成 |
| 敵人 | 已 Rig 的怪物套件 | 外觀改造 | Image-to-3D |
| Boss | 成熟模型＋Kitbash | Image-to-3D | 全新客製 |
| 建築 | 完整建築 Kit | 模組組合 | 程序化建模 |
| 遺跡 | 手繪遺跡 Kit | Retexture | 全新生成 |
| 地形 | 現成地形場景 | 地形工具＋紋理庫 | 自建演算法 |
| 植被 | 成熟植被套件 | 色彩及尺寸變體 | 生成模型 |
| 武器 | 成熟道具包 | Kitbash | Image-to-3D |
| 機械 | 現成機械模組 | Kitbash＋Retexture | 全新建模 |
| 載具 | 現成載具 | 模組改造 | Image-to-3D |
| 地面材質 | 紋理庫 | 生成式紋理 | 自建材質算法 |
| 資源圖示 | 成熟圖示庫 | AI Image Editing | 全新生成 |
| UI | 完整 UI Kit | Theme 改造 | 全新設計 |
| 2D 角色 | Sprite Kit | Spiffy 生成 | 自建 Sprite Pipeline |
| 骨架 | 現成標準骨架 | Auto Rig | 自建 Rig 系統 |
| 動畫 | 動畫庫 | Retarget／AI Motion | 手動重做 |
| VFX | 成熟 VFX／Shader | 修改參數 | 全新實作 |
| 場景配置 | Demo Scene | Layout Template | 全新配置 |
| 宣傳美術 | 實際遊戲渲染 | AI 編輯 | 全新插畫 |

這張表應成為 AI Agent 的預設路線，而不是絕對限制。核心美術差異化資產可以直接進入客製生產，不必浪費時間搜尋明知不存在的完整替代品。

---

# 十三、免費開源與付費成熟方案的效率比較

主人本輪要求的是最快完成時間，而不是單純最低金錢成本。

因此，不能只研究免費模型，也應將成熟商業服務納入比較，但不能未經批准就產生費用。

| 方案 | 首次環境建置 | 本地 GPU 負擔 | 自動化潛力 | 建議 |
|--------|--------|--------|--------|--------|
| 免費 Game-ready Kit | 低 | 低 | 高 | 首選 |
| 付費完整美術 Kit | 低 | 低 | 高 | 有預算時優先比較 |
| Spiffy Asset Studio | 中至高 | 依模型而定 | 高 | 2D 缺口 |
| Effigy | 中至高 | 較高 | 高 | 3D 缺口 |
| AssetFurnace | 中至高 | 依後端而定 | 待資格化 | 替代方案 |
| ComfyUI 個別 Workflow | 中至高 | 依模型而定 | 高 | 特定需求 |
| Meshy API | 低 | 低 | 高 | 授權付費候選 |
| Tripo API | 低 | 低 | 高 | 授權付費候選 |
| 自行訓練模型 | 極高 | 極高 | 長期才有價值 | 不採用 |

2026 年 11 月 30 日 Meshy 發布的 Godot 技術指南，已將生成、紋理、面數控制、GLB 匯入及碰撞配置整理成可直接套用的工作流。\[[AI Asset Pipeline for Godot Games: 5-Stage Workflow](https://www.meshy.ai/blog/ai-asset-pipeline-godot?utm_source=chatgpt.com)\]

但它屬於服務供應商的技術資料，不應據此直接判定 Meshy 優於 Tripo 或本地開源模型。

### 建議提供三種生產 Profile

| Profile | 主要工具 | 適合目標 |
|--------|--------|--------|
| Reuse Local | 素材庫＋Blender＋Godot | 最少安裝、低 GPU 負擔 |
| Open AI Art | 上述＋Spiffy／Effigy／ComfyUI | 本地生成、可控制成本 |
| Accelerated Art | 上述＋核准的商業素材及生成 API | 優先縮短完成時間 |

這三種是現有 CNPGP Production Profile 的候選配置，不是三套新框架。

---

# 十四、CNPGP 美術資產庫應如何實作才不會再次造輪子？

CNPGP 不應自行建立一個大型線上素材交易平台，也不應一開始就建立複雜的向量資料庫。

現有 AAF-CN、Asset Registry、CKRS、AIKD 已經可以承擔相當多責任。

## 14.1 最小必要資產索引

建議只在現有 AssetSpec 或 Registry 中擴充必要欄位：

| 欄位 | 用途 |
|--------|--------|
| asset\_id | 資產身份 |
| asset\_family | 所屬素材套件 |
| source\_url | 原始來源 |
| license | 使用權 |
| approval\_ref | 授權准入 |
| sha256 | 版本及完整性 |
| preview | 視覺預覽 |
| semantic\_tags | 物件語義 |
| style\_tags | 美術風格 |
| format | GLB、PNG、FBX 等 |
| rig\_profile | 骨架相容性 |
| adaptation\_recipe | 改造配方 |
| quality\_receipt | AD-VQA 驗收 |
| project\_usage | 已使用專案 |

這些資料足以支援首批遊戲的素材搜尋及重用。

## 14.2 大規模素材檢索的成熟方案

近期 Tripo × Zilliz 的技術教學展示了文字搜尋、圖片搜尋及混合語義搜尋的 3D 素材庫實作。\[[Build a Searchable AI 3D Asset Library with Tripo and Zilliz](https://www.tripo3d.ai/blog/tripo-zilliz-3d-asset-library?utm_source=chatgpt.com)\]

這項能力很適合 CNPGP 長期累積大量資產後使用。

例如 AI 收到一張古代沙漠機械概念圖，可以先搜尋既有素材庫中視覺最相近的物件，再決定是否改造。

但首版不需要導入 Zilliz Cloud 或另外建造完整 RAG 平台。

| 素材規模 | 建議檢索方法 |
|--------|--------|
| 少量素材 | 現有 Registry＋標籤 |
| 多個完整套件 | SQLite／既有索引 |
| 大量跨專案資產 | CKRS／AIKD 檢索能力 |
| 大規模視覺搜尋 | 成熟多模態 Embedding＋向量索引 |

應根據實際檢索成本與資產規模觸發升級，而不是提前建造全部基礎設施。

---

# 十五、完整 AI 美術 Reuse-First 決策閉環

建議在現有 SBB 中加入美術領域決策 Profile。

**Visual Target Contract**

先確定目標美術、物件語義及品質底線

**Game Observatory × AD-VQA**

實際畫面驗收、修補、資產准入及知識沉澱

這個流程不是要求每個資產都完整搜尋七個層級。

應採用 JIT 決策：有合適的成熟套件就直接進入整合；已存在可信資產就停止搜尋；真正具有差異化價值的 Hero Asset 才進入客製路線。

---

# 十六、如何避免 Search Before Build 反而浪費大量時間？

過度研究也是重複造輪子的另一種形式。

例如 AI 為了一個背景木箱，搜尋 30 個網站、比較 20 個模型、產出 5 份研究報告，可能比直接使用成熟素材更浪費時間。

因此應依資產價值及風險設定不同研究深度。

| 資產類型 | 建議研究方式 |
|--------|--------|
| 通用背景道具 | 既有素材庫快速檢索 |
| 普通消耗品 | 同系列素材直接取得 |
| 常見角色動畫 | 既有動畫庫搜尋 |
| 主要場景套件 | 多候選比較 |
| 主角及 Boss | 目標導向深度研究 |
| 全新生成工具 | CKRS＋SBB 完整資格化 |
| 授權不清楚資產 | 停止使用或替換 |

建議首次工程試行採用以下搜尋預算，之後依實際成本校準。

| 工作 | 建議初始時間預算 |
|--------|--------|
| 已有素材搜尋 | 1-3 分鐘 |
| 普通資產外部搜尋 | 5-10 分鐘 |
| 完整美術套件比較 | 20-40 分鐘 |
| 核心 Hero Asset 選型 | 30-60 分鐘 |
| 新工具資格化 | 獨立工作包 |

以上是規劃用時間盒，不是已實測的完成速度，也不是品質不足時必須強行結束的硬限制。

---

# 十七、Windforge Expedition 最快美術修復方案

本輪不建議先建置完整 AI 美術工廠，再回頭修復 Windforge。

**應先用成熟素材直接替換最嚴重的視覺缺陷，證明 Reuse-First 生產方法有效，再按真正缺口導入生成工具。**

## 17.1 具體美術替換計畫

| v0.2.1 現有問題 | 最短修復路線 |
|--------|--------|
| 三角形山體 | 現成沙漠地形及岩石套件 |
| 粗糙圓柱石柱 | Hand Painted Ruins &amp; Stone |
| 不明幾何道具 | 同系列具象道具包 |
| 大面積空白地面 | 成熟地面紋理、岩石、植被 |
| 工坊缺乏機械身份 | 現成機械及營地素材 Kitbash |
| 主角辨識不足 | 已 Rig 角色＋機械技師外觀 |
| 敵人輪廓不足 | 成熟怪物套件 |
| 動畫不足 | Quaternius Animation Library |
| HUD 大面積遮蔽 | 成熟 UI Kit＋Godot Theme |
| 資源物件難辨識 | 現成 Scrap、Gear、Crystal 模型 |
| Shader 條紋過度 | 保留原始具象紋理，替換全域色帶 |
| 場景構圖不足 | 參考現成完整 Demo Scene |

## 17.2 第一批候選素材組合

[![Free Low Poly - Raft on the desert | Fab](https://images.openai.com/static-rsc-4/71Eo3KJzeyePK_W3hNQfUXyEtyAWm-CzYYZ4z-zvxC3pUYYhe3_R7HI6Yt_Oiw_3it4rYeWf97LJFTdqefzWusSSbLx6s2Nkyed4wwhWlO43AE1oFlYhKQSEugO_MeVP_paEX6hR5Ig3K_zLe9wqczxxpj78fPth9BeOiRTR3kCEtswvktSiABE0N9Aq2laN?purpose=fullsize)](https://www.fab.com/listings/725e2f8e-18dc-432d-b427-86431d1fa9f2?lang=ru)

**主要環境基礎**

Raft on the Desert：地形、岩石、營地、植被及場景配置。

---

[![Desert_{X}_Ruins-I - Download Free 3D model by -X-ScornGames (@XX-XX) \[0971ab1\] - Sketchfab](https://images.openai.com/static-rsc-4/5qMynFFPxYaXpsdtamy3dLMBALCUsE6NK4LpyLNt9sVOA1kGc0VoTK8ObyAMa_NVqYbwwxG5h7PxHJTDn_Ilk7KIXGB3M0PGAmvZW7WFNv9fgIf6ntl0J3Tp-5IVU5fjtmwy3oe2faReu9fENWqfb5HXLnJcUKohS55-dVdIf64VaIw8dNYWKhEO2CwduCYr?purpose=fullsize)](https://sketchfab.com/3d-models/desert-x-ruins-i-0971ab129455431998736d972cfae0f2)

**遺跡藝術資產**

Hand Painted Ruins &amp; Stone：石柱、拱門、祭壇及建築。

---

[![Universal Base Characters by Quaternius](https://images.openai.com/static-rsc-4/OZkxGKswzHwcMq7W5_T9U9mbLBwiSMn6z6wQsXu9KwWOlPuMtdW0FJY4T3qMq66NiLgkjNBMjBPWGk_1XvxVPGeWN8y-ZJ8FuT8QgEVypR7GmZg-Hgdp0rVnXbGjkznYRfjIICZC9YPeVz4nUIiwYCdp4oJpNhJp7PPm4gJ2ngrwlpuzT4Px0bXY5rf_FjqU?purpose=fullsize)](https://quaternius.itch.io/universal-base-characters)

**角色及骨架**

Universal Base Characters：重用骨架及角色基礎，修改服裝與身份。

---

[![Universal Animation Library 2 by Quaternius](https://images.openai.com/static-rsc-4/TVJ2hyPDhwwDnlZNFNh1VLswvidVLPJBkuAr58AWuOG_rsD0_L9VTRCeruUUy20-VSfcMu8cu-dwQs4AXGb5mBKB6MBtwl3dCuyEAMPxXzxCUYY2JcCygrKFCYWk_H1OCvJCL_eExV0cxG3bMLtpEYDgcIfHf_HU_601oo2G8zgrBALLNsXTE9v40fqVfNHD?purpose=fullsize)](https://quaternius.itch.io/universal-animation-library-2)

**動作資產**

Universal Animation Library 2：重用成熟移動、戰鬥及其他角色動畫。

---

[![Kenney: "UI Pack has been remade! Includes many elements i…" - Gamedev Mastodon](https://images.openai.com/static-rsc-4/gkxsmwjiO40tEj2Q78bYzh0FizQ0UTNWP-GIntidrwjJWszOx6hoW70LGqOwc5iGfRIjvBvvelW7BBRf16clA9vgz4K6StrW6AJR87ZLVzi05CHTIDPpbFh5O8FhhnrQU5H-TEa9wNDbh_goMiOC5dHa6mfuYk7yqWtsCBLtGyITn9viVg9UmPnV6Drw93uf?purpose=fullsize)](https://mastodon.gamedev.place/%40kenney/112604228055851654)

**UI 基礎**

Kenney UI Assets：直接使用成熟介面元件，再進行風格改造。

這些是優先候選，不是已完成相容性測試的最終素材組合。

尤其角色、遺跡及場景套件之間，仍應先比較風格一致性。不能為了追求最快速度而形成明顯的 Asset Flip 拼貼感。

---

# 十八、重新規劃 DuneCrawl＋Hades 雙核心美術

[![Check Out How Hand-Painted Environments Were Created for DuneCrawl](https://images.openai.com/static-rsc-4/1EJEY9yEgzBNHG0jLZZF3Xcvcf6myBLy9jk7t2qUpSR4XdBYGyhlu1O1Ooa53eGJxIPKRu5ijP9_LYMhyiC-0NiphfELylR1f6e0p9wqlh6ScVnlx5O_jNzI5PUw5Y80x98SWJNQy75sXTLypYIIHI4V9y1Ldvtxs_7ttpQ1eb8_qoud3XoNk3bL3IiWgm0c?purpose=fullsize)](https://80.lv/articles/check-out-how-hand-painted-environments-were-created-in-this-unity-game)

**Painted Frontier**

DuneCrawl 類型的插畫式場景、手繪材質及固定視角。

[!['Hades 2' Proves Lightning Can Strike Twice | WIRED](https://images.openai.com/static-rsc-4/sPPUXTCsa5s5Pgmm4DKKMk36qWb5L0H1SoX6xAU0iwxBH7I5k2lNIO70l2Ap4OnUU_-eLT9fkidKaE6Aazhl-TWI2T_7BXjpdnTW7T_tBP0bkpLrZf6g8lnBILU9oh2qItRcJ54vBsGZ3W5z-6swq_Or160IIlx-0Vg9eaibGJJSW0v8CoHg1yEshEW0zDpE?purpose=fullsize)](https://www.wired.com/story/hades-ii-first-impressions/)

**Inked Myth**

Hades 類型的高對比、角色輪廓、戰鬥光影及插畫式表現。

前回合已經確認，雙核心不能只是使用相同模型，再替換兩個不同顏色的 Shader。

但也不需要為兩種美術風格重新製作全部資產。

## 18.1 最大化共用既有資產

| 資產層 | 是否共用 | 處理方式 |
|--------|--------|--------|
| 基礎 Mesh | 優先共用 | 成熟 Game-ready 模型 |
| 骨架 | 優先共用 | 標準 Rig |
| 動畫 | 優先共用 | Retarget |
| 碰撞 | 共用 | 保持玩法 |
| UV | 優先共用 | 保留拓撲 |
| 紋理 | 分別適配 | 手繪／高對比風格 |
| 材質 | 分別適配 | 不同表面表現 |
| 環境光照 | 獨立 | 不同場景氣氛 |
| 場景裝飾 | 部分獨立 | 強化藝術身份 |
| UI | 部分共用 | 不同 Theme |
| VFX | 分別適配 | 玩法可讀性一致 |
| Hero Asset | 按需求 | 保留獨特藝術設計 |

這樣既能維持雙核心美術原意，又能避免兩倍的完整生產成本。

---

# 十九、三種工程方案的效率鑑定

以下是基於現有能力及生產步驟的工程評估，並非實際 Benchmark 分數。

| 比較維度 | A：自行程序化建造 | B：全面 AI 生成 | C：成熟資產＋AI 改造 |
|--------|--------|--------|--------|
| 首次可見成果 | 中 | 中 | 快 |
| 具象物件辨識 | 取決於建模能力 | 不穩定 | 成熟素材較有優勢 |
| 風格一致性 | 可控制但易粗糙 | 需大量約束 | 同系列套件有優勢 |
| 模型拓撲 | 可控制 | 需驗收整理 | Game-ready 優勢 |
| 動畫成本 | 高 | 中至高 | 較低 |
| GPU 要求 | 低 | 高 | 低至中 |
| 工具整合成本 | 高 | 中至高 | 較低 |
| 美術獨特性 | 可高 | 可高 | 需適當改造 |
| 專業品質潛力 | 高但耗時 | 高但不穩定 | 高度取決於素材選擇 |
| 首次 DEMO 適配性 | 低至中 | 中 | **高** |

**本輪推薦 C：成熟資產＋AI 改造＋必要生成的混合式生產。**

A、B 並非淘汰，而是降為按需使用的補充能力。

---

# 二十、可互動的美術生產時間估算

以下計算器用來比較不同資產生產比例對時間的影響。

所有時間都是可調整的假設值，不是本次研究已實測的數據。資產數量代表需要處理的獨立資產或資產工作項目，而非場景中重複放置的物件總數。

## Reuse-First 生產效率模擬

獨立資產數量

**個**

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 20 至 300
>
> **調整幅度：** 10

直接重用比例

**%**

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 0 至 100
>
> **調整幅度：** 5

修改套用比例

**%**

> **滑桿**
>
> 目前的值無法使用。
>
> **最小值：** 0
>
> **調整幅度：** 1

必要生成比例

**%**

● 重用  個 ● 改造  個 ● 生成  個

---

重用／每個分鐘

[無法取得輸入值]

改造／每個分鐘

[無法取得輸入值]

生成／每個分鐘

[無法取得輸入值]

重用路線額外建置小時

[無法取得輸入值]

---

全部重新生成

# 小時

Reuse-First

# 小時

假設串行處理、同等品質驗收，單項時間包含搜尋／生成、必要整合及返工。未計算平行工作、共同遊戲開發成本或硬體費用。

在預設的假設條件下，70% 直接重用、20% 修改套用、10% 必要生成，比全部重新生成具有明顯的時間優勢。

但不應將 70／20／10 寫成 CNPGP 強制 KPI。AI 應依遊戲類型、素材品質及差異化需求自主決定比例。

---

# 二十一、CNPGP × AES 如何實際落地？

本輪研究不建議新增獨立 AI Art Plugin。

AES v0.10.0 已具備 TRC、JIT、RCC、EDL 等能力，CNPGP v0.2.1 也已具有八個領域 Skills 及 AAF-CN。

應直接擴充既有能力。

| 既有能力 | 本輪升級責任 |
|--------|--------|
| OIRP | 保存直接／修改套用優先的原意 |
| CKRS | 搜尋成熟素材、工作流及技術 |
| SBB | Asset Kit-first 選型 |
| AMBP | 美術目標、准入及驗收義務 |
| TRC | 外部工具真實安裝及消費 |
| JIT | 按資產需求調用工具 |
| AAF-CN | 素材取得、改造、來源及授權 |
| Game Runtime | 現成資產與場景整合 |
| AD-VQA | 真實美術品質驗收 |
| PDQS | 最終專業 DEMO 品質 |
| AIKD | 已驗收素材及工作流重用 |
| EDL | 本次真實美術失敗修補 |
| LOOP B | 共用能力改善 |
| LOOP A | 使用改善後能力完成遊戲 |

## 21.1 八個現有 CNPGP Skills 的最小修改

| Skill | 建議新增或修正內容 |
|--------|--------|
| `cnpgp` | Reuse-First 美術生產預設 |
| `cnpgp-game-design` | 以現有美術能力輔助設計，不降低原意 |
| `cnpgp-ambp-domain` | 資產重用、改造、授權及品質契約 |
| `cnpgp-procedural-assets` | 完整素材套件、Kitbash、Retexture、Provider 路由 |
| `cnpgp-game-runtime` | Game-ready Scene／GLB／Sprite 整合 |
| `cnpgp-experience` | 風格統一、Dream Loop、現成 UI |
| `cnpgp-observatory-qa` | 修補美術 Oracle 語義錯配 |
| `cnpgp-evolution` | 資產庫、成功配方及自然 DOGFOOD |

不需要改變 AES 的控制面責任，也不需要重新開發 CKRS、SBB、素材生成模型或完整資產管理平台。

---

# 二十二、建議的最終工具鏈

**AES × PA-ASES × CKRS**

唯一工程控制面、研究、選型及工具准入

**CNPGP SBB - Reuse-First Art Profile**

完整套件優先、既有資產優先、必要生成

**成熟素材庫**

Quaternius、Kenney、KayKit、itch.io

**完整美術套件**

場景、角色、動畫、UI

**2D 美術工廠**

Spiffy Asset Studio

**3D 美術工廠**

Effigy 或 AssetFurnace

[![Streaming Dedicated Server, Streaming VPS, Video Streaming Hosting](https://images.openai.com/static-rsc-4/QKvW85PiFdAdkGtTdQfL6zrwQCvV8Y6kD3QHnopdJmAan3W58Z6ITHDbKn4vt9Q7Ogn2MkrHoDt-drB0O-gTz78xXLZU2IK-VoLaYRuLFubv1ZW1a45WecqgIm8Co9L8L6MzSN4uYw9LdtMWweV3uF6g43gLuMgEWY9-3_t85HnvohQCI_r_MZTfYrHJUjQX?purpose=fullsize)](https://www.databasemart.com/streaming)

**Blender**

最小必要改造

[![ComfyUI Icon & Logo (selfh.st) | Dashboard Icons & Logos](https://images.openai.com/static-rsc-4/HJ2oENh8xxhSu-BufUAAntBXvCA1v64KJi00lNV8789XbWIQB82ndV9ySfm7oBja6JfRafM-56c-UlBEH7v7ti0CqwrX6M3dsS5hKlXaTRwRxozYBfUkKeq0HaArnKHAGnv7YEti9s3kKvz9xuSaSHNfKRkvtQ-FNLmOPSP5FNYsyUU8IoR069Lnnazp38c-?purpose=fullsize)](https://dashboardicons.com/icons/external/comfyui)

**ComfyUI**

現成生成 Workflow

**AAF-CN × Godot Runtime**

資產准入、場景整合及真正遊戲畫面

**Dream Loop × AD-VQA × PDQS**

品質比較、修補、驗收及資產重用

**LOOP A × LOOP B × AIKD**

---

# 二十三、完整工具選型優先級總表

P0 代表優先採用或優先資格化，不代表已安裝完成。

| ID | 工具／方案 | 類型 | 優先級 |
|--------|--------|--------|--------|
| A01 | Quaternius | 3D 素材及動畫 | P0 |
| A02 | Kenney | UI、2D、3D、音效 | P0 |
| A03 | KayKit | 同系列美術套件 | P0 |
| A04 | Godot Asset Store／Library | 完整場景及 Addon | P0 |
| A05 | itch.io Game Assets | 專業風格素材 | P0 |
| A06 | Hand Painted Ruins &amp; Stone | Windforge 候選 | P0 |
| A07 | Raft on the Desert | Windforge 候選 | P0 |
| A08 | Poly Haven | 材質、HDRI | P0 |
| A09 | ambientCG | 紋理及材質 | P0 |
| A10 | Game-icons.net | 遊戲圖示 | P0 |
| A11 | Godot Shaders | 既有 Shader | P0 |
| A12 | Blender | 美術改造 | P0 |
| A13 | Godot | Runtime 整合 | P0 |
| A14 | Dream Loop | 視覺品質迭代 | P0 |
| A15 | Godogen | 專業 Skills | P0 |
| A16 | Spiffy Asset Studio | 完整 2D 美術工廠 | P0 資格化 |
| A17 | Effigy | 完整 3D 美術工廠 | P1 資格化 |
| A18 | AssetFurnace | 3D 工廠替代方案 | P1 |
| A19 | ComfyUI | 現成 Workflow 執行 | P1 |
| A20 | Poly Pizza | 個別素材檢索 | P1 |
| A21 | Material Maker | 程序化材質 | P1 |
| A22 | ProtonScatter | 場景物件配置 | P1 |
| A23 | LDtk／Tiled | 2D 地圖 | P1 |
| A24 | Pixelorama | Sprite 編輯 | P1 |
| A25 | Mixamo | 骨架及動畫 | P1 |
| A26 | TRELLIS.2 | 3D 生成後端 | P1／JIT |
| A27 | Pixal3D | 3D 生成後端 | P1／JIT |
| A28 | Qwen-Image-Edit | 圖像改造 | P1／JIT |
| A29 | Z-Image-Turbo | 概念美術 | P1／JIT |
| A30 | UniRig | 自動骨架 | P1／JIT |
| A31 | BiRefNet | 去背 | P1／JIT |
| A32 | Meshy | 商業生成服務 | P1／授權 |
| A33 | Tripo | 商業生成服務 | P1／授權 |
| A34 | Synty Studios | 商業完整素材包 | P1／授權 |
| A35 | Terrain3D | 大型地形 | P2／JIT |
| A36 | MeshAxiom | 近期研究模型及素材庫 | P2 |
| A37 | SceneAgent | 場景經驗重用 | P2 |
| A38 | 多模態資產向量檢索 | 大規模素材庫 | P2 |
| A39 | 自行訓練 LoRA | 特殊風格缺口 | P3／例外 |
| A40 | 自行訓練大型美術模型 | 模型研發 | 不採用 |

這 40 項是候選能力清單，不是要求安裝 40 套工具。

例如 Effigy 已包含部分 3D 生成、Rigging 及資產處理能力，CNPGP 就不應再將其所有內部依賴分別建造一套平行工作流。

---

# 二十四、最短工程落地計畫

建議將前回合較長的美術升級工程，重新排序為六個階段。

01

**修正品質驗收與資產政策**

修補 HG08、Q06、Visual Semantics，建立 CN-0／CN-1 條件式准入提案，保存 v0.2.1 負向案例。

---

02

**直接取得成熟美術套件**

選擇主要環境 Kit、角色 Kit、動畫庫及 UI Kit。優先測試附有完整 Godot Demo Scene 的素材。

---

03

**完成第一個真實 Art Vertical Slice**

直接使用現成素材整合代表性場景，透過 Dream Loop 比較真實遊戲畫面。

---

04

**只針對缺口導入 AI 美術工廠**

需要 2D 就資格化 Spiffy；需要特殊 3D 資產才資格化 Effigy 或 AssetFurnace。

---

05

**擴展至完整 Windforge DEMO**

重用已通過驗收的資產家族及改造配方，完成雙美術 Profile 與完整遊戲場景。

---

06

**自然 DOGFOOD 與通用能力升格**

完成 AD-VQA、PDQS、功能回歸及 LOOP B 證據，再以新遊戲 Holdout 驗證可重用性。

最重要的調整是將「直接完成第一個具備成熟美術的真實場景」提前，而不是將所有外部生成工具安裝及整合完畢後，才開始製作遊戲。

---

# 二十五、CKRS 研究覆蓋與證據限制

本輪已完成指定 CKRS Skills 讀取、公開網路重新搜尋、CNPGP／AES GitHub 現行資料取得、十份專案 Markdown 主題檢索，以及前回合 RCA 與實際截圖的交叉比對。

| 研究來源 | 本次狀態 |
|--------|--------|
| CKRS Research | 已讀取及採用 |
| CKRS Technical Investigation | 已讀取及採用 |
| CKRS Knowledge Search | 已讀取及採用 |
| GitHub 開源專案 | 已取得多項候選 |
| arXiv 專業研究 | 已取得近期研究 |
| 技術社群論壇 | 已取得近期實務討論 |
| 網站及部落格 | 已取得 |
| 技術教學 | 已取得 |
| 影片 | 已搜尋，主要相關結果早於指定日期 |
| CNPGP Repo | 已重新核查 |
| AES Repo | 已重新核查 |
| 專案附件 | 十份 Markdown 已進行主題檢索 |
| Windforge 實際畫面 | 已納入前回合 RCA |

仍有以下限制需要揭露：

- 本環境未找到可執行的 CKRS CLI，未完成正式 JIT DAG、Evidence Verify、Report Audit 及 Manifest Verify，因此正式 CKRS 狀態仍為 `LIMITED`。
- 十份專案附件均有進行相關主題檢索，但不是逐行完整重新審計。
- 已找到近期研究、開源方案、技術教學及具有社群關注度的案例，但未取得全部工具最近 60 天的 Stars 增量及 Issue／PR 活動，不能宣稱已完成嚴格熱度排名。
- Effigy 等部分工具的完整版本歷史、實際硬體相容性及所有依賴授權尚未完成資格化。
- 本次沒有實際下載素材、安裝工具、執行生成模型、修改儲存庫或重新製作 Windforge。
- CN-0／CN-1 政策變更、工具優先級、時間盒及 Production Profile 均為本次研究建議，不是已批准的正式工程契約。

---

# 二十六、最終鑑定與裁決

| 方案 | 最終裁決 |
|--------|--------|
| 全部美術自行程序化建造 | 不再作為預設 |
| 全部美術使用 AI 從零生成 | 不作為預設 |
| 自行訓練美術模型 | 不採用 |
| 成熟完整 Game-ready 素材套件 | **第一優先** |
| 修改、組合、重新貼圖 | **第二優先** |
| 現成 AI 美術工廠 | **第三優先** |
| 已訓練模型及現成 Workflow | 按缺口使用 |
| 客製 Hero Asset | 按差異化需求使用 |
| Dream Loop | 保留並重用 |
| AD-VQA／PDQS Oracle | 必須修補 |
| AES 控制面 | 保留及最大化重用 |
| 新增獨立美術框架 | 不採用 |

## 最終核心方案：Reuse-First AI Art Production

CNPGP 最值得採用的美術生產方式，應由以下六項能力組成：

本輪研究最重要的結論是：CNPGP 不需要先具備從零製作所有遊戲美術的能力，才有資格成為自主遊戲生產框架。

它真正需要的是自主尋找、鑑定、取得、改造、組合、生成及驗收成熟美術成果的能力。

**將人類美術師、開源社群、現成素材庫、已訓練模型及成熟工具多年累積的成果，直接轉化為 CNPGP 可自主消費的生產能力，才是最快提高遊戲美術品質、縮短完成時間及降低工程成本的路線。**

## Prompt:
2026/12/22 下午6:28:45

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
為何不直接讓CODEX接管瀏覽器，並開啟獨立分頁，直接使用網頁GPT產出美術圖片的相關示意素材和資產，然後再讓CNPGP & AES去照著高品質的美術示意圖，進行相關美術素材的產出?
"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/22 下午6:28:59 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨3⁩ 個網站⁩**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨4⁩ 個網站⁩**
>
> 
>
> **整理 CNPGP 專案說明文件內容**
>
> 
>
> **檢視 Godot 混合式 3D 設定**
>
> 
>
> **整理 CNPGP、Godot 與 AES 專案文件設定**
>
> 
>
> **搜尋相關檔案與關鍵字**
>
> 
>
> **搜尋相關檔案與關鍵字**
>
>
> **已執行工作**
>
> 
>
> 處理時間為 46s

# CNPGP × AES × Codex × ChatGPT：瀏覽器原生 AI 美術生產方案研究報告

## 一、核心裁決

**主人的構想值得優先納入 CNPGP 的美術生產方案，而且應排在自行部署大型圖像生成模型、建立完整 ComfyUI 工作流及自行訓練模型之前。**

這個構想的本質，是將 ChatGPT 已經具備的高品質圖像生成能力，直接轉化為 Codex 可以消費的外部美術生產能力，再由 CNPGP 與 AES 負責工程化、資產化、遊戲整合及品質驗收。

它同時符合前回合確立的 Reuse-First、Build-Minimum、Capability-Before-Brand 原則。

更重要的是，ChatGPT 不應只負責產出概念示意圖。對於能夠直接用於遊戲的 2D 美術資產，應優先直接使用或加工其輸出成果，避免 CNPGP 再次從零製作。

但工程上必須區分三件事：Codex 的瀏覽器操作能力、ChatGPT 的圖像生成能力，以及兩者之間是否存在受支援且可持續使用的自動化交付通道。前兩項能力的存在，並不自動證明第三項已經成立。

## 二、官方能力核查：其實存在比「Codex 操作網頁 GPT」更直接的方案

本輪重新研究 OpenAI 官方產品資料後，發現一項足以改變工程選型的重要事實。

**Codex 本身已經具備原生圖像生成能力。**

因此，主人提出的方案不只可以作為美術生產方向，還可以進一步縮短工具調用鏈。

### 2.1 官方技術發展

| 官方資料日期 | 能力 | 對 CNPGP 的價值 |
|--------|--------|--------|
| 2026/04/16 | Codex 原生圖像生成、Computer Use、內建瀏覽器 | 不必自行建立圖像生成介面 |
| 2026/05/07 | Codex for Chrome | 獨立分頁及背景瀏覽器操作 |
| 2026/09/08 | ChatGPT Images 2.5 | ChatGPT 與 Codex 共用新一代圖像生成能力 |
| 現行官方文件 | Chrome、Edge、Brave、Opera、Vivaldi 支援 | 使用已登入的瀏覽器環境 |
| 現行 API 文件 | GPT Image 2.6 Flare／Sunburst | 正式程式化圖像生成及編輯接口 |

來源：[openai.com](https://openai.com/index/codex-for-almost-everything/?utm_source=chatgpt.com)、[openai.com](https://openai.com/index/introducing-chatgpt-images-2-5/?utm_source=chatgpt.com)、[learn.chatgpt.com](https://learn.chatgpt.com/docs/chrome-extension?utm_source=chatgpt.com)、[developers.openai.com](https://developers.openai.com/api/docs/guides/image-generation?utm_source=chatgpt.com)。\[[Codex for (almost) everything](https://openai.com/index/codex-for-almost-everything/?trk=article-ssr-frontend-pulse_little-text-block&utm_source=chatgpt.com); [Introducing ChatGPT Images 2.5](https://openai.com/index/introducing-chatgpt-images-2-5/?utm_source=chatgpt.com); [ChatGPT &amp; Codex changelog](https://learn.chatgpt.com/docs/changelog?date=2026-10-15&utm_source=chatgpt.com); [Browser extension](https://learn.chatgpt.com/docs/chrome-extension?utm_source=chatgpt.com); [Image generation](https://developers.openai.com/api/docs/guides/image-generation?utm_source=chatgpt.com)\]

上述歷史公告早於指定的 11 月 1 日，列入是為了確認能力演進及現行架構，而不是將它們冒充近兩個月的新公告。

### 2.2 三種可用的 GPT 美術生產路線

方案 A：主人提出的瀏覽器路線

Codex

Chrome／Edge

網頁 GPT

美術圖片

---

方案 B：Codex 原生圖像生成

Codex

原生 Image Generation

美術圖片

---

方案 C：正式 Image API

AES × CNPGP

GPT Image API

美術圖片

從減少工具鏈、降低操作成本及避免重複造輪子的角度，**方案 B 應成為首選，方案 C 是正式批次自動化路線，方案 A 則保留網頁互動及人工協作價值。**

---

## 三、2026 年 11 月以後的最新技術：Images 2.6 已經改變美術工具選型

本輪找到最重要的近期官方資料，是 OpenAI 在 **2026 年 11 月 4 日發布的 Images 2.6**。

這項更新直接涵蓋 ChatGPT、Codex 及 API，而不是只有網頁版 ChatGPT 才能使用。

官方宣告生成速度提升

# 50%

Flare API 低品質設定最快案例

# 6 秒

跨平台每週圖片生成量

# 40 億張

正式發布日期

# 2026/11/04

以上為 OpenAI 官方發布數據，不是 CNPGP 的實測 Benchmark。

[openai.com](https://openai.com/index/introducing-images-2-6/?utm_source=chatgpt.com)。\[[Introducing Images 2.6](https://openai.com/index/introducing-images-2-6/?utm_source=chatgpt.com)\]

### 3.1 與 CNPGP 直接相關的新增能力

| Images 2.6 能力 | 遊戲美術用途 | 工程價值 |
|--------|--------|--------|
| 更快生成 | 大量概念及設計變體 | 縮短美術探索 |
| 多輪編輯一致性 | 同角色、同道具、同場景 | 降低風格漂移 |
| 精確局部編輯 | 修正服裝、材質、配色 | 減少完整重做 |
| GIF 動畫 | 角色動作、特效示意 | 動畫設計參考 |
| SVG API 輸出 | UI、向量圖示 | 減少重新描繪 |
| Markup-guided Editing | 指定區域修正 | 精準美術返工 |
| Complexity Control | 控制生成規劃複雜度 | 依任務調整成本 |
| Flare／Sunburst | 快速探索／高品質精修 | 分級美術生產 |

其中 SVG、複雜度控制等屬官方 API 文件明確記載的能力，不應直接假定 Codex 原生工具也開放完全相同的參數。\[[Image generation](https://developers.openai.com/api/docs/guides/image-generation?utm_source=chatgpt.com)\]

### 3.2 最近更新的瀏覽器能力

OpenAI Help Center 在本輪檢索時顯示，內建瀏覽器文件約於 2026 年 12 月 4 日更新。

文件確認：

- Windows、macOS 桌面環境支援內建瀏覽器。
- 可以開啟及操作多個分頁。
- 可以使用已登入的網站環境。
- 支援檔案下載及網站權限控制。
- Chrome Extension 可以使用現有瀏覽器 Profile。

來源：[help.openai.com](https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app?utm_source=chatgpt.com)。\[[Using the built-in browser in the ChatGPT desktop app](https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app?utm_source=chatgpt.com)\]

因此，主人提出的瀏覽器操作構想具有明確的官方技術基礎。但在選擇具體生產路線時，還必須考慮服務條款及原生能力是否已經取代這層間接操作。

---

## 四、為何不直接讓 Codex 接管瀏覽器、使用網頁 GPT？

### 4.1 從技術能力來看

主人的構想在工程邏輯上是合理的。

Codex 可以利用瀏覽器操作能力，在獨立分頁中進行網站互動，而 ChatGPT 本身也具有圖像生成、參考圖片編輯、透明背景生成及圖片儲存能力。

這種跨應用協作方式，原本就是 Computer Use 與 Browser Use 所要解決的問題之一。

但現階段存在更短的原生調用路徑。

| 比較項目 | Codex 操作網頁 GPT | Codex 原生 Image Generation |
|--------|--------|--------|
| 額外開啟瀏覽器 | 需要 | 不需要 |
| 額外登入環境 | 需要管理 | 不需要額外網頁登入 |
| 網頁介面變更影響 | 有 | 較低 |
| 圖片交付 | 經網頁及下載流程 | 原生工具輸出 |
| 任務上下文 | 跨對話傳遞 | 同一工程任務 |
| Prompt 傳遞 | 額外操作 | 直接 |
| 工程協作 | 間接 | 直接 |
| 維護成本 | 較高 | 較低 |
| Native-first 原則 | 次佳 | 最符合 |

### 4.2 從服務條款來看

這是不能忽略的工程邊界。

OpenAI 現行個人服務條款明確限制：

> Automatically or programmatically extract data or Output

也禁止規避使用限制及保護措施。\[[Terms of Use](https://openai.com/policies/terms-of-use/?utm_source=chatgpt.com)\]

官方 Browser Use 支援網站操作及下載，並不等同於授權使用消費者網頁介面建立無人值守的批次圖像生成 API。

因此，應將兩種使用情境分開：

| 使用情境 | 工程裁決 |
|--------|--------|
| 主人使用網頁 GPT 生成圖片，再交付 Codex | 採用 |
| Codex 使用原生圖像生成工具 | 優先採用 |
| 使用正式 Image API 批次生成 | 採用 |
| 使用官方瀏覽器進行授權範圍內的互動協作 | 保留 |
| 自行建立 ChatGPT 網頁批次輸出擷取系統 | 不採用 |
| 利用多分頁或多帳號規避生成額度 | 不採用 |
| 逆向工程 ChatGPT 私有 API | 不採用 |

### 4.3 成本與訂閱額度

網頁 GPT 路線也不能直接被視為免費、無限量的美術生產後端。

最新官方 Images 說明文件指出，圖片生成受到方案額度限制；ChatGPT 與 Codex 共用使用額度的機制也正在向 Plus 推出。\[[Images in ChatGPT](https://help.openai.com/en/articles/11084440-images-in-chatgpt?utm_source=chatgpt.com)\]

因此，開啟獨立分頁本身並不能保證額外的生成額度。

**本輪裁決：採納主人的美術能力重用構想，但將具體實作優先改為 Codex Native Image Generation，而不是建造瀏覽器自動化中介層。**

---

# 五、主人的構想真正解決了什麼問題？

前回合 CNPGP 美術生產最大的缺陷，不只是缺少美術工具，而是缺少明確、具體、可觀測的視覺目標。

例如 AI 接收到以下文字：

「製作 DuneCrawl 類型的手繪沙漠機械遺跡。」

AI 必須自行推導造型、構圖、比例、材質、色彩、攝影機、光照及場景密度。

這些決策全部使用文字傳遞，容易出現語義漂移。

主人的方案則是先讓專業圖像生成模型完成視覺設計，再讓工程 Agent 根據具體圖片進行實作。

原本的生產方式

文字需求

AI 自行推導美術

程式化建模

---

**本輪建議的生產方式**

文字需求

高品質視覺目標

搜尋／改造／生成

實際遊戲

這種方法可以稱為：

**Visual Reference-Driven Game Art Production（視覺參考驅動的遊戲美術生產）。**

這是本報告提出的領域方法名稱，不是要求建立新的框架或宣稱存在同名業界標準。

其核心價值是讓 AI 不再同時承擔全部抽象美術設計與工程實作，而是利用專門的圖像生成模型建立具體視覺目標，再由工程 Agent 負責實現。

---

# 六、不能只生成概念圖：GPT 應同時承擔七種美術生產責任

主人提出「美術圖片的相關示意素材和資產」，這個方向可以進一步擴展。

GPT Images 不應只作為 Concept Artist，也應作為部分正式美術資產的直接供應者。

| ID | GPT 美術責任 | 產出內容 | CNPGP 後續工作 |
|--------|--------|--------|--------|
| V01 | Art Direction | 美術風格板、色彩及材質方向 | 建立美術契約 |
| V02 | Concept Art | 角色、場景、機械、建築概念圖 | 搜尋及改造素材 |
| V03 | Production Reference | 正側背視圖、結構拆解圖 | 3D 建模參考 |
| V04 | Direct Asset | 圖示、肖像、背景、Sprite | 直接匯入或加工 |
| V05 | Texture Production | 手繪材質、表面紋理、Decal | UV／材質整合 |
| V06 | Motion Reference | GIF、動作關鍵姿勢 | 動畫及骨架適配 |
| V07 | Visual Correction | 針對實際遊戲畫面提出修改示意 | 局部修補 |

這七項責任可以全部整合至現有 `cnpgp-procedural-assets`、`cnpgp-experience` 與 `cnpgp-observatory-qa`，不需要新增七個外掛。

---

# 七、專業遊戲美術應採用的圖片生產規格

不能只要求 GPT 生成一張漂亮的遊戲宣傳圖，然後要求 Codex 照著製作。

漂亮的宣傳圖與可施工的美術設計圖，具有不同用途。

CNPGP 應建立以下視覺交付物。

| ID | 視覺交付物 | 用途 |
|--------|--------|--------|
| VR01 | Art Direction Board | 統一整款遊戲美術方向 |
| VR02 | Target Gameplay Screenshot | 定義真正遊戲畫面目標 |
| VR03 | Environment Concept Sheet | 場景、地形、建築 |
| VR04 | Character Turnaround | 角色正面、側面、背面 |
| VR05 | Asset Breakdown Sheet | 將場景拆解成獨立資產 |
| VR06 | Modular Kit Sheet | 可重用建築及道具模組 |
| VR07 | Material &amp; Texture Sheet | 表面材質及紋理 |
| VR08 | Color &amp; Lighting Board | 色票、光照、陰影 |
| VR09 | Animation Key Pose Sheet | 動作及姿態 |
| VR10 | UI Design Board | HUD、選單、圖示 |
| VR11 | VFX Reference Sheet | 技能、受擊、環境特效 |
| VR12 | Visual Correction Sheet | 針對實際畫面進行修正 |

不需要每款遊戲強制生成全部十二類圖片。應由 CNPGP 根據遊戲需求 JIT 選擇。

例如純 2D 卡牌遊戲不需要 3D 角色 Turnaround；固定視角的 2.5D 遊戲也不需要為所有背景物件生成完整多視角參考。

---

# 八、以 DuneCrawl 類型美術為例：最短生產方式

假設以 Windforge Expedition 的沙漠行動工坊為工程案例。

以下為建議的生產任務，不是已經生成或完成的遊戲美術。

## 8.1 第一階段：先建立目標遊戲畫面

Codex 原生調用 GPT Images，根據 GDD 及 Art Direction Contract 生成：

| 圖片 | 內容 |
|--------|--------|
| A | 沙漠行動工坊實際遊戲視角 |
| B | 遺跡探索及戰鬥場景 |
| C | 主角與敵人同畫面比例 |
| D | 完整 HUD 與遊戲資訊配置 |

這些圖片應採用與實際遊戲相同的攝影機方向、可見範圍、角色尺寸及介面配置。

不能使用電影式特寫取代實際遊戲視角。

## 8.2 第二階段：以目標圖反向搜尋成熟資產

CKRS × SBB 根據圖片及物件需求搜尋：

| 目標圖片元素 | 最短生產路線 |
|--------|--------|
| 手繪石柱 | 現成手繪遺跡素材 |
| 沙漠岩石 | 成熟岩石套件 |
| 行動工坊 | 現成機械模組 Kitbash |
| 布料與帳篷 | 成熟營地套件 |
| 沙地紋理 | 現成材質或 GPT 紋理加工 |
| 機械技師 | 已 Rig 角色＋服裝改造 |
| 機械敵人 | 現成機械模型＋局部生成 |
| 資源圖示 | GPT Images 直接生成 |
| HUD 裝飾 | GPT Images＋Godot UI |

這樣就能將前回合的 Asset Kit-first 與本輪的 Visual Reference-first 結合起來。

**圖片決定美術目標，成熟素材庫提供最快實作路徑。**

## 8.3 第三階段：只對真正缺少的資產進行生成

例如行動工坊的核心風力機械具有原創辨識度，現有素材庫沒有完全符合需求的成品。

此時才採用：

GPT 概念圖 → 多視角參考 → 現成 Image-to-3D Provider → Blender 整理 → Godot 匯入。

不需要為每一塊石頭、木箱及背景裝飾重複這個流程。

---

# 九、GPT 生成圖片能否直接作為正式遊戲資產？

答案是：**部分資產可以直接使用，而且這應該成為 CNPGP 的優先策略。**

| 資產類型 | 直接使用 GPT 圖片 | 必要工程加工 |
|--------|--------|--------|
| 角色肖像 | 高度適合 | 裁切、尺寸 |
| 技能圖示 | 高度適合 | 透明背景、統一尺寸 |
| 道具圖示 | 高度適合 | Atlas |
| 卡牌插畫 | 高度適合 | 排版及文字分離 |
| 遊戲背景 | 高度適合 | 分層及尺寸 |
| 2D 裝飾 | 高度適合 | 去背 |
| UI 裝飾 | 適合 | NinePatch／Theme |
| Decal | 適合 | Alpha、投影 |
| Billboard | 適合 | 透明背景、方向 |
| 2D Sprite | 適合 | 對齊、碰撞及動畫 |
| Tileset | 有條件適用 | 接縫、網格及重複驗收 |
| Sprite Animation | 有條件適用 | 逐幀一致性、時間軸 |
| 手繪 Albedo | 適合 | UV、接縫及光影分離 |
| PBR 材質 | 部分適用 | Normal、Roughness 等 |
| 3D Mesh | 不直接適用 | Image-to-3D／既有模型 |
| 骨架及蒙皮 | 不直接適用 | Rigging |
| 3D 角色動畫 | 不直接適用 | Retarget／Motion Pipeline |
| 遊戲碰撞及物理 | 不適用 | Godot Runtime |

最重要的原則是：**已經是可用圖片的資產，就不要再讓 Codex 使用程式碼重新畫一遍。**

Code-Native 不代表每一個像素都必須由遊戲程式碼即時計算。

它應代表 AI 能透過可追蹤、可管理、可驗收的工程流程，完成資產取得、處理、整合及交付。

---

# 十、與前回合 AI 美術工具鏈重新交叉比對

導入 GPT Images 2.6 後，前回合提出的部分工具應降級為按需使用，而不是全部安裝。

| 工具／能力 | 前回合定位 | 本輪調整 |
|--------|--------|--------|
| Codex Native Image Generation | 未列主要生產後端 | P0 首選圖像生成 |
| 網頁 GPT Images | 未列入 | 人工協作及視覺探索 |
| GPT Image API | 未列主要方案 | 正式批次自動化 |
| Quaternius | P0 | 保留 |
| Kenney | P0 | 保留 |
| KayKit | P0 | 保留 |
| 完整 Game-ready Kit | P0 | 保留 |
| Blender | P0 | 保留 |
| Godot | P0 | 保留 |
| Dream Loop | P0 | 保留並強化 |
| Spiffy Asset Studio | P0 資格化 | 專業 Sprite／動畫缺口 |
| Effigy | P1 | 3D 生產缺口 |
| AssetFurnace | P1 | 3D 替代方案 |
| ComfyUI | P1 | 本地生成及特殊工作流 |
| Z-Image-Turbo | P1 | 替代圖像生成後端 |
| Qwen-Image-Edit | P1 | 替代圖片編輯後端 |
| TRELLIS.2 | P1 | 保留 Image-to-3D |
| UniRig | P1 | 保留骨架生成 |
| 自行訓練 LoRA | P3 | 進一步降低優先級 |
| 自行訓練大型模型 | 不採用 | 不採用 |

GPT Images 並不能取代所有美術工具，但它能大幅減少首版 CNPGP 必須部署的圖像生成基礎設施。

---

# 十一、重新核查 CNPGP v0.2.1 與 AES v0.10.0

本輪已透過 GitHub 重新取得現行儲存庫資料，而非只引用前回合的版本結論。

| 項目 | 本輪確認 |
|--------|--------|
| CNPGP | v0.2.1 |
| CNPGP AMBP | 2026.12.22-r7 |
| AES | v0.10.0 |
| AES AMBP | 2026.12.22-r11 |
| CKRS | 0.6.0 |
| Blueprint Compiler | 0.4.0 |
| FDE Stack | 0.2.0 |

## 11.1 CNPGP 已經具備的工具

本輪特別讀取：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/profiles/production/godot-hybrid-3d-active.json?utm_source=chatgpt.com)

其內容記錄以下工具已取得本地 Smoke Verification 收據：

| 工具 | 本輪方案用途 |
|--------|--------|
| Godot Editor | 真實遊戲場景 |
| Godot Export Templates | 遊戲交付 |
| Blender | 3D 素材加工 |
| glTF Validator | GLB 驗證 |
| GUT | 遊戲功能測試 |
| Godot Agent Kit | 引擎操作 |
| FFmpeg | 動畫及影像處理 |
| Pillow | 圖片加工 |
| Trimesh | Mesh 分析 |
| Godogen Selected Skills | 遊戲製作知識 |

這是一項非常有價值的發現。

**CNPGP 已經具有處理 GPT 圖片及 3D 資產所需的多數基礎工具，不需要為本輪構想重新建立完整美術工具鏈。**

但現行 Profile 的 `provider_refs` 尚未列出 GPT Image Provider，也未建立本輪所提原生圖片生成與遊戲資產交付的端到端證據。

此外，現行設定仍明確記錄 `godogen_assets` 為 `DO_NOT_INSTALL_GATED_OFF (CR-25)`，不應因本輪研究而擅自解除。

## 11.2 AES 已經具備的工程控制能力

[github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com) 明確將 Native Codex 作為宿主，並以 TRC、JIT、RCC、EDL 等能力負責工程閉環。

| AES 能力 | 本輪用途 |
|--------|--------|
| Native Goal／Plan | 管理整體美術生產目標 |
| Native Subagents | 分配不同資產工作 |
| SBB | 決定重用或生成 |
| TRC | 確認工具能力、授權及消費 |
| JIT | 依需求調用圖像生成 |
| RCC | 確認美術工作包完成 |
| EDL | 真實美術缺陷修補 |
| FDE Assure | 資產品質及驗收 |
| AIKD | 重用圖片、配方及美術知識 |

因此，本輪方案與 AES 的 Native-first 架構高度互補。

沒有必要新增瀏覽器控制框架、中央圖片生成排程器或獨立 Multi-Agent 美術平台。

---

# 十二、與原始專案藍圖交叉比對

本輪重新對掛載的十份 Markdown 資料進行相關主題檢索。

| 原始資料 | 本輪方案的對應關係 |
|--------|--------|
| CNPGP\_藍圖 | AAF-CN、CN-0～CN-5 |
| CNPGP\_討論 | 自主遊戲生產及美術資產 |
| CNPGP\_升級\_討論 | 外部能力重用 |
| CNPGP 藍圖外部工具整合\_討論 | 外部美術工具整合 |
| CNPGP × AES 全域升級藍圖 | Reuse-First 及全生命週期 |
| AES × CNPGP E2E＋DOGFOOD 討論 | 混合程序化資產 |
| AES × CNPGP 完整工程執行方案 | 資產來源、權利及重建 |
| AES-PA-ASES 升級藍圖 | SBB 五大原則 |
| AES-CKRS 升級藍圖 | 原生能力復用及研究證據 |
| AES 全域藍圖 | Native-first 與最小自建 |

其中最直接的原始設計依據包括：

《AES-PA-ASES\_升級藍圖》第 260 行：Search-Before-Build、Reuse-First、Capability-Before-Brand、Build-Minimum、Reuse-with-Exit。

《AES × CNPGP\_E2E＋DOGFOOD+雙LOOP\_討論》第 282 行：保留混合程序化，不強迫全部 Runtime 生成。

《AES × CNPGP\_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案》第 333-334 行：CN-0 固定外源及 CN-1 外源加代碼變換的授權准入。

這些原則共同支持本輪提出的方向。

但 GPT 生成的圖片仍需要來源及權利紀錄。不能單純因為圖片由 AI 生成，就跳過 AAF-CN 的資產分類與准入政策。

建議依資產來源及改造程度映射至現有 CN 分類，避免新增一套平行分類系統。

---

# 十三、最值得導入的工程方法：Visual Contract × Dream Loop

主人提出的構想，還能直接解決前回合 AD-VQA 品質 Oracle 語義錯配問題的一部分。

原本的品質驗收偏重：

- 資產是否存在。
- GLB 是否有效。
- Shader 是否存在。
- 是否產生截圖。
- 顏色數量是否足夠。

這些只能證明技術及結構條件，不能充分證明美術是否符合目標。

現在可以將 GPT 產出的高品質視覺參考圖納入 Visual Contract，再使用實際遊戲畫面進行比較。

**GDD × Art Direction Contract**

遊戲原意、風格及技術限制

**GPT Images**

目標畫面、資產示意、正式圖片資產

**Visual Target Contract**

鎖定可施工的視覺目標

**Reuse**

成熟素材

**Adapt**

修改套用

**Generate**

必要生成

**Godot 真實遊戲畫面**

**AD-VQA × Dream Loop**

目標圖與實際畫面比較

未達標：局部修補

達標：正式驗收

**PDQS × AIKD × LOOP B**

品質驗收、成功配方與資產沉澱

## 13.1 比較的不是單純像素相似度

AD-VQA 應檢查以下視覺維度：

| 維度 | 驗收內容 |
|--------|--------|
| Semantic Fidelity | 物件是否具有正確具象語義 |
| Silhouette | 角色及道具輪廓 |
| Proportion | 比例及尺寸關係 |
| Composition | 場景構圖 |
| Palette | 色彩關係 |
| Material | 材質表現 |
| Lighting | 光照及陰影 |
| Style Coherence | 美術風格一致性 |
| Visual Density | 細節及場景豐富度 |
| Gameplay Readability | 遊戲資訊可讀性 |
| Animation | 動作表現 |
| UI Hierarchy | 介面資訊層級 |

不能要求所有實際畫面與概念圖逐像素一致，因為真實遊戲存在攝影機移動、動畫、光照變化及玩家行為。

同樣不能讓 GPT 生成的概念圖直接充當遊戲完成證據。

**概念圖是目標，Godot Runtime 畫面才是驗收對象。**

---

# 十四、如何避免 GPT 生成不具工程可行性的漂亮圖片？

這是本輪方案最大的設計風險。

圖像生成模型可以產出非常漂亮的場景，但不負責保證其幾何結構、遊戲物理、效能及互動規則全部成立。

因此，CNPGP 不應使用無限制的美術 Prompt，而應將現有遊戲工程契約一併傳入。

## 建議的 Visual Target Contract 欄位

| 欄位 | 責任 |
|--------|--------|
| camera\_profile | 攝影機方向及視角 |
| projection | 正交／透視 |
| gameplay\_scale | 遊戲空間比例 |
| character\_screen\_size | 角色畫面尺寸 |
| target\_resolution | 目標解析度 |
| scene\_budget | 場景及資產預算 |
| asset\_families | 可重用素材家族 |
| art\_direction | 造型及材質方向 |
| palette | 色彩規格 |
| required\_objects | 必須存在的物件 |
| gameplay\_readability | 可讀性要求 |
| prohibited\_elements | 不可出現的元素 |
| reference\_hash | 參考圖版本 |
| production\_constraints | 實際生產限制 |
| acceptance\_ref | AD-VQA 驗收義務 |

這些欄位應擴充現有 AMBP、Art Direction 或 AssetSpec，而不是另外建立第二套 SSOT。

在美術目標鎖定前，CNPGP 必須檢查它是否符合遊戲玩法、攝影機、素材能力及效能預算。

避免 AI 先生成一張遠超遊戲實際生產範圍的圖片，再投入大量時間追逐無法合理交付的視覺效果。

---

# 十五、以 GPT 直接改造現有美術，比重新生成更有效率

主人的構想還有一個可以進一步縮短完成時間的方向：

**直接讓 GPT 參考已取得的成熟資產，而不是先自由生成完全不同的概念圖。**

| 生產方式 | 流程 |
|--------|--------|
| 從零生成 | 概念圖 → 尋找模型 → 重新建模 |
| Reference-first | 目標圖 → 尋找最相近的模型 |
| Asset-conditioned Reference | 現有模型截圖 → GPT 改造示意 → 原模型加工 |

第三種方式尤其適合前回合的 Reuse-First 原則。

例如：

1. CNPGP 先取得合法的成熟沙漠遺跡素材。
2. 使用 Blender 或 Godot 產出其標準視角圖片。
3. GPT Images 根據該圖片設計手繪風格、材質及色彩改造。
4. CNPGP 保留原始 Mesh、UV、碰撞及 LOD。
5. 只修改必要紋理、材質及場景表現。
6. AD-VQA 比較改造目標與實際成果。

這樣可以避免先生成一個完全不同的模型造型，再要求 Blender 或 Image-to-3D 重新製作。

建議同時保留三種生產方法，根據資產的差異化價值選擇最短路徑。

---

# 十六、AI RTS 遊戲的實際應用

以主人先前提出的自主 NPC 作戰、肉鴿策略選擇及 DuneCrawl 類型美術的 AI RTS 為例，這套方法同樣適用。

| 生產領域 | GPT Images 責任 | CNPGP 責任 |
|--------|--------|--------|
| 戰場美術 | 目標遊戲畫面 | 地形、場景及導航 |
| 作戰單位 | 角色外觀、服裝變體 | 3D Mesh、Rig |
| 單位識別 | 輪廓、色彩、標誌 | 隊伍識別及渲染 |
| 受傷狀態 | 視覺狀態示意 | 生理狀態及動畫映射 |
| 動作姿勢 | 關鍵姿勢參考 | 動畫系統及程序化混合 |
| 環境破壞 | 破壞前後示意 | 狀態切換及物理 |
| 策略卡牌 | 正式卡牌插畫 | Roguelite 策略系統 |
| 戰場 HUD | 介面設計 | 即時資料綁定 |
| 技能特效 | VFX 示意 | Godot 粒子及 Shader |

GPT Images 可以大幅加快這款遊戲的美術方向探索與資產設計，但 NPC 自主決策、即時生理狀態、物理反應及動畫混合仍屬 Runtime 工程責任。

不能將一張具有真實作戰氛圍的圖片，視為已經具備真實 NPC 行為能力。

---

# 十七、最小必要工程升級方案

本輪不建議增加獨立 Plugin。

建議在 CNPGP 現有八個 Skills 及 AES 原生控制面內進行最小擴充。

| 現有 Skill | 升級內容 |
|--------|--------|
| `cnpgp` | Visual-first 生產路線 |
| `cnpgp-game-design` | 將 GDD 轉換成視覺生產需求 |
| `cnpgp-ambp-domain` | Visual Target Contract |
| `cnpgp-procedural-assets` | GPT 原生生成、圖片准入、資產改造 |
| `cnpgp-game-runtime` | PNG、SVG、Sprite、Texture、GLB 整合 |
| `cnpgp-experience` | 美術目標及體驗一致性 |
| `cnpgp-observatory-qa` | 目標圖與實際畫面比較 |
| `cnpgp-evolution` | 美術配方及已驗收資產重用 |

## 17.1 GPT Image Provider 建議路由

| 優先級 | Provider | 使用方式 |
|--------|--------|--------|
| P0 | Codex Native Image Generation | 同一工程任務內直接調用 |
| P0 | 已驗收 GPT 圖片 | 直接重用 |
| P1 | ChatGPT 人工交付圖片 | 視覺協作 |
| P1 | GPT Image API | 正式批次及程式化生成 |
| P2 | ComfyUI | 本地生成及特殊需求 |
| P2 | 其他已訓練模型 | 替代 Provider |
| Reject | 非官方網頁批次擷取 | 不導入 |

這些是邏輯上的 Provider 路由候選，不代表目前已存在對應的 CNPGP Provider 實作。

## 17.2 必須保留的資產來源資訊

每次生成或加工的圖片應記錄：

| 欄位 | 用途 |
|--------|--------|
| asset\_id | 資產身份 |
| provider | 原生工具／API／人工交付 |
| model | 實際可取得的模型資訊 |
| prompt | 生成指令 |
| reference\_assets | 輸入參考圖 |
| output\_sha256 | 原始圖片完整性 |
| transformation\_recipe | 加工配方 |
| rights\_ref | 權利及授權 |
| target\_contract | 美術目標 |
| quality\_receipt | 驗收結果 |

生成式 AI 的輸出不一定能透過相同 Prompt 完全重現，因此應保存實際原始圖片及雜湊，而不是只保存 Prompt。

---

# 十八、建議的工程落地順序

| 階段 | 工程任務 | 完成證據 |
|--------|--------|--------|
| M0 | 核對原生圖像工具及宿主權限 | 真實 capability receipt |
| M1 | 接入現有 AAF-CN 資產准入 | 圖片及來源收據 |
| M2 | 建立 Windforge 目標遊戲畫面 | Visual Target Contract |
| M3 | 直接取得成熟素材並改造 | Game-ready 資產 |
| M4 | GPT 直接產出 2D 正式資產 | 實際 Runtime 使用 |
| M5 | 對缺口使用 Image-to-3D | 驗收後 GLB |
| M6 | 完成代表性 Art Vertical Slice | 真實遊戲畫面 |
| M7 | AD-VQA、PDQS 修補及驗收 | 同一 Build 證據 |
| M8 | LOOP B、AIKD 重用 | 成功資產及配方 |
| M9 | 新遊戲 Holdout | 跨遊戲能力證據 |

不應將 M0 至 M9 全部轉換成新的中央工作流。

應直接由 AES 現有 Goal／Plan、AMBP DAG、TRC、JIT、RCC、FDE 及 EDL 承擔。

---

# 十九、綜合工程評估

以下為依照現有工具能力、架構複雜度及整合步驟所作的定性評估，不是實際對照 Benchmark。

| 評估項目 | 網頁 GPT | Codex 原生生成 | GPT Image API | 本地模型 |
|--------|--------|--------|--------|--------|
| 初次使用成本 | 低 | 低 | 中 | 高 |
| 本地 GPU 負擔 | 低 | 低 | 低 | 高 |
| 自動化整合 | 受限 | 高 | 高 | 高 |
| 同一工程上下文 | 間接 | 直接 | 可整合 | 可整合 |
| 批次生產 | 不作正式後端 | 受宿主額度約束 | 正式支援 | 依硬體 |
| 可離線執行 | 否 | 否 | 否 | 是 |
| 工具維護成本 | 中至高 | 低 | 低至中 | 高 |
| 生成品質 | 高潛力 | 高潛力 | 高潛力 | 依模型 |
| 首次 DEMO 適配性 | 高 | 很高 | 高 | 中 |
| CNPGP Native-first 適配性 | 中 | 很高 | 高 | 中 |

## 最終優先順序

1

**Codex Native Image Generation**

最少中介層，直接服務遊戲工程任務。

---

2

**成熟素材庫＋GPT 視覺改造**

避免重做已經成熟的 Mesh、Rig、UV 及動畫。

---

3

**GPT Image API**

正式、自動化、批次美術生產。

---

4

**網頁 GPT 人工協作**

主人直接參與美術方向選擇及圖片交付。

---

5

**專業本地 AI 美術工具**

特殊資產、離線需求及其他能力缺口。

---

# 二十、CKRS 研究證據及限制

本輪已實際讀取指定 CKRS-0.6.0 外掛的 Research、Technical Investigation、Knowledge Search 三項 Skills，並依其方法進行來源檢索、技術交叉比對及證據邊界區分。

| 研究義務 | 本輪狀態 |
|--------|--------|
| CKRS Skills | 已讀取 |
| 2026/11/01 以後公開資料搜尋 | 已執行 |
| Images 2.6 官方公告 | 已取得 |
| 最新 Browser Use 文件 | 已取得 |
| 最新 Images 說明文件 | 已取得 |
| Image API 文件 | 已取得 |
| OpenAI 服務條款 | 已取得 |
| CNPGP 現行 Repo | 已直接核查 |
| AES 現行 Repo | 已直接核查 |
| 十份專案 Markdown | 已進行主題檢索 |
| 正式 CKRS CLI | 未找到可執行入口 |
| 正式 CKRS Evidence Verify | NOT\_RUN |
| Codex 原生生成端到端實測 | NOT\_RUN |
| 網頁 GPT 自動化實測 | NOT\_RUN |

正式 CKRS 研究狀態為 `LIMITED`。

本輪最新資料主要來自 OpenAI 官方文件，足以確認產品功能與服務規範，但未取得足夠的獨立遊戲美術生產 Benchmark，不能據此宣稱某條路線已實測節省特定百分比的工時。

此外，本輪並未逐行重新審計全部專案附件、實際操作主人的瀏覽器、生成測試圖片、修改 CNPGP／AES 或產生 API 費用。

Visual Reference-Driven Game Art Production、Visual Target Contract 欄位、Provider 優先級及工程階段均為本次研究提出的候選方案，尚未寫入正式 AMBP。

---

# 二十一、最終鑑定與高信心度裁決

| 主人提出的構想 | 最終裁決 |
|--------|--------|
| 利用 GPT 高品質圖片生成能力 | 採納 |
| 先產出美術示意圖再施工 | 採納 |
| 直接使用 GPT 生成的正式圖片資產 | 採納 |
| 以高品質示意圖引導成熟素材搜尋 | 採納 |
| 以 GPT 圖片引導現有素材改造 | 採納 |
| 以 GPT 圖片引導 Image-to-3D | 採納 |
| Codex 接管瀏覽器進行一般協作 | 保留 |
| 將網頁 GPT 作為無人值守批次 API | 不採納 |
| Codex 原生 Image Generation | **首選** |
| 正式 GPT Image API | **批次生產首選** |
| 自行部署全部圖像生成模型 | 降低優先級 |
| 自行訓練大型美術模型 | 不採納 |
| 新增獨立 AI 美術控制框架 | 不採納 |

## 最終建議架構

**AES × CNPGP × Native Codex**

唯一工程生產及控制體系

**GPT Images 2.6**

概念圖、視覺目標、正式圖片資產

**CKRS × SBB × AAF-CN**

搜尋、重用、改造、必要生成

**2D 資產**

直接使用 GPT 圖片及必要加工

**3D 資產**

成熟模型、Blender、必要 Image-to-3D

**Godot Runtime**

真正可玩的遊戲

**Dream Loop × AD-VQA × PDQS**

真實視覺品質比較及修補

**LOOP A × LOOP B × AIKD**

本輪最重要的結論是：前回合研究過度集中於外部開源美術模型及生產工具，沒有充分優先利用 Codex 宿主本身已具備的圖像生成能力。這是應當修正的選型缺漏。

主人提出的構想，正確指出了這個問題。

**CNPGP 最有效率的升級方向，不是先打造一套自己的 AI 美術工廠，而是直接將 GPT Images 當成專業視覺設計與圖片資產生產能力，結合成熟 Game-ready 素材、Blender、Godot 及現有 AES 工程閉環。**

讓專門擅長美術的模型負責美術，讓擅長工程的 Codex 負責實現，再讓 CNPGP 與 AES 負責整體品質、遊戲體驗及自主閉環，才是符合原始目標的最小自建、高效率生產路線。

## Prompt:
2026/12/22 下午8:11:20

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
是否需要為CNPGP開闢一個「美術視覺總監督」的專LANE，主要負責「CODE NATIVE」與「真實美術視覺美感」的雙向銜接/轉譯層，並使用獨立的模型「MiMo-V2.6-Pro」，因為這款兼具成本和視覺模態；譬如先用GPT產出圖片之後，由此LANE進行圖片鑑定，是否合格(此工作也能由用戶先進行)；確認合格美術視覺基線後，再讓此LANE以「CODE NATIVE」技術產出美術視覺的基礎CODE、函數、算法，CNPGP以此基礎CODE、函數、算法試產遊戲美術視覺截圖，讓此LANE進行審核確認、修補，直到確認了美術視覺基礎CODE、函數、算法，再用這些進行其他美術視覺的延伸，最終在設計適當美術審核點讓此LANE進來審核，達成便宜DEEPSEEK模型和稍貴的視覺模型的成本平衡?

以上這些項目，是否有高可落地性和高價值?\
目前外部是否有相關不須重複"自造&設計" 的現成可用輪子/開源/方案/方法論?\
你是否有符合用戶目前「設計原意、需求、痛點、目標、要求」，並符合目前外界最新「AI美術視覺 」實務做法共識的最佳規劃方案? 
"

任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索「AI美術視覺 」相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的評估 / 鑑定 / 規劃。

最後你必須直接以文字提出完整報告。

## Response:
2026/12/22 下午8:11:32 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨8⁩ 個網站⁩**
>
> 
>
> **檢視 CNPGP 專案說明文件**
>
> 
>
> **讀取 AES 專案說明文件**
>
> 
>
> **檢視 CNPGP、AES 與 Observatory QA 文件**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨7⁩ 個網站⁩**
>
> 
>
> **搜尋專案文件相關關鍵字**
>
> 
>
> **搜尋專案文件相關關鍵字**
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
> 處理時間為 1m 9s

# CNPGP × AES 美術視覺總監督 LANE：架構選型、模型分工與成本最佳化研究報告

## 一、核心鑑定與裁決

主人提出的構想，具有很高的工程價值。它所要解決的，正是 CNPGP v0.2.1 暴露出來的核心能力缺口：**AI 能夠完成遊戲程式、資產生成及技術驗證，卻缺乏將人類美術審美轉譯成可執行工程規格，並持續監督實際視覺成果的能力。**

前回合的 GPT Images 方案解決了高品質美術目標與圖片資產的供應問題；本輪提出的專屬 LANE，則進一步解決了美術目標與實際遊戲成果之間的落差。

我的初步架構裁決如下：

| 主人提出的設計 | 工程裁決 |
|--------|--------|
| 建立美術視覺總監督專屬 LANE | 建議採納 |
| 使用獨立視覺模型 | 建議採納 |
| MiMo-V2.6-Pro 作為指定模型 | 列入優先鑑定候選 |
| GPT 生成高品質視覺基線 | 採納 |
| 用戶確認或 AI 自主確認視覺基線 | 採納 |
| 視覺基線轉譯為 Code-Native 工程能力 | 採納 |
| 反覆渲染、視覺審查、修補 | 強烈建議採納 |
| 成功的美術函數、算法、配方持續重用 | 採納 |
| 在關鍵生產節點調用視覺模型 | 採納 |
| DeepSeek 負責大量低成本工程工作 | 採納為模型路由策略 |
| 新建獨立美術控制平台 | 不建議 |

不過，有一項重要的架構修正：**美術視覺總監督應是持續存在的專業責任與按需啟動的 LANE，而不是全程運行、逐行監督程式碼的昂貴視覺 Agent。**

這個區別將直接影響成本、速度、工程權限及閉環效率。

## 二、MiMo-V2.6-Pro 模型鑑定：主人的選型具有充分的成本與功能依據

本輪取得小米 MiMo 官方模型規格，以及 **2026 年 11 月 18 日更新的海外 API 定價文件**。

### 2.1 MiMo-V2.6-Pro 官方能力

| 能力 | 官方規格 | CNPGP 適用性 |
|--------|--------|--------|
| 文字理解 | 支援 | GDD、AMBP、Art Contract |
| 圖片理解 | 支援 | 美術參考圖及遊戲截圖 |
| 影片理解 | 支援 | 動畫、遊戲動態視覺 |
| 音訊理解 | 支援 | 延伸至影音一致性 |
| 深度推理 | 支援 | 視覺缺陷分析 |
| 程式碼生成 | 文字輸出 | Shader、GDScript、Python |
| Tool Calling | 支援 | 工具調用 |
| Structured Output | 支援 | 結構化審查報告 |
| Context Cache | 支援 | 重複使用美術契約 |
| Context Window | 1M tokens | 大型工程上下文 |
| 最大輸出 | 128K tokens | 複雜設計及程式碼 |

來源：[mimo.mi.com](https://mimo.mi.com/models/zh-CN/mimo-v2.6-pro?utm_source=chatgpt.com)。\[[Xiaomi MiMo Home](https://mimo.mi.com/models/zh-CN/mimo-v2.6-pro?utm_source=chatgpt.com); [Xiaomi MiMo Home](https://mimo.mi.com/platform/ultraspeed?utm_source=chatgpt.com)\]

MiMo 的輸出模態是文字，因此它非常適合擔任視覺理解、鑑定、工程轉譯及程式碼設計角色，而不是取代 GPT Images 的圖片生成角色。

值得注意的是，較舊的英文模型頁面將輸入模態列為 Text，現行中文頁面及官方 Ultraspeed 頁面則明確列出文字、圖片、影片、音訊。這是文件版本間的不一致，正式接入應以實際 API endpoint 的能力收據為準。

### 2.2 MiMo 的成本優勢

依據 2026 年 11 月 18 日官方海外定價：

即時 API，每百萬 tokens，美元

| 模型 | 輸入 | 輸出 |
|--------|--------|--------|
| MiMo-V2.6-Flash | \$0.14 | \$0.28 |
| **MiMo-V2.6-Pro** | **\$0.435** | **\$0.87** |
| Pro-Ultraspeed | \$4.35 | \$8.70 |

---

Pro 快取命中輸入

# \$0.0036

每百萬 tokens

Batch API

# 50% 費率

適合非即時批次審查

來源：[mimo.mi.com](https://mimo.mi.com/platform/docs/en-US/pricing?utm_source=chatgpt.com)、[mimo.mi.com](https://mimo.mi.com/docs/quick-start/usage-guide/text-generation/batch-api?utm_source=chatgpt.com)。\[[Xiaomi MiMo Home](https://mimo.mi.com/platform/docs/en-US/pricing?utm_source=chatgpt.com); [Xiaomi MiMo Home](https://mimo.mi.com/docs/quick-start/usage-guide/text-generation/batch-api?utm_source=chatgpt.com)\]

### 2.3 美術視覺 LANE 成本試算

## 美術監督模型成本估算器

- MiMo Pro
- MiMo Flash
目前的選取項目無法使用。

整款遊戲審查次數

[無法取得輸入值]

每次輸入 tokens

[無法取得輸入值]

每次輸出 tokens

[無法取得輸入值]

推理方式

- 即時 API
- Batch API
目前的選取項目無法使用。

輸入快取命中比例

**%**

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 0 至 100
>
> **調整幅度：** 5

---

預估 MiMo 模型費用

# US\$

試算包含假設的圖片及文字輸入 token 總量；不包含 GPT 圖片生成、DeepSeek、工具、網路及其他工程成本。實際圖片 token 計量以 API usage 為準。

按照上述預設工作量，200 次 Pro 美術審查，每次 30,000 輸入及 4,000 輸出 tokens，完全沒有快取命中的模型費用也僅為 **US\$3.306**。

這不是實際 CNPGP 帳單，但足以說明：在此工作量假設下，沒有必要為了節省視覺模型費用而犧牲重要的美術品質審查。

真正需要控制的，是反覆生成錯誤資產、重新建模及整款遊戲返工所造成的時間成本。

---

## 三、重大新發現：DeepSeek 已經不再只是文字工程模型

本輪查閱 DeepSeek 最新官方 API 文件後，發現另一項會直接影響主人模型分工構想的更新。

現行 `deepseek-flash` 已由 **DeepSeek-V4.1-Flash-1214** 提供服務，而且官方明確列出 Vision 支援。

這意味著 CNPGP 不必將每一次圖片理解工作都交給 MiMo-Pro。

### 3.1 最新模型成本與能力交叉比對

| 模型 | 視覺輸入 | 輸入／百萬 tokens | 輸出／百萬 tokens |
|--------|--------|--------|--------|
| MiMo-V2.6-Flash | 支援 | \$0.14 | \$0.28 |
| MiMo-V2.6-Pro | 支援 | \$0.435 | \$0.87 |
| DeepSeek Flash 離峰 | 支援 | \$0.15 | \$0.60 |
| DeepSeek Flash 尖峰 | 支援 | \$0.30 | \$1.20 |
| DeepSeek V4 Pro 離峰 | 不支援 | \$0.66 | \$1.98 |
| DeepSeek V4 Pro 尖峰 | 不支援 | \$1.32 | \$3.96 |

以上皆為未命中快取的美元定價。

來源：[api-docs.deepseek.com](https://api-docs.deepseek.com/quick_start/pricing/?utm_source=chatgpt.com)、[mimo.mi.com](https://mimo.mi.com/platform/docs/en-US/pricing?utm_source=chatgpt.com)。\[[Models &amp; Pricing](https://api-docs.deepseek.com/quick_start/pricing/?utm_source=chatgpt.com); [Xiaomi MiMo Home](https://mimo.mi.com/platform/docs/en-US/pricing?utm_source=chatgpt.com)\]

**每百萬輸出 tokens 成本**

### 3.2 必須修正原先的成本假設

主人原本的構想是：

便宜 DeepSeek 大量施工，稍貴 MiMo 負責視覺。

但是最新價格顯示：

- MiMo Flash 的未快取輸入及輸出價格，低於 DeepSeek Flash 的離峰價格。
- MiMo Pro 的輸出價格，低於 DeepSeek Flash 的尖峰價格。
- MiMo Pro 的未快取輸入及輸出價格，均低於 DeepSeek V4 Pro 的離峰價格。
- DeepSeek Flash 已經具備圖片理解能力。

因此，最合理的模型路由不應固定成「DeepSeek 便宜、MiMo 昂貴」。

**應該以任務能力、實際完成品質、返工率、推理速度及有效交付成本進行動態分工。**

MiMo-Pro 仍然適合擔任專業美術總監候選；MiMo-Flash 與 DeepSeek-Flash 則應共同承擔低成本施工及第一層視覺審查。

---

# 四、2026 年 11 月以後的最新研究：外部已經出現與主人構想高度一致的方法

本輪找到一項特別重要的研究，它與主人提出的「圖片→程式碼→渲染→獨立視覺監督→修補」方法高度吻合。

## 4.1 GenByCode × DrawTrace：最直接相關的外部研究

**GenByCode: Can Coding Agents Do the Job of Image Generation Models?**

2026/12/11 · arXiv:2612.18142

程式化美術生成、獨立視覺評論者、渲染結果驅動修補。

[arxiv.org](https://arxiv.org/abs/2612.18142?utm_source=chatgpt.com)

該研究提出兩項核心成果：

- **EaselBench**：包含 1,000 項美術生成及編輯任務的評估基準。
- **DrawTrace**：專門面向程式化圖像生產的 Agent Harness。

DrawTrace 包含三個與 CNPGP 高度相關的設計：

| DrawTrace 方法 | 主人的構想 |
|--------|--------|
| Adaptive Drawing Representation | 選擇適合的美術 Code-Native 表達 |
| On-demand Multimodal Memory | 保存已確認的美術基線及成果 |
| Render-Grounded Revision | 實際渲染、視覺審查、修補 |
| Independent Visual Critic | 美術視覺總監督專 LANE |

研究報告指出，在 GPT-6.1 Sol 的實驗設定下，DrawTrace 相對 Codex：

Token 使用量減少

# 76.3%

整體評估分數改善

# 1.78%

但研究同時指出，程式化圖像生成在藝術美感及照片類任務上，仍然落後專業圖像生成模型，整體生成成本也往往更高。\[[GenByCode: Can Coding Agents Do the Job of Image Generation Models?](https://arxiv.org/abs/2612.18142?utm_source=chatgpt.com)\]

這項研究提供了兩個重要裁決依據：

第一，主人提出的獨立視覺監督與渲染修補閉環，已有非常直接的近期研究支持。

第二，不能因此要求所有美術都必須轉換成純程序化生成算法。專業圖像模型、成熟素材及 Code-Native 工程應採用混合生產。

DrawTrace 是本輪最值得深入採納的方法論，但本輪尚未核實其完整實作程式碼、授權及 Godot 整合成熟度，因此不能直接宣稱它是已可安裝的 CNPGP 生產工具。

## 4.2 GameAtlas：專業遊戲視覺程式化能力

**GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development**

發布日期：2026 年 11 月 26 日。

[arxiv.org](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com) · [allspark-research.github.io](https://allspark-research.github.io/GameAtlas/?utm_source=chatgpt.com)

GameAtlas 將專業遊戲開發分解成八個階段、91 項可獨立驗證的任務，重點評估視覺程式設計及空間推理。

研究中最高分模型的初次與最終提交成績

初次提交

**55.95 / 100**

多輪修正後

**69.10 / 100**

改善 13.15 分；並未達到完整專業能力。

研究證明，反覆檢查實際成果並修正具有價值，但即使是最強的受評模型，仍無法全面滿足精確的專業視覺與空間需求。\[[GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)\]

對 CNPGP 的啟示是：

**應建立可獨立驗證的美術基礎能力，再進行整體遊戲生產，而不是每次都要求 Agent 一次生成完整遊戲美術。**

這與主人提出的先確認基礎 Code、函數、算法，再向其他美術資產延伸的構想一致。

## 4.3 GameFactory-3A GameBench：最接近完整遊戲生產的方法

[github.com](https://github.com/OpenDCAI/GameFactory-3A/blob/main/docs/papers/GameFactory3A-GameBench.md?utm_source=chatgpt.com)

近期公開的 GameBench 文件將遊戲生產分為三個主要階段：

| 階段 | 工作 |
|--------|--------|
| Whitebox Construction | 玩法、規則、可玩原型 |
| Standalone Asset Generation | 3D、場景、影音、動作資產 |
| Integration and Refinement | 資產整合、Game Feel、VFX、材質 |

其評估使用實際遊戲引擎執行、遊戲錄影及評估規則，支援 Godot、Unity、Unreal Engine 與 Three.js。\[[GameFactory-3A/docs/papers/GameFactory3A-GameBench.md at main · OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/blob/main/docs/papers/GameFactory3A-GameBench.md?utm_source=chatgpt.com)\]

這套方法值得 CNPGP 重用的是：

資產獨立生產、引擎實際執行、凍結評估標準，以及整合後的遊戲品質驗收。

不需要直接移植 GameFactory-3A 的整套 Agent 控制框架，因為 AES 已承擔這項責任。

## 4.4 GameDevBench：成熟的視覺回饋研究基礎

這是 2026 年 7 月發表的 ICML 研究，早於本輪日期要求，因此列為補充基礎證據。

[github.com](https://github.com/waynchi/gamedevbench?utm_source=chatgpt.com) · [proceedings.mlr.press](https://proceedings.mlr.press/v306/chi26a.html?utm_source=chatgpt.com)

其研究包含 333 項遊戲開發任務，發現圖像及影片回饋能改善 Agent 的遊戲開發能力。其中 GPT-5.4 的成功率由 41.1% 提升至 52.0%。\[[GameDevBench: Evaluating Agentic Capabilities Through Game Development](https://proceedings.mlr.press/v306/chi26a.html?utm_source=chatgpt.com)\]

這再次支持視覺回饋閉環，而不是單純依賴程式碼正確性。

### 4.5 研究交叉比對總結

| 技術方向 | DrawTrace | GameAtlas | GameFactory-3A | GameDevBench |
|--------|--------|--------|--------|--------|
| Code-Native 視覺生產 | ✓ | ✓ | ✓ | ✓ |
| 真實渲染證據 | ✓ | ✓ | ✓ | ✓ |
| 多輪視覺修補 | ✓ | ✓ | ✓ | ✓ |
| 獨立視覺評論者 | ✓ | - | 評估角色 | - |
| 基礎能力獨立驗證 | 部分 | ✓ | ✓ | ✓ |
| 遊戲引擎整合 | - | ✓ | ✓ | ✓ |
| 混合美術生產 | 研究支持 | - | ✓ | ✓ |

**綜合裁決：主人的構想不是單純增加一個 AI Agent，而是與近期研究中 Render-Grounded Revision、Independent Visual Critic、Visual Coding 及 Hybrid Generation 的發展方向高度一致。**

不過，這些研究尚不足以證明 MiMo-Pro 在遊戲美術審美方面優於所有其他模型，也不能將研究結果直接當成 CNPGP 的實際效能提升數據。

---

# 五、重新核查 CNPGP 與 AES：目前已經有足夠的架構基礎

本輪直接讀取兩個 GitHub Repository 後，確認 CNPGP 已經再次更新。

| 項目 | 前回合 | 本輪直接核查 |
|--------|--------|--------|
| CNPGP | v0.2.1 | **v0.2.2** |
| CNPGP AMBP | r7 | r7，重新編譯 |
| AES | v0.10.0 | v0.10.0 |
| AES AMBP | r11 | r11 |
| CKRS | 0.6.0 | 0.6.0 |
| Blueprint Compiler | 0.4.0 | 0.4.0 |
| FDE Stack | 0.2.0 | 0.2.0 |

## 5.1 CNPGP v0.2.2 新增的能力

根據現行 [github.com](https://github.com/shw097-team/CNPGP/blob/main/README.md?utm_source=chatgpt.com)，本版已新增：

| 新增內容 | 對本輪方案的價值 |
|--------|--------|
| GPCR Capability Registry | 可登錄美術視覺監督能力 |
| 23 個 Capability | 可擴充現有能力選擇 |
| REUSE／ADAPT／DEFER | 支援最小自建 |
| Provider Identity Crosswalk | 可映射 MiMo 等外部 Provider |
| Capability Schema | 可驗證能力契約 |
| 9/10 RFCC Gates PASS | 已有能力層准入基礎 |

其中授權覆蓋率仍記錄為 63.64%，不應將全部工具視為已完成正式准入。

本版同時保留前版 PDQS 85.20、Hard Gates 15/15 PASS 等成果。

然而，主人先前提供的實際遊戲畫面已經清楚指出：**現行品質評估分數與用戶實際視覺感受之間存在重大落差。**

這不等同於所有技術測試失效，而是表示現有技術通過與視覺美感通過之間，需要更明確的語義區隔。

## 5.2 現有 Observatory QA 的責任

本輪直接讀取：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/skills/cnpgp-observatory-qa/SKILL.md?utm_source=chatgpt.com)

目前已有以下能力契約：

- 真實遊戲啟動。
- 截圖、影片、Trace、音訊及效能收集。
- 實際輸入及場景驗證。
- Build Identity 綁定。
- Exact-set 驗證。
- Tamper、過期證據及錯誤版本拒絕。

但該 Skill 本身主要描述證據取得與驗證責任，沒有完整定義本輪所提出的專業美術轉譯、獨立視覺監督及美術能力沉澱工作。

因此，美術總監 LANE 應直接消費 Observatory 的真實畫面，而不是再建立第二套截圖、錄影及證據收集工具。

## 5.3 AES 已經提供所需控制面

根據 [github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com)，現行 AES 已經具有：

| AES 能力 | 美術總監 LANE 的對應責任 |
|--------|--------|
| Native Goal／Plan | 美術工作包 |
| Subagent／Worktree | 隔離的美術候選施工 |
| TRC | MiMo Provider 能力及授權 |
| JIT | 視覺審查觸發 |
| RCC | 美術任務完成契約 |
| SBB | 搜尋成熟美術能力 |
| FDE Execute | 實際程式及資產施工 |
| FDE Assure | 獨立品質驗收 |
| EDL／RCA | 美術缺陷修補 |
| AIKD | 美術知識與成功經驗沉澱 |

AES 明確規定 Main 為唯一 Canonical Writer，並禁止新增平行控制面。

因此，**新增美術 LANE 不需要修改 AES 的基本架構，更不應另外建立美術排程器或獨立工程控制系統。**

---

# 六、與《CNPGP × AES 全域升級藍圖》原始設計交叉比對

本輪重新確認目前掛載的十份專案 Markdown，以及主人提供的遊戲畫面。

其中《CNPGP × AES 全域升級藍圖》已經具有非常明確的相關設計原則。

| 原始定位 | 藍圖原始位置 | 本輪延伸 |
|--------|--------|--------|
| AES 唯一控制面 | L14、L156 | 美術 LANE 受 AES 管理 |
| 美術及手感不足 | L84 | 獨立視覺語義審查 |
| AAF-CN 資產生產 | L163、L253 | 保存成功美術配方 |
| 美術品質 AD-VQA | L165、L177、L257 | MiMo 視覺評論者 |
| SBB 全資產重用 | L203-207 | 優先重用成熟算法及素材 |
| Art Bible／Golden Reference | L165、L194 | GPT 圖片視覺基線 |
| 真實遊戲畫面驗收 | L253 | Render-Grounded Revision |
| 不建立重複控制面 | L156、L298 | 不新增美術調度框架 |

特別是第 253 行，原始藍圖已要求資產生產包含：

Geometry Generator、Geometry Nodes、Godot Scene Scripts、UV、Painted Texture、Shader、Skeleton、Animation、LOD、真實遊戲畫面及 AD-VQA。

也就是說，主人現在提出的方案不是推翻原始藍圖，而是補足原始藍圖中最關鍵的執行角色：

**誰負責將高品質美術目標轉化為上述工程能力？又由誰判斷這些工程能力真的產出了具有美感的成果？**

這正是美術視覺總監督 LANE 應承擔的責任。

---

# 七、外部現成可用輪子：不需要自己重新設計美術算法庫

除了前述研究，本輪還找到兩個特別符合主人要求的外部技術資源。

它們比重新要求 MiMo 從零發明 Shader、光照算法及視覺效果，更符合 CNPGP 的 SBB 原則。

## 7.1 ShaderStory：2026 年 12 月新發布的 Technical Art 技術庫

[![Projects | Miskatonic Studio](https://images.openai.com/static-rsc-4/7GdMlSFnLgPGzAaRV8A3RrNvX7LVb3c-lgKKKgiSYQBhFoISioAlXqmChTW1AVOX69DeQTYiojRrU1HaVbzYGe1440U0ZnDp0ADKcmv1RRfoaajxweS_oHNe2Q3vaUw4E14M9w3OBNaC8MEtVXzCvZeS_qETEuELXG-7lxz7205b34r-_Jd3pyzHCuHLm6xq?purpose=fullsize)](https://miskatonicstudio.com/projects/)

**[degged.github.io](https://degged.github.io/ShaderStory/?utm_source=chatgpt.com)**

2026 年 12 月首次公開發布

Godot／Unity 技術美術教學、可直接參考的 Shader Code、視覺展示及參數調整。

目前技術內容包含：

| 技術領域 | 內容規模 |
|--------|--------|
| 渲染基礎 | 5 章 |
| 紋理與 UV | 26 章 |
| 常用函數 | 20 章 |
| 微分及輪廓 | 4 章 |
| 圖案及形狀 | 21 章 |
| 光照模型 | 12 章 |
| 頂點動畫 | 24 章 |
| 動態示範 GIF | 79 個 |
| 技術示意圖 | 95 個 |

2026 年 12 月 15 日的 Godot 社群發布文，取得約 135 個正向投票，並確認 1.01 更新加入 Godot Spatial Shader 及 CanvasItem Shader 支援。\[[Shader Story](https://degged.github.io/ShaderStory/?utm_source=chatgpt.com); [A free technical art library, ShaderStory, now supports Godot shaders](https://www.reddit.com/r/godot/comments/1ylnbmh/a_free_technical_art_library_shaderstory_now/?utm_source=chatgpt.com)\]

**工程裁決：P0 優先研究及選擇性重用。**

它非常符合主人提出的「基礎 Code、函數、算法」需求。

MiMo 不必自行發明 Triplanar Mapping、Toon Lighting、Voronoi Noise、Dissolve、Vertex Animation 等成熟技術，而應先搜尋 ShaderStory 的對應實作，再進行必要修改。

免費閱讀不等同於所有程式碼均已取得商業重用授權，仍需由 SBB 核查實際採用項目的授權。

## 7.2 Godot Visual Quality Skills：專為 Coding Agent 設計的美術品質技能

[![Environment and post-processing — Godot Engine (4.x) 문서 (한국어)](https://images.openai.com/static-rsc-4/OEUyHmneSLe3rxFQydpy5Ff2zx8xpI_jjV8lQorMuCL4fn8RjcAJRfJofwg0shSdqG4zB2rQVlk-vChXG1YtGpowfPKbCw5HBbtan72Q5m_U2xqU1QDIdFXAjVd6s21OoiEH6celhjzbXAuSpJenz8MvA-JDgqPCDiLOq4DLOykfc6ROnnX3xr0HVQbjfOXp?purpose=fullsize)](https://docs.godotengine.org/ko/stable/tutorials/3d/environment_and_post_processing.html)

**[github.com](https://github.com/laurentvv/godot-skill-quality?utm_source=chatgpt.com)**

MIT · Agent Skills · Godot 4.7

專門指導 Coding Agent 改善 Godot 3D 場景的光照、材質及整體視覺品質。

該專案提供四項 Agent Skills，並包含可直接使用的 GDScript、Shader 及 Blender Scripts。

其技術範圍包含：

| 技術 | 對 CNPGP 的用途 |
|--------|--------|
| Lighting | 主光、補光、場景層次 |
| AgX | 色調映射 |
| SSAO／SDFGI | 空間深度及環境光 |
| Fog | 氣氛及距離層次 |
| Foliage | 植被視覺 |
| Wind Shader | 自然動態 |
| Post FX | 整體畫面處理 |
| GPU Performance | 視覺品質與效能平衡 |

該專案宣稱技術已在 Godot 4.7.2 實際場景重現及測量，並保存對應證據。\[[GitHub - laurentvv/godot-skill-quality: Agent skills (SKILL.md) that make Godot 4 3D scenes look good: lighting, AgX, SSAO/SDFGI, fog, foliage and wind shaders, fill lights, post FX and GPU perf. Every technique measured in Godot 4.7.](https://github.com/laurentvv/godot-skill-quality?utm_source=chatgpt.com)\]

**工程裁決：P0 優先採納其 Skills 與成熟技術片段。**

但 CNPGP 目前的渲染證據使用 ANGLE，不能直接假定 Forward+ 專屬效果如 SDFGI 均能在現行 Renderer 使用。

此外，這些技能主要改善渲染、光照及材質，不能將沒有辨識度的幾何方塊直接變成專業角色或建築模型。

## 7.3 其他成熟外部資源

| 工具／資源 | 可重用能力 | 建議 |
|--------|--------|--------|
| [github.com](https://github.com/gdquest-demos/godot-shaders?utm_source=chatgpt.com) | 2D／3D Shader 與 Demo Scene | P0 選擇性重用 |
| [github.com](https://github.com/paddy-exe/GodotVisualShader-Extras/?utm_source=chatgpt.com) | 通用 Shader Nodes | P1 |
| [github.com](https://github.com/wakeofluna/godot-procedural-textures?utm_source=chatgpt.com) | 程序化紋理組合 | P1 |
| [github.com](https://github.com/waynchi/gamedevbench?utm_source=chatgpt.com) | 視覺工程任務及回饋方法 | P0 評估參考 |
| [allspark-research.github.io](https://allspark-research.github.io/GameAtlas/?utm_source=chatgpt.com) | 獨立視覺及空間能力評估 | P0 評估參考 |
| [github.com](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com) | 資產及遊戲整合方法 | P1 薄整合 |
| [github.com](https://github.com/ShyFoo/TerraVis?utm_source=chatgpt.com) | 圖像語義及世界一致性評估 | P1 補充 Oracle |
| [github.com](https://github.com/facebookresearch/MMRB2?utm_source=chatgpt.com) | 多模態比較評估方法 | P1 評估規則參考 |
| DrawTrace | 獨立視覺評論與渲染修補 | P0 方法論 |

GDQuest 已提供大量 Shader 與可執行 Demo，但 Godot 4 移植仍有版本注意事項；TerraVis 則提供現成圖像一致性評估實作及多種圖像指標。\[[GitHub - gdquest-demos/godot-shaders: A large library of free and open-source shaders for the Godot game engine. Here, you'll get 2D and 3D shaders with playable demos.](https://github.com/gdquest-demos/godot-shaders?utm_source=chatgpt.com); [GitHub - ShyFoo/TerraVis: \[NeurIPS 2026\] Official code for TerraVis: Towards Evaluation of World-Grounded Visual Consistency in Text-to-Image Generation via MLLM Workflows. Also includes other widely used text-to-image evaluation metrics.](https://github.com/ShyFoo/TerraVis?utm_source=chatgpt.com); [MMRB2/evaluate/generate\_judgements/evaluator\_apis/llm\_judges/evaluation\_prompts.py at main · facebookresearch/MMRB2](https://github.com/facebookresearch/MMRB2/blob/main/evaluate/generate_judgements/evaluator_apis/llm_judges/evaluation_prompts.py?utm_source=chatgpt.com); [GitHub - paddy-exe/GodotVisualShader-Extras: Visual Shader Nodes Library](https://github.com/paddy-exe/GodotVisualShader-Extras/?utm_source=chatgpt.com); [GitHub - wakeofluna/godot-procedural-textures: High quality procedural textures for your Godot gaming design pleasure.](https://github.com/wakeofluna/godot-procedural-textures?utm_source=chatgpt.com)\]

上述資源並非全部在近兩個月首次發布。近期性、成熟度、社群熱度與實際適用性必須分開判定，不能單純因為工具較新就淘汰成熟輪子。

## 7.4 現成輪子的完整採納策略

| CNPGP 所需能力 | 優先重用 | 不需要自建 |
|--------|--------|--------|
| 高品質概念圖 | GPT Images | 圖像生成模型 |
| 美術理解 | MiMo-Pro | 自訓練視覺模型 |
| 初步圖片檢查 | MiMo-Flash／DeepSeek-Flash | 專用辨識模型 |
| Shader 知識 | ShaderStory／GDQuest | 基礎算法庫 |
| Godot 視覺改善 | Godot Visual Quality Skills | 完整技術美術教材 |
| 程序化幾何 | Blender Geometry Nodes | 新建模引擎 |
| 場景及光照 | Godot Native | 新渲染引擎 |
| 圖片處理 | Pillow／Blender | 新圖片處理庫 |
| 視覺修補方法 | DrawTrace | 新研究框架 |
| 評估案例 | GameAtlas／GameDevBench | 全新 Benchmark 體系 |
| 實際畫面取得 | CNPGP Observatory | 第二套錄影系統 |
| 工程控制 | AES | 第二套 Agent Orchestrator |

---

# 八、最佳架構：AVD-LANE 美術視覺總監督

建議命名：

**AVD-LANE - Art &amp; Visual Director Lane**

中文：美術視覺總監督 LANE。

這是本報告提出的 CNPGP 領域角色名稱，不是要求建立新的外掛或通用框架。

其定位應為：

> 負責將用戶的美術意圖、已核准的視覺參考、成熟技術美術能力及實際遊戲畫面進行雙向轉譯，形成可施工、可重用、可驗收的 Code-Native 美術能力。

## 8.1 整體架構

**Owner × AES × Native Codex**

唯一目標、授權及工程控制面

**CNPGP Game Design × GDD × AMBP**

玩法、產品意圖、美術需求及技術限制

**GPT Images**

視覺基線及正式圖片資產

**CKRS × SBB**

成熟素材、Shader、算法及 Skills

## AVD-LANE

**MiMo-V2.6-Pro**

美術鑑定、雙向轉譯、技術選擇、修補指導

---

視覺 → 工程

工程 → 視覺

**CNPGP Production LANE**

DeepSeek-Flash／MiMo-Flash

大量施工、資產變體、場景整合

**Blender × Godot × AAF-CN**

實際可執行的遊戲資產及畫面

**Observatory × AD-VQA**

真實截圖、影片、效能及缺陷證據

返回 AVD-LANE 審查及修補

---

**Independent Assure × PDQS**

獨立最終驗收，不允許自產自驗

**AIKD × Experience Registry × LOOP B**

已驗收的美術能力、配方、算法及回歸證據

## 8.2 必須將「角色」與「模型」分離

AVD-LANE 是責任及權限契約。

MiMo-V2.6-Pro 是該責任目前的優先 Provider 候選。

不能把 AVD-LANE 的所有能力永久硬編碼到某個特定模型。未來 MiMo 更新、價格變動或其他模型在實際美術鑑定中表現更好，CNPGP 應能直接更換 Provider，而不需要重寫美術生產流程。

---

# 九、AVD-LANE 的十二項核心責任

| ID | 責任 | 實際產出 |
|--------|--------|--------|
| AVD01 | 美術原意理解 | 視覺意圖及不可偏離項目 |
| AVD02 | 視覺基線鑑定 | 合格／拒絕及具體原因 |
| AVD03 | 美術語義拆解 | 物件、輪廓、材質、構圖 |
| AVD04 | 技術美術轉譯 | 可施工的工程規格 |
| AVD05 | SBB 技術選擇 | 成熟輪子及重用決策 |
| AVD06 | 基礎美術能力設計 | Shader、函數、配方、候選 Code |
| AVD07 | 試產畫面審查 | 具體缺陷及位置 |
| AVD08 | 美術修補指導 | 修改目標及候選 Patch |
| AVD09 | 能力升格建議 | 合格美術基礎能力 |
| AVD10 | 大量生產抽查 | 風格及語義一致性 |
| AVD11 | 整體畫面監督 | 場景、UI、VFX、動態視覺 |
| AVD12 | 美術知識沉澱 | 可重用經驗及失敗模式 |

AVD-LANE 可以負責設計與修補，但不能同時擁有最終正式驗收權限。

這是避免再次發生「AI 自己做出低品質畫面，再自行評定高分」的必要設計。

---

# 十、真正重要的雙向轉譯層

主人所提出的雙向銜接／轉譯，是整套方案中價值最高的部分。

它不是一般的圖片描述，也不是讓 MiMo 看完圖片後直接產出一段任意 Shader。

而是建立美術語義與工程表達之間的映射。

## 10.1 正向轉譯：Visual-to-Code

以手繪風格沙漠機械遺跡為例。

| 視覺特徵 | 工程轉譯 | 優先實作 |
|--------|--------|--------|
| 不規則手繪石材 | 色塊、筆觸、邊緣變化 | 現成材質＋Shader |
| 具有重量感的機械 | 結構比例、支撐及輪廓 | Game-ready Mesh |
| 柔和陰影 | 光照方向、環境光、陰影設定 | Godot Native |
| 色彩和諧 | Palette、明度及飽和度約束 | Material Profile |
| 地面自然變化 | 紋理混合、Decal、噪聲 | 成熟 Shader |
| 有設計感的建築 | 模組、比例、造型語彙 | Kitbash |
| 遠近空間層次 | Camera、Fog、對比度 | Godot Environment |
| 手繪角色外觀 | 輪廓、服裝、材質、紋理 | Rigged Mesh＋貼圖 |
| 戰鬥衝擊感 | Timing、Particles、Animation | Native VFX |
| 畫面統一性 | 全域材質及風格契約 | Art Profile |

AVD-LANE 的工作，是將「好看」這種抽象需求轉換成可以執行、觀察及修改的技術項目。

## 10.2 反向轉譯：Code-to-Visual

當 CNPGP 已經產出遊戲畫面，AVD-LANE 應進行反向分析。

| 實際畫面問題 | 應追查的工程位置 |
|--------|--------|
| 物件無法辨識 | Mesh、輪廓、比例、資產選擇 |
| 像積木或占位物 | Geometry、Asset Family |
| 色彩混濁 | Palette、Lighting、Tonemap |
| 材質像塑膠 | Roughness、Normal、Albedo |
| 缺乏手繪感 | Texture、Projection、Shader |
| 場景空洞 | Composition、Scatter、Set Dressing |
| UI 遮蔽畫面 | HUD Layout、Theme |
| 角色融入背景 | Silhouette、Value Contrast |
| 畫面過度刺眼 | Exposure、Light Intensity |
| 動作僵硬 | Animation、Blend、Timing |

不能在看到物件不可辨識時，只調整曝光或增加 Shader。

必須將缺陷分類到正確的工程責任，才能避免無效修補。

---

# 十一、以 Windforge Expedition 實際失敗畫面進行對照

[![¿Imaginas cruzar el desierto a lomos de un cangrejo armado hasta las pinzas? Esto es justo lo que propone DuneCrawl, que acaba de aterrizar en Steam - PC - 3DJuegos](https://images.openai.com/static-rsc-4/MkF1TCjL4rR0TIyPB7eDKODvPyGlcinEO1LTl3Elf5uOcDgG96LiLngVV0ojuKic0TnJAyW1fYiVYXaEKWghZihq-PhGXMN5lsMTAsCl9JPH9FWpnydzbrSsd6OyGyTZR6BSUdGTF8xA-wTO4RhJ0e2RIo_1qF2bckcvfP23rgcq7e4F5UFbniQJdCwd6YHk?purpose=fullsize)](https://www.3djuegos.com/pc/noticias/imaginas-cruzar-desierto-a-lomos-cangrejo-armado-pinzas-esto-justo-que-propone-dunecrawl-que-acaba-aterrizar-steam)

**原始視覺方向：DuneCrawl**

具象角色、機械結構、手繪材質、完整環境構圖，以及具有一致性的遊戲世界。

外部風格參考，非 Windforge 實作成果。

對照主人提供的 Windforge v0.2.1 畫面，最明顯的問題不是缺少多邊形或 Shader 數量，而是：

| 缺陷 | AVD-LANE 應提出的裁決 |
|--------|--------|
| 大量柱狀及方塊物件 | 缺乏可辨識物件語義 |
| 山體呈現重複條紋 | 材質及幾何造型不足 |
| 場景中央機械不易辨識 | 主體輪廓與結構失敗 |
| 大面積單調棕色地面 | 環境細節及層次不足 |
| 光照呈現過強橘色 | 色彩及光照方向需修正 |
| 黑色 HUD 占據大量畫面 | UI 視覺層級與構圖不足 |
| 整體缺乏成熟世界感 | 資產家族及場景美術整合不足 |

這些是根據畫面可直接觀察的缺陷，不是已透過程式碼隔離實驗確認的根因。

對此畫面的工程處置應為 **REJECT\_VISUAL\_BASELINE**，不得因為遊戲可啟動、資產格式有效、動畫存在或效能達標，就直接升格為美術品質通過。

---

# 十二、建立可重用的美術基礎能力，而不是只保存成功圖片

主人提出的「先確認基礎 Code、函數、算法，再大量延伸」應成為 CNPGP 的重要生產策略。

建議將其映射為現有 AAF-CN Recipe 與 Experience Registry 的一種能力分類：

**Verified Visual Capability（已驗收視覺能力）**

## 12.1 建議優先沉澱的二十種能力家族

| ID | 能力家族 | 主要重用方式 |
|--------|--------|--------|
| VC01 | 色彩與 Palette | Resource／Config |
| VC02 | 手繪材質 | Texture＋Shader |
| VC03 | Toon Lighting | Shader Library |
| VC04 | 輪廓及描邊 | Shader／Mesh |
| VC05 | UV 投影 | Shader Include |
| VC06 | 自然噪聲 | Noise Functions |
| VC07 | 石材及岩壁 | Material Recipe |
| VC08 | 木材及布料 | Material Recipe |
| VC09 | 金屬及鏽蝕 | Material Recipe |
| VC10 | 地形及地表 | Terrain Recipe |
| VC11 | 建築模組 | Mesh／Scene Kit |
| VC12 | 機械組件 | Kitbash Library |
| VC13 | 角色造型 | Rigged Asset Family |
| VC14 | 動畫混合 | Animation Profile |
| VC15 | 植被及風動 | Shader／Scatter |
| VC16 | 場景構圖 | Scene Recipe |
| VC17 | 攝影機 | Camera Profile |
| VC18 | 環境光照 | Lighting Profile |
| VC19 | VFX | Particle／Shader Recipe |
| VC20 | UI 視覺 | Theme／Component |

這二十種是能力分類候選，不是要求 CNPGP 立即從零製作二十套系統。

每個能力家族都必須先進行 SBB，優先取得現有成熟實作。

## 12.2 以手繪石材能力為例

[![Stylized Sandstone Seamless Texture by zames1992d](https://images.openai.com/static-rsc-4/DF5tk2a4LgweiOdGlyMoob3evUOi4VbAK-ZEvTGn_4d-2NfelnIQ4kz-xMbSzFNOEtbA-P46aqwFmHc20GoK9DE9mGf_YRswXzmcmRSoC1FUmPBGa8KgpQALdMRQnRJWeWUWxH0axkZjB4V00lJfZTY5iV0h5tRqIt1d4tu0-lT3SJ5W3uNwNJfy979V_uh1?purpose=fullsize)](https://www.renderhub.com/zames1992d/stylized-sandstone-seamless-texture)

**視覺目標**

造型、色彩、筆觸及材質

[![非現実的な砂岩の岩の 3D モデル](https://images.openai.com/static-rsc-4/x1BuHAH7od_-lvROEJ_fBAYCBBBVoDcYcTWvyGO_gOYItW_iMAxKHkfyrU9PFmNEC8eqp2OxHaoI4U2PmqDrptT9d89-b3676LXuxskbNhMMBr-4uo7Dr-9ihZ5brq2bfLgcJoXI7PvbQ030yjf6Ruys4pwKHJWzAMbiQE2nL42Pik0coTZ9reQ9tD6BtHLI?purpose=fullsize)](https://llllline.com/jp/stylized-sandstone-rock-pack)

**成熟資產**

優先重用 Mesh 與 UV

**MiMo 技術轉譯**

Palette＋Texture Projection＋Edge Variation＋Material

[![Sand Pillar - Download Free 3D model by LowlyPoly \[66031ab\] - Sketchfab](https://images.openai.com/static-rsc-4/0psNFRQQ5_YuTtYHO1fk_D5oltoanELiPhk14oALVWIBK5yhC8grLDVUXKN7k2a6VTW-w45Zkr4sO5nOYqZmBWMr2VE7SSbiyr4l5tkaj9fq5De_wj75YDTmUHyYgaqyKkcWopVZF_t01EJ9zr6ENk4RVy9cqBIMXGL7g6KNIU6qy-XCD99Md_dfziXXdA64?purpose=fullsize)](https://sketchfab.com/3d-models/sand-pillar-66031ab18dfa4979892455996084b280)

石柱變體

[![3D Model Rubble Walls Stone Ruins - TurboSquid 1615414](https://images.openai.com/static-rsc-4/tGJa6Lyz9SogmLOkhIEVakcuw5Gv39aIGpoDsH93HWpoJDbxP9_j-fbLF0B3t4JKJ4gfUHT7vN_Yw5bbERIc-pdG0MjIY9s8-VL-vTSc4P2zfjeG8wc-Q7Uq9aitM2jwfIk0qKsNhEKidu4hQS4oWoAFyC7cky7810MsCMF7c8JJiVKlVPoN9TVTZ2iADWUw?purpose=fullsize)](https://www.turbosquid.com/3d-models/3d-model-rubble-walls-stone-ruins-1615414)

牆體變體

[![Desert Ruins – Lost World Remnants - 3D model by ARTEL_3D \[42ed701\] - Sketchfab](https://images.openai.com/static-rsc-4/Z4Cyfvff8doQ-uXzjouC_ssLdM4CZrEveQLsHjpGV-612xFT-6FukBquWAVd6UtiSRrFlU6mWTDrsQ41nh-Dz6idjYWbTlHUsi22AGel0CjmbIAh3OPoR18gAgDp_AJUseUAfMpAFj3s028KLDyMaVbcghK1cLqhQytNh-cUrxt84ejy7vVX8yQ2r9Xcb5Jk?purpose=fullsize)](https://sketchfab.com/3d-models/desert-ruins-lost-world-remnants-42ed7016454d401fa782d7286b25f082)

拱門變體

以上為外部視覺參考，用於說明能力重用方式，並非本輪已生成的 CNPGP 資產。

只要石材能力完成驗收，後續石柱、牆體、拱門、地板等資產就可以共享同一組材質規則及視覺風格。

但不同物件的 Mesh 及結構仍然必須具備正確語義，不能只將同一個方塊套用不同 Shader。

## 12.3 能力升格的必要內容

每項已驗收視覺能力應保存：

| 欄位 | 用途 |
|--------|--------|
| capability\_id | 能力身份 |
| source\_ref | 成熟技術來源 |
| license\_ref | 權利及授權 |
| code\_digest | 基礎 Code 完整性 |
| recipe\_digest | 生產配方完整性 |
| dependency\_ref | 工具及版本 |
| parameter\_schema | 可調整參數 |
| valid\_parameter\_range | 已確認的有效範圍 |
| reference\_image\_hash | 美術目標 |
| golden\_render\_hash | 已驗收實際畫面 |
| applicable\_profiles | 適用遊戲風格 |
| performance\_budget | 效能限制 |
| regression\_ref | 回歸案例 |
| known\_failure\_modes | 已知失敗模式 |

保存至現有 AAF-CN、GPCR、AIKD 與 Experience Registry 的對應資料結構即可，不需要再建立獨立美術知識資料庫。

---

# 十三、最有效率的美術生產閉環

建議採用 DrawTrace 的研究方向，結合 CNPGP 已有的 Dream Loop、AD-VQA 及 AES 工程閉環。

## 13.1 十個生產階段

| 階段 | 主要工作 | 模型／能力 |
|--------|--------|--------|
| V0 | 美術意圖確認 | Owner／Codex |
| V1 | 生成高品質視覺目標 | GPT Images |
| V2 | 視覺基線鑑定 | MiMo-Pro |
| V3 | 美術技術轉譯及 SBB | MiMo-Pro＋CKRS |
| V4 | 基礎能力試產 | MiMo／DeepSeek |
| V5 | 真實渲染與截圖 | Godot／Blender |
| V6 | 視覺缺陷鑑定及修補 | MiMo-Pro |
| V7 | 基礎能力獨立驗收 | Assure |
| V8 | 大量延伸及遊戲整合 | Flash 模型 |
| V9 | 整體視覺驗收及沉澱 | AVD＋Assure＋AIKD |

## 13.2 基礎能力內部修補迴圈

修補迴圈不能無限制執行。

建議沿用 AES 現行有效的輪次、策略及預算限制。達到上限仍不合格時，應切換成熟素材、修改生產方案或進入 RCA，而不是繼續生成相似的低品質結果。

---

# 十四、何時才需要啟動 MiMo-Pro 美術總監？

不建議每個檔案、每個 Shader 參數、每次 Commit 都調用 MiMo-Pro。

建議設計八個主要美術審核點，映射至現有 AMBP DAG 及 AD-VQA。

| 審核點 | 時機 | 主要審查 |
|--------|--------|--------|
| AG0 | 美術方向確立 | GPT 目標圖及用戶意圖 |
| AG1 | Golden Scene 試產 | 基礎美術可行性 |
| AG2 | Asset Family 完成 | 資產辨識度及風格 |
| AG3 | Visual Vertical Slice | 真實遊戲畫面品質 |
| AG4 | 大量內容生產 | 抽查變體及風格漂移 |
| AG5 | 整體場景整合 | 構圖、光照、UI、VFX |
| AG6 | 動態遊戲審查 | 動畫、戰鬥、視覺可讀性 |
| AG7 | Demo 交付 | 整體美術品質及回歸 |

## 14.1 按事件觸發，而不是固定頻率

| 事件 | 處理方式 |
|--------|--------|
| 新美術風格 | MiMo-Pro |
| 新資產家族 | MiMo-Pro |
| 已驗收資產的普通變體 | Flash＋技術檢查 |
| Shader 小幅參數調整 | 自動回歸＋Flash |
| 攝影機重大變更 | MiMo-Pro |
| Lighting Profile 變更 | MiMo-Pro |
| 角色不可辨識 | MiMo-Pro＋RCA |
| 新增普通場景裝飾 | Flash／抽樣 |
| 非視覺遊戲邏輯修改 | 不調用美術總監 |
| 最終 Demo | MiMo-Pro＋獨立 Assure |

這樣才能將昂貴或較慢的深度視覺推理集中在高價值決策。

---

# 十五、最佳模型分工：四層成本與品質路由

本輪建議不只採用主人原先的雙模型設計，而是建立四層能力路由。

**L3 - GPT Images**

專業視覺創作、概念圖及正式圖片資產

---

**L2 - MiMo-Pro**

美術總監、複雜轉譯、重大缺陷及修補

---

**L1 - MiMo-Flash／DeepSeek-Flash**

大量工程施工、資產延伸、低成本視覺預檢

---

**L0 - Deterministic Tools**

格式、尺寸、碰撞、效能、權利、雜湊及回歸

最底層不需要 LLM 的工作，就不應浪費模型 tokens。

例如檢查圖片尺寸、透明通道、GLB 結構、Shader 編譯、Mesh Bounds、碰撞及效能，都應優先使用現成確定性工具。

只有涉及美術語義、風格、美感及複雜工程轉譯時，才使用視覺模型。

## 15.1 多模型成本試算

以下是可調整的工程預算模型，不是實際生產 Benchmark。

## 混合模型生產成本比較

總模型工作次數

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 100 至 10000
>
> **調整幅度：** 100

MiMo-Pro 工作占比

**%**

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 0 至 100
>
> **調整幅度：** 5

大量施工模型

- MiMo Flash
- DeepSeek Flash 離峰
- DeepSeek Flash 尖峰
目前的選取項目無法使用。

每次輸入 tokens

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 5000 至 100000
>
> **調整幅度：** 5000

每次輸出 tokens

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 1000 至 20000
>
> **調整幅度：** 1000

---

全部使用 MiMo-Pro

# \$

混合模型路由

# \$

全部 Pro

混合路由

## %

使用官方未快取即時 API 費率，假設不同模型每次使用相同 tokens，未包含重試、圖片生成、工具及模型品質差異。

實際成本最佳化應追求的是：

$$
\text{有效生產成本}=
\frac{\text{推理費用＋工具費用＋返工成本}}
{\text{通過驗收的資產數量}}
$$

而不是只比較每百萬 tokens 價格。

---

# 十六、如何避免美術總監自己產出、自己驗收？

這是本輪架構中必須強制修正的問題。

主人希望 MiMo-LANE 同時負責基礎 Code 設計、審核及修補，這在生產過程中合理，但在最終品質裁決時會產生自我評價偏差。

建議保留一個專屬 AVD-LANE，內部分成三種工作模式，而不是建立三個永久 Agent。

| 工作模式 | 責任 | 權限 |
|--------|--------|--------|
| DESIGN | 美術轉譯、Code、函數、配方 | 提出候選 |
| CRITIC | 真實畫面審查及修補建議 | 拒絕或提出缺陷 |
| ASSURE | 最終獨立驗收 | 交由既有 FDE Assure |

其中 DESIGN 與 CRITIC 可以使用 MiMo-Pro，但應使用不同任務上下文。

最終 ASSURE 則應由沒有參與該次施工的審查者執行，必要時採用不同模型進行交叉鑑定。

不同模型不必然等於獨立審查；同模型不同上下文也不能保證消除共同偏差。因此，還需要固定評估標準、真實畫面證據及負面案例。

## 16.1 建議的審查輸出

不應只要求 MiMo 輸出：

「這張圖片很好看，評分 85 分。」

應要求它產出結構化、可定位、可執行的缺陷報告。

例如以下是候選資料格式：

```json
{
  "review_type": "visual_critic",
  "subject_build_digest": "...",
  "reference_image_digest": "...",
  "verdict": "REJECT",
  "findings": [
    {
      "dimension": "semantic_recognizability",
      "severity": "blocking",
      "object_id": "mobile_workshop",
      "observed_defect": "indistinct silhouette",
      "evidence_ref": "capture/frame_012.png",
      "suspected_layer": "mesh_and_composition",
      "repair_objective": "recognizable mechanical structure",
      "reuse_first": true
    }
  ],
  "required_recheck": [
    "silhouette",
    "gameplay_camera",
    "scene_integration"
  ]
}
```

這只是候選契約範例，不是已存在的 CNPGP Schema。

其中 `suspected_layer` 不能直接視為已確認根因；正式 RCA 仍需實際工程證據。

---

# 十七、AD-VQA 美術品質 Oracle 必須同步升級

只增加 MiMo-Pro 而不修改現有美術驗收方法，仍然不足以解決 v0.2.1 的問題。

建議將現有 AD-VQA 擴充為下列十二項視覺評估維度，並映射至既有 PDQS，而不是新增第二套互相競爭的品質分數。

| 維度 | 建議權重 | 評估內容 |
|--------|--------|--------|
| 具象辨識度 | 15% | 物件能否正確辨識 |
| 造型及輪廓 | 12% | 角色及物件外形 |
| 風格一致性 | 12% | 統一美術語彙 |
| 參考目標符合度 | 10% | 原始視覺意圖 |
| 構圖及空間層次 | 10% | 場景配置 |
| 材質及紋理 | 8% | 表面視覺 |
| 光照及色彩 | 8% | 整體光色 |
| 遊戲可讀性 | 8% | 戰鬥及資訊辨識 |
| 細節豐富度 | 5% | 場景內容 |
| UI 美術 | 5% | 介面層級 |
| 動態視覺 | 5% | 動畫及 VFX |
| 原創辨識度 | 2% | 整體視覺特色 |

上述權重是本輪提出的候選配置，並非已校準的業界標準。

## 17.1 新增不可被平均分數抵銷的視覺硬缺陷

建議將以下條件映射到既有 Hard Gates 及 Q06 美術品質要求：

| Hard Defect | 裁決 |
|--------|--------|
| 核心角色或物件不可辨識 | REJECT |
| 大量明顯占位素材 | REJECT |
| 主要畫面嚴重偏離已核准風格 | REJECT |
| 遊戲資訊因美術而不可讀 | REJECT |
| 核心動畫或視覺表現缺失 | REJECT |
| 使用概念圖冒充 Runtime 畫面 | REJECT |
| 審查證據與實際 Build 不一致 | REJECT |
| 缺乏必要畫面證據 | HOLD |

這樣就不會再出現核心美術不可辨識，但透過其他技術項目取得高平均分數的情況。

---

# 十八、如何進行真正的美術模型資格化？

MiMo-Pro 的價格、模態及結構化輸出已具備官方證據，但它的遊戲美術審美能力不能單靠通用模型排名決定。

建議建立一組很小、可重用的 CNPGP Visual Qualification Set，直接借用 GameAtlas、GameDevBench 及現有 CNPGP 回歸方法。

不需要自行訓練模型，也不需要新建大型 Benchmark。

| 評估案例 | 評估能力 |
|--------|--------|
| 高品質目標圖與占位畫面 | 明顯美術缺陷辨識 |
| 正確及錯誤角色輪廓 | 語義辨識 |
| 相同 Mesh 不同材質 | 材質審查 |
| 相同場景不同光照 | 光照及構圖 |
| 正確及錯誤 UI | 可讀性 |
| 動畫正常及異常影片 | 動態視覺 |
| 成熟 Shader 選擇 | 技術美術轉譯 |
| 已知缺陷與修補結果 | 修補有效性 |
| 跨遊戲未見資產 | 泛用性 |
| 交換圖片比較順序 | 審查偏差 |

其中主人提供的 Windforge v0.2.1 截圖，應成為一項固定負面案例。

**任何將這張畫面直接評定為專業美術完成的模型，都不應取得 CNPGP 美術總監的正式品質裁決資格。**

模型資格化的目的不是尋找最高通用分數，而是找到最適合 CNPGP 真實任務的模型。

---

# 十九、最小工程改造方案

## 19.1 CNPGP 現有 Skills 的擴充

| 現有 Skill | 新增或擴充責任 |
|--------|--------|
| `cnpgp` | AVD-LANE 准入及路由 |
| `cnpgp-game-design` | 美術意圖與視覺目標 |
| `cnpgp-ambp-domain` | Visual Contract、審核點 |
| `cnpgp-procedural-assets` | 基礎美術能力及候選 Code |
| `cnpgp-game-runtime` | 試產、真實渲染、整合 |
| `cnpgp-experience` | 美術總監領域責任 |
| `cnpgp-observatory-qa` | 多模態視覺審查 |
| `cnpgp-evolution` | 成功能力及缺陷經驗重用 |

建議以 `cnpgp-experience` 承擔美術總監主要領域契約，再由其他現有 Skills 配合。

不建議建立第九個獨立美術外掛。

## 19.2 AES 的最小擴充

AES 不需要加入遊戲美術專用算法。

它只需透過現有通用契約管理：

| AES 責任 | 擴充內容 |
|--------|--------|
| TRC | 外部多模態 Provider 准入 |
| JIT | 任務觸發及模型路由 |
| Grant | 圖片、程式碼及 API 使用權限 |
| Lease | 美術工作包隔離 |
| RCC | 美術完成義務 |
| Assure | 不可自產自驗 |
| Budget | Token、費用、重試上限 |
| AIKD | 經驗重用 |

MiMo 官方已提供 OpenAI-compatible 與 Anthropic-compatible API 形式。\[[Xiaomi MiMo Home](https://mimo.mi.com/models/en-US/mimo-v2.6-pro?utm_source=chatgpt.com)\]

因此，應優先重用現有相容 SDK 或 Provider Adapter，而不是自行設計新的模型通訊協議。

但 Codex 是否能在現行 Native Subagent 中直接指定 MiMo 模型，與 MiMo 本身是否提供相容 API，是兩件不同的事情。

在尚未取得宿主直接支援證據前，建議將 MiMo 作為 AES 授權的外部 Provider Tool，而不是宣稱它已經是 Codex 原生子代理。

---

# 二十、建議實作階段及優先級

| 階段 | 工作 | 優先級 | 完成標準 |
|--------|--------|--------|--------|
| M0 | MiMo／DeepSeek Provider 能力核查 | P0 | 真實圖片輸入及結構化輸出 |
| M1 | AVD-LANE 責任與權限契約 | P0 | AES 唯一控制面 |
| M2 | GPT 視覺基線 | P0 | 合格目標圖 |
| M3 | ShaderStory 等技術重用 | P0 | SBB 決策及實際消費 |
| M4 | 基礎美術能力試產 | P0 | Golden Asset Family |
| M5 | Render-Grounded Revision | P0 | 真實紅→修補→綠 |
| M6 | AD-VQA 語義硬門檻 | P0 | 拒絕既有低品質案例 |
| M7 | Visual Vertical Slice | P0 | 真實高品質代表場景 |
| M8 | Flash 大量生產及抽查 | P1 | 風格一致的資產變體 |
| M9 | AIKD／Experience 沉澱 | P1 | 已驗收能力可重用 |
| M10 | 跨遊戲 Holdout | P1 | 泛用美術生產證據 |

最重要的工程順序是：

**先完成一個真正具有專業美術辨識度的代表場景，再大量擴展整款遊戲。**

不要再次先完成三個區域、幾十項功能及大量測試，最後才發現基礎美術完全不符合原意。

---

# 二十一、綜合價值及可落地性鑑定

以下是基於架構、已取得的技術證據及整合複雜度作出的定性工程裁決，不是實測評分。

| 評估項目 | 鑑定 | 理由 |
|--------|--------|--------|
| 符合用戶原意 | 極高 | 直接處理美術與 Code-Native 落差 |
| 架構相容性 | 高 | AES 已具備控制面 |
| 技術可落地性 | 高 | 已有視覺 API、引擎及 Shader 工具 |
| 外部方法成熟度 | 中高 | 有多項研究及現成技術資源 |
| 美術品質改善價值 | 極高 | 引入真正的視覺回饋 |
| 成本控制價值 | 高 | JIT、快取、Flash、能力重用 |
| 自主化價值 | 高 | 降低持續人工美術指導 |
| 跨遊戲泛用價值 | 高 | 美術能力家族可重用 |
| MiMo 專業審美優勢 | 尚未證實 | 缺少本領域模型對照 |
| 整體實作完成度 | 未實作驗證 | 本輪為研究及規劃 |

## 與其他方案比較

| 方案 | 工程裁決 |
|--------|--------|
| 單一 DeepSeek 全程製作 | 不作為唯一美術生產方式 |
| GPT 圖片＋DeepSeek 直接施工 | 可用，但缺乏專業監督 |
| 全程使用 MiMo-Pro | 不必要，未充分利用成本路由 |
| 自建完整美術模型及工具鏈 | 不採用 |
| 只使用成熟素材庫 | 保留，但缺少原創風格轉譯 |
| GPT＋AVD-LANE＋Flash＋SBB | **優先推薦** |

---

# 二十二、CKRS 研究執行狀態與證據限制

本輪已實際使用指定 CKRS-0.6.0 外掛的 Research、Technical Investigation、Knowledge Search Skills，並進行最新公開資料檢索、兩個 GitHub Repository 的直接讀取，以及本地專案藍圖相關內容核查。

| 研究項目 | 執行狀態 |
|--------|--------|
| CKRS 三項 Skills | 已讀取 |
| 2026/11/01 後公開資料搜尋 | 已執行 |
| MiMo 官方模型及價格 | 已取得 |
| DeepSeek 最新官方價格及能力 | 已取得 |
| DrawTrace／GenByCode | 已取得研究摘要 |
| GameAtlas | 已取得研究摘要 |
| GameFactory-3A | 已取得評估文件 |
| ShaderStory | 已取得近期發布及社群資料 |
| Godot Visual Quality Skills | 已取得專案資料 |
| CNPGP v0.2.2 | 已直接核查 README 及 QA Skill |
| AES v0.10.0 | 已直接核查 README |
| 全域升級藍圖 | 已進行相關原文定位 |
| 全部十份附件逐條語義審計 | 未完成 |
| CKRS CLI／正式 DAG 收據 | 未取得可執行入口 |
| CKRS Evidence Verify | NOT\_RUN |
| MiMo／DeepSeek 實際 API 調用 | NOT\_RUN |
| DrawTrace 完整實作及授權核查 | 未完成 |
| CNPGP 實際美術修補 | NOT\_RUN |

本輪正式研究狀態為 `LIMITED`，不能宣稱 CKRS 完整證據驗證通過。

近期研究已支持視覺回饋、獨立評論者、分階段生產及混合美術生成方向；但尚未建立涵蓋所有技術社群、影片及工具近兩個月熱度變化的完整統計，也未取得足以證明 MiMo-Pro 是全球最佳遊戲美術監督模型的獨立實測。

AVD-LANE 名稱、十二項責任、二十項美術能力分類、八個審核點及候選權重，均為本輪提出的工程設計，尚未經主人正式授權寫入 AMBP。本輪沒有修改任何 Repo 或產生 API 費用。

---

# 二十三、最終裁決

主人提出的美術視覺總監督 LANE，應當成為 CNPGP 下一輪重大能力升級的優先項目。

但最佳方案不是單純新增一個使用 MiMo-Pro 的 Agent，而是同時完成以下六項關鍵改造。

## 最值得採納的核心生產公式

## CNPGP Visual Production

**GPT Images**

專業美術創作

**MiMo-Pro AVD-LANE**

專業美術監督及雙向轉譯

**CKRS × SBB × Mature Art Libraries**

成熟技術及資產重用

**DeepSeek／MiMo Flash**

低成本大量工程生產

**Render-Grounded Revision**

實際畫面鑑定及修補

**AES × Independent Assure × AIKD**

唯一工程閉環、獨立驗收及能力沉澱

這套架構最有價值的地方，是讓 CNPGP 不再只會「使用程式碼生成某些畫面」，而是逐步取得**能夠理解美術、實現美術、鑑定美術、修補美術，並持續重用已成功美術能力的工程生產體系**。

同時保留 Code-Native 的可控、可修改、可追蹤及可重建優勢，又不犧牲專業圖片生成模型與成熟美術資產的品質優勢。

這才是我認為最符合主人原始設計目標、成本要求及自主遊戲生產願景的升級方向。

## Prompt:
2026/12/22 下午8:19:37

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
目前" [https\\://github.com/shw097-team/CNPGP]"的實作已經有更新升級修補版 CNPGP v0.2.2，你必須重新對REPO 進行深度研究分析+交叉比對+鑑定評估，是否已經把《CNPGP × AES 全域升級藍圖》&「本頁全篇對話與CNPGP有關內容 & 《CNPGP_升級_討論》」（包含所有CNPGP的用戶設計原意、需求、痛點、要求、目標、技術選型、欲整合導入工具、決策紀錄）都落地實作完成了?

你必須再整合前回合提出有關「AI美術視覺」的CNPGP升級相關全部規劃，進一步提出完整可行的方案。\
"\
\
任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索「AI美術視覺」相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」、「CNPGP REPO」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的「AI美術視覺」工程評估 / 鑑定 / 規劃。
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/22 下午8:19:44 · gpt-6-2

> **讀取能力註冊表內容**
>
> 
>
> **正在擷取機器摘要設定**
>
> 
>
> **擷取並整理 CNPGP、AMBP-R7、能力註冊及 AES 文件資訊**
>
> 
>
> **擷取 CNPGP v0.2.2 發行說明**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨12⁩ 個網站⁩**
>
> 
>
> **擷取稽核資料與程式碼並檢查驗證規準**
>
> 
>
> **擷取 Blender AAF3D 產生器程式碼**
>
> 
>
> **擷取稽核發現資料**
>
> 
>
> **檢查檔案並擷取文件標題**
>
> 
>
> **檢查檔案並擷取文件標題**
>
>
> **已執行工作**
>
> 
>
> 處理時間為 49s

# CNPGP v0.2.2 全域落地鑑定暨 AI 美術視覺升級研究報告

**鑑定基準：2026 年 12 月 22 日**

本輪必須將兩種不同的完成度分開鑑定：

- **工程架構落地完成度**：CNPGP 是否已經具備原始藍圖要求的生產流程、工具整合、工程控制、品質驗收及雙 LOOP 演化能力。
- **實際遊戲生產能力完成度**：CNPGP 是否真正能夠自主產出符合用戶原意、具有專業美術品質、遊戲手感及完整可玩性的遊戲作品。

即使第一項取得全部本地工程驗收，也不能直接推導第二項已經完成。

尤其是前回合提出的 GPT Images、美術視覺總監督 AVD-LANE、MiMo 多模態模型、Code-Native 美術雙向轉譯及視覺能力重用方案，必須獨立納入本輪需求基線，不能僅憑既有 AMBP r7 的驗收結果判定已經落地。

## 一、最重要的鑑定結果：v0.2.2 尚未達成全域落地完成

這一次不需要僅依靠外部推論來判斷。

CNPGP v0.2.2 的正式 Release 文件本身，已經明確承認仍存在尚未完成的工程義務，並且明文限制不得將本版描述為全域完成。

原始證據：[github.com](https://github.com/shw097-team/CNPGP/blob/main/RELEASE-v0.2.2.md?utm_source=chatgpt.com)。

因此，本輪可以作出高信心度的否定裁決：

# 全域落地完成

(未達成)

| 鑑定範圍 | 裁決 |
|--------|--------|
| v0.2.2 主用版本發布 | 已完成 |
| AMBP r7 本地工程驗收 | Repo 記錄已通過 |
| 全域升級藍圖全部工程義務 | 未完成 |
| 全部原始需求的獨立證據閉環 | 未完成 |
| 全部工具及能力的實際資格化 | 未完成 |
| 最新 AES v0.10.0 完整整合驗收 | 現有證據不足 |
| 專業美術視覺生產能力 | 尚未建立充分驗收證據 |
| 前回合 AVD-LANE 升級方案 | 尚未取得落地證據 |
| 專業 Steam Demo 品質 | 未取得充分證據 |

這不是否定 v0.2.2 的工程成果，而是將**版本發布成功、工程局部驗收成功、完整產品能力達成**三種不同狀態正確分離。

## 二、v0.2.2 實際完成了哪些升級？

### 2.1 現行版本與技術基線

| 項目 | CNPGP 現行基線 | AES 現行基線 |
|--------|--------|--------|
| Product Version | 0.2.2 | 0.10.0 |
| AMBP | 2026.12.22-r7 | 2026.12.22-r11 |
| Blueprint Compiler | 0.4.0 | 0.4.0 |
| FDE Stack | 0.2.0 | 0.2.0 |
| CKRS | 0.6.0 | 0.6.0 |
| CNPGP 實際驗收使用的 AES | 0.9.0／r10 | 最新為 0.10.0／r11 |
| 證據範圍 | TEST\_ENV\_ONLY | TEST\_ENV\_ONLY |

原始來源：[github.com](https://github.com/shw097-team/CNPGP/blob/main/RELEASE-v0.2.2.md?utm_source=chatgpt.com)、[github.com](https://github.com/shw097-team/CNPGP/blob/main/AMBP/machine/machine_summary.json?utm_source=chatgpt.com)、[github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com)。

此處已發現第一項版本整合缺口：**CNPGP 最新發布版的驗收基線仍然是 AES 0.9.0，而非最新 AES 0.10.0。**

這不代表兩者不相容，但目前不能將 0.9.0 的整合驗收直接繼承為 0.10.0 的驗收成果。

### 2.2 v0.2.2 的工程成果

AMBP 需求

# 63

Acceptance Cases

# 83

DAG Tasks

# 56

Lifecycle Receipts

# 100

GPCR Capabilities

# 23

Repo 記錄 pytest 通過

# 90

v0.2.2 的主要新增成果，集中在以下五個方向：

| 升級領域 | 實際成果 |
|--------|--------|
| 現況真理修補 | 修正舊版 AMBP、過期 digest、錯誤品質門檻 |
| 歷史版本保護 | 還原遭覆寫的 v0.2.0 發布資產 |
| GPCR 能力層 | 新增能力 Registry、Schema、驗證器 |
| 工具身分一致性 | 建立 Provider Identity Crosswalk |
| 發布及證據一致性 | 修補 Manifest、Handoff、Machine Summary 等問題 |

其餘 Godot 遊戲、雙美術 Profile、Windforge、75 條 QA 命令、9 個 AES Work Package E2E 等成果，主要是繼承 v0.2.1 已有的施工成果。

**因此 v0.2.2 的主要性質是工程真理、能力登錄、追溯性與發布治理修補版，而不是一次全面的 AI 美術生產能力升級。**

---

## 三、Repo 已經承認的九項重大殘留缺口

這是本輪鑑定最重要的直接證據。

v0.2.2 Release 文件的 Known residuals 章節，明確列出以下尚未完全閉環的問題：

| ID | Repo 記錄的缺口 | 對全域完成度的影響 |
|--------|--------|--------|
| R-A1 | 33 項 U-T 缺少獨立 Raw Evidence | 無法證明全部升級回歸均獨立完成 |
| R-A2 | Case／Task Traceability 模板化 | 需求與實際驗收關係不足 |
| R-A3 | 83 項驗收中有 64 項屬歷史基線 | 不能全部視為本版新增獨立驗收 |
| R-B1 | SBB Decisions 不符合 Domain Schema | 重用決策契約不完整 |
| R-B2 | Provider Schema 未被實際使用 | Provider 登錄與執行約束尚有落差 |
| R-B3 | 授權覆蓋率 63.64%，3 項 DEFER | 工具能力尚未全面閉環 |
| R-C1 | Lifecycle 證據存在模板化 | 100 項收據不等於 100 項完整能力 |
| R-D1 | Checkrun Contract 殘留舊 HOLD | 現況契約仍有不一致 |
| R-D2 | Docs／Timestamp／Skills 殘留 | 文件與工程真理尚未完全對齊 |

**83 項 Acceptance Cases 的歷史來源分布**

# 77.1%

屬於歷史驗收基線

64 項歷史基線 19 項其他案例

此比例描述驗收案例來源，不代表 77.1% 的測試失敗或未執行。

---

**RFCC Capability Gates**

# 9/10

Repo 記錄通過

未通過項目：License Coverage。

### 3.1 為何 `open_cr=[]` 不能證明全域完成？

現行 `AMBP/machine/machine_summary.json` 確實記錄：

```json
"open_cr": []
```

但 Release 同時保留上述九項殘留缺口。

兩者不一定構成邏輯矛盾：CR Register 與 Residual Findings 可以是不同的追蹤範圍。

然而，不能以 CR Register 已清空為理由，推導全部原始需求及工程缺陷都已完成。

**CR 關閉、需求完成、證據充分、實際產品品質，是四種必須分開管理的狀態。**

---

## 四、深入程式碼與證據後，發現比版本文件更重要的問題

### 4.1 GPCR 已經落地，但仍屬於結構性能力登錄

本輪直接讀取了：

- [github.com](https://github.com/shw097-team/CNPGP/blob/main/stack/capability-registry.json?utm_source=chatgpt.com)
- [github.com](https://github.com/shw097-team/CNPGP/blob/main/scripts/verify_capability_registry.py?utm_source=chatgpt.com)

目前的 23 項 GPCR Capability 確實存在，驗證器也確實會檢查能力 ID、Provider 參照、Evidence 檔案存在性、BUILD\_DELTA 理由及 DEFER 重新啟用條件。

但這些檢查與實際能力品質仍有區別。

例如 `geometry.generate` 的證據指向 Blender 生成器與 GLB 報告；這證明存在幾何資產生成能力，不代表該能力已能生成專業美術造型。

同理，`material.generate` 指向 Godot Shader，不能單憑 Shader 存在就判定具備成熟的手繪美術表現。

### 4.2 SBB 與 Provider 資格化仍有實質契約缺陷

直接讀取 [github.com](https://github.com/shw097-team/CNPGP/blob/main/research/audit-v021-2026-12-22/findings.json?utm_source=chatgpt.com) 後，取得更精確的數據：

| 缺陷 | 實際記錄 |
|--------|--------|
| 需求追溯涉及的 DAG Tasks | 僅 9/56 |
| Acceptance Oracle 文字與 Sources Expected 不同 | 52/83 |
| r7 重新驗證案例 | 19/83 |
| 不符合 Acquisition Decision Schema 的 SBB Decisions | 9 |
| Provider Registry 項目 | 267 |
| Toolchain Lock Providers | 17 |
| Lifecycle Detail Templates | 8 |
| 共用三項參照的 Lifecycle Receipts | 45 |

其中九份 SBB Decisions 被記錄為不符合 `contracts/domain/acquisition-decision.schema.json`，而且其 `Qualified` 狀態與 Registry 中零個正式 Qualified Provider 的狀態不一致。

這表示 CNPGP 已經具有 SBB 執行機制，但仍需要完成**能力選擇、Provider 資格、實際調用、權利與證據的語義閉環**。

---

## 五、AI 美術生產能力的實際程式碼鑑定

### 5.1 目前 3D 資產生成器的根本能力範圍

本輪直接讀取：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/generators/blender/aaf3d_generator.py?utm_source=chatgpt.com)

Blob SHA：`7957d515a3688103460b2c2b3b3072273b2a08cd`

其程式開頭明確定義自身為 deterministic low-poly GLB generator，並刻意不讀取外部 Mesh、圖片及網路資源。

實際包含的基礎幾何生成函數有：

```python
add_cube(...)
add_uv_sphere(...)
add_cone(...)
add_cylinder(...)
```

角色與敵人則由這些幾何基本體組合而成，例如：

```python
build_scout(...)
build_hound(...)
build_sentry(...)
build_colossus(...)
```

這是合理的原型資產生成技術，具備可重建、可追蹤、可參數化的優點。

但是它也解釋了為什麼主人先前看到的遊戲畫面具有明顯的幾何占位物特徵。

**目前生成器的實作路徑，與主人要求優先使用成熟美術資產、GPT 高品質圖片、專業造型及外部現成能力的最新設計原意，存在明確差異。**

不能再將純幾何程序生成視為唯一或預設的正式美術生產方式。

### 5.2 PDQS 美術高分的證據問題

本輪直接讀取：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/evidence/windforge/pdqs/reviewer-A.json?utm_source=chatgpt.com)

該審查收據確實記錄：

| 項目 | Reviewer A7 |
|--------|--------|
| Q06 美術品質 | 84 |
| Q12 整體品質 | 87 |
| Q04 遊戲手感 | 88 |
| Q07 動畫及影音 | 87 |
| 加權總分 | 86.99 |
| Hard Gates | 15/15 PASS |

但同一份收據的扣分說明亦明確承認：

- 美術以低多邊形程序幾何及 256px 程序貼圖為主，細節層次有限。
- 動畫僅四種片段，音訊偏原型。
- 缺少完整可點選選單、按鍵重綁及語系切換。
- 內容短，遭遇形式相似。
- 存在 150ms 單次 Frame Spike。

收據的主要證據則包括檔案雜湊、GLB 驗證、動畫數量、RGB 差異、非空白畫面、執行事件及效能指標。

這些都是有價值的工程證據，但不足以單獨證明專業美術品質。

## 目前的品質證據斷層

**資產技術有效性**

GLB、Shader、動畫、格式及雜湊

**實際渲染及遊戲執行**

GPU、截圖、遊戲事件及效能

---

**專業美術語義與美感**

辨識度、造型、構圖、藝術風格及成熟度

**實際用戶意圖符合度**

與核准的高品質美術目標進行直接比較

本輪取得的審查收據沒有提供足以獨立重建 Q06＝84 這項審美裁決的逐圖語義分析及評分錨點。

因此，正確處置不是任意否定所有 PDQS 分數，而是將目前美術品質分數限定在既有本地評估範圍，並對專業美術品質重新建立更具辨別力的驗收方法。

---

# 六、與全域升級藍圖的完整能力域交叉比對

本輪將原始藍圖的生命週期、技術架構、方法論、工具選型、品質要求及雙 LOOP，與目前 Repo 已取得的實作證據進行分層比對。

以下使用五種裁決狀態：

| 狀態 | 定義 |
|--------|--------|
| 已落地 | 有對應實作及本地執行證據 |
| 局部落地 | 有實作，但能力或驗收範圍不足 |
| 結構落地 | 已有契約、Registry 或驗證器 |
| DEFER | Repo 明確延後 |
| 未證實 | 尚未取得充分落地證據 |

## 6.1 全生命週期二十個能力域

| 原始藍圖能力域 | v0.2.2 鑑定 | 主要剩餘問題 |
|--------|--------|--------|
| D01 用戶意圖理解 | 局部落地 | OIRP 原意追溯完整性 |
| D02 研究及 SBB | 局部落地 | Schema、資格及消費證據 |
| D03 核心玩法設計 | 已落地 | 現有遊戲樣本範圍 |
| D04 內容及敘事設計 | 局部落地 | 專業內容深度 |
| D05 美術、UX、影音設計 | 局部落地 | 美術原意轉譯 |
| D06 技術架構及 AMBP | 已落地 | AES 最新版本對齊 |
| D07 Graybox 原型 | 已落地 | 泛用生產能力 |
| D08 Vertical Slice | 局部落地 | 專業視覺品質 |
| D09 遊戲 Runtime | 已落地 | 複雜物理及導航延後 |
| D10 美術資產生產 | 局部落地 | 成熟資產及混合生成 |
| D11 Rig、動畫、影音、VFX | 局部落地 | 動畫品質及複雜度 |
| D12 內容大量生產 | 局部落地 | 資產家族及變體品質 |
| D13 美術整合 | 局部落地 | 專業美術視覺 Oracle |
| D14 遊戲體驗及手感 | 局部落地 | 語義品質證據 |
| D15 E2E QA | 局部落地 | 33 項升級回歸證據 |
| D16 效能、權利、安全 | 局部落地 | 授權覆蓋及硬體範圍 |
| D17 整體品質鑑定 | 局部落地 | PDQS 審美校準 |
| D18 Build 及封裝 | 已落地 | 發布產品範圍限制 |
| D19 Steam Store Kit | 局部落地 | 不等於 Steam-ready |
| D20 交付、重用及演化 | 局部落地 | 自然遊戲 Dogfood 閉環 |

這是能力域層級的研究裁決，不是已完成原始 100 項義務逐條重新執行的驗收報告。

## 6.2 原始核心架構與方法論

| 原始設計要求 | 鑑定 |
|--------|--------|
| AES 唯一工程控制面 | 已保留 |
| CNPGP Game-neutral Core | 已保留 |
| 八個專業 Skills | 已保留 |
| PA-ASES 真實 AMBP Compiler | 已落地 |
| CKRS 全生命週期研究 | 局部落地 |
| SBB 全生命週期重用 | 局部落地 |
| AAF-CN 資產生產 | 已有本地實作 |
| GPCR 能力層 | 結構落地 |
| Observatory 真實畫面 | 已有本地實作 |
| Multi-Oracle | 局部落地 |
| PDQS 60 項品質要求 | 已有執行及評估機制 |
| AD-VQA 專業美術鑑定 | 語義品質證據不足 |
| LOOP A 遊戲生產 | 已有本地 E2E |
| LOOP B 引擎演化 | 已有基礎，完整自然演化未證實 |
| AIKD／Experience 重用 | 完整跨遊戲效益未證實 |
| 一句話到專業完整 Demo | 未證實 |

## 6.3 原始工具鏈整合程度

原始全域升級藍圖並沒有要求將所有外部工具無條件安裝，而是要求按照能力、實際任務、成熟度及 SBB 決策進行 JIT 整合。

因此，不能將尚未安裝所有工具視為缺陷；真正的缺陷是：

**當遊戲生產已經出現明確能力不足時，系統仍未有效利用成熟外部輪子解決該不足。**

例如 Windforge 已經存在美術品質不足的問題，此時成熟角色模型、手繪貼圖、Shader Library、動畫素材及美術生成模型，就不應繼續停留在一般候選清單。

---

# 七、2026 年 11 月以後最新 AI 美術視覺研究

本輪重新執行公開網路搜尋後，取得數項與 CNPGP 下一階段升級直接相關的研究及開源方案。

其中有一個比前回合更值得注意的現成整合方案：**ref2game-godot**。

## 7.1 GenByCode × DrawTrace

[arxiv.org](https://arxiv.org/abs/2612.18142?utm_source=chatgpt.com)

2026 年 12 月 11 日發布

研究將 Coding Agent 與專業圖片生成模型放在統一評估框架下比較。

結果支持三項重要結論：

- Coding Agent 在結構化圖形及長期可修改性方面具有優勢。
- 專業圖片生成模型在藝術圖像、美感及生成成本方面仍具優勢。
- 獨立視覺評論者及渲染結果驅動的修補，有助於改善程序化視覺生成。

研究中的 DrawTrace 在特定 GPT-6.1 Sol 實驗下，降低了 76.3% 的 Token 使用量，同時改善整體評估分數 1.78%。\[[GenByCode: Can Coding Agents Do the Job of Image Generation Models?](https://arcxiv.org/abs/2612.18142?utm_source=chatgpt.com); [GenByCode: Can Coding Agents Do the Job of Image Generation Models?](https://zga-arxiv.unionpdf.com/abs/2612.18142?utm_source=chatgpt.com)\]

### 對 CNPGP 的裁決

採納 DrawTrace 的核心方法，但不直接建立第二套 Harness。

應將以下能力映射至現有架構：

| DrawTrace | CNPGP × AES |
|--------|--------|
| Adaptive Representation | AAF-CN＋GPCR |
| Multimodal Memory | AIKD＋Experience Registry |
| Independent Visual Critic | AVD-LANE＋Assure |
| Render-Grounded Revision | Observatory＋FDE Execute |
| Iterative Revision | LOOP A／B |

最重要的是，該研究提供了反對純 Code-Native 圖像生成策略的實證理由。

**Code-Native 應控制美術生產流程，而不應限制所有美術資產都必須由基礎程式碼從零生成。**

## 7.2 GameAtlas

[arxiv.org](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)

2026 年 11 月 26 日發布

研究涵蓋八個遊戲開發階段、91 項可獨立驗證的任務，重點在於視覺程式設計及空間推理。

最高分模型在多輪提交後仍只有 69.10 分，初次提交則為 55.95 分。\[[GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arcxiv.org/abs/2611.36351?utm_source=chatgpt.com)\]

**GameAtlas 最高分模型表現**

初次提交

**55.95**

最終提交

**69.10**

研究基準滿分 100；不是 CNPGP 實測分數。

這支持主人先前提出的策略：先將美術能力分解成獨立可驗證的基礎能力，完成驗收後再大量延伸。

## 7.3 GameFactory-3A

[github.com](https://github.com/OpenDCAI/GameFactory-3A?utm_source=chatgpt.com)

本輪重新取得的專案文件顯示，該框架已涵蓋圖片、3D 資產、動作、影音及多引擎整合，並展示 Godot、Unity、Unreal、Blender、Three.js 等遊戲成果。

其實際展示採用的資產來源包括 Meshy、Hunyuan3D、Mixamo、外部素材及引擎資產庫，而非全部從基礎幾何程式碼生成。\[[GameFactory-3A/README.md at main · OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A/blob/main/README.md?utm_source=chatgpt.com)\]

### 對 CNPGP 的裁決

優先借用其資產生產及整合能力，包括：

| 能力 | 採納方向 |
|--------|--------|
| Image Generation | GPT Images Provider |
| Image-to-3D | 外部成熟 Provider |
| Rigging | 成熟自動綁骨流程 |
| Motion | 既有動畫庫及 Retarget |
| VFX | 引擎原生效果及可執行配方 |
| GameBench | 資產、整合、精修分階段評估 |

不採納其完整控制框架，避免與 AES 重複。

---

# 八、新發現：ref2game-godot 是高度符合用戶原意的現成方案

[![Abyss Environment Art](https://images.openai.com/static-rsc-4/V7wK9e7BVXXoOMteEf1K0C4jfpbK37woPTIOp-6LNguBfhAHyDLZV42vJlQgfLEvY2HL8E2GwLUCRLZEpcg45SyJCRIYYEXV2DzVd7NdhpjlZDdjU5N8TpJTlbGKfj9NMy2awYGJsYv8tN7kyxXAUgIfWINKbwL-zpdnKpP0JCYLkXRDeC7LX6uDL9gOgI7u?purpose=fullsize)](https://alanocull.com/topic/abyss_environment_art)

**[github.com](https://github.com/nik48rus/ref2game-godot?utm_source=chatgpt.com)**

MIT · Reference-to-Game · Blender × Godot

以參考截圖、遊戲影片或概念圖作為起點，透過 Blender 生產資產，再於 Godot 中執行遊戲及視覺驗收。

其公開 README 描述了以下流程：

- 分析參考圖片及遊戲影片。
- 建立 Style Bible。
- 使用 AI 美術資產。
- Blender 產出模型、Rig 及動畫。
- 透過 GLB 整合 Godot。
- 在生產關鍵點使用 Critic Agents。
- 自動渲染並檢查動作、比例及效能。

這幾乎直接對應主人前回合提出的 GPT Images → 美術總監 → Code-Native → Runtime → 視覺修補流程。\[[ref2game-godot/README.md at main · nik48rus/ref2game-godot](https://github.com/nik48rus/ref2game-godot/blob/main/README.md?utm_source=chatgpt.com)\]

不過，其文件記載的 Fork 適配日期為 2026 年 10 月 25 日，早於本輪指定的 11 月 1 日。因此，它應列為現行可檢索的補充成熟方案，而非近兩個月新發布的研究成果。

## 8.1 與 CNPGP 的交叉比對

| ref2game-godot | CNPGP 現有能力 | 採納方式 |
|--------|--------|--------|
| Reference Analysis | OIRP／Game Design | ADAPT |
| Style Bible | Art Profile | ADAPT |
| AI Art | AAF-CN | ADAPT |
| Blender MCP／CLI | Blender Toolchain | REUSE |
| GLB Export | AAF-CN 3D | REUSE |
| Godot Runtime | Godot Hybrid Profile | REUSE |
| Critic Gates | AD-VQA | ADAPT |
| Render QA | Observatory | REUSE |
| Agent Workflow | AES | 不重複導入 |

**本輪建議將 ref2game-godot 升格為 P0 技術研究候選。**

它比自行設計完整美術生產工作流更符合主人的速度要求，但其實際程式碼品質、近期維護狀態及與 CNPGP 的整合尚未取得完整資格化證據。

## 8.2 另一項可用的現成 Skill

[github.com](https://github.com/ProfesseurHaipeng/godot-indie-game-skill?utm_source=chatgpt.com)

其現有 Skill 涵蓋可執行 Vertical Slice、2D／3D 控制、敵人 AI、HUD、實際截圖及證據驅動修補。\[[godot-indie-game-skill/README.md at main · ProfesseurHaipeng/godot-indie-game-skill](https://github.com/ProfesseurHaipeng/godot-indie-game-skill/blob/main/README.md?utm_source=chatgpt.com)\]

對 CNPGP 而言，其 Graybox 與 Runtime 技術可作為 SBB 候選，但它明確包含程序化占位資產生成，因此不能把它當成專業美術品質的直接解決方案。

---

# 九、整合前回合全部 AI 美術方案後的工具選型

本輪不建議再進行無限制工具擴張，而是將工具依照實際生產價值分成四類。

## 9.1 P0：優先形成可運行生產閉環

| 工具／方法 | 主要責任 | 處置 |
|--------|--------|--------|
| GPT Images | 高品質概念圖、正式圖片資產 | ADAPT |
| MiMo-V2.6-Pro | AVD 美術監督 | Provider 候選 |
| MiMo-Flash | 低成本視覺預檢及施工 | Provider 候選 |
| DeepSeek-Flash | 大量工程施工 | Provider 候選 |
| ref2game-godot | Reference-to-Game 方法 | ADAPT |
| DrawTrace | 獨立視覺修補閉環 | ADAPT |
| GameFactory-3A | 成熟資產生產工作流 | ADAPT |
| ShaderStory | Shader、函數及技術美術知識 | 選擇性重用 |
| Godot Visual Quality Skills | 光照、材質、渲染改善 | 選擇性重用 |
| Godot Agent Kit | Runtime 操作及證據 | REUSE |
| Blender | 3D 資產加工及程序化生產 | REUSE |
| CKRS × SBB | 研究、能力選擇及重用 | REUSE |

ShaderStory 與 Godot Visual Quality Skills 是前回合提出的候選，本輪未重新完成其原始碼、授權及近期社群熱度審查，不能視為已完成准入。

## 9.2 P1：直接取得成熟遊戲美術資產

| 工具／資產來源 | 用途 |
|--------|--------|
| [kenney.nl](https://kenney.nl/assets?utm_source=chatgpt.com) | 遊戲 UI、2D／3D 基礎素材 |
| [quaternius.com](https://quaternius.com/?utm_source=chatgpt.com) | Stylized 3D、角色、場景 |
| [kaylousberg.itch.io](https://kaylousberg.itch.io/?utm_source=chatgpt.com) | 模組化風格化遊戲資產 |
| [polyhaven.com](https://polyhaven.com/?utm_source=chatgpt.com) | HDRI、材質、3D 素材 |
| [ambientcg.com](https://ambientcg.com/?utm_source=chatgpt.com) | PBR 材質 |
| [mixamo.com](https://www.mixamo.com/?utm_source=chatgpt.com) | 角色動畫及綁骨 |
| [meshy.ai](https://www.meshy.ai/?utm_source=chatgpt.com) | AI 3D 資產生成 |
| [github.com](https://github.com/Tencent-Hunyuan?utm_source=chatgpt.com) | AI 3D 生成技術 |
| [github.com](https://github.com/gdquest-demos/godot-shaders?utm_source=chatgpt.com) | 成熟 Shader 實作 |

這些是成熟工具及素材來源候選，並非全部符合近期新發布條件。實際採用仍依每個資產的權利、風格、技術適配及生產成本決定。

## 9.3 P2：需要時才啟動

包括 ComfyUI、其他 Image-to-3D 模型、程序化地形工具、進階動作生成、複雜角色 Rigging 及高階材質工作流。

不建議為了追求工具鏈完整度而一次安裝。

## 9.4 明確不採用的方案

| 方案 | 不採用理由 |
|--------|--------|
| 自行訓練圖片生成模型 | 不符合最快交付目標 |
| 自行訓練美術鑑定模型 | 已有多模態 Provider |
| 自建完整 Shader Library | 已有成熟外部實作 |
| 自建 Blender 替代工具 | 重複造輪子 |
| 自建第二套美術 Agent 控制面 | 違反 AES 唯一控制面 |
| 全部資產強制純程序生成 | 限制美術品質及效率 |
| 所有工作強制使用高階模型 | 浪費成本 |
| 所有外部工具一次性導入 | 增加維護及相容負擔 |

---

# 十、下一版最佳架構：CNPGP Visual Production Upgrade

建議下一版候選施工基線命名為：

**CNPGP v0.3.0／AMBP r8 - Visual Production &amp; Semantic Quality Upgrade**

這是本輪建議版本名稱，不是已發布版本，也不是已經獲得 Owner 授權的正式版本。

其核心原則是：

**保留 v0.2.2 已有工程架構，修補其證據缺口，新增真正的專業美術生產能力。**

## 10.1 整合架構

## Owner × Native Codex × AES

唯一工程控制面、Goal、Plan、Grant、Lease

**CNPGP × OIRP × AMBP**

原意、GDD、Art Bible、PDQS、工程契約

**GPT Images**

高品質視覺基線及正式圖片

**CKRS × SBB**

成熟素材、Shader、Skills、算法

## AVD-LANE

**MiMo-Pro 優先候選**

美術語義理解、雙向轉譯、技術選擇、缺陷鑑定

Hybrid Art Production

AAF-CN × GPCR × Flash Production LANE

**Godot Runtime × Observatory**

真實遊戲畫面、影片、輸入及效能

Render-Grounded Revision 返回 AVD

**Independent Assure × AD-VQA × PDQS**

獨立驗收、語義硬缺陷、不可自產自驗

**AIKD × Experience Registry × LOOP B**

成功美術能力、資產家族、配方及失敗經驗重用

---

# 十一、最重要的架構修正：重新定義 Code-Native

主人需要的是 Code-Native 遊戲生產引擎，而不是純程式碼圖像生成引擎。

這兩者必須區分。

| 項目 | 不建議的解讀 | 建議的正式定義 |
|--------|--------|--------|
| 圖片 | 必須由 Code 繪製 | 可以使用專業圖片生成模型 |
| 3D 模型 | 必須從幾何基本體生成 | 可以重用、生成及修改成熟 Mesh |
| 動畫 | 必須自行編寫全部關鍵影格 | 可以使用成熟動畫及 Retarget |
| Shader | 必須自己撰寫 | 優先重用成熟 Shader |
| 美術控制 | 每個像素都由 Code 產生 | 由 Code、契約及配方管理生產 |
| 可重建性 | 每次重新生成全部素材 | 固定來源資產、版本、Hash 及加工流程 |

**Code-Native 的核心價值是生產控制權、可修改性、可驗證性及可重用性，而不是拒絕外部成熟資產。**

例如 GPT 生成的圖片經過核准後，可以直接作為正式 Texture Source。CNPGP 只需要透過程式碼完成裁切、透明化、UV 投影、材質配置、資產打包及 Runtime 整合。

不需要再讓 Coding Agent 嘗試使用數百個幾何圖形重新畫出同一張圖片。

---

# 十二、GPT 網頁圖片生成整合方案

延續前回合主人的構想，保留 Codex 使用瀏覽器、獨立分頁及網頁 GPT 生成美術圖片的工作流。

但應將其納入正式 Provider 契約，而不是讓瀏覽器操作成為不受管理的旁路。

## 12.1 三種取得模式

| 模式 | 用途 | 建議 |
|--------|--------|--------|
| Owner 提供 GPT 圖片 | 快速確立美術方向 | P0 |
| 授權瀏覽器操作 | 使用既有 ChatGPT 圖片功能 | P0 候選 |
| 官方圖片 API | 大量自動化生產 | P1 |

網頁模式適合概念探索、風格確認及少量高價值資產。

API 模式則較適合需要批次、重試、明確計費及可程式化管理的工作。

瀏覽器模式必須遵循宿主支援能力及服務使用規範，不應透過未授權的私有 API、Cookie 擷取、驗證繞過或其他非正式介面達成自動化。

## 12.2 圖片不只是參考圖

GPT Images 應同時承擔以下三類美術產出：

[![Wind Soul :: Behance](https://images.openai.com/static-rsc-4/spo8ueNXD89--czyxOVb1Hi1vjO6QYhACvvEDvKg62d82f2kqbJ-rp32dYKDGJL0u_TDCbUjlHuP5AXKBIxhxR-_O0hQWkUDdhYulk9lm8H_OP-DZiFpuUAS0-cauMSrU89xyvdjYfUbPANTjPhquH_1iVzEW0JLENzDfrp4FYv410DMxXMF8ru51tyLO7-j?purpose=fullsize)](https://www.behance.net/gallery/22134855/Wind-Soul)

**概念基線**

風格、色彩、構圖

[![Flux CharTurn, Multi-view, Turnaround,... | Tensor.Art | Tensor.Art](https://images.openai.com/static-rsc-4/SKe3IjYFnREE_wUIcXf3RGrkWfNmV0h7tl0oa9u4gF92OYUlMnK4d_KtN7L2Jgfuk-TQjcgIuZYnMW1j9nWuVDrKNZkSKNOrY6qUXINyYuthc6BdSXQ8UxwxHoDIE20H57S9zr6FB272trjSrRJMOvouzwfK00CIl8X-oqn0yelF2Hb8ec4eOHcgINXvmUk5?purpose=fullsize)](https://tensor.art/images/777715004448292017?model_id=777715004439903413)

**生產參考**

角色、造型、比例

[![Hand Painted Textures Mega Pack by gamertose](https://images.openai.com/static-rsc-4/FtqJOInBRtndFLVkfsXWtKDd7Hk4wX4UJB2ZlOWg0s-Lxr5BvX3diBbzyxHf-SwoysbQw5qNQrGZ-dru9ohsg886fXhVD5naiQdjRWEFzQPePf-t5HfrKq3oNbYyyia0D_Uo7OmC14zMzQYzBABOYLA5gdPWD8sTIPYL1-CIwpFHTB9RTb9w7qzke-E0WZdM?purpose=fullsize)](https://gamertose.itch.io/hand-painted-textures-mega-pack)

**正式資產**

貼圖、UI、Sprite

以上為視覺用途示例，不是 CNPGP 已生成資產。

將圖片全部限制為示意圖，反而會浪費圖片生成模型最具價值的直接資產生產能力。

---

# 十三、AVD-LANE：美術視覺總監督正式責任規劃

本輪維持前回合的 AVD-LANE 選型。

其十二項責任應完整映射到現有 Skills。

| ID | 責任 | 主要承接位置 |
|--------|--------|--------|
| AVD01 | 美術意圖理解 | Game Design |
| AVD02 | GPT 視覺基線鑑定 | Experience |
| AVD03 | 視覺語義拆解 | Experience |
| AVD04 | Visual-to-Code | Procedural Assets |
| AVD05 | SBB 技術選擇 | CKRS／FDE SBB |
| AVD06 | 基礎能力及候選 Code | Procedural Assets |
| AVD07 | 真實畫面審查 | Observatory |
| AVD08 | 缺陷修補指導 | Runtime／FDE |
| AVD09 | 美術能力升格建議 | Assure |
| AVD10 | 大量生產抽查 | Experience |
| AVD11 | 整體動態視覺監督 | Observatory |
| AVD12 | 美術知識沉澱 | Evolution／AIKD |

## 13.1 模型與角色必須分離

MiMo-V2.6-Pro 是美術總監的優先 Provider 候選，而不是 AVD-LANE 本身。

其正式架構應為：

```text
AVD-LANE
  ├─ Role Contract
  ├─ Visual Input Contract
  ├─ Visual Review Contract
  ├─ Candidate Patch Contract
  └─ Provider Binding
       ├─ MiMo-Pro
       ├─ Alternative Vision Model
       └─ Owner Review
```

本輪維持 MiMo 的優先選型，但不將其尚未取得的專業美術鑑定能力直接升格為已驗證能力。

同樣地，不將外部 API Provider 冒充 Native Codex Subagent。宿主不具備跨 Provider 原生子代理能力時，應由 AES 管理的 Provider Tool 執行多模態工作。

---

# 十四、建立真正的 Visual-to-Code／Code-to-Visual 轉譯能力

## 14.1 Visual-to-Code

AVD-LANE 不應只描述圖片內容，而應直接產出工程可消費的美術規格。

| 美術語義 | 工程規格 |
|--------|--------|
| 手繪沙岩 | Texture、Palette、UV、Material |
| 機械重量感 | Mesh 結構、比例、支撐 |
| 角色辨識度 | Silhouette、裝備、服裝 |
| 空間層次 | Camera、Fog、Lighting |
| 自然地表 | Texture Blending、Decal |
| 戰鬥可讀性 | Value Contrast、VFX Timing |
| 統一世界感 | Asset Family、Style Rules |

工程規格必須同時包含成熟輪子候選、可調整參數、實際輸出及驗收方式。

## 14.2 Code-to-Visual

實際畫面出現缺陷後，AVD-LANE 應指出最相關的工程層級。

例如：

| 視覺缺陷 | 優先處置 |
|--------|--------|
| 角色像幾何積木 | 更換或重建 Mesh |
| 場景缺乏手繪感 | 貼圖、投影、材質 |
| 光照刺眼 | Lighting、Exposure |
| 機械不可辨識 | 造型、結構、構圖 |
| UI 過度遮蔽 | HUD Layout |
| 動作僵硬 | 動畫、Blend、Rig |
| 大量資產風格不一致 | Asset Family Contract |

視覺評論提供缺陷及候選原因；真正的根因由 RCA 使用工程證據確認。

---

# 十五、Verified Visual Capability：美術基礎能力沉澱

保留前回合提出的二十個美術能力家族，但不將它們變成二十個新外掛或永久 Agent。

| 類型 | 能力家族 |
|--------|--------|
| 色彩及材質 | Palette、手繪材質、Toon Lighting、UV、Noise |
| 表面資產 | 石材、木材、布料、金屬、地表 |
| 幾何資產 | 建築、機械、角色、輪廓 |
| 動態能力 | 動畫混合、植被風動、VFX |
| 整體視覺 | 場景構圖、攝影機、光照、UI |

每個已驗收能力應綁定：

```json
{
  "capability_id": "material.painted_sandstone",
  "status": "CANDIDATE",
  "source_ref": "...",
  "license_ref": "...",
  "provider_ref": "...",
  "recipe_digest": "...",
  "asset_digest": "...",
  "reference_digest": "...",
  "golden_render_digest": "...",
  "valid_parameter_range": {},
  "performance_budget": {},
  "regression_refs": [],
  "known_failure_modes": []
}
```

這是候選資料格式，正式施工應擴充現有 AAF-CN、GPCR 及 Experience Registry，而不是另外建立一個重複的 Visual Capability Database。

## 15.1 最快的美術延伸方式

[![Hand Painted Environment 2](https://images.openai.com/static-rsc-4/GXgWqMSc29S3lMehe451sVa-FbOXCqP4oxeiIaoiEP_VFaTX239kyAEGh_H4uJi1U_K6KhBN7juWl4EP0k6zQbzTNooYsIEjbZBmPv_txZcPg0f66W2VMe_2I1h8UsqHA9VXGScTvzBtwTMypnTW6l_b-cnTJL1HCGpuv_Gr6Sh7mXfwKr0hX7wBxp7ctvqq?purpose=fullsize)](https://www.gameassetdeals.com/asset/268420/hand-painted-environment-2)

**取得成熟資產家族**

Mesh、UV、Texture、Material

**AVD-LANE 確立統一美術規則**

已驗收 Shader、色彩、比例及加工配方

[![Desert Ruins – Lost World Remnants - 3D model by ARTEL_3D \[42ed701\] - Sketchfab](https://images.openai.com/static-rsc-4/Z4Cyfvff8doQ-uXzjouC_ssLdM4CZrEveQLsHjpGV-612xFT-6FukBquWAVd6UtiSRrFlU6mWTDrsQ41nh-Dz6idjYWbTlHUsi22AGel0CjmbIAh3OPoR18gAgDp_AJUseUAfMpAFj3s028KLDyMaVbcghK1cLqhQytNh-cUrxt84ejy7vVX8yQ2r9Xcb5Jk?purpose=fullsize)](https://sketchfab.com/3d-models/desert-ruins-lost-world-remnants-42ed7016454d401fa782d7286b25f082)

拱門

[![Sci-Fi Egyptian Tomb / Dungeon - Handpainted Stylized](https://images.openai.com/static-rsc-4/UtLzmh6SaD-T_6az5pcLZu_F1VnVjj6Il0FkHmm9D6aIXy8jULKzyrflbf14Cxtqxckn7OBSVxH9S2Zl2FJvd8L2dfieSrQiNAyRGXgLccvHGzEI8tQA5LgD4cWntJ2I32Av_bhK-ub3CA9gfnkKaqh53G7-Cd6uLhbmOP0erCAGEOdDnT4dPjEIp0SaCtNA?purpose=fullsize)](https://www.gameassetdeals.com/asset/249778/sci-fi-egyptian-tomb-dungeon-handpainted-stylized)

牆體

[![3D model  ARABIC DESERT COLUMN RUINS PILE PEDESTAL EGYPTIAN SAND STONE VR / AR / low-poly | CGTrader](https://images.openai.com/static-rsc-4/N7Ypc3913suIw0yN3TImsJUnU4tCzVgBMKSUXEOv41vGNL8taGGYsfmAVdxiZMG_f2Hc0S8QoV52xZ8qjO9u-edGDGojaWYOVeiXYEmMwhNHKtaSt8huDCY8F9BSyvWjorjZrLj7rmOtkkxhLxLTRXkw8JPzO0IDc0iO91QBz2NIQr61WyHdborMIztzRzAO?purpose=fullsize)](https://www.cgtrader.com/3d-models/exterior/historic-exterior/arabic-desert-column-ruins-pile-pedestal-egyptian-sand-stone-b111b1c8-9e4c-4879-b5fe-2b3828a957c1)

石柱

外部視覺參考，用於說明同一能力家族的資產延伸。

這比每個資產都重新研究、重新生成 Shader、重新設計造型，更符合高效率生產原則。

---

# 十六、成本最佳化：MiMo × DeepSeek × GPT 的分工

前回合提出的四層路由仍應保留。

| 層級 | Provider／工具 | 責任 |
|--------|--------|--------|
| L0 | 確定性工具 | 格式、效能、雜湊、尺寸、權利 |
| L1 | DeepSeek／MiMo Flash | 大量施工及一般預檢 |
| L2 | MiMo Pro | 複雜視覺轉譯及重要審查 |
| L3 | GPT Images | 專業圖片創作及資產生成 |

本輪不重新將前回合的模型價格視為已核實的現行帳單。正式路由應讀取 Provider 最新價格、圖片 Token 計量及實際完成成本。

以下試算使用前回合的候選 MiMo 費率，僅用來展示架構的成本特性。

## AVD-LANE 混合模型成本試算

總模型工作次數

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 100 至 10000
>
> **調整幅度：** 100

Pro 美術監督占比

**%**

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 0 至 100
>
> **調整幅度：** 5

每次輸入 tokens

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 5000 至 100000
>
> **調整幅度：** 5000

每次輸出 tokens

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 1000 至 20000
>
> **調整幅度：** 1000

---

全部使用 Pro

# \$

Pro＋Flash

# \$

全部 Pro

\$

混合路由

\$

## 模型費用減少 %

美元。假設各模型使用相同 tokens；未計入 GPT Images、DeepSeek、工具、重試及返工費用。不是實際生產 Benchmark。

真正的成本控制關鍵不是一味降低模型價格，而是：

**避免低品質資產被大量複製，直到最後才發現整款遊戲需要重新製作。**

---

# 十七、PDQS 與 AD-VQA 必須同步修補

不建議廢除 PDQS，也不建議建立第二套互相競爭的品質分數。

應保留現行 85／75／80 門檻，擴充 Q06 與其他視覺相關 Domain 的語義證據要求。

## 17.1 美術鑑定十二項維度

| 維度 | 審查重點 |
|--------|--------|
| 具象辨識度 | 玩家能否辨識角色、敵人及物件 |
| 造型及輪廓 | 是否具備成熟造型設計 |
| 風格一致性 | 是否屬於同一視覺世界 |
| 參考符合度 | 是否符合核准美術方向 |
| 構圖 | 主體、視線、畫面層級 |
| 空間層次 | 遠近、遮擋、深度 |
| 材質及紋理 | 表面特徵及美術表現 |
| 光照及色彩 | 氣氛、色彩和諧 |
| 遊戲可讀性 | 戰鬥及資訊辨識 |
| UI 美術 | 介面一致性及可用性 |
| 動態視覺 | 動畫、VFX、Game Feel |
| 原創辨識度 | 整體作品特色 |

不建議直接採用未校準的新權重作為正式驗收標準。應先利用高品質正面案例、Windforge 低品質負面案例及未見 Holdout 建立評分錨點。

## 17.2 不可被平均分數抵銷的視覺缺陷

| 缺陷 | 裁決 |
|--------|--------|
| 核心角色或物件不可辨識 | REJECT |
| 大量明顯占位資產 | REJECT |
| 嚴重偏離核准美術方向 | REJECT |
| 美術造成核心玩法不可讀 | REJECT |
| 核心動態視覺缺失 | REJECT |
| 概念圖冒充遊戲畫面 | REJECT |
| 審查與 Build 身分不一致 | REJECT |
| 缺少必要畫面證據 | HOLD |

上述條件應整合進現有 Hard Gates 及 PDQS，避免再以其他技術項目高分抵銷核心美術失敗。

## 17.3 獨立審查契約

美術總監可以同時負責設計及生產期間的評論，但最終驗收必須由既有 Assure 承擔。

應使用：

- 固定的評估標準。
- 真實遊戲畫面及影片。
- 不參與該次施工的審查者。
- 獨立上下文。
- 具體缺陷定位。
- 正負面案例及未見案例。

單純將 JSON 中的 `independent_from_maker` 設定為 `true`，並不足以證明獨立審查真的完成。

---

# 十八、八個美術審查點與 JIT 觸發

| Gate | 審查內容 | 主要模型 |
|--------|--------|--------|
| AG0 | GPT 視覺基線 | Owner／Pro |
| AG1 | Golden Scene | Pro |
| AG2 | Golden Asset Family | Pro |
| AG3 | Visual Vertical Slice | Pro＋Assure |
| AG4 | 大量資產變體 | Flash＋抽樣 |
| AG5 | 場景整合 | Pro |
| AG6 | 動態遊戲及戰鬥 | Pro |
| AG7 | Demo 交付 | Independent Assure |

這八個審查點應映射現有 AMBP DAG 及 AD-VQA，而不是新增第二套排程。

日常 Shader 小幅修改、普通資產變體及非視覺邏輯施工，優先使用確定性工具與 Flash。

新風格、新資產家族、重大光照變更、視覺不可辨識、整體場景整合及最終交付，才啟動 Pro。

---

# 十九、AES 全棧能力如何真正參與美術生產

這次升級不能只讓 AES 負責最後的工程驗收。

應讓其現有能力實際作用於每個美術工作包。

| AES 能力 | 美術生產中的用途 |
|--------|--------|
| DOP | 區分私人使用、商業交付及授權要求 |
| RCC | 明確每個美術工作包完成條件 |
| TRC | 工具及模型實際准入、版本及回滾 |
| JIT | 按需調用美術模型及外部工具 |
| CKRS | 研究成熟技術及缺陷 |
| SBB | 先重用、再修改、最後才自建 |
| Execute | 實際施工 |
| Assure | 獨立視覺及技術驗收 |
| EDL／RCA | 真實缺陷修補及能力演化 |
| AIKD | 成功配方、素材及技術經驗重用 |
| Deliver | 正式資產、遊戲及證據交付 |

其中最重要的是讓 SBB 具備實際生產後果。

當 AVD-LANE 判定現有幾何生成器無法滿足角色美術要求時，SBB 應直接比較成熟角色資產、AI 3D 生成、Kitbash 及現有程序化生成方式，選擇最有效的生產路徑。

而不是只生成一份研究報告後，仍繼續使用原本不合適的幾何生成器。

---

# 二十、完整工程施工方案

建議將下一輪施工分成三條互相依賴的工作流。

**工作流 A：既有全域落地缺口修補**

R-A1～R-D2、AES 0.10.0、Schema、證據追溯

**工作流 B：AI 美術生產能力升級**

GPT、AVD、Hybrid Assets、SBB、Visual Capability

**工作流 C：真實遊戲 Dogfood**

Windforge 美術修補 → 同一 Oracle → 獨立驗收 → 能力重用

## 20.1 建議施工 DAG

| WP | 工作包 | 優先級 | 主要完成條件 |
|--------|--------|--------|--------|
| WP00 | 凍結 v0.2.2 LKG | P0 | 歷史版本不可改寫 |
| WP01 | AES 0.10.0 對齊 | P0 | 真實整合收據 |
| WP02 | 需求及案例追溯修補 | P0 | Exact-set 對應 |
| WP03 | SBB／Provider Schema 修補 | P0 | 實際 Schema 驗證 |
| WP04 | 33 項 U-T 回歸 | P0 | 獨立 Raw Evidence |
| WP05 | AVD-LANE 契約 | P0 | AES 管理的領域責任 |
| WP06 | GPT 圖片 Provider | P0 | 真實圖片取得及使用 |
| WP07 | MiMo／DeepSeek Provider | P0 | 多模態輸入及結構化輸出 |
| WP08 | 外部成熟輪子整合 | P0 | 實際調用及消費證據 |
| WP09 | Golden Visual Baseline | P0 | 凍結視覺目標 |
| WP10 | Golden Asset Family | P0 | 成熟角色、場景、材質 |
| WP11 | Render-Grounded Revision | P0 | 真實缺陷紅→修補→綠 |
| WP12 | AD-VQA 語義升級 | P0 | 正負面案例辨別 |
| WP13 | Windforge Visual Slice | P0 | 實際遊戲視覺成果 |
| WP14 | 大量生產及變體 | P1 | 已驗收能力延伸 |
| WP15 | 跨遊戲 Holdout | P1 | 未見遊戲重用能力 |
| WP16 | LOOP B 經驗升格 | P1 | 獨立回歸及 LKG |
| WP17 | 發布及交付 | P1 | 完整授權與證據 |

WP 數量是規劃層級的工作包，不代表要求建立十七個永久 Agent 或固定任務排程。AES 應按照真實依賴關係及 JIT 動態展開。

## 20.2 最小 Repo 變更位置

| 現有位置 | 變更內容 |
|--------|--------|
| `AMBP/sources.json` | 新需求、DAG、Acceptance |
| `AMBP/bundle/` | 由真實 Compiler 重編 |
| `stack/capability-registry.json` | 新增視覺能力分類 |
| `stack/provider-registry.json` | 圖片及視覺 Provider |
| `stack/toolchain.lock.json` | 實際採用工具版本 |
| `contracts/domain/` | 擴充美術及 Provider 契約 |
| `skills/cnpgp-experience/` | AVD 主要責任 |
| `skills/cnpgp-procedural-assets/` | 混合資產生產 |
| `skills/cnpgp-observatory-qa/` | 視覺語義證據 |
| `skills/cnpgp-evolution/` | 美術能力升格 |
| `generators/` | 成熟資產加工及薄 Adapter |
| `games/windforge-expedition/` | 實際遊戲美術修補 |
| `verification/` | 新增語義驗收案例 |
| `evidence/` | 真實施工及審查證據 |
| `tests/` | 正負面及回歸案例 |

特別注意：目前 GPCR 驗證器將 23 個能力 ID 寫成固定順序的 Exact-set。

新增美術能力時，需要同步更新能力分類契約、Schema、驗證器及測試，或將美術子能力映射至現有能力分類。不能只在 Registry 中新增幾個名稱便宣稱完成。

---

# 二十一、最重要的實際施工樣本：Windforge Visual Rescue

本輪不建議再做一款新的低品質示範遊戲。

應直接以 Windforge Expedition 作為真實美術修補 Dogfood，保留其已完成的玩法及 Runtime，針對現有不足進行改善。

## 21.1 原始與目標美術方向

[![¿Imaginas cruzar el desierto a lomos de un cangrejo armado hasta las pinzas? Esto es justo lo que propone DuneCrawl, que acaba de aterrizar en Steam - PC - 3DJuegos](https://images.openai.com/static-rsc-4/MkF1TCjL4rR0TIyPB7eDKODvPyGlcinEO1LTl3Elf5uOcDgG96LiLngVV0ojuKic0TnJAyW1fYiVYXaEKWghZihq-PhGXMN5lsMTAsCl9JPH9FWpnydzbrSsd6OyGyTZR6BSUdGTF8xA-wTO4RhJ0e2RIo_1qF2bckcvfP23rgcq7e4F5UFbniQJdCwd6YHk?purpose=fullsize)](https://www.3djuegos.com/pc/noticias/imaginas-cruzar-desierto-a-lomos-cangrejo-armado-pinzas-esto-justo-que-propone-dunecrawl-que-acaba-aterrizar-steam)

**Painted Frontier**

參考 DuneCrawl 類手繪混合 3D 美術方法。

[!['Hades 2' Proves Lightning Can Strike Twice | WIRED](https://images.openai.com/static-rsc-4/sPPUXTCsa5s5Pgmm4DKKMk36qWb5L0H1SoX6xAU0iwxBH7I5k2lNIO70l2Ap4OnUU_-eLT9fkidKaE6Aazhl-TWI2T_7BXjpdnTW7T_tBP0bkpLrZf6g8lnBILU9oh2qItRcJ54vBsGZ3W5z-6swq_Or160IIlx-0Vg9eaibGJJSW0v8CoHg1yEshEW0zDpE?purpose=fullsize)](https://www.wired.com/story/hades-ii-first-impressions/)

**Inked Myth**

參考 Hades 類插畫化造型及戰鬥視覺方法。

上述為外部美術方向參考，不是要求複製商業遊戲資產。

## 21.2 最小代表場景

建議先完成一個高品質 Golden Scene，而非立即重製全部三個區域。

| 資產 | 最小生產範圍 |
|--------|--------|
| 主角 | 一個可辨識成熟角色 |
| 敵人 | 一個具有清晰輪廓的敵人 |
| 核心機械 | 一個完整移動工坊 |
| 環境 | 一組手繪建築及岩石家族 |
| 地面 | 一組成熟材質及 Decal |
| 動畫 | 代表性移動、攻擊、受擊 |
| VFX | 代表性攻擊及互動效果 |
| UI | 一套完整一致的遊戲 HUD |
| 光照 | 一組已核准場景光照 |
| 攝影機 | 一組正式遊戲視角 |

這個場景必須在真實 Godot Runtime 中可玩，不能只交付漂亮的 Blender Render 或 GPT 概念圖。

## 21.3 實際 Dogfood 的正確定義

本輪應取得以下完整因果鏈：

```text
既有真實遊戲美術缺陷
  → 凍結失敗畫面及 Build
  → AVD 語義缺陷鑑定
  → CKRS / SBB 成熟方案選擇
  → 候選資產及 Code 修補
  → 真實 Godot Runtime
  → 同一視覺 Oracle 重新審查
  → 獨立 Assure
  → 美術能力升格
  → 其他資產及未見遊戲重用
```

只有這樣，才能證明 LOOP B 的能力演化真正改善了遊戲生產，而不是只改善工程文件、Schema 或驗證器。

---

# 二十二、下一版必須具備的驗收條件

以下是建議新增的最低驗收集合，應與原始 33 項 U-T 及現行 83 項 Acceptance 合併管理。

| ID | 驗收項目 |
|--------|--------|
| VIS01 | GPT 圖片實際取得並綁定來源 |
| VIS02 | 正式美術基線獲得核准 |
| VIS03 | AVD-LANE 實際多模態調用 |
| VIS04 | 視覺語義轉譯產出工程規格 |
| VIS05 | 成熟輪子優先選擇 |
| VIS06 | SBB 實際取得及消費 |
| VIS07 | 正式圖片資產整合 |
| VIS08 | 成熟 Mesh 資產整合 |
| VIS09 | 材質及 Shader 重用 |
| VIS10 | Rig／Animation 整合 |
| VIS11 | Golden Scene 真實渲染 |
| VIS12 | 低品質負面案例被拒絕 |
| VIS13 | 視覺缺陷具體定位 |
| VIS14 | 同一 Oracle 紅→修補→綠 |
| VIS15 | 獨立 Assure 審查 |
| VIS16 | 已驗收能力產生資產變體 |
| VIS17 | 未見場景重用 |
| VIS18 | 視覺模型失效時誠實降級 |
| VIS19 | 模型成本及重試紀錄 |
| VIS20 | 真實遊戲 Dogfood |
| VIS21 | 跨遊戲 Holdout |
| VIS22 | 原始 Build 回滾 |
| VIS23 | 資產權利及來源完整 |
| VIS24 | 最終遊戲與驗收 Build 一致 |

新增這些驗收項目不是為了追求測試數量，而是為了補足目前最缺乏的因果及語義證據。

---

# 二十三、應採用的工程完成狀態

建議未來 CNPGP 將以下五種狀態明確分離，避免再次出現「全域落地」語義過度延伸。

| 狀態 | 真正代表的成果 |
|--------|--------|
| `STRUCTURAL_IMPLEMENTED` | 契約、Schema、程式存在 |
| `LOCAL_RUNTIME_VERIFIED` | 真實本地執行 |
| `VISUAL_CAPABILITY_VERIFIED` | 特定美術能力取得語義驗收 |
| `AI_ASSESSED_PROFESSIONAL_DEMO` | 完整 Demo 通過 AI 獨立評估 |
| `HUMAN_VALIDATED_DEMO` | 取得真實人類體驗驗證 |

不應將這些狀態合併成一個 `FULL_LANDING_PASS`。

同時，遵循 AES 現行私人使用及社群用途治理原則，不必將 J5、外部正式認證及商業發布等非阻斷項目強制變成所有本地生產的前置條件。

真正需要阻斷的是與當前任務直接相關的重大美術缺陷、證據失真、未授權操作及不可用產品。

---

# 二十四、研究證據及執行限制

本輪已使用指定 CKRS-0.6.0 的 Research、Technical Investigation、Knowledge Search 技能內容，並直接讀取 CNPGP 與 AES 的現行 Repo 資料。

主要原始碼及文件定位如下：

| 直接讀取來源 | Blob SHA 前綴 |
|--------|--------|
| CNPGP `RELEASE-v0.2.2.md` | `a5002e2b` |
| CNPGP `verification/AMBP-R7-ACCEPTANCE.md` | `32e59e8c` |
| CNPGP `stack/capability-registry.json` | `623d2d30` |
| CNPGP `scripts/verify_capability_registry.py` | `6f5194a8` |
| CNPGP `research/audit-v021-2026-12-22/findings.json` | `e1fdacd8` |
| CNPGP `generators/blender/aaf3d_generator.py` | `7957d515` |
| CNPGP `evidence/windforge/pdqs/reviewer-A.json` | `dec6ca5d` |
| CNPGP `evidence/windforge/pdqs/rubric.json` | `1d68d62c` |
| AES `README.md` | `cbded32f` |

這些是檔案 Blob SHA，不是完整 Repo Commit Pin。

本輪也確認工作環境中存在十份相關 Markdown，包括《CNPGP\_升級\_討論》、《CNPGP × AES 全域升級藍圖》及原始雙 LOOP 工程方案。

但仍有以下研究限制：

| 研究義務 | 狀態 |
|--------|--------|
| CKRS Skills 使用 | 已讀取 |
| CKRS CLI 實際執行及 DAG 收據 | 未取得 |
| 兩個 Repo 直接讀取 | 已執行 |
| 全 Repo 原始碼逐檔審計 | 未完成 |
| 十份附件逐條語義追溯 | 未完成 |
| 近期公開網路搜尋 | 已執行 |
| 全部影片、論壇及近兩月熱度統計 | 未完成 |
| CKRS Evidence Verify | NOT\_RUN |
| Godot 遊戲重新執行 | NOT\_RUN |
| MiMo 實際模型鑑定 | NOT\_RUN |
| Repo 修改及工具安裝 | 未執行 |

因此，本輪研究狀態為 `LIMITED`。

**否定 v0.2.2 已經全域完成的裁決，具有直接 Repo 證據支持；完整逐條落地率及所有外部工具的成熟度排名，則尚未取得足以正式裁決的完整證據。**

本輪提出的 v0.3.0／r8、十八個工作包、二十四項視覺驗收案例及 AVD 責任擴充，均屬於尚待 Owner 授權的候選工程方案。

---

# 二十五、最終鑑定與建議

## 25.1 CNPGP v0.2.2 到底完成了什麼？

我的裁決是：

**CNPGP 已經具備相當完整的 AI Code-Native 遊戲工程生產基礎，但尚未具備充分證實的專業遊戲美術生產能力，也尚未完成全域升級藍圖的全部工程及證據義務。**

## 25.2 下一輪不應再以什麼為主要目標？

不應再以增加更多工程契約、更多治理文件、更多收據、更多測試數量作為主要升級成果。

這些仍然需要維護，但必須服務於真正的遊戲生產。

下一輪的主要成功標準應是：

**CNPGP 是否能夠把一個明顯不符合用戶美術原意的真實遊戲畫面，透過成熟素材、GPT Images、AVD-LANE、Code-Native 工程及 AES 閉環，修補成具有專業視覺辨識度的可玩遊戲。**

## 25.3 最佳升級方案

保留 v0.2.2 作為 LKG，修補現有九項殘留缺口，對齊 AES v0.10.0，然後優先導入以下核心生產體系：

## CNPGP Visual Production vNext

**GPT Images**

高品質美術基線及正式圖片資產

**AVD-LANE × MiMo-Pro**

美術監督與 Code-Native 雙向轉譯

**ref2game-godot × GameFactory-3A × Mature Assets**

現成美術生產方法及成熟輪子

**DeepSeek／MiMo Flash**

低成本大量工程生產

**DrawTrace-style Render-Grounded Revision**

真實視覺缺陷修補閉環

**AES × CKRS × SBB × Assure × AIKD**

全棧工程控制、獨立驗收及能力重用

這套方案不需要推翻 CNPGP，也不需要自行訓練模型或重新發明完整美術工具鏈。

它需要的是將 CNPGP 已經具有的工程能力，真正作用於專業美術資產、視覺語義、實際遊戲畫面及用戶原意。

**最終升級方向應從「證明 CNPGP 的工程系統能運行」，轉向「證明 CNPGP 能利用這套工程系統，持續生產真正高品質的遊戲」。**

## Prompt:
2026/12/22 下午8:28:38

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
但你必須進一步研究，為何以《Saltline》為例，全靠代码当场算出来的技術完成，也沒有用AGENT搞這麼複雜的AI美術視覺架構和LANE，用就直接用代码当场算出来一套專業等級、美術視覺、遊戲畫面令人驚豔結果，而目前CNPGP卻做不到??這是為什麼?\
是否我們在某些設計上路走偏了，沒有針對以《Saltline》為例的全代码美術視覺畫面，進行研究、技術選型和符合該技術的設計架構?
是否能對《Saltline》的技術進一步逆向工程?或是更深入尋找網路社群對此技術的研究、套件、工具、素材、代碼/算法/函數庫、方法論?
"

任務要求：

你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索《Saltline》相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的《Saltline》工程評估 / 鑑定 / 規劃。
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。\

## Response:
2026/12/22 下午8:28:46 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨10⁩ 個網站⁩**
>
> 
>
> **檢視多個專案程式碼與說明文件**
>
> 
>
> **檢視 Blender 3D 生成器程式碼**
>
> 
>
> **檢視 Painted Frontier 遊戲著色器**
>
> 
>
> **已搜尋 ⁨www.meowsolo.com⁩**
>
> 
>
> **搜尋 Saltline 程序化美術資料**
>
> 
>
> **搜尋 Saltline 程序化美術資料**
>
>
> **已執行工作**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨8⁩ 個網站⁩**
>
> 
>
> 處理時間為 2m

# 《Saltline》全程式碼美術技術研究暨 CNPGP 架構方向重新鑑定

這次研究必須重新檢討前回合的一項核心技術決策：**CNPGP 的美術品質不足，究竟是缺少 AI 美術監督與圖片生成能力，還是根本沒有掌握成熟的程序化美術與即時渲染技術？**

兩者是完全不同的工程問題。

前回合已經確認，CNPGP v0.2.2 的 Blender 資產生成器主要依賴 Cube、Sphere、Cone、Cylinder 等基礎幾何體組合，搭配程序貼圖與 Shader。這只能代表 CNPGP 目前採用的程序化美術實作較為基礎，不能代表全程式碼美術技術本身的品質上限。

因此，不能因為 Windforge 的美術成果不足，就直接裁決純 Code-Native 美術路線不可行，更不能直接認定增加 GPT Images、AVD-LANE 或更多 Agent 是解決問題的必要條件。

本輪應優先研究真正產生畫面的技術，而不是繼續擴張管理畫面的工程架構。

## 一、核心裁決：CNPGP 的程序化美術技術選型確實需要修正

本輪找到兩份直接針對 Saltline 程式碼進行拆解的技術分析，以及一個已經將其數學公式、程序化模型、函數及音效整理成互動技術資料庫的 GitHub 專案。

這些資料的重要性遠高於一般 AI 遊戲生成 Benchmark，因為它們直接回答了主人提出的問題：**Saltline 究竟如何用程式碼產生如此高品質的遊戲畫面？**

image_group{"query":["Saltline Claude Fable 5.2 FPS wet asphalt shipping container harbor gameplay screenshot"],"aspect_ratio":"4:3","layout":"carousel","num_per_query":1}

**Saltline 港口場景**

程序化材質、濕地反射、環境光照

[![Last of Us 3D Materials & Shaders - Adobe Substance 3D](https://images.openai.com/static-rsc-4/fWn3R8SwNYMCc2VA8PHumi9GPChk7XVA7auT71pKtLgHMHRoWXd4MytwgZRdm-umR8MgZJ5Uj8bCoDZjW_9aSUlGioATjl02fuhxjs7uawfqVderkDChXXCUBZsxtL5a5YDHurtzEpnhWYtfWiEw8PfBOuzb2ufLutVfWx-W-rLvhaTfnmaGjuVVVjZmwn0i?purpose=fullsize)](https://www.adobe.com/products/substance3d/magazine/designing-the-last-of-us-3d-materials-and-shaders.html)

**Saltline 材質展示**

由 GLSL 數學函數生成的表面細節

根據已取得的技術資料，可以先作出以下裁決：

| 鑑定問題 | 裁決 |
|--------|--------|
| 全程式碼能否產生高品質遊戲畫面？ | **能，Saltline 已展示** |
| 是否必須使用 GPT Images？ | 不必 |
| 是否必須建立 AVD-LANE？ | 不必 |
| 是否必須使用外部圖片與模型資產？ | 不必 |
| Saltline 是否只使用簡單幾何體？ | 否，另有成熟材質、幾何及渲染算法 |
| CNPGP 是否已掌握同等技術組合？ | 已讀取的實作並未達到 |
| 是否應重新研究程序化美術路線？ | 應列為 P0 |
| 是否應推翻 AES 與 CNPGP？ | 不應 |
| 是否已有 Saltline 技術拆解成果可重用？ | 有 |

**前回合過度強調 AI 美術監督、圖片生成及混合資產生產，卻沒有優先研究高階程序化圖形學技術，確實存在技術方向上的偏差。**

---

## 二、先正確理解 Saltline 的技術本質

Saltline 是一款由 Claude Fable 5.2 生成的瀏覽器 FPS，主要使用 Three.js、JavaScript、GLSL 與 Web Audio。

其核心遊戲場景、幾何、材質及音效均由程式碼生成，而不是依賴外部模型、圖片及錄製音效。

### 2.1 Saltline 並不是普通的小型程序化遊戲

原始生成時間

# 約 8 小時

報導 API 等值成本

# US\$550

輸入 tokens（含大量快取）

# 4.45 億

常見獨立遊戲版本體積

# 約 1.4 MB

來源：[tweaktown.com](https://www.tweaktown.com/news/114611/saltline-is-a-playable-fps-created-by-anthropics-fable-5-2-in-8-hours/index.html?utm_source=chatgpt.com)。\[[Saltline is a playable FPS created by Anthropic's Fable 5.2 in 8 hours](https://www.tweaktown.com/news/114611/saltline-is-a-playable-fps-created-by-anthropics-fable-5-2-in-8-hours/index.html?utm_source=chatgpt.com); [Claude Fable 5.2 如何製作 Saltline](https://saltline.games/zh-tw/how-saltline-was-made?utm_source=chatgpt.com)\]

這裡有三項需要區分的事實：

- 一次 Prompt 不代表一次模型推理，也不代表沒有長時間自主工程迭代。
- 後續公開版本包含作者的人工改善，不能把所有版本的品質都歸功於原始 One-shot。
- 小型程式碼檔案不代表低運算成本，資產在執行期間仍需要 GPU、CPU 與記憶體資源。

因此，Saltline 證明了**不需要額外複雜的美術 Agent 架構也能達到驚豔的程序化視覺成果**，但並沒有證明高品質遊戲不需要充分的工程施工時間。

### 2.2 可直接體驗及研究的版本

| 資源 | 用途 |
|--------|--------|
| [claude.ai](https://claude.ai/artifact/BGY1SztrAYcJQHSsnHHGmp?utm_source=chatgpt.com) | 原始作品研究 |
| [meowsolo.com](https://meowsolo.com/gameaaa?utm_source=chatgpt.com) | 瀏覽器 Runtime |
| [github.com](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com) | 函數、模型、數學及音效拆解 |
| [meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com) | 渲染及資產架構 |
| [waytoagi.com](https://www.waytoagi.com/kb/columns/pcg?utm_source=chatgpt.com) | 中文程序化生成技術研究 |

---

# 三、最重要的新發現：Saltline 已經有人進行技術逆向工程

## 3.1 Saltline Field Archive

[![3D model Archicad 24 Editable House Shipping Container UPD VR / AR / low-poly | CGTrader](https://images.openai.com/static-rsc-4/j2x_bMk97dsQ4g-hap6dmrcsak8qbmAeP9o-Z7803ivMS3CqA-IhR7IcLXxkx5y3tHSslWqCQo5O8ozoEF-ZhNX597FQE10h5505vvnp8_qWlpqj3nutD1MQTAwUuiUAOh5us7P3jrf7-_cY6RYM_FBpHvb77yYpjRAKiFMoOvYxJZeRfpI1ErhVMu7lP4GI?purpose=fullsize)](https://www.cgtrader.com/3d-models/architectural/architectural-street/archicad-24-editable-house-shipping-container-upd)

**[github.com](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)**

這不是單純的遊戲介紹，而是已經整理原始遊戲程式碼、數學公式、程序化資產及音效生成器的互動式技術資料庫。

本輪已直接透過 GitHub 讀取該專案 README，取得以下資料：

已整理技術目錄

# 131

抽取的應用程式函數

# 506

數學公式解說

# 17

程序化音效變體

# 136

其功能包括：

- 36 種已登錄港口物件及其他程序化模型。
- 可旋轉、縮放、檢視 Wireframe 的互動模型檢視器。
- 可修改 Seed 並觀察資產變化。
- 原始函數名稱、行號及 Byte Offset。
- 數學公式與 IK 求解解說。
- 79 種音效及 136 個變體。
- 中文、英文、德文技術資料。

該 Repo 甚至提供本地執行方法：

```bash
git clone https://github.com/TholeG/saltline-field-archive.git
cd saltline-field-archive
bun run start
```

這表示 CNPGP 不必從零開始逆向分析全部 Saltline 壓縮程式碼。

**應優先利用這個既有研究成果建立程序化技術知識庫，再回到原始遊戲函數驗證。**

來源：[github.com](https://github.com/TholeG/saltline-field-archive/blob/main/README.md?utm_source=chatgpt.com)，本輪讀取 Blob SHA `87b9c11eebb9ab4b94dd62de74867be299693086`。\[[GitHub - TholeG/saltline-field-archive: Procedural 3D geometry, mathematical formulas and synthesized sound from Saltline / Claude Fable 5.2. Trilingual Three.js and Web Audio catalog with WAV export.](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)\]

注意：公開可讀的原始碼不等於已取得開源重用授權。技術研究、數學原理重建與直接複製原始遊戲程式碼，必須分開管理。

## 3.2 Meow Solo：目前最值得優先吸收的 Saltline 技術解剖

[meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)

- 發布日期：2026 年 11 月 11 日。
- 更新日期：2026 年 12 月 13 日。
- 作者：Dũng Nguyễn。
- 研究方式：原始 Bundle 靜態分析、部分 Runtime 量測、GPU 貼圖擷取及畫面觀察。

這份資料完全符合本輪要求的時間範圍，並且直接提供 CNPGP 所缺少的程序化美術技術細節。\[[Procedural game assets in Three.js](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)\]

另有一份韓文技術拆解：

[seosoyoung.eiaserinnys.me](https://seosoyoung.eiaserinnys.me/digest/saltline-fable-5-2-oneshot-fps/?utm_source=chatgpt.com)

兩者對於 GPU 材質生成、程序化貼圖、環境 Shader、反射及後處理的描述大致一致。部分材質家族數量與 Pass 統計不同，應視為版本及計數口徑差異，不宜強行合併成單一精確數字。\[[Saltline: Fable 5.2가 원샷으로 만든 브라우저 FPS](https://seosoyoung.eiaserinnys.me/digest/saltline-fable-5-2-oneshot-fps/?utm_source=chatgpt.com)\]

---

# 四、Saltline 真正使用的不是單一技術，而是完整的程序化圖形學技術組合

這是本輪最關鍵的研究結論。

Saltline 並不是只靠 Noise、SDF、Ray Marching 或一個神奇 Shader 產生全部畫面。

它實際結合了至少八個圖形學領域：

Saltline 的技術組合示意。AI 負責編寫程式碼，真正產生畫面的是圖形學算法與渲染器。

這與增加八個 Agent 或八條 LANE 完全不同。

這八項是**實際產生畫面的技術能力**，不是管理施工的組織角色。

## 4.1 程序化幾何：Procedural Modeling

[![Bevel mitering in Blender 2.8? - Blender Development Discussion - Blender Artists Community](https://images.openai.com/static-rsc-4/BiCV5zuvxgyW82_4sjTaaONQjKyWjx0y_s-_M26YBmr3Cj7W_gcWbuKaGwmsCLtHIX3X86-ZeoPylVZ3jUcAF43yJMjzzuB5hwjRZ0PM6N4Vv6WgV8To3W6ip6WaDxJWuIOmAtKhtXZOQ-bbSWc9EmwYNs6wpHQwPA5k1XWzky5Ud8UbrIxB1Q6jHGa8Z14f?purpose=fullsize)](https://blenderartists.org/t/bevel-mitering-in-blender-2-8/1140915)

**Chamfer／Rounded Box**

倒角與圓角捕捉光照，避免積木感。

[![The Immersive Experience | The world in 3D | Peachpit](https://images.openai.com/static-rsc-4/638S3KFmD-IVWFcX7BJc-LTAZr2c1P07U7LM6kx6EyLLNRdcPWUTmZ2pM9_XaWyFFvp7wmHSaE-fNnj73MihwB6XwMi9u9ue-FpdFrcXVDaOc1AYrA7CWXQCTdOw63ospzIHr3AdMcw6JhgZSQ-dAq1HxljdXVoR8SAH3FkuDAWnnt2RkDlYV4ZTKRl5pY7u?purpose=fullsize)](https://www.peachpit.com/articles/article.aspx?p=3136547)

**Loft／Extrude／Lathe**

由輪廓及曲線生成複雜立體結構。

[![Drop 12 - Twitch Drops - No Man's Sky - Hello Games](https://images.openai.com/static-rsc-4/vMbXDQcafXkQB2ibdtSLU_EWNOpq3H55qk6Lwunf9K3Y2AxS-tlfLd9zJvIr-mcxfVZsHM1KE7nKtr6l95KiQmt-3NXTxjYuVocLUGD19xlIziQCXEIptJxJIhXiWaNIjykiHMJC9FS-99ISBQERDqRC5liP4D6AhnhJDGeFOvgInt3A5GlupPA6eTyUJi6G?purpose=fullsize)](https://cloud.nomanssky.com/twitch/drops/12)

**Mesh Deformation**

變形算法生成帆布、凹陷及柔性外觀。

[![Gameready 3D Models for Free Download - Meshy](https://images.openai.com/static-rsc-4/KUVY3ihIk-yImv9eDURLVPizymniF07hgvegHGbilIqRsfjxr5k8Mw_7saTi5PbsxLHruy8UiCdmNmVTsEPyx4RejMoJPrQCAueTjEn0soAOSe9oRhGS9azychb_Dl343NAvRSMwBXGIM7nMryipivnLbis--F6Jz-U00ZrOqYRg-IKBC9v3vB3rGHEPTtXZ?purpose=fullsize)](https://www.meshy.ai/tags/gameready)

**Parametric Surface**

參數化表面生成規律結構及磨損。

Saltline 的幾何同樣從基礎形狀出發，但會透過曲線掃掠、輪廓擠出、倒角、法線處理、表面變形、頂點著色及材質分組，建立具有真實物件特徵的模型。

這正是 CNPGP 現行基礎幾何生成器與 Saltline 的第一個重大技術差距。

## 4.2 程序化材質：Procedural PBR Material Synthesis

這是 Saltline 最值得 CNPGP 優先研究的能力。

普通程序化貼圖只是產生顏色圖案；成熟程序化 PBR 材質則同時描述表面的多種物理性質。

[![Painted Old Metal PBR Texture](https://images.openai.com/static-rsc-4/EhcEHCwkqtt7jzZrE_FFs_IfpU1lHfKb7_Llf0zXF4VIiExwVvX_jRcu6GsKZLL00MmSTws-3tQl6eWcR8rbVpF6-tKYN9FHPITeVy9lrDabt76fh9W2nFM91x4OBjCOxUSZIATHFY1-kxIcZpdpmXs74xyZa6Lig9zL5yPjdvj4kLb3RXgvxREYOgkRhZdt?purpose=fullsize)](https://cgaxis.com/product/painted-old-metal-pbr-texture-2/)

**Albedo**

基礎色彩

[![Environment Textures - Show Photos - High Resolution Textures for 3D artists and Game Developers](https://images.openai.com/static-rsc-4/5BjC32z8XZ1MutylxPxR3N7uR5eUXs8fJDznr0NC6IOlOyGXLqkEYrN9fKA_-9Q8Soyg5sQJvzYc4WeHErqLN0gbFH96TGxtMnJ9E0fn9JEd4r00vEvpsxgDQij0sUojPpud_K246M6frbFL-uyj5ZioYTOrX0Zyphbarc_z9ojzYH-NXMWFwaSbtv3TwJaz?purpose=fullsize)](https://www.environment-textures.com/photos/show/id/seamless-metal-rusty-normal-mapping-0003)

**Normal**

微表面方向

[![File:Metal013 8K Roughness.png - Wikimedia Commons](https://images.openai.com/static-rsc-4/o33KqeWewxWW5yxPajdPbIb-3C4FIpk0sQfNyhymMLxYT9_FZUFBOeAFxeJOYbyu6CkrdyH_nH1LgROK_OwYA5gIgTYko29n-GOCFQO-sE7bCBqNLJSWt1oME9VY0-DjWYs35_vvj2YJI4pBFdAuf_1_r8jAVR-jYJdu_W2DVP4Co_zjDQcs5QakcJXHhg3d?purpose=fullsize)](https://commons.wikimedia.org/wiki/File%3AMetal013_8K_Roughness.png)

**Roughness**

反射粗糙度

[![Сильно ржавая текстура Metallic - Poliigon](https://images.openai.com/static-rsc-4/nv52SztOAZ2MpADXHYiHEoxBghUdWzDX67Lutl0eUmJZt-Dl4yCWRHfQkF7VfbIzHwOHdUf94D0AMerGDgR4ztTX6YL-lfbTnyOm67vAzwAVHh7O_O2Kqd1qiIi7iGqamHOFxv9l2PhiuJhdkHHGqdg9FTFM1OOJS0P5-87fwQsINmUmmMHPELYf2-o7BeC9?purpose=fullsize)](https://www.poliigon.com/ko/texture/heavily-rusted-metal-texture/3226)

**Metallic**

金屬性

[![Rusty Metal (Texture) - Bump Map](https://images.openai.com/static-rsc-4/6MQ8FDQZqZ5Oi3gJMlnOlpayjsIGcYs9cl5WFg9zjTyw1n3EATHIdRWTE_1dpv4d_XsT-BWBNEI5nbVUBURHZBhMlJiMCry-1vpCScm6s6_vtevcxZ7h3miyKQBCdsHqxufulBOdSyMZ-QG5jM3Ww5Uh3rkgOPpcL9Phm_m7SOxnhvzWFiT0jqlzHeRU5J1o?purpose=fullsize)](https://www.filterforge.com/filters/2212-bump.html)

**Height**

表面高度

[![Brushed Metal with Depth (Texture) - Ambient Occlusion Map](https://images.openai.com/static-rsc-4/nVb0OvKNZrINs_4lb4r3Y2pXQDqrnv6Ji1z6BekrfK1-Jkb7YrD01pC4-HaGAfX2hdOKcdArEZC01ix6As6HoOce0qyVjoG7luAgBTXVKxLEWv02GIstxAfOKTgyXTkLMA34acw49LaGOpjPQpE9-HINs_QWVSVm2ev2p8hCKUpZA7krUwzQVhBLxlG8KiXq?purpose=fullsize)](https://www.filterforge.com/filters/13767-ambientocclusion.html)

**AO**

環境遮蔽

以上是各材質通道的示意參考，並非本輪從 Saltline GPU 親自擷取的原始貼圖。

Saltline 的材質生成器將數學函數計算結果轉成多通道貼圖，再交由標準 PBR 渲染器使用。其效果不是單純改變物件顏色，而是讓表面細節真正參與光照計算。

例如一塊鏽蝕金屬，可以透過同一個程序化材質函數控制：

| 材質特徵 | 數學及工程表示 |
|--------|--------|
| 油漆剝落 | Threshold Noise＋Mask |
| 鏽蝕分布 | 多尺度 Noise＋邊界擴散 |
| 向下鏽痕 | 方向性 Noise |
| 金屬與油漆交界 | Metallic Mask |
| 刮痕及凹陷 | Height Field |
| 微表面凹凸 | Height-to-Normal |
| 潮濕程度 | Roughness Variation |
| 不同物件顏色 | Tint Mask |

這些能力可以參數化及重複使用，不需要為每個貨櫃生成一張獨立圖片。

## 4.3 GPU Baking：不是每個畫面都重新生成全部資產

Saltline 的「程式碼當場算出來」包含不同執行時機。

**程序化材質函數**

Seed＋Noise＋Material Parameters

**GPU 一次性生成**

Offscreen Render Target

**Normal Map＋Mipmaps＋Cache**

**每幀使用標準 PBR 渲染**

不必每幀重新計算全部貼圖

這是非常重要的工程設計。

它兼顧了全程式碼生產、材質品質、資產重用及即時效能。

因此 CNPGP 應研究的是 **Procedural Asset Compilation＋Runtime Generation**，而不是要求所有資產都在每個 Frame 即時計算。

## 4.4 光照、陰影與環境

Saltline 另外採用專門的天空、海面、雨水及濕地渲染技術。

[![Image](https://images.openai.com/static-rsc-4/lPm1HcJuhZVOMo37n4f06uf9rLdflUxdJSVrRQtn4d8R5Xx3qc2NrPBmgy3LN3Z_hPcg8_iBGgrOKulyjZzsBq9GYkydsE1z4ENjVf_OBtgmmIVqIun5swJl_w5UTPmlta48Gutikc6OSLXKZnOD-P8-znvSwtcUuGqYDojaiOJipzCHBFKManZCkaYMUhyC?purpose=fullsize)](https://store.steampowered.com/news/posts/?appids=513710&enddate=1608659015&feed=steam_community_announcements)

**Volumetric Lighting**

霧氣、空氣散射及逆光層次。

[![Motor Town: Behind The Wheel Screenshots · SteamDB](https://images.openai.com/static-rsc-4/u8hIhfazUtav3cQvGA1RfFHaKL9I5Ciz5lHwym9ki64JCkGdGS8XR1m4vxx4poHCO4qm7aMB_lRFa9E1hIG7MFOvNH6MTdUXqFDYscRlKyAYb_sLCtoHOsmrBdyn9PQDteVMQS_RwYfdHBQtWHeCaewD0R_WSW9O5S4KGa4ku3puJZ1N7_tu4QDjP66QcaPP?purpose=fullsize)](https://steamdb.info/app/1369670/screenshots/)

**Planar Reflection**

積水、濕地與環境反射。

[![Real-time ocean simulation | Ryan Welch](https://images.openai.com/static-rsc-4/QzOP_kdsN5z5ez4ULVXaxmzU3O3VPyTLX9KW6A_OP7KqvU6CRHvsYvFiqvlqKKI5g0aeCJ3ogPL2voU2yj9nXuvrRqGfBiOsUerk8eCRFYJzKWt1HX1ZOtsmoZY5qF_whIJNX_9KizgOFW-4rxvVys-C1kqwm1fq43xkh2XEWGux0Z4pfZ2M3-3Vfb4U8-UB?purpose=fullsize)](https://ryanwelch.co.uk/project/ocean-simulation/)

**Gerstner Waves**

參數化波浪及水面光照。

[![Games202 Hw1 Percentage Closer Soft Shadow - 🥰Howl's Blog](https://images.openai.com/static-rsc-4/vzj9wmpF9sXNBSlcibSyPhh3g0RE7p3Eeab50MTqPpoUINqzQ7JECEd4T18bDIqjP7WSK45qUmeEkFPk1_MUgY7pjHkghM-GIT1GWLD3ZS3xXsUp511_6qZ1V7z2XTJC400BS8IhuVG01dCCnLyj9iUsJV5NFfT56mxrILXPv0AwsCZS78brKKJWiX3Yy5jd?purpose=fullsize)](https://howl144.github.io/2023/05/15/00015.%20Games202%20Hw1/)

**Soft Shadows**

陰影柔化及距離相關半影。

即使幾何模型完全相同，成熟的環境渲染、陰影、光照及後處理也能大幅改變畫面的質感。

Saltline 的成果不是來自某一個獨立資產，而是所有視覺系統在同一場景中共同作用。

## 4.5 SDF 並不是 Saltline 的主要建模方式

這項技術選型尤其需要避免誤判。

Saltline 主體採用 Three.js 三角形 Mesh Rasterization，並在部分環境及距離計算中使用 SDF 等數學方法。

不能因為它全部由程式碼生成，就認定它是一款全場景 SDF Ray Marching 遊戲。

因此不建議 CNPGP 為了模仿 Saltline，直接改造成一套自製 SDF 遊戲引擎。

應重用成熟的 Mesh 渲染器，再按需求導入 SDF、Ray Marching、程序化材質及其他圖形學算法。

---

# 五、重新檢查原始用戶意圖：我們確實曾經把技術優先順序放錯

本輪重新搜尋專案附件後，發現一項非常重要的歷史決策。

在《CNPGP\_討論.md》第 863 行，主人已經明確提出：

> 必須以《Saltline》為例的「全代码JIT遊戲技術」為主要技術選型

這不是本輪才新增的要求，而是 CNPGP 最初的核心設計原意之一。

然而，在後續《CNPGP\_升級\_討論.md》第 7519 行，Saltline 相關研究已經被列為：

| 技術 | 用途 | 優先級 |
|--------|--------|--------|
| Saltline 相關研究 | 全代碼遊戲美術及生產技術 | P3，方法研究 |

這是一項明確的優先級偏移。

## 5.1 歷史設計原意追溯

| 原始文件及定位 | 設計原意 |
|--------|--------|
| 《CNPGP\_討論.md》L863 | Saltline 全代碼 JIT 為主要技術選型 |
| 《CNPGP\_討論.md》L895-978 | 已有 Saltline 技術研究 |
| 《CNPGP\_藍圖.md》L38 | Saltline 全代碼 JIT 優先 |
| 《CNPGP\_藍圖.md》L102 | PCG、程序化材質、音效及 Runtime |
| 《CNPGP 藍圖外部工具整合\_討論.md》L229-247 | Mirage、GeoMeshy 程序化候選 |
| 《CNPGP\_升級\_討論.md》L7519 | Saltline 降為 P3 方法研究 |

這些定位來自本輪對已掛載 Markdown 附件的直接文字搜尋。

原始討論並沒有要求拒絕所有外部資產，也沒有強制所有資產每幀重新生成；它要求的是將 Saltline 式全程式碼程序化生產放在主要技術路線。

後續允許混合資產生產本身不是錯誤。

**錯誤在於混合資產路線逐漸成為美術問題的主要解決方案，而原始程序化圖形學能力卻沒有取得相應的實作深度及優先級。**

## 5.2 技術方向的偏移

原始設計方向

Saltline 式高階程序化美術

AI 編寫成熟圖形學算法及遊戲

專業遊戲畫面

---

後續實際發展方向

工程契約、治理、工具登錄、驗收

基礎幾何生成器＋簡單 Shader

美術品質不足

嘗試增加圖片模型、監督角色及 LANE

最後一步並沒有直接修復第二步缺少的圖形學能力。

---

# 六、CNPGP 與 Saltline 的實際程式碼交叉比對

本輪重新讀取 CNPGP v0.2.2 與 AES v0.10.0 的現行 Repo，確認不是單純沿用前回合的版本判斷。

## 6.1 CNPGP 現行 Painted Frontier Shader

原始碼：[github.com](https://github.com/shw097-team/CNPGP/blob/main/games/windforge-expedition/shaders/painted_frontier.gdshader?utm_source=chatgpt.com)

Blob SHA：`7c620cddec51c4d5063ab8984b45b41bab7f08be`

現行 Shader 的核心內容為：

```glsl
float wave = sin(
    world_pos.x * 2.7 * brush_scale
    + sin(world_pos.z * 1.9)
) * 0.5 + 0.5;

float layers = floor(wave * 3.0) / 2.0;

float speck = sin(
    (world_pos.x + world_pos.z + world_pos.y)
    * 11.0
) * 0.05;

float mix_value = clamp(
    0.16 + 0.68 * layers + speck,
    0.0, 1.0
);
```

然後透過兩種顏色與 Grain Texture 混合產生表面：

```glsl
ALBEDO = mix(
    primary_color.rgb,
    secondary_color.rgb,
    mix_value
) * (0.62 + 0.62 * grain);

ROUGHNESS = 0.92;
METALLIC = 0.0;
```

此外，Shader 使用 `specular_disabled`。

這個 Shader 是合理的簡易風格化材質，但它並不是成熟的程序化手繪材質生成系統。

其本身沒有實作多尺度材質合成、材質特徵遮罩、Height-to-Normal、可變粗糙度、邊緣磨損及其他進階表面技術。

## 6.2 兩者真正的技術差距

| 技術能力 | Saltline 已有技術 | CNPGP 已讀取實作 |
|--------|--------|--------|
| 幾何生成 | 參數化組件及複雜輪廓 | 基礎幾何組合 |
| 倒角及法線 | 專門處理 | 代表性生成函數未展示同等能力 |
| 表面變形 | 多種物件專用算法 | 代表性生成函數未展示 |
| 材質家族 | 多種專用 PBR 函數 | 簡易風格 Shader |
| Height／Normal | GPU 生成 | Painted Shader 未實作 |
| Roughness | 隨表面變化 | 固定 0.92 |
| Metallic | 依材質區域變化 | 固定 0 |
| Specular | 使用標準 PBR | 明確停用 |
| 材質變體 | 遮罩、Seed、Tint | 主要為顏色及 Profile |
| GPU Baking | 專門的材質生成流程 | 未取得同等實作證據 |
| 環境效果 | 專用環境 Shader | 未取得同等實作證據 |
| 多階段後處理 | 專門渲染流程 | 未取得同等實作證據 |
| 動態視覺 | 程序化動態及效果 | 已有基礎動畫與 VFX |
| 效能最佳化 | 批次、快取、品質分級 | 已有 LOD 與本地效能驗收 |

這裡不是要求手繪風格必須使用金屬反射或寫實 PBR。停用 Specular 在某些插畫化風格中完全合理。

真正的問題是：**CNPGP 尚未建立足夠成熟、符合各種美術方向的程序化材質能力，卻已經使用相對簡單的材質來代表專業美術生產成果。**

## 6.3 根因鑑定

| 根因層級 | 鑑定結果 | 證據強度 |
|--------|--------|--------|
| R1 原意優先級偏移 | Saltline 主要技術降為 P3 | 高 |
| R2 幾何實作深度不足 | 直接讀取 Blender 生成器 | 高 |
| R3 材質算法深度不足 | 直接讀取 Godot Shader | 高 |
| R4 美術驗收語義不足 | 前回合 PDQS 審查收據 | 高 |
| R5 場景渲染技術整合不足 | 與 Saltline 技術組合比對 | 中高 |
| R6 工程資源分配偏治理 | Repo 成果與歷史決策比對 | 中 |
| R7 模型能力及推理預算差距 | 缺少同條件對照實驗 | 未鑑定 |

R1-R4 是已經具有直接證據的設計或實作缺口。

但尚未執行隔離式因果實驗，因此不能宣稱已經證明某一項是所有美術品質問題的唯一根因。

---

# 七、真正應該研究的技術領域及方法論

Saltline 所代表的技術路線，在電腦圖形學領域早已存在多年，並非 Claude Fable 5.2 發明的新技術。

AI 的突破在於能夠自主組合及實作這些成熟技術。

| 技術領域 | 英文研究關鍵字 | CNPGP 價值 |
|--------|--------|--------|
| 程序化內容生成 | Procedural Content Generation | 世界及內容 |
| 程序化建模 | Procedural Modeling | 角色及物件 |
| 參數化建模 | Parametric Modeling | 資產家族 |
| 程序化材質合成 | Procedural Material Synthesis | 表面美術 |
| 程序化紋理 | Procedural Texture Generation | 紋理細節 |
| 即時渲染 | Real-time Rendering | 整體畫面 |
| 數學式圖形 | Mathematical Graphics | 基礎算法 |
| 著色器藝術 | Shader Art | 視覺表現 |
| 非寫實渲染 | Non-photorealistic Rendering | 手繪及插畫 |
| 程序化動畫 | Procedural Animation | 動態表現 |
| 數位訊號處理 | DSP Audio Synthesis | 程序化音效 |
| 極小體積圖形 | Demoscene／Sizecoding | 全代碼生成 |
| 技術美術 | Technical Art | 各項技術整合 |

其中最值得補入 CNPGP 的方法論，是 **Technical Art × Procedural Graphics × Demoscene Engineering**。

Demoscene 長期研究如何利用數學函數及少量程式碼生成大量高品質圖形、動畫及音樂。Saltline 可以視為這類成熟技術與 AI Coding Agent 自主施工能力的結合。

## 7.1 Demoscene 的經典技術案例

[![kkrieger, a First Person Shooter From the Demoscene That’s Only 96K – Dynamic Subspace](https://images.openai.com/static-rsc-4/q4Y8RRvDz_6tjoMkDppEAdf5vqC2LYkAjzrq98g1c7McZlV67Rd6viP_p7Hw9fqdFhQFE6kcNEf2jjR--DlAKqBEqa6OD9T7ie8J0far3UbDCmXkhz8_IoBwBl12bKfLHXqSRPfVp7vHUOP7nAd1eV7u-esRWanDKpRgxWGeAuwC1zWk1qgm7c4s6z9bCnn0?purpose=fullsize)](https://dynamicsubspace.net/2024/07/30/kkrieger-a-demoscene-first-person-shooter-thats-only-96k/)

**\.kkrieger**

96KB 級程序化 3D FPS 經典案例。

[![Fermi Paradox: 64KB of Virtual Space](https://images.openai.com/static-rsc-4/PLG36HBipHsg0pRBh5i0H7LmXZpHs3cOSo_NzayGQ_eNy8-jVsu6arHbrNdZFbC7ZqgRakgIigNeG-1WwNc_BY5AksVAycDy9Q1Y4wm2JqJdD8dZP0BrGWNQRlf3-81zMEv7l3P-IzVEN9U7n-FHC3ph05jH_C5ulmsGkw0uM20Awwi1btnozQ0w-Wb1Owkt?purpose=fullsize)](https://80.lv/articles/fermi-paradox-64kb-of-virtual-space)

**Fermi Paradox**

以極小程式碼體積呈現複雜程序化圖形。

[![fr-041: Debris by Farbrausch - Demozoo](https://images.openai.com/static-rsc-4/svJNzeVoh9iR_Wfc-3fGQr7nL2gl-4_xJlkg0GoLVr853K54UPL27C-rzg4vzZkA5fUMfdkWToCKmsjFYMtEdgv5yr8g6lpaI3qERjMOVYkMPoZ8XxLX4hJs4R2X6z7UUUwQirOBujX_mTgIPDJMg5DeZHT1g9IFVCg03yz8RPwqyUjQPmjZhd_MFbpMY5qk?purpose=fullsize)](https://demozoo.org/productions/100/)

**Debris**

程序化城市及電影化畫面。

[![Image](https://images.openai.com/static-rsc-4/b5MmEXABLNb4d40CR6Qhy8cZwbxFI7nxYes9G8r1i96MA7GPGRS-I3xLIbOWe6DmFYO7vjlOra9Ua7h9Gn105oUQxpcq-DtE9XmAkNRqESKeceAlZcjH57OsTBS3_reSENS8x-SpouR6keAcnrWemXnn4oTOiN1sZr3AUGfqVL54qq29hnzzCPoWzMwlqUus?purpose=fullsize)](https://www.kevs3d.co.uk/dev/shaders/)

**Elevated**

數學式地形及大氣渲染。

這些是歷史技術案例，不是 2026 年 11 月以後的新作品。其價值在於提供成熟技術傳承，避免 CNPGP 重新發明早已存在的程序化圖形算法。

---

# 八、最值得 CNPGP 導入的成熟開源工具及函數庫

本輪工具選型應與前回合不同。

優先尋找能直接提升程序化圖形生產能力的工具，而不是尋找更多 AI Agent Framework。

## 8.1 P0：Material Maker

[![Install Material Maker on Linux | Flathub](https://images.openai.com/static-rsc-4/6NDsWFtLiol3xSwO2U0mLWRFcuIBCUeem6QG5-MgU27-ep_Omm-EtVM783v1lFGjgb5STrIt1oC9gudckwTwXNeompfhwgN4w0Vs1vtqvwlBQWbWos_ztwfw9XCpxyFSJFAf8NehzFixGbpWU8B4eu2QgqnT5ec3WtX-OgQeqJU51fmo-LcvsWKXGPBCyWFk?purpose=fullsize)](https://flathub.org/en/apps/io.github.RodZill4.Material-Maker)

**[github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com)**

MIT · Godot · GLSL · Procedural PBR

開源程序化材質生成工具，能透過節點及 GLSL 函數合成材質。

本輪研究中，這是最符合 CNPGP 當前材質缺口的成熟現成輪子之一。

其官方資料確認具備：

- 超過 200 種節點。
- GLSL 自訂節點及 Shader 合成。
- PBR 多通道材質。
- Godot、Unity、Unreal 材質輸出。
- 社群材質、節點及筆刷庫。
- 開源 MIT 程式碼。

本輪搜尋快照顯示 GitHub 約 6,600 Stars，但這是累積熱度，不是近兩個月新增熱度。\[[GitHub - RodZill4/material-maker: A procedural textures authoring and 3D model painting tool based on the Godot game engine](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com); [Material Maker](https://www.materialmaker.org/?utm_source=chatgpt.com); [GitHub](https://github.com/RodZill4/material-maker?ref=winstall&utm_source=chatgpt.com)\]

### CNPGP 整合方式

不需要要求 AI 模擬人類逐個拖曳節點。

應研究如何由 Coding Agent 直接建立及修改材質圖、GLSL 函數與參數，並利用既有生成及輸出能力。

```text
Material Recipe
  → Material Maker Graph / GLSL
  → Procedural Texture Generation
  → PBR Maps
  → Godot / Three.js Material
```

對於嚴格 Runtime-only 的 Saltline Profile，則需要將已授權的算法適配成 Runtime Shader，而不是直接把預先輸出的圖片當成全 Runtime 生成成果。

**裁決：P0 ADAPT，優先解決材質生產能力。**

## 8.2 P0：LYGIA Shader Library

[![LYGIA v1.1.6 is out! https://lygia.xyz/ is the first cross shading language library. And this new version is packed with new features.  * better parity between HLSL and GLSL * new SDF functions *… | Patricio Gonzalez Vivo](https://images.openai.com/static-rsc-4/_m97b4LtvvMjrfI4m9Bpo7Bt9PQ8zaqaOq1oTHfowGy3EHzWGAp1xiHSXm1MqCRoTVDbjpWWyGEG_n3w_jjpMazpXvCUIFwX4gQbxuQ5CH8vzWceryG-BonPfN5EPYRJtodGJvScTMZxcj6zBkM6nImb3KbIEeoSLUuriayK9XXmJ8AKjCI5gPLp8ITRsUpt?purpose=fullsize)](https://www.linkedin.com/posts/patricio-gonzalez-vivo-238672165_lygia-v116-is-out-httpslygiaxyz-is-activity-7120379530598354944-2t5o)

**[github.com](https://github.com/patriciogonzalezvivo/lygia?utm_source=chatgpt.com)**

跨平台 Shader 函數庫

將大量圖形學算法整理為可組合及按需引用的函數。

LYGIA 支援多種 Shader 語言及環境，適合提供程序化材質與即時圖形效果的基礎函數。\[[GitHub - patriciogonzalezvivo/lygia: LYGIA, it's a granular and multi-language (GLSL, HLSL, Metal, WGSL, WEGL and CUDA) shader library designed for performance and flexibility](https://github.com/patriciogonzalezvivo/lygia?utm_source=chatgpt.com)\]

CNPGP 不應重新從零撰寫所有 Noise、色彩轉換、取樣及圖形數學函數。

應由 SBB 按實際需求挑選既有函數，並完成授權與 Godot Shader 語法適配。

**裁決：P0 REUSE／ADAPT，不整包無條件導入。**

## 8.3 P0：Godot 原生程序化圖形能力

Godot 本身就具備成熟的程序化 Mesh 建立介面。

| 原生能力 | 用途 |
|--------|--------|
| `ArrayMesh` | 直接建立頂點及索引資料 |
| `SurfaceTool` | UV、Normal、Vertex Color |
| `MeshDataTool` | 幾何及拓撲加工 |
| `FastNoiseLite` | Noise 及程序化分布 |
| `NoiseTexture2D` | 程序化紋理 |
| `ShaderMaterial` | 自訂材質 |
| `SubViewport` | Offscreen Texture Baking |
| `RenderingDevice` | 進階 GPU 計算 |
| `MultiMesh` | 大量重複物件 |
| `GPUParticles3D` | 即時特效 |
| `WorldEnvironment` | 光照及後處理 |
| `Skeleton3D` | 骨架及動態模型 |

官方文件已確認 `ArrayMesh` 與 `SurfaceTool` 支援直接由程式碼生成幾何。\[[Using the SurfaceTool](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/surfacetool.html?utm_source=chatgpt.com); [ArrayMesh](https://docs.godotengine.org/en/stable/classes/class_arraymesh.html?utm_source=chatgpt.com)\]

這代表 CNPGP 不需要先建立另一套自製 Mesh Runtime。

**裁決：P0 REUSE。**

## 8.4 其他成熟技術庫與研究資源

以下列為後續 SBB 的具體候選，不代表本輪已完成所有版本及授權資格化。

| 工具／資源 | 主要能力 | 建議 |
|--------|--------|--------|
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | Noise、FBM、Domain Warp | 優先原生重用 |
| [github.com](https://github.com/LucasLuchetta/GeoMeshy?utm_source=chatgpt.com) | 參數化幾何 | 延續原選型 |
| [github.com](https://github.com/blender/blender?utm_source=chatgpt.com) | 幾何節點、BMesh、曲線及加工 | 保留 |
| [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | Saltline 同類渲染環境 | P0 參考 Profile |
| [github.com](https://github.com/zeux/meshoptimizer?utm_source=chatgpt.com) | Mesh 最佳化 | P1 |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 幾何布林運算 | P1 |
| [github.com](https://github.com/libigl/libigl?utm_source=chatgpt.com) | 幾何處理算法 | JIT |
| [mercury.sexy](https://mercury.sexy/hg_sdf/?utm_source=chatgpt.com) | Demoscene SDF 函數 | JIT |
| [iquilezles.org](https://iquilezles.org/articles/?utm_source=chatgpt.com) | SDF、Noise、光照、數學圖形 | 技術知識庫 |
| [thebookofshaders.com](https://thebookofshaders.com/?utm_source=chatgpt.com) | Shader 數學與圖案 | 技術知識庫 |
| [godotshaders.com](https://godotshaders.com/?utm_source=chatgpt.com) | 社群 Shader 實作 | 逐項授權重用 |
| [github.com](https://github.com/gdquest-demos/godot-shaders?utm_source=chatgpt.com) | Godot Shader 範例 | ADAPT |
| [faust.grame.fr](https://faust.grame.fr/?utm_source=chatgpt.com) | 程序化音訊 DSP | P1 |
| [github.com](https://github.com/KilledByAPixel/ZzFX?utm_source=chatgpt.com) | 程序化音效 | Web Profile |
| [github.com](https://github.com/galloscript/TexGraph-Public?utm_source=chatgpt.com) | 節點式程序化紋理 | Material Maker 備選 |

其中 Mirage、AssetMaking、PICG、Threedog.js 等原始討論中的候選，也應重新依本輪拆解出的具體圖形能力評估，而不是僅因為名稱包含 PCG 或全代碼生成便直接導入。

---

# 九、2026 年 11 月以後的社群成果：Saltline 並非無法延伸的單一案例

## 9.1 Saltline 四關卡擴充

[dliangthinks.me](https://www.dliangthinks.me/technology/saltline/?utm_source=chatgpt.com)

2026 年 12 月近期發表的文章，展示將原始 Saltline 延伸為四個任務場景，整體單一 HTML 約 1.7 MB。\[[Saltline and the 1.4 MB World](https://www.dliangthinks.me/technology/saltline/?utm_source=chatgpt.com)\]

這是與 CNPGP 重用目標高度相關的案例。

它展示了當基礎程序化幾何、材質及遊戲系統已經建立後，增加場景內容不必等比例增加大型外部資產。

## 9.2 Codex × Bevy 的 Saltline 重製

[github.com](https://github.com/ianpurton/saltline?utm_source=chatgpt.com)

2026 年 11 月 11 日，開發者在 Reddit 分享使用 Codex、Rust 與 Bevy 0.20 重製 Saltline 的經驗。

但作者承認視覺成果不如原作，後續留言亦確認不少模型使用 GLB，只有部分物件為程序化生成。\[[I rebuilt the Anthropic Showcase in Bevy.](https://www.reddit.com/r/bevy/comments/1xtmqrt/i_rebuilt_the_anthropic_showcase_in_bevy/?utm_source=chatgpt.com)\]

這項反證很重要：

**更換遊戲引擎、使用另一個高能力 Coding Agent，並不會自動複製 Saltline 的美術品質。**

真正需要轉移的是技術實作、材質、光照、場景構成及其整合方式。

## 9.3 其他近期全程式碼案例

GitHub 的 Procedural Graphics 主題索引中，還找到 2026 年 11 月 3 日更新的相關專案：

| 專案 | 技術方向 |
|--------|--------|
| [github.com](https://github.com/StarKnightt/jungle-trail?utm_source=chatgpt.com) | Three.js 程序化叢林 |
| [github.com](https://github.com/StarKnightt/foggy-pine-trail?utm_source=chatgpt.com) | 程序化森林與霧氣 |
| [github.com](https://github.com/Boning1011/motion-cops?utm_source=chatgpt.com) | 程序化即時圖形 |

來源：[github.com](https://github.com/topics/procedural-graphics?utm_source=chatgpt.com)。\[[procedural-graphics · GitHub Topics](https://github.com/topics/procedural-graphics?utm_source=chatgpt.com)\]

這些案例值得作為不同場景類型的技術候選，但目前沒有足夠資料將它們評定為 Saltline 同等品質，也未取得近兩個月 Star Growth、Contributor Activity 或社群討論量的完整統計。

---

# 十、應該選擇 Godot 還是 Three.js？

這次必須重新評估前回合將 Godot Hybrid 3D 設為主要路線的決策。

Saltline 使用 Three.js，這使 Three.js 成為目前最適合進行 Saltline 技術重建及對照研究的環境。

但這並不代表 Three.js 的美術品質上限高於 Godot。

| 比較項目 | Three.js | Godot | Blender |
|--------|--------|--------|--------|
| Saltline 技術直接對照 | 最佳 | 需要移植 | 不適用 |
| 全程式碼 Runtime 生成 | 優秀 | 優秀 | 主要為離線生成 |
| GLSL 算法移植 | 容易 | 需要語法適配 | 依工作流 |
| 自訂渲染流程 | 高度自由 | 有引擎約束 | 非遊戲 Runtime |
| 原生遊戲系統 | 需自行整合 | 完整 | 不適用 |
| 物理及導航 | 外部或自建 | 原生 | 非主要用途 |
| 複雜遊戲生產 | 工程量較大 | 較完整 | 資產生產 |
| Steam 桌面遊戲 | 需要額外封裝 | 原生 Export | 不適用 |
| CNPGP 現有整合 | 已有 Web 基礎 | 已有 3D E2E | 已有生成器 |

## 10.1 最佳方案：雙 Runtime Profile，而非全面換引擎

| Profile | 定位 | 主要用途 |
|--------|--------|--------|
| **Procedural Web 3D** | Three.js | Saltline 技術重建、快速視覺實驗、Web 遊戲 |
| **Procedural Native 3D** | Godot | 完整遊戲生產、複雜 Runtime、Steam |
| Hybrid Art 3D | Godot＋Blender＋外部資產 | 特定美術需求 |
| Canvas 2D | 現有 Web Profile | 輕量 2D 遊戲 |

應優先恢復及強化 Procedural Web 3D，直接研究 Saltline 的圖形技術。

當某項算法在 Three.js 中已經建立清晰的輸入、輸出及視覺成果後，再將適合的能力移植到 Godot。

這樣做比同時改寫所有圖形算法及切換 Runtime 更容易定位問題。

---

# 十一、CNPGP 正確的程序化美術生產架構

本輪建議的架構應比前回合 AVD-LANE 方案更加簡單。

**不新增外掛、不新增永久 Agent、不新增獨立控制面。**

直接擴充現有 AAF-CN、GPCR、Skills 與 Runtime Profile。

**Owner × Codex × AES**

用戶原意、工程目標及既有施工控制

**CNPGP Game Design**

遊戲設計＋Art Direction＋場景視覺目標

**CKRS × SBB**

搜尋成熟圖形學算法、函數庫及現成配方

## AAF-CN Procedural Graphics

成熟算法＋原生 API＋可重用程序化配方

**Three.js**

Web Runtime

**Godot**

Native Runtime

**真實遊戲畫面**

Screenshot／Video／Runtime Performance

Codex 直接觀察及修補

**既有 Observatory × Assure**

品質驗收及回歸

**Experience Registry**

沉澱成熟算法及程序化美術能力

這個架構不需要指定 MiMo Pro，也不需要 GPT Images 才能開始運作。

AI 的主要責任是選擇成熟算法、編寫程式碼、執行遊戲、觀察實際畫面並修補缺陷。

這才是最接近 Saltline 的工程生產方式。

---

# 十二、前回合的 AVD-LANE、GPT Images、MiMo 應如何處置？

不建議完全刪除這些規劃，但應重新調整優先級及必要性。

| 前回合方案 | 原優先級 | 本輪修正 |
|--------|--------|--------|
| AVD-LANE | P0 | 非必要，延後 |
| GPT Images Provider | P0 | 選用 |
| MiMo-Pro 美術監督 | P0 | 選用 |
| DeepSeek／Flash 施工 | P0 | 模型路由選項 |
| Visual-to-Code | P0 | 保留為既有 Skill 方法 |
| DrawTrace 視覺修補 | P0 | 保留核心方法 |
| ref2game-godot | P0 | Hybrid Profile 候選 |
| GameFactory-3A | P0 | Hybrid Profile 候選 |
| 成熟外部模型資產 | P0／P1 | 按遊戲需求 |
| 程序化幾何 | 基礎能力 | **升為 P0** |
| 程序化材質 | 基礎能力 | **升為 P0** |
| 程序化環境渲染 | 未充分展開 | **升為 P0** |
| Saltline 技術逆向研究 | P3 | **升為 P0** |

最重要的是，不再要求每個遊戲美術工作包都經過複雜的模型分工。

Native Codex 本身已經可以承擔相當程度的技術研究、圖形程式設計、視覺觀察及修補工作。

只有出現具體能力或成本瓶頸時，才按 JIT 原則引入額外 Provider。

---

# 十三、應建立的程序化圖形能力庫

前回合提出 Verified Visual Capability 的概念仍然有價值，但其內容應從 AI 美術監督收據，轉向真正可以執行及重用的圖形算法。

建議將其定位為現有 AAF-CN 與 GPCR 下的 **Procedural Graphics Recipes**。

以下是建議的 40 項能力分類，並不是要求新增 40 個 Skill、Agent 或外掛。

## 13.1 Geometry：程序化幾何

| ID | 能力 | 用途 |
|--------|--------|--------|
| PG01 | Bevel／Chamfer | 硬表面倒角 |
| PG02 | Rounded Primitives | 圓角幾何 |
| PG03 | Extrusion | 輪廓擠出 |
| PG04 | Loft／Sweep | 曲線及截面建模 |
| PG05 | Lathe | 旋轉體 |
| PG06 | Parametric Surface | 參數化表面 |
| PG07 | Mesh Deformation | 凹陷、變形、布料外觀 |
| PG08 | SDF／Boolean | 特殊幾何 |
| PG09 | Normal／Tangent Processing | 表面光照 |
| PG10 | UV／Vertex Color | 材質映射及細節 |

## 13.2 Material：程序化材質

| ID | 能力 | 用途 |
|--------|--------|--------|
| PG11 | Seeded Noise | 確定性生成 |
| PG12 | FBM／Domain Warp | 多尺度自然紋理 |
| PG13 | Voronoi／Cellular | 石材及細胞圖案 |
| PG14 | Material Masks | 材質區域分離 |
| PG15 | Height-to-Normal | 表面微結構 |
| PG16 | PBR Channel Synthesis | 多通道材質 |
| PG17 | Edge Wear／Weathering | 邊緣磨損 |
| PG18 | Triplanar／Projection | 材質投影 |
| PG19 | GPU Texture Baking | 高效材質生成 |
| PG20 | Atlas／Tint／Variants | 材質重用 |

## 13.3 Environment &amp; Rendering

| ID | 能力 | 用途 |
|--------|--------|--------|
| PG21 | Procedural Terrain | 地形 |
| PG22 | Sky／Clouds | 天空及雲層 |
| PG23 | Water／Waves | 水面 |
| PG24 | Vegetation | 植被 |
| PG25 | Atmospheric Scattering | 大氣層次 |
| PG26 | Lighting／IBL | 環境光照 |
| PG27 | Shadow Techniques | 陰影 |
| PG28 | Reflections | 反射 |
| PG29 | Post-processing | 畫面整體效果 |
| PG30 | NPR／Illustrative Rendering | 手繪、插畫化 |

## 13.4 Dynamic Graphics &amp; Optimization

| ID | 能力 | 用途 |
|--------|--------|--------|
| PG31 | Procedural IK | 程序化肢體 |
| PG32 | Motion Blending | 動態混合 |
| PG33 | Secondary Motion | 次級運動 |
| PG34 | GPU Particles | 即時特效 |
| PG35 | Procedural Decals | 表面細節 |
| PG36 | Procedural UI | 介面圖形 |
| PG37 | Mesh Batching／Instancing | 大量物件 |
| PG38 | LOD／Culling | 效能 |
| PG39 | Seed／Cache／Lazy Bake | 生成效率 |
| PG40 | Adaptive Quality | 動態品質分級 |

這 40 項應優先映射至現有 23 項 GPCR Capability，而非直接破壞其 Exact-set 契約。

例如 PG11-20 可作為 `material.generate` 與 `texture.generate` 的子能力。

---

# 十四、最重要的重用策略：算法、材質、物件及場景四級重用

Saltline 式技術最大的價值，不只是生成一個漂亮畫面，而是建立可以大量延伸的程序化能力。

**Level 1：Algorithm**

Noise、Bevel、Loft、Height-to-Normal

[![Scratched Worn Metal (Procedural) | FREE metal materials | BlenderKit](https://images.openai.com/static-rsc-4/po1s8nKJYs-LhIPBh6n8OHdsL132lq4e8Q1IJkqEIpBJW7R2hMPK8WHj_rrWBUDEmvSfhP7oNpzYdi2TZin9lyzRf7-pt-lf0zVfzMAsJcrY7iEZ6FHAzn9ee90jmnM7DSOE76DohFu3hQaFYEcpk4CjD2GJocW9WOUq4W-1nScqDD0QLwQq1oTZYWuMq_WX?purpose=fullsize)](https://www.blenderkit.com/asset-gallery-detail/e53134f9-d6ab-4e64-aed6-99085ebf8456/)

**Level 2：Material**

金屬、鏽蝕、油漆

[![Desert - Poliigon](https://images.openai.com/static-rsc-4/vJOpcjoA4P60vgsogCq9pC8ph0WiOznGvwDT73bj4mF5zG8KzF87-7BuGne67cglaryzoQDlf5ssbbH5RzOQlaeVRFQHQmJzsB_pCuRAmptIjX6i7nf-1_CB5kqaJyPpaR3NcTyJQlrhP1ot8JC4vKT7St2Cx6PFREn_8GzSaszoz_OZBvzsHvHJNtqSk1is?purpose=fullsize)](https://www.poliigon.com/search/desert)

**Level 2：Material**

岩石、沙土、風化

[![Combine 3D Models for Free Download - Meshy](https://images.openai.com/static-rsc-4/x0Pfl7vh-MPJvfkYLbClCA52tYSedL7twTGFEXdqBd4OKtZVID3iwUcYfY3hBtrkZDqbgMJXcAEvuUEABPZ3GeIC21mKjb7vpN7Jx4FvAZLks6Ld4xlKt3fpyKWFTdj9Bp4SVzGki0gOx0CJ2jZ8XlQ35kP2g2HVhc8geFwuuDyCJfwpxy8VD8g3vX5nH4Fw?purpose=fullsize)](https://www.meshy.ai/tags/combine)

機械家族

[![Low Poly Desert Town | Proto Series 3D Model](https://images.openai.com/static-rsc-4/lAbZSHY7JMkzW3rNVm7drYn6ip4EXhmOyJlMyjSqvLo2ZzLnmPF_N0OADp9FniQPjHAObuBIffsjdQrifTC3tm1vUW_fdUcXH1xMS3MUbkhpqz3avMJOnha2yu89z3BmaKpT4rBdKPcKS6kf3naFUj2u0X2XMudGiLAYyDmYZ118swseWWnMGN_4dXvFdm6O?purpose=fullsize)](https://shop.bitgem3d.com/products/desert-town-construction-kit-low-poly-3d-proto-series)

建築家族

[![Get This Incredible Stylized Rock Generator Made in Unity](https://images.openai.com/static-rsc-4/bwZKJs6Sjft3GpFLdUmI9_81eFPUGi-ETJFIIS1jWNBCzU9Hf_j44nV3_auZzB1HCBnAwsB_6VKvLu20mmQi8ebleCtiENqWDJd7Z6ojWCj1cm1xAle2V9i1Y5Ll7uRlyMlAhdBTHH4uF_fMREd_VmwL3FUJpO0KrGaNu46C4RgkJy6ReSL51HYQlb_NhgtR?purpose=fullsize)](https://80.lv/articles/create-rock-formations-with-this-incredible-stylized-generator-made-in-unity)

岩石家族

Level 3：Parametric Asset Families

[![How Splash Damage Built Efficient Material Systems for Gears Tactics](https://images.openai.com/static-rsc-4/k2WQvC7POrVlEeBNnJfRaITrOFM3vtboCSI4x18ci50q4TEddFJtGyWeOzku9qgx8_tBRvcZPP_XN24_86ac0NbOIwVAmcB8VxymQS00lP604AJxVPmRYwHCYKeAw6257mjdy4q1FNkYTw4sZf-n3LaRsiiKejWsdZHcEtiWxHYBqeZvKqHiPYtwIgPSXJYZ?purpose=fullsize)](https://80.lv/articles/how-splash-damage-built-efficient-material-systems-for-gears-tactics)

Level 4：完整場景組合（示意參考）

這與前回合「先完成基礎能力，再大量延伸」的設計原意完全一致。

差異在於，本輪將基礎能力明確定義為**可執行的圖形學函數與程序化配方**，而不是主要依賴 AI 美術總監的視覺分析。

---

# 十五、Saltline 技術逆向工程的完整可行方案

建議直接建立一次受 AES 管理的技術研究工作包：

**Saltline Procedural Graphics Technical Reconstruction**

它不是複製 Saltline 遊戲，而是研究及獨立重建其具有泛用價值的技術能力。

## 15.1 第一階段：原始版本與技術來源凍結

取得原始 One-shot 版本、後續人工修補版本、Meow Solo Bundle 及 Field Archive，分別建立版本與雜湊定位。

不同版本的程式碼、畫面及統計不能混用。

尤其 Field Archive 所記錄的 3.55 MB 原始 HTML 與常見的約 1.4 MB 遊戲版本，具有不同封裝內容，不能直接視為互相矛盾。

## 15.2 第二階段：重用現有逆向工程成果

利用 Field Archive 已抽取的 506 個函數、131 項技術目錄及數學公式，建立功能對應關係。

建議技術索引包含：

```text
Source Function
    → Mathematical Principle
    → Input Parameters
    → Generated Geometry / Texture
    → Runtime Dependencies
    → Visual Effect
    → Existing Open-source Equivalent
    → License / Reuse Decision
```

不應直接將 506 個函數全部複製到 CNPGP。

應先辨識哪些屬於通用圖形學算法、哪些是 Saltline 專屬遊戲邏輯、哪些已有成熟開源替代方案。

## 15.3 第三階段：建立最小獨立重建案例

| 案例 | 研究目的 |
|--------|--------|
| Procedural Metal | 多通道材質生成 |
| Procedural Concrete | 多尺度紋理 |
| Parametric Industrial Object | 複雜幾何生成 |
| Procedural Tarp | 幾何變形 |
| Procedural Decal Atlas | 標示及表面細節 |
| Procedural Sky | 天空及環境光 |
| Wet Surface | 粗糙度及反射 |
| Atmospheric Scene | 光照及霧氣 |
| Procedural Animation | IK 及動態 |
| Integrated Scene | 完整技術組合 |

每項案例使用原創內容，優先重用授權明確的外部算法。

## 15.4 第四階段：進行消融實驗

這是找出真正視覺品質來源最有效的方法之一。

將同一場景的各項能力逐步加入，固定攝影機、解析度、物件及 Seed，觀察視覺品質變化。

## 程序化畫面消融實驗示意

- [ ] 幾何細節與倒角 \(目前的選取項目無法使用。)

- [ ] 程序化材質與磨損 \(目前的選取項目無法使用。)

- [ ] 光照、陰影與反射 \(目前的選取項目無法使用。)

- [ ] 大氣及背景層次 \(目前的選取項目無法使用。)

- [ ] Decal 與場景細節 \(目前的選取項目無法使用。)

[恢復全部效果]

此為原理示意圖，不是 Saltline 或 Godot 的真實 GPU 渲染，也不是已執行的 Benchmark。

實際工程實驗應以真實 Runtime 畫面為準。

透過這種方法，CNPGP 才能分辨究竟是 Mesh、Material、Lighting 還是 Composition 造成品質不足，而不是將所有缺陷一律交給美術監督模型。

---

# 十六、如何將 Saltline 技術轉移到 DuneCrawl 類美術？

這是另一個非常重要的區別。

主人原本的遊戲目標包含 DuneCrawl 類手繪視覺、俯視角及風格化世界，而 Saltline 是偏寫實的工業港口 FPS。

兩者的美術方向不同，但大量基礎技術可以共用。

[![Docked - Game Database - gamepressure.com](https://images.openai.com/static-rsc-4/yAbdDruskOfuMeaB92UsOLgdFWmc35oSqdaqHqrXLoUYwegxREymjYlQOfNOOWO2SPyCmcnUHsTMNXezrTcZJGNUmnK_4UH2Wzyl5__yq75oUeO6cWjzdwlVfw-ao0v_agxuRy_ylROczkJDPQn511dM1ntcHGJ5931mQKYG3IN4_fw_noWER-aMkbP55c1n?purpose=fullsize)](https://www.gamepressure.com/games/docked/z36eec)

**Saltline**

寫實材質、濕地、反射、工業幾何

[![¿Imaginas cruzar el desierto a lomos de un cangrejo armado hasta las pinzas? Esto es justo lo que propone DuneCrawl, que acaba de aterrizar en Steam - PC - 3DJuegos](https://images.openai.com/static-rsc-4/MkF1TCjL4rR0TIyPB7eDKODvPyGlcinEO1LTl3Elf5uOcDgG96LiLngVV0ojuKic0TnJAyW1fYiVYXaEKWghZihq-PhGXMN5lsMTAsCl9JPH9FWpnydzbrSsd6OyGyTZR6BSUdGTF8xA-wTO4RhJ0e2RIo_1qF2bckcvfP23rgcq7e4F5UFbniQJdCwd6YHk?purpose=fullsize)](https://www.3djuegos.com/pc/noticias/imaginas-cruzar-desierto-a-lomos-cangrejo-armado-pinzas-esto-justo-que-propone-dunecrawl-que-acaba-aterrizar-steam)

**DuneCrawl**

手繪材質、插畫構圖、風格化幾何

## 16.1 共用技術與風格專用技術

| 技術 | Saltline | DuneCrawl 類目標 |
|--------|--------|--------|
| Parametric Geometry | 適用 | 適用 |
| Mesh Deformation | 適用 | 適用 |
| Noise／FBM | 適用 | 適用 |
| Texture Baking | 適用 | 適用 |
| Vertex Color | 適用 | 適用 |
| Atlas／Decal | 適用 | 適用 |
| PBR | 主要路線 | 選擇性使用 |
| 寫實反射 | 重要 | 非必要 |
| Painterly Texture | 非主要 | 重要 |
| Camera Projection | 非主要 | 重要候選 |
| NPR Shader | 非主要 | 重要 |
| Stylized Lighting | 非主要 | 重要 |
| 色彩及輪廓設計 | 重要 | 重要 |

因此，不能直接將 Saltline 的鏽蝕金屬、雨水及寫實港口 Shader 移植到 Windforge，就認為已達成 DuneCrawl 的美術原意。

應建立共用圖形學基礎，再為不同美術方向選擇專用的程序化配方。

## 16.2 手繪程序化美術的研究方向

應補充研究以下 NPR 技術：

| 技術 | 目的 |
|--------|--------|
| Painterly Shading | 筆觸及繪畫式明暗 |
| Color Quantization | 色彩層次簡化 |
| Palette Mapping | 統一色彩風格 |
| Directional Brush Patterns | 方向性筆觸 |
| Edge Stylization | 風格化邊緣 |
| Stylized Ambient Occlusion | 插畫式空間深度 |
| Camera-aligned Projection | 固定視角美術 |
| Hand-painted Procedural Texture | 程序化手繪紋理 |
| Stylized Shadow | 風格化陰影 |
| Composition-driven Lighting | 構圖導向光照 |

這是 Saltline 路線延伸至主人真正遊戲目標時，必須補足的專業圖形學領域。

---

# 十七、CNPGP × AES 最小工程升級方案

本輪建議不再將下一版定位為大型 AI 美術架構升級，而改為：

**CNPGP Procedural Graphics Foundation Upgrade**

候選版本仍可使用 v0.3.0／AMBP r8，但正式版本由 Owner 決定。

## 17.1 工程工作包

| WP | 施工目標 | 主要交付 |
|--------|--------|--------|
| WP00 | 原意及優先級修正 | Saltline P0 基線 |
| WP01 | Saltline 技術逆向研究 | 函數與算法索引 |
| WP02 | 成熟工具 SBB | 實際選型及授權 |
| WP03 | Geometry Foundation | 成熟幾何生成配方 |
| WP04 | Material Foundation | 程序化多通道材質 |
| WP05 | Environment Foundation | 天空、地表、光照 |
| WP06 | Dynamic Graphics | 動畫及 VFX |
| WP07 | Three.js Golden Scene | 原創高品質場景 |
| WP08 | Godot 技術移植 | 原生 Runtime 能力 |
| WP09 | NPR／Painterly Profile | 手繪風格 |
| WP10 | Windforge Visual Rescue | 真實遊戲修補 |
| WP11 | Reuse／Holdout | 跨場景能力重用 |
| WP12 | Regression／Release | 原有功能及新能力驗收 |

這十三個工作包是候選施工分解，不代表新增十三個永久 Agent。

前回合 v0.2.2 已確認的九項殘留缺口仍應處理，但不應再次將治理修補變成阻止圖形技術研究的漫長前置階段。可在 AES 授權的互斥工作範圍內平行處理。

## 17.2 最小 Repo 變更範圍

| 現有位置 | 建議變更 |
|--------|--------|
| `skills/cnpgp-procedural-assets/` | 增加高階程序化圖形方法 |
| `skills/cnpgp-game-runtime/` | GPU Baking、渲染及 Runtime 整合 |
| `skills/cnpgp-experience/` | Art Direction、Composition |
| `skills/cnpgp-observatory-qa/` | 視覺消融及真實畫面 |
| `generators/` | 可執行程序化配方 |
| `profiles/` | Procedural Web／Native Profile |
| `stack/` | 圖形學 Provider 與能力映射 |
| `verification/` | 圖形能力及視覺回歸 |
| `evidence/` | 實際渲染及比較證據 |
| `AMBP/` | 原意、工作包及驗收更新 |

AES v0.10.0 的 README 已明確要求保持薄控制面，不新增第二個 Scheduler、Daemon 或 Canonical Writer。

本輪方案完全符合這項架構原則。

原始來源：[github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com)，本輪讀取 Blob SHA `cbded32f2304a0e035477c7a441546160e3f39f3`。

---

# 十八、工程驗收應如何設計，才不會再次出現 Windforge 問題？

不應再將主要驗收目標設定為：

- 生成了多少 GLB。
- Shader 是否成功編譯。
- 是否具有多個 Art Profile。
- 是否取得大量 Lifecycle Receipts。
- 畫面是否非空白。

這些仍然是必要的技術檢查，但不足以證明程序化美術品質。

## 18.1 新的程序化圖形驗收重點

| ID | 驗收目標 |
|--------|--------|
| PGC01 | 原創資產由程式碼完整重建 |
| PGC02 | 生成結果具有明確物件特徵 |
| PGC03 | 倒角、法線及 UV 正確 |
| PGC04 | 多通道材質具有可辨識表面特徵 |
| PGC05 | 材質變體保留合理一致性 |
| PGC06 | Seed 與參數可重建 |
| PGC07 | GPU Baking 與 Cache 正常 |
| PGC08 | 光照及陰影具有空間層次 |
| PGC09 | 場景整體具有統一美術方向 |
| PGC10 | 動態效果及動畫可讀 |
| PGC11 | 真實遊戲畫面達到核准目標 |
| PGC12 | 既有低品質案例不被錯誤判為專業品質 |
| PGC13 | 已驗收能力可延伸新資產 |
| PGC14 | 已驗收能力可重用至未見場景 |
| PGC15 | 效能及生成成本符合目標硬體 |

這些驗收應整合現有 PDQS、AD-VQA 與 Observatory，不另建一套競爭性的品質治理系統。

## 18.2 必須區分的三種全程式碼成果

| 等級 | 定義 |
|--------|--------|
| Code-generated | 資產由程式碼生成，允許離線輸出 |
| Runtime-generated | 遊戲啟動或按需由程式碼生成 |
| Fully procedural runtime | 核心美術資產不依賴外部預製圖片、Mesh 或音訊 |

Saltline 技術重建 Profile 應以第三類為目標。

CNPGP 整體則保留三種方式，避免對所有遊戲強加不必要的 Runtime 生成成本。

---

# 十九、為何不應立即重新製作整款 Windforge？

應先隔離技術問題。

目前最有效的順序是：

1. **Material Lab**
   
   先建立具有成熟質感的程序化材質。
2. **Geometry Lab**
   
   建立一組具有成熟造型的原創程序化物件。
3. **Lighting Lab**
   
   建立具有空間感、構圖及環境層次的場景。
4. **Procedural Golden Scene**
   
   將上述能力整合成一個完整可運行畫面。
5. **Playable Vertical Slice**
   
   加入實際互動、動畫、遊戲及 VFX。
6. **Windforge Visual Rescue**
   
   使用已建立的成熟能力修補原有遊戲。
7. **Cross-game Reuse**
   
   將相同算法應用至其他原創遊戲。

如此才能證明 CNPGP 得到的是一套真正可以重用的程序化圖形能力，而不是只針對 Windforge 寫了一次特殊美術程式碼。

---

# 二十、研究證據、限制及裁決信心度

## 20.1 本輪已取得的主要證據

| 來源 | 取得內容 |
|--------|--------|
| Saltline Field Archive | 直接 GitHub README |
| Meow Solo 技術拆解 | 11 月發布、12 月更新 |
| 韓國 Saltline 技術拆解 | 材質及渲染交叉證據 |
| 通往 AGI 之路 | 中文 PCG 研究 |
| Dong Liang | 近期四關卡擴充 |
| Bevy 社群 | 跨引擎重製反證 |
| Material Maker | 官方及 GitHub 文件 |
| LYGIA | GitHub 函數庫文件 |
| Godot | 官方程序化 Mesh 文件 |
| CNPGP | 現行 README、生成器、Shader |
| AES | 現行 README |
| 原始專案附件 | Saltline 原意及優先級定位 |

## 20.2 本輪執行限制

已掛載使用 CKRS-0.6.0 的 Research、Technical Investigation、Knowledge Search Skills，並使用 GitHub、網路搜尋及本地專案附件檢索工具。

但本輪仍有以下限制，必須如實揭露：

| 項目 | 狀態 |
|--------|--------|
| CKRS Skills | 已使用 |
| CKRS CLI／JIT DAG 完整收據 | 未取得 |
| CNPGP、AES 直接 Repo 讀取 | 已完成本輪相關部分 |
| Saltline 原始 Bundle 全函數審計 | 未完成 |
| Field Archive 506 函數逐條鑑定 | 未完成 |
| 真實 GPU 逆向擷取 | NOT\_RUN |
| 同一場景消融實驗 | NOT\_RUN |
| 近期社群及技術文章搜尋 | 已完成部分 |
| ArXiv、影片及社群熱度完整統計 | 未完成 |
| 全部候選工具的版本與授權資格化 | 未完成 |
| CKRS Evidence Verify／Report Audit | NOT\_RUN |
| Repo 實際修改及工具安裝 | 未執行 |

本輪 CKRS 研究狀態為 `LIMITED`，並非完整的正式逆向工程驗收。

報告中的 40 項程序化能力、13 個工作包、15 項驗收及 Profile 優先級調整，均是本輪提出的候選設計決策，尚未寫入正式 AMBP。

## 20.3 高信心度裁決與尚未建立的結論

| 裁決 | 信心度 |
|--------|--------|
| Saltline 證明全程式碼高品質視覺可行 | 高 |
| CNPGP 原始意圖以 Saltline 為主要技術 | 高 |
| 後續 Saltline 研究優先級發生偏移 | 高 |
| 現行幾何及材質實作深度不足 | 高 |
| AVD-LANE 並非必要前置條件 | 高 |
| 應優先補足程序化圖形學能力 | 高 |
| Material Maker 等成熟輪子值得優先研究 | 高 |
| Godot 無法達到 Saltline 品質 | 不成立 |
| Codex 無法達到 Fable 的程序化品質 | 未建立 |
| 完成上述方案必然達到 Saltline 同等品質 | 尚無實證 |
| 已確認唯一因果根因 | 尚無隔離實驗證據 |

---

# 二十一、最終裁決

## 21.1 我們是否走偏了？

**是，在程序化美術的技術優先級及實作深度上，確實走偏了。**

但不是整個 CNPGP 架構錯誤，也不是 AES 沒有價值。

主要問題是 CNPGP 投入大量工程能力建立生產治理、工具登錄、資產生成契約及驗收流程，卻沒有同步建立足夠成熟的程序化圖形學算法及視覺生產配方。

工程控制面可以保證工作依規則執行，但它不能代替圖形學技術本身。

## 21.2 Saltline 真正值得學習的是什麼？

不是它的單一 HTML 檔案，也不是它使用 Claude，更不是它沒有外部圖片。

真正值得學習的是：

**將成熟圖形學算法、程序化幾何、多通道材質、環境渲染、動態效果及場景構成，整合成一套可由 Coding Agent 直接編寫、執行、觀察、修補及重用的遊戲生產技術。**

## 21.3 修正前後的 CNPGP 技術優先順序

**前回合方向**

AI 美術監督優先

**本輪修正方向**

程序化圖形技術優先

## 21.4 最佳下一步

應先對 Saltline Field Archive 的 506 個函數、17 項數學公式及相關 Shader 系統進行完整技術研究，再與 Material Maker、LYGIA、Godot、Three.js、Blender 及成熟圖形學函數庫逐項交叉比對。

最後只將真正缺少的能力，以最小程式碼增量整合進 CNPGP。

不再以新增美術 Agent、LANE、Registry 數量或工程治理文件作為主要升級目標。

**CNPGP 下一階段最需要的，不是更複雜的 AI 美術管理架構，而是一套真正成熟的、能夠直接用程式碼產生專業遊戲畫面的程序化圖形技術基礎。**

## Prompt:
2026/12/22 下午8:59:18

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
但是，是否執行模型的能力也有明顯差距，因為製作《**Saltline**  》的是CLAUDE的旗艦模型，期多模態和代碼的雙能力都屬頂級，而目前我們的CNPGP就是嘗試以詳細分工、流水線，最大化發揮DEEPSEEK V4.1 FLASH的能力，並以低成本的視覺多模態模型「MiMo-V2.6-Pro」輔助，進行關鍵美術視覺美感的獨立LANE審核，以低成本達成高成本旗艦模型的成果。

而且，CLAUDE的旗艦模型能自檢審查《**Saltline**  》的美術算法代碼的成果，是否能夠符合用戶的視覺美感需求，肯定也是有旗艦模型的高階視覺能力在幫助，所以CNPGP的美術監督獨立LANE的相關設計，是否還是有存在的必要?但整體CNPGP，還是必須往《**Saltline**  》的「**直接用程式碼產生專業遊戲畫面的程序化圖形技術基礎**  」的方向，進行必要的重構、升級、擴充?

"

"\
\
任務要求：\
\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後相關主題的最新資料，並對「搜索資料」進行「研究分析+交叉比對」。\
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整報告。

## Response:
2026/12/22 下午8:59:28 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨13⁩ 個網站⁩**
>
> 
>
> **檢視 CNPGP 與 AES 文件及相關程式碼**
>
> 
>
> **檢視 CNPGP 專案 README 文件**
>
> 
>
> **檢視 Painted Frontier 著色器程式碼**
>
> 
>
> **檢視 QA 執行載入器程式碼**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨9⁩ 個網站⁩**
>
> 
>
> **搜尋專案資料與關鍵字**
>
> 
>
> **搜尋專案資料與關鍵字**
>
>
> **已執行工作**
>
> 
>
> 處理時間為 44s

# CNPGP × Saltline：低成本模型協同、程序化圖形技術與獨立美術監督架構再鑑定

本輪必須同時從兩個不同層面重新評估 CNPGP，而不能只從前回合的程序化圖形技術角度進行裁決。

- **圖形技術能力層**：CNPGP 是否具備直接用程式碼產生專業遊戲畫面的成熟算法、函數庫、材質、幾何及渲染能力。
- **AI 模型認知能力層**：負責施工的模型是否具備足夠的圖形學知識、程式設計、視覺理解、美感判斷及自主修補能力。

前回合主要修正了第一個層面的技術方向，但不應因此否定第二個層面的模型分工價值。

**程序化圖形技術基礎與獨立美術視覺監督 LANE 並不互相排斥。** 前者負責真正產生高品質畫面，後者負責辨識畫面與用戶原意之間的差距，並引導施工模型進行修補。

尤其 CNPGP 的目標並不是不計成本地使用最昂貴的旗艦模型完成單一遊戲，而是透過成熟技術重用、模型分工、工程閉環及經驗累積，建立具有成本效益的泛用 AI 遊戲生產引擎。

這使得 Saltline 的單一旗艦模型生產方式，與 CNPGP 的異質模型協同生產方式，需要採用不同的工程設計。

## 一、核心裁決

**應保留獨立美術視覺監督 LANE，並同步將 Saltline 式程序化圖形技術提升為 CNPGP 的 P0 核心生產能力。**

這不是回到前回合過度複雜的 AI 美術架構，而是將兩種能力放回正確的位置。

| 鑑定項目 | 本輪裁決 | 優先級 |
|--------|--------|--------|
| 執行模型能力差距是否值得重視 | 是 | P0 |
| DeepSeek Flash 是否適合大量工程施工 | 適合定位為主力候選 | P0 |
| MiMo-Pro 是否適合獨立視覺審核 | 適合定位為專職候選 | P0 |
| 獨立美術監督 LANE 是否應保留 | 應保留 | P0 |
| Saltline 式程序化圖形技術 | 必須強化 | P0 |
| 模型分工能否完全取代旗艦能力 | 尚無等效實證 | 不作保證 |
| 是否需要永久運作的美術 Agent | 不需要 | - |
| 是否需要全面重寫 AES | 不需要 | - |
| 是否需要全面重寫 CNPGP | 不需要，應針對能力層重構 | P0 |
| GPT Images 是否為必要依賴 | 否，按需求使用 | JIT |

本輪最重要的修正是：

**AVD-LANE 應是 CNPGP 的核心邏輯能力，但不是常駐執行程序。**

也就是架構上必須存在、執行上按關鍵事件觸發、成本上受到 AES 管理、技術上直接服務程序化圖形生產。

---

## 二、近期外部研究：模型能力與工程 Harness 確實需要共同考量

### 2.1 GameAtlas：旗艦模型本身也存在視覺程式設計缺陷

2026 年 11 月 26 日發表的研究：

[arxiv.org](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)

研究將專業遊戲開發拆分為八個階段、91 項可獨立驗證的任務，並評估 17 個模型。

最佳模型 GPT-6-Astra 的結果為：

首次提交

**55.95**

迭代修補後

**69.10**

滿分 100；增加 13.15 分。此為該研究的遊戲視覺與空間程式設計任務分數，不是美術美感分數。

即使最強模型獲得反覆檢查、修補及提交的機會，也沒有完全滿足專業遊戲開發的精確視覺與空間需求。\[[GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)\]

這直接支持 CNPGP 的分階段施工、可重用能力及回饋修補設計。

同時也反駁了「只要採用旗艦模型，就不需要視覺驗收」的觀點。

### 2.2 Vision-as-a-Tool：視覺能力可以從施工模型中解耦

2026 年 11 月研究：

[arxiv.org](https://arxiv.org/abs/2611.17797?utm_source=chatgpt.com)

該研究提出將視覺理解作為可獨立調用的工具，而不是完全依賴施工模型自身的視覺能力。

研究指出，將感知能力與 Coding Agent 緊密耦合，會使整體能力受到該模型自身感知上限限制。\[[arXiv Troller](https://arxiv-troller.com/?q=paper%3A+2611.19202&utm_source=chatgpt.com)\]

這與主人提出的設計高度吻合：

```text
低成本 Coding Model
    → 產生程式碼
    → 執行及取得畫面
    → 獨立 Vision Model 分析
    → 結構化修補指令
    → Coding Model 修改程式碼
```

這是本輪支持 AVD-LANE 最直接的近期研究方向之一。

### 2.3 GameAnything：獨立 Playtesting Critic 與經驗累積

2026 年 11 月研究：

[arxiv.org](https://arxiv.org/abs/2611.29238?utm_source=chatgpt.com)

其架構結合 Coding Agent、獨立遊戲測試評論者、持續開發狀態及可重用經驗，進行遊戲生成與迭代改善。\[[arXiv Troller](https://arxiv-troller.com/?q=paper%3A+2611.20688&utm_source=chatgpt.com)\]

這與 CNPGP 已有的 Observatory、Experience Registry、雙 LOOP，以及本輪提出的 AVD-LANE 具有高度方法論相容性。

應吸收其獨立評論及持續修補方法，而不是再引入一整套與 AES 重複的 Agent 控制面。

### 2.4 Harness Tax：工程架構確實能改變模型表現，但也能拖累模型

2026 年 11 月研究：

[arxiv.org](https://arxiv.org/abs/2611.36377?utm_source=chatgpt.com)

該研究涵蓋 126 種 Harness 配置，發現單純改變操作介面，就能使部分模型的表現產生超過 50 個百分點的變化。\[[AI Paper Digest](https://amarcu.github.io/ai-paper-digest/archive/2026-12-01.html?utm_source=chatgpt.com)\]

這對 CNPGP 有雙重啟示：

一方面，成熟工程工具、良好的任務分解及回饋機制能顯著改善低成本模型的施工表現。

另一方面，過度分工、繁瑣交接、冗長契約與重複審查，也會形成額外的 Harness Tax。

因此，不能以 Agent 數量、LANE 數量或工作包數量來衡量工程架構的先進程度。

### 2.5 PlayCompass：本輪最符合 CNPGP 雙 LOOP 設計的研究

2026 年 11 月 26 日發表：

[arxiv.org](https://arxiv.org/abs/2611.36378?utm_source=chatgpt.com)

這項研究特別值得納入 CNPGP，因為它不是單純讓 AI 反覆生成遊戲，而是將驗收分為兩種：

| 驗收類型 | 作用 | CNPGP 對應 |
|--------|--------|--------|
| Fixed Anchor Rubric | 固定原始核心需求 | OIRP／AMBP／PDQS |
| Visually Grounded Evolving Rubric | 根據真實畫面發現新的改善目標 | Observatory／AVD-LANE |
| Frozen Theme Library | 重用已累積的設計經驗 | Experience Registry |
| Showcase Demos | 捕捉真正需要驗收的遊戲狀態 | Runtime Capture |
| Recursive Improvement | 逐輪改善遊戲 | LOOP A／LOOP B |

該研究在 55 項遊戲生成任務中取得以下結果：

平均遊戲評分提升

# \+14.0 分

相較固定驗收迴圈

# \+5.4 分

相較固定驗收迴圈 Token 消耗

# -32%

人類評審偏好改善後作品

# 25 / 30

\[[PlayCompass: Recursive Self-Improvement for Game Generation with Visually Grounded Evolving Rubrics](https://arxiv.org/abs/2611.36378?utm_source=chatgpt.com)\]

這是對主人「透過工程方法提高模型能力利用率，同時控制成本」構想的強力支持。

但該研究各角色使用同一模型，並未直接驗證 DeepSeek Flash × MiMo-Pro 的異質模型組合。因此可以重用其方法論，不能直接宣稱 CNPGP 已能獲得相同的提升幅度。

---

# 三、三款模型的能力差距與正確定位

## 3.1 一項重要的新發現：DeepSeek V4.1 Flash 本身已經具有視覺能力

根據本輪重新查閱的 DeepSeek 官方 API 文件，目前 `deepseek-flash` 已由 **DeepSeek-V4.1-Flash-1214** 提供服務。

官方文件確認具備原生 Vision、Tool Calls、JSON Output、Thinking Mode 及 1M Context。\[[Models &amp; Pricing](https://api-docs.deepseek.com/quick_start/pricing/?utm_source=chatgpt.com)\]

這代表 CNPGP 不需要將所有圖片分析工作都轉交 MiMo。

更合理的分工是：

| 工作 | DeepSeek Flash | MiMo-Pro |
|--------|--------|--------|
| 程式碼施工 | 主力 | 關鍵技術輔助 |
| 一般 Screenshot 自檢 | 主力 | 不必重複 |
| Shader 編譯錯誤 | 主力 | 不必參與 |
| 基礎畫面缺陷 | 主力 | 複雜缺陷介入 |
| 美術方向鑑定 | 初步分析 | 專職獨立審核 |
| 視覺與原意差距 | 初步分析 | 專職獨立審核 |
| 高階圖形算法選擇 | 依 CKRS／SBB 施工 | 技術美術輔助 |
| 最終場景美感 | 不得自行驗收 | 獨立提供審核證據 |
| 工程最終接受 | 無權單獨決定 | 無權單獨決定 |

**MiMo 的價值不再是替沒有眼睛的模型提供眼睛，而是提供獨立的第二視角、專門的美術推理，以及對施工模型的錯誤進行交叉審查。**

這個定位比單純的多模態補足更準確。

## 3.2 模型能力差距是否存在？

2026 年 11 月公開的 Midas Terminal-Bench 2.1 比較資料，提供一項值得參考的案例：

來源：Midas 2026 年 11 月 6 日內部測試及其引用的 10 月 1 日 vals.ai 結果。不同 Harness、不同測試來源，並非嚴格控制變因的模型能力比較。

\[[Terminal-Bench 2.1](https://trymidas.io/benchmarks?utm_source=chatgpt.com)\]

這份資料具有兩項研究價值：

第一，裸模型或一般 Harness 下的表現確實存在差距。

第二，專門優化的工程 Harness 能讓低成本模型在特定任務取得很高的表現。

但 Terminal-Bench 是終端工程任務，並非程序化美術或美感鑑定 Benchmark。不能用上述分數證明 MiMo 的美術視覺能力，也不能證明 DeepSeek 已超越製作 Saltline 的 Fable 5.2。

因此本輪裁決是：**模型能力差距是 CNPGP 必須管理的工程變因；透過 Harness 與分工補償差距是合理且具有研究支持的方向，但等效程度必須以實際成果衡量。**

## 3.3 Saltline 是否證明 Claude 使用高階視覺能力自主審查？

這裡需要嚴格區分作品成果與生成過程。

目前公開資料支持 Saltline 由 Claude Fable 5.2 長時間自主生成，原始任務要求小型範圍、極高細節及寫實視覺。公開資料亦記錄約 445M 輸入 Tokens、2.7M 輸出 Tokens，大量輸入使用快取，API 等值成本約 US\$550。\[[ummydev/awesome-claude-fable-games](https://githubhelp.com/ummydev/awesome-claude-fable-games?utm_source=chatgpt.com); [Saltline: shooter game made with Claude](https://amusehall.com/games/saltline/?utm_source=chatgpt.com)\]

但是，本輪沒有取得完整原始 Agent Trace，無法確認 Fable 實際執行了多少次 Screenshot Review、使用何種視覺審核流程，以及每次視覺判斷如何導致程式碼修補。

因此不能將「Fable 具備高階視覺能力」直接當成「已證實 Saltline 的成功主要來自視覺自檢」的因果證據。

這並不削弱 AVD-LANE 的工程價值。前述 Vision-as-a-Tool、GameAtlas 及 PlayCompass 已經提供更直接的研究依據。

---

# 四、重新對 CNPGP v0.2.2 與 AES v0.10.0 進行實作鑑定

本輪再次直接讀取兩個 Repo 的現行程式碼及 README，並重新檢索《CNPGP × AES 全域升級藍圖》。

## 4.1 CNPGP 現行美術驗收仍存在根本缺口

原始碼：[github.com](https://github.com/shw097-team/CNPGP/blob/main/scripts/qa_execution_runner.py?utm_source=chatgpt.com)

Blob SHA：`26a68296415e74e417796996f8093e27da9a4287`

| 行號 | 驗收項目 | 實際判定方式 |
|--------|--------|--------|
| L105 | no\_placeholder | Art、Assets 狀態及 Golden 數量 |
| L138 | composition | Contact Sheet 存在及 Golden 數量 |
| L139 | no\_artifacts | 資產檢查及至少 24 種取樣顏色 |
| L140 | visual\_readability | HUD 程式碼字串及戰鬥截圖存在 |
| L195 | HG08 | 資產檢查及至少 24 種取樣顏色 |

這些判定沒有真正回答：

- 畫面中的物件是否能被辨識？
- 角色是否具有專業造型？
- 材質是否符合預期？
- 場景構圖是否合理？
- 是否達成用戶指定的美術風格？
- 是否仍存在明顯 Placeholder？

因此，即使換成旗艦模型執行現有 QA 腳本，也不能自動解決這個問題。

**這是 Oracle 的語義缺陷，而不只是模型能力缺陷。**

獨立美術視覺監督 LANE 必須直接補足這個缺口，而不是在原有錯誤驗收之上再增加一層形式化收據。

## 4.2 原始藍圖其實已經具備 AVD-LANE 的設計基礎

重新讀取《CNPGP × AES 全域升級藍圖》後，確認以下內容已存在：

| 原始定位 | 已有設計 |
|--------|--------|
| L165 | `cnpgp-experience` 負責美術、音訊、UX、AD-VQA |
| L253 | AAF-CN 生成、材質、Shader、真實畫面及 AD-VQA |
| §5.5，L257 起 | 自主美術品質 AD-VQA 與 PDQS |
| L617 | 獨立 AD-VQA、原創 Golden、Anti-reference |
| L653 | Fresh Calibrated Reviews |
| L1524 | 真實 Build、Frozen Baseline、Raw Evidence、獨立判讀者 |

所以 AVD-LANE 並不是需要從零設計的新系統。

它更應被定位為：

**將原有 AD-VQA 的獨立視覺判讀能力真正落地，並向前延伸至程序化技術美術設計與修補。**

這樣既符合原始藍圖，也避免建立與現有 Skills、Observatory 及 Assure 重複的品質治理系統。

## 4.3 AES 已有足夠的工程控制能力

[github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com) 確認 AES v0.10.0 已具備 DOP、RCC、TRC、JIT、EDL，以及既有 PA-ASES、CKRS 整合。

| AES 能力 | 對 AVD-LANE 的用途 |
|--------|--------|
| DOP | 用戶意圖與授權邊界 |
| RCC | 美術能力驗收及閉環 |
| TRC | 模型、工具及 Provider 資格化 |
| JIT | 按工作需求調用視覺模型 |
| EDL | 真實美術缺陷的紅→綠修補 |
| FDE Execute | 程式碼施工 |
| FDE Assure | 獨立驗收 |
| FDE SBB | 成熟算法與外部工具重用 |
| CKRS | 圖形學研究及 RCA |

不需要為 AVD-LANE 新建 Scheduler、Daemon、Agent Framework 或第二個 Canonical Writer。

---

# 五、最佳技術架構：雙能力基礎 × 異質模型協同

本輪建議將 CNPGP 的升級定位為：

**Procedural Graphics Foundation × Adaptive Visual Director**

簡稱 PGF × AVD。這是候選能力名稱，不是新增兩個外掛。

**Owner × AES**

原意、目標、預算、授權及工程控制

**CNPGP Main**

遊戲設計、工作分解、整合及唯一正式寫入者

### PGF 生產能力

主要施工：DeepSeek Flash

---

程序化幾何

程序化材質

光照及環境渲染

動畫及 VFX

場景構成

成熟算法重用

### AVD 監督能力

專職候選：MiMo-Pro

---

美術原意轉譯

視覺基線鑑定

技術美術分析

算法設計建議

真實畫面審核

結構化修補建議

視覺結果 ↔ 技術修補

**Godot／Three.js／Blender**

真正執行程序化圖形算法

**Runtime Screenshot／Video**

真實遊戲畫面及效能證據

LOOP A 反覆修補

**AD-VQA × PDQS × Assure**

技術、語義、美感及整體品質驗收

**Experience Registry × LOOP B**

將已驗收算法、配方及失敗經驗沉澱為泛用能力

這個架構具有三項互補關係：

**PGF 解決「如何畫出來」。AVD 解決「畫得對不對、好不好」。AES 解決「如何可靠且有成本效益地完成工程」。**

三者不可互相替代。

---

# 六、AVD-LANE 不應只是美術審核員

主人提出的構想中，最有價值的一部分，是讓視覺模型參與美術算法的基礎設計，而不是只在工程結束時打分數。

這項設計應完整保留。

## 6.1 AVD 的六項核心職責

| 職責 | 主要輸入 | 主要輸出 |
|--------|--------|--------|
| Art Direction | 用戶原意、參考作品 | 美術目標及風格約束 |
| Visual Baseline | 示意圖片、參考場景 | 核准視覺基線 |
| Visual-to-Code | 視覺基線、技術資料 | 圖形算法及參數建議 |
| Technical Art Design | 現有函數庫及 Runtime | 基礎 Code、函數、配方候選 |
| Visual Critique | 真實遊戲截圖及影片 | 具體缺陷及修補方向 |
| Capability Admission | 已修補成果及變體 | 可重用能力驗收證據 |

其中 Technical Art Design 與 Visual-to-Code 是 AVD 最重要的前置生產能力。

例如，不應讓 MiMo 只輸出：

> 這個場景不夠漂亮，建議增加細節。

而應輸出具有施工價值的內容：

**AVD 修補指令示例**

以下為建議的輸出形式，非實際 MiMo 執行結果。

---

**觀察到的問題**

機械工坊缺少明確的主體輪廓、機械關節、功能部件及材質層次，視覺上仍像基礎幾何組合。

**技術定位**

`geometry/workshop`、`material/painted_metal`、`scene/lighting`

**施工建議**

使用倒角、曲線掃掠及參數化機械部件；建立金屬、油漆、磨損遮罩；依實際遊戲攝影機調整輪廓與明暗層次。

**重用優先**

Blender 原生 Bevel／Curve、Godot ShaderMaterial、既有程序化材質函數庫。

**驗收證據**

固定攝影機前後截圖、無名稱物件辨識、實際遊戲比例及三組參數變體。

**禁止修補方式**

只增加幾何體數量、只更換顏色、只調高 QA 分數。

如此 DeepSeek 才能將視覺模型的判斷轉化為可執行的工程任務。

## 6.2 必須區分設計者與驗收者

MiMo 可以參與基礎美術 Code、函數及算法設計，但不能讓同一個具有完整施工歷史的對話直接驗收自己的成果。

建議同一模型採用不同的執行上下文：

| 角色 | 權限 |
|--------|--------|
| AVD-Design | 讀取參考、研究資料、程式碼，提出設計或 Patch |
| AVD-Review | 獨立讀取目標與真實畫面，提供審核結果 |
| CNPGP Main | 接受建議、整合程式碼 |
| AES／Assure | 依契約及證據決定工程接受狀態 |

這不代表需要再增加兩條永久 LANE。

它們只是同一 AVD 能力的兩種任務模式。使用獨立上下文能減少自我確認偏差，但同一模型仍有共通盲點，因此最終關鍵審核應保留異質模型或 Owner 的交叉判讀能力。

---

# 七、Saltline 技術基礎應如何與 AVD 結合？

前回合提出的 40 項程序化圖形能力分類應保留，但不應要求 MiMo 逐一監督所有函數。

應以可見成果作為審核單位。

## 7.1 四級生產及審核

**L1 - Graphics Algorithm**

Noise、Bevel、Loft、SDF、Normal、IK。

主要由 DeepSeek、原生工具及自動化測試負責。

---

**L2 - Visual Recipe**

程序化金屬、岩石、手繪木材、風化材質、角色造型。

AVD 審核首個代表性配方。

---

**L3 - Parametric Asset Family**

機械家族、建築家族、敵人家族、植被家族。

DeepSeek 批量延伸，AVD 審核代表性及異常變體。

---

**L4 - Integrated Game Scene**

攝影機、構圖、環境、UI、動畫、戰鬥及整體視覺。

AVD 進行必要的整體審核，Assure 執行最終驗收。

這是降低成本的核心設計。

假設一套成熟的程序化機械材質能延伸出 100 種機械資產，應優先審核材質基礎、資產家族的代表性樣本及實際場景，而不是讓較昂貴的模型重複閱讀 100 份完整程式碼。

但抽樣審核不代表每一項資產都已獲得個別美感驗證。未經個別審查的資產仍需通過自動化技術檢查及整體場景驗收。

## 7.2 建立真正可重用的 Verified Visual Capability

每個已驗收的程序化圖形能力應保存：

| 資料 | 用途 |
|--------|--------|
| Algorithm／Code | 真正可執行的生成能力 |
| Parameters／Seed | 可控制的變體 |
| Dependencies | 工具及函數庫依賴 |
| Visual Target | 原始視覺目標 |
| Actual Render | 真實生成畫面 |
| Accepted Range | 已驗收參數範圍 |
| Negative Examples | 已知失敗情況 |
| AVD Findings | 視覺審核及修補經驗 |
| Performance | 生成及 Runtime 成本 |
| Provenance／License | 來源及授權 |
| Reuse Scope | 適用引擎、風格及物件類型 |

這些資料應沉澱至現有 AAF-CN、GPCR 與 Experience Registry，不必再建立第四套能力資料庫。

---

# 八、最有效的低成本模型路由策略

不建議簡單地規定所有工作中 85% 使用 DeepSeek、15% 使用 MiMo。

固定比例容易造成不必要的審核，也會限制真正需要高階模型介入的困難工作。

更適合 CNPGP 的方式是 **Capability-aware JIT Routing**：依任務能力需求與缺陷風險調用模型。

## 8.1 四級路由

| Tier | 執行能力 | 使用時機 |
|--------|--------|--------|
| T0 | 確定性工具，不使用 LLM | 編譯、Hash、幾何驗證、效能及回歸 |
| T1 | DeepSeek V4.1 Flash | 大量施工、一般視覺自檢、測試 |
| T2 | MiMo-V2.6-Pro | 美術基線、技術美術、獨立視覺審核 |
| T3 | 已授權旗艦模型或 Owner | 高難度技術瓶頸、重大判斷衝突 |

T3 不應成為常態，也不應完全禁止。

低成本模型反覆執行大量無效修補，同樣會產生高昂成本。少量高能力模型用於突破困難的基礎算法，再由 Flash 大量重用，反而符合主人追求的成本效率。

## 8.2 AVD 必要觸發點

| 觸發事件 | AVD 處理 |
|--------|--------|
| 新遊戲美術方向確立 | 必須 |
| 新風格 Profile | 必須 |
| 首個新材質家族 | 必須 |
| 首個新幾何家族 | 必須 |
| 既有能力正常參數延伸 | 不必逐次 |
| 超出已驗收參數範圍 | 重新審核 |
| 首個完整場景 | 必須 |
| Vertical Slice | 必須 |
| Flash 修補持續無改善 | 介入 |
| 美術方向發生漂移 | 介入 |
| 最終可玩版本 | 必須 |
| 已驗收能力未變更的普通程式碼提交 | 不觸發 |

這樣可以保留獨立 LANE 的價值，又避免把每個工程任務都變成多模型會議。

---

# 九、成本效益鑑定

## 9.1 目前可取得的模型價格

本輪查閱 DeepSeek 官方現行價格，以及 2026 年 12 月的第三方 MiMo 價格比較。

單位為美元／百萬 Tokens。

| 模型／渠道 | 非快取輸入 | 輸出 | 快取輸入 |
|--------|--------|--------|--------|
| DeepSeek Flash 官方離峰 | \$0.15 | \$0.60 | \$0.003 |
| DeepSeek Flash 官方尖峰 | \$0.30 | \$1.20 | \$0.006 |
| MiMo V2.6 Pro 第三方報價 | \$0.435 | \$0.87 | \$0.0036 |

DeepSeek 為官方資料；MiMo 為第三方渠道價格快照，不能視為小米官方統一報價。\[[Models &amp; Pricing](https://api-docs.deepseek.com/quick_start/pricing/?utm_source=chatgpt.com); [DeepSeek V4.1 Flash vs MiMo-V2.6-Pro: API Pricing Compared](https://modelfees.com/compare/deepseek-v4-1-flash-vs-mimo-v2-6-pro/?utm_source=chatgpt.com)\]

11 月 3 日的另一渠道亦曾公布 MiMo-Pro 約 \$0.426／\$0.861 的輸入輸出價格。\[[Changelog](https://quicksilverpro.io/changelog/?utm_source=chatgpt.com)\]

因此兩款模型的低成本定位具有價格依據，但實際帳單必須綁定具體 Provider、時段及模型版本。

## 9.2 CNPGP 模型協同成本試算

以下可調整施工任務數量、MiMo 額外審核比例、每次調用 Token 消耗及快取比例。

## DeepSeek × MiMo 協同成本模型

Flash 施工調用次數

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 100 至 10000
>
> **調整幅度：** 100

額外 MiMo 審核比例

### %

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 0 至 100
>
> **調整幅度：** 5

額外  次審核，不取代 Flash 施工。

每次平均輸入 Tokens

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 5000 至 100000
>
> **調整幅度：** 5000

每次平均輸出 Tokens

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 1000 至 20000
>
> **調整幅度：** 1000

輸入快取命中率

### %

> **滑桿**
>
> 目前的值無法使用。
>
> **範圍：** 0 至 95
>
> **調整幅度：** 5

- Flash 離峰
- Flash 尖峰
目前的選取項目無法使用。

---

協同模型總推理費用

# US\$

Flash 施工

\$

MiMo 審核

\$

---

僅為推理費用情境試算，未包含額外圖片計費、工具費、重試、GPU、旗艦模型升級及開發時間。各方案也未證明具有相同成果品質。

## 9.3 不能只看 Token 單價

CNPGP 真正應追求的成本指標不是每百萬 Token 最便宜，而是：

$$
\text{Cost per Accepted Capability}
=
\frac{\text{總施工與驗收成本}}
{\text{成功驗收的可重用能力數量}}
$$

例如：

| 方案 | 初次投入 | 後續重用 | 長期價值 |
|--------|--------|--------|--------|
| 每個資產重新設計 | 低至中 | 低 | 差 |
| 旗艦模型完成整個遊戲 | 高 | 取決於成果整理 | 中至高 |
| Flash 不斷盲目修補 | 單次低 | 低 | 差 |
| MiMo 設計基礎配方＋Flash 延伸 | 中 | 高 | 高 |
| 成熟算法重用＋AVD 驗收 | 低至中 | 高 | 最符合 CNPGP |

最後兩項是本輪推薦的工程策略，不是已完成的成本實測排名。

---

# 十、外部成熟輪子的重用方案

本輪不應再設計一套新的 Multi-Agent 美術 Framework，而應優先吸收近期研究的方法，配合前回合已整理的程序化圖形技術庫。

| 外部技術／研究 | CNPGP 整合用途 | 裁決 |
|--------|--------|--------|
| Vision-as-a-Tool | 獨立視覺工具調用 | ADAPT |
| PlayCompass | 固定原意＋動態改善目標 | ADAPT |
| GameAnything | 獨立評論及經驗累積 | ADAPT |
| GameAtlas | 可獨立驗收的視覺施工任務 | ADAPT |
| Interaction-as-a-Judge | 真實互動式驗收 | ADAPT |
| Saltline Field Archive | 程序化圖形技術索引 | RESEARCH |
| Material Maker | 程序化材質生成 | ADAPT |
| LYGIA | 成熟 Shader 函數 | REUSE／ADAPT |
| Godot Native APIs | 幾何、材質、光照、Runtime | REUSE |
| Three.js | Saltline 同類技術研究環境 | REUSE |
| Blender Python／Geometry Nodes | 高階程序化建模 | REUSE |
| FastNoiseLite | 成熟 Noise 算法 | REUSE |
| meshoptimizer | 幾何最佳化 | JIT |
| GPT Images | 原創視覺基線及概念參考 | JIT |

其中 Interaction-as-a-Judge 的 2026 年 11 月 17 日修訂版，亦研究透過實際操作應用程式改善評估及生成，與 CNPGP 的真實遊戲觀測高度相容。\[[Interaction-as-a-Judge](https://arxiv.cnoctave.top/pdf/2610.17895?utm_source=chatgpt.com#page=1)\]

上述研究的論文方法可以先吸收；其完整程式碼是否公開、授權是否允許重用，以及與現有工具鏈的相容性，尚未全部完成資格化。不能將論文存在直接等同於已取得可部署套件。

---

# 十一、CNPGP 原有雙 LOOP 應如何強化？

這是本輪非常重要的架構整合。

## 11.1 LOOP A：遊戲美術生產與修補

核准美術目標

CKRS／SBB 搜尋成熟圖形技術

Flash／AVD 設計及實作程序化配方

Runtime 產生真實畫面

自動化檢查＋Flash 自檢

AVD 關鍵視覺審核

**FAIL**

回到具體算法或配方修補

**PASS**

沉澱配方並延伸資產

LOOP A 處理的是當前遊戲的美術缺陷。

例如某個敵人的輪廓不清楚、某個場景的光照不合理，應先修補該遊戲的程式碼。

## 11.2 LOOP B：CNPGP 泛用程序化能力演化

LOOP B 則處理真正的共享能力缺陷。

例如：

| 發現的問題 | 應處理位置 |
|--------|--------|
| 單一角色造型不好 | LOOP A |
| 共用 Bevel 算法存在錯誤 | LOOP B 候選 |
| 單一場景構圖不佳 | LOOP A |
| 共用場景生成器總是產生空曠場景 | LOOP B 候選 |
| 單一材質參數不合理 | LOOP A |
| 共用材質生成器無法表達磨損 | LOOP B 候選 |
| AD-VQA 將 Placeholder 判定為專業美術 | LOOP B 候選 |

每項 LOOP B 候選仍應依既有 B0-B6 分類、授權、重現及同 Oracle 紅綠回歸流程處理。

不能讓 AVD 直接改寫 CNPGP Core 或降低驗收門檻。

---

# 十二、最重要的工程設計：美術能力的固定基線與動態改善

吸收 PlayCompass 的方法後，建議將 AVD 的驗收分成兩層。

## 12.1 固定美術基線

來源為 Owner 原意及核准的 Art Direction。

包含：

- 美術風格及世界觀。
- 攝影機、視角及構圖。
- 角色與物件的語義特徵。
- 色彩、材質及明暗方向。
- 最低品質及不可接受的缺陷。
- 原始 PDQS／AD-VQA 門檻。

AVD 不得自行降低或改寫這些要求。

## 12.2 動態改善目標

根據真實遊戲畫面，由 AVD 發現並提出具體改善事項。

例如某個原創工業沙漠場景：

| 迭代 | 改善重點 |
|--------|--------|
| Round 1 | 物件輪廓及語義辨識 |
| Round 2 | 材質及表面細節 |
| Round 3 | 環境光照及空間層次 |
| Round 4 | 色彩統一及場景構成 |
| Round 5 | 動態效果及遊戲可讀性 |

每一輪保留原始要求，不因新增改善目標而遺失核心功能。

這比一開始就要求 Flash 遵守數百條抽象美術規則，更適合低成本模型的施工特性。

---

# 十三、模型協同的關鍵工程契約

AVD 與 Flash 的交接應盡量簡短、具體且機器可讀。

建議重用既有 Finding／Evidence Contract，加入以下欄位，而不是另建大型協定：

```json
{
  "finding_id": "VIS-001",
  "build_digest": "<actual-build-digest>",
  "target_ref": "<approved-visual-target>",
  "frame_ref": "<actual-runtime-frame>",
  "status": "FAIL",
  "severity": "MAJOR",
  "observation": "Hero object lacks semantic identity",
  "region": "scene-center",
  "affected_capability": "geometry.generate",
  "suspected_cause": "Insufficient parametric detail",
  "repair_direction": [
    "Improve silhouette",
    "Reuse bevel and sweep functions",
    "Add functional component hierarchy"
  ],
  "acceptance_case": "VIS-SEMANTIC-01",
  "review_mode": "INDEPENDENT"
}
```

注意 `suspected_cause` 仍然只是技術診斷候選，不能直接當成已經確認的 RCA。

這個契約應具備以下特性：

| 特性 | 工程價值 |
|--------|--------|
| 綁定真實 Build | 避免審核錯誤版本 |
| 綁定實際畫面 | 避免只看程式碼推測 |
| 綁定原始目標 | 避免美術方向漂移 |
| 定位具體區域 | 減少 Flash 搜尋成本 |
| 指定受影響能力 | 直接導向修補 |
| 區分觀察與根因 | 避免錯誤 RCA |
| 綁定驗收 Case | 形成可追蹤閉環 |

---

# 十四、AVD 應如何控制反覆修補成本？

獨立 LANE 最大的風險不是單次模型價格，而是兩個模型互相傳遞大量上下文、反覆提出模糊建議，最終形成無效迴圈。

建議沿用 AES 的既有 RoundGuard 及預算控制。

| 情況 | 處置 |
|--------|--------|
| 第一次視覺缺陷 | Flash 依 AVD Finding 修補 |
| 修補後有明顯改善 | 繼續目前策略 |
| 同類缺陷反覆出現 | CKRS／SBB 搜尋替代算法 |
| 原有策略無法改善 | 切換技術方案 |
| MiMo 與 Flash 判斷衝突 | Fresh Review |
| 超過工作包預算 | AES 停止無效迴圈 |
| 重大技術瓶頸 | JIT 升級高能力模型 |
| 原意或授權衝突 | Owner 裁決 |

不應讓兩個模型自行無限迭代，也不應在達不到美術目標時，透過改寫目標或 Golden Image 來製造 PASS。

---

# 十五、CNPGP 下一版完整工程規劃

建議將下一版升級分為三條施工主軸。

**主軸 A：Procedural Graphics Foundation**

Saltline 技術研究、成熟算法重用、程序化幾何、材質、環境、動畫及 NPR。

---

**主軸 B：Adaptive Visual Director**

視覺原意轉譯、基線鑑定、技術美術設計、獨立審核及結構化修補。

---

**主軸 C：Cost-aware Engineering Loop**

模型路由、JIT、成本控制、經驗重用、LOOP A／B 及真實成果驗收。

## 15.1 候選工作包

| WP | 施工內容 | 優先級 |
|--------|--------|--------|
| WP00 | 修正原意、Saltline 優先級及 AMBP | P0 |
| WP01 | 修補現有美術 Oracle | P0 |
| WP02 | Saltline 函數及技術逆向研究 | P0 |
| WP03 | 圖形學外部工具 SBB／TRC | P0 |
| WP04 | 程序化 Geometry Foundation | P0 |
| WP05 | 程序化 Material Foundation | P0 |
| WP06 | Environment／Lighting Foundation | P0 |
| WP07 | AVD-Design／Review 能力 | P0 |
| WP08 | DeepSeek／MiMo Provider 及 JIT 路由 | P0 |
| WP09 | 原創全程式碼 Golden Scene | P0 |
| WP10 | NPR／Painterly 美術能力 | P0 |
| WP11 | Windforge 真實視覺修補 | P0 |
| WP12 | 資產家族與跨遊戲能力重用 | P1 |
| WP13 | 模型協同成本及品質對照 | P0 |
| WP14 | 雙 LOOP、回歸及正式交付 | P0 |

這 15 個工作包只是施工分解，不是 15 個新增 Agent。

## 15.2 最短施工關鍵路徑

**M0：修正 Oracle 與原意**

**M1-A**

Saltline 技術重建

**M1-B**

AVD 模型與審核整合

**M2：首批高品質程序化配方**

**M3：原創高品質 Golden Scene**

**M4：可玩 Vertical Slice**

**M5：Windforge 美術救援**

**M6：未見場景重用及正式交付**

M1-A 與 M1-B 應平行施工，而不是先花大量時間建立完整美術監督系統，再開始研究程序化圖形。

---

# 十六、如何證明低成本模型協同真正補償了旗艦模型差距？

這是整套設計最重要的成果驗收。

不能僅以模型成功調用、Token 成本低廉、工作包完成或 AVD 給予高分來證明。

建議使用同一個原創程序化場景、相同美術目標、相同工具庫、相同硬體及可比較的施工預算，建立四組對照。

| 組別 | 模型 | 技術基礎 |
|--------|--------|--------|
| A | Flash | 現有 CNPGP |
| B | Flash | 升級 PGF |
| C | Flash＋MiMo AVD | 升級 PGF |
| D | 旗艦模型 | 升級 PGF |

四組比較能分別回答：

| 比較 | 回答的問題 |
|--------|--------|
| B - A | 成熟程序化圖形技術的貢獻 |
| C - B | 獨立 AVD 的額外貢獻 |
| D - B | 同一技術基礎下的模型能力差距 |
| C 與 D | 異質模型協同的成本品質效率 |

為進一步隔離 AVD 本身的作用，亦可增加「Flash＋MiMo、舊 PGF」對照組，避免將技術升級成果錯誤歸因於模型分工。

## 16.1 評估指標

| 指標 | 目的 |
|--------|--------|
| Visual Quality | 整體美術品質 |
| Intent Alignment | 原意符合程度 |
| Semantic Recognition | 物件辨識 |
| Style Consistency | 美術一致性 |
| Gameplay Readability | 遊戲可讀性 |
| Accepted Capability Count | 可重用能力成果 |
| Total Cost | 全部推理及工具成本 |
| Wall-clock Time | 實際完成時間 |
| Repair Iterations | 修補效率 |
| Cross-scene Reuse | 泛用能力 |
| Holdout Performance | 未見內容表現 |

這些對照是工程交付的驗收設計，而不是將本輪架構裁決推遲。

**本輪已足以裁決應採用 PGF × AVD 的方向；尚不足以宣稱它已達到旗艦模型等效品質。**

---

# 十七、應保留、重構、擴充及拒絕的架構

| 現有能力 | 本輪處置 |
|--------|--------|
| AES 薄控制面 | 保留 |
| PA-ASES AMBP | 保留 |
| CKRS | 保留 |
| CNPGP 八個 Skills | 保留並擴充 |
| AAF-CN | 重構圖形生產能力 |
| GPCR | 擴充能力映射 |
| AD-VQA | 修補語義並落地獨立視覺監督 |
| PDQS | 保留原門檻 |
| Experience Registry | 擴充程序化配方及失敗經驗 |
| LOOP A／B | 保留並強化 |
| AVD-LANE | P0 邏輯能力 |
| DeepSeek Flash | P0 主力施工候選 |
| MiMo-Pro | P0 技術美術及獨立審核候選 |
| GPT Images | JIT 選用 |
| Godot／Three.js／Blender | 保留 |
| 自製完整渲染引擎 | 拒絕 |
| 新增獨立 Agent Scheduler | 拒絕 |
| 常駐美術 Agent | 拒絕 |
| 無限制模型互審 | 拒絕 |
| 重頭訓練美術模型 | 不列入目前施工 |
| 以簡單顏色指標代表美感 | 拒絕 |

---

# 十八、研究限制與證據誠實性

本輪已實際掛載並讀取 CKRS-0.6.0 的三項相關 Skills，執行近期網路研究、GitHub 直接程式碼檢索及原始藍圖相關段落檢索。

但依 CKRS 自身的研究規範，本輪仍應標記為 `LIMITED`。

| 項目 | 實際狀態 |
|--------|--------|
| CKRS Research／Technical Investigation／Knowledge Search | 已使用 |
| 2026 年 11 月以後研究搜尋 | 已執行 |
| CNPGP v0.2.2 相關實作重讀 | 已執行 |
| AES v0.10.0 相關架構重讀 | 已執行 |
| 原始藍圖相關段落 | 已重新檢索 |
| 全部專案附件逐行重審 | 未完成 |
| CKRS CLI、JIT DAG、Evidence Verify | 未取得正式執行收據 |
| CKRS Report Audit／Manifest Verify | NOT\_RUN |
| Saltline 原始生成 Agent Trace | 未取得 |
| Fable 5.2、Flash、MiMo 同條件美術 Benchmark | 未取得 |
| MiMo 官方現行完整價格及模型卡 | 未完整取得 |
| 外部研究程式碼及授權完整資格化 | 未完成 |
| Repo 修改、模型調用及真實 GPU 實驗 | NOT\_RUN |

此外，本輪提出的 PGF × AVD 命名、四級模型路由、四級能力重用、15 個工作包及對照實驗，均為研究後提出的候選工程設計，尚未獲得 Owner 正式批准，也未修改現行 AMBP。

---

# 十九、最終綜合裁決

## 19.1 主人提出的設計原意是否正確？

**正確，而且比單純追求 Saltline 式 One-shot 生成更符合 CNPGP 的長期產品目標。**

Saltline 主要展示高能力旗艦模型在特定小型遊戲中的自主工程成果。

CNPGP 則追求將成熟技術、工程經驗、低成本模型及獨立品質能力組合成可持續重用的泛用遊戲生產系統。

兩者的最終目標不同，因此不需要完全複製 Saltline 的生產組織方式。

## 19.2 獨立美術監督 LANE 是否仍有存在必要？

**有，應恢復為 P0。**

其必要性不在於每次施工都需要第二個模型，而在於 CNPGP 必須具備獨立於主力施工模型的視覺判斷、技術美術設計及品質修補能力。

尤其現行 CNPGP 已經出現真實畫面品質不足、驗收卻通過的情況，這項能力具有直接的工程需求。

## 19.3 是否仍須向 Saltline 式程序化圖形技術方向重構？

**必須，而且這仍然是最核心的施工主軸。**

AVD 再強，也不能以美感分析代替真正的 Mesh、Material、Lighting、Shader、Animation 及 Composition 技術。

程序化圖形基礎越成熟，Flash 需要重新設計的內容越少，MiMo 需要反覆審核的次數也越少。

這才是長期降低模型成本的關鍵。

## 19.4 最佳方案的五項強化循環

成熟算法降低施工難度；獨立監督改善成果；已驗收成果沉澱為新能力，再降低下一次生產成本。

這個強化循環才真正符合原始 CNPGP 藍圖中的 Feasibility、Coherence、Complementarity、Closed Loop 與 Reinforcing Loops。

---

## 二十、最終建議

下一版 CNPGP 不應在「Saltline 式全程式碼美術」與「AVD 獨立美術監督」之間二選一。

應採用以下統一設計原則：

> **以 Saltline 式成熟程序化圖形技術作為生產基礎，以 DeepSeek V4.1 Flash 作為低成本大量施工主力，以 MiMo-V2.6-Pro 作為按需調用的獨立技術美術及視覺監督能力，以 AES × CKRS 負責研究、重用、施工、驗收、成本控制及雙 LOOP 演化。**

最終目的不是讓低成本模型在每一項認知能力上都等於旗艦模型，而是透過成熟技術、可重用配方及有針對性的模型協同，讓整個 CNPGP 生產系統以更低的總工程成本，交付符合相同專業品質要求的遊戲。

**這是本輪最值得採納的 CNPGP 全域升級方向。**

## Prompt:
2026/12/22 下午9:15:42

你必須掛載使用「[$ckrs-0-6-0](app://Plugin_5cb5e4e6d76081918e13ef5d085f7c27) 」外掛程式+對應工具鏈，再執行以下研究任務。\
\
任務目標：\
你必須整合前回合的「 鑑定、分析、評估、規劃 」，再進行以下項目的「研究分析 + 交叉比對 + 鑑定評估」：\
"\
1.因為MiMo-Pro的模型，在外界對模型各能力表現上，其視覺美術能力，並沒有顯著勝過DEEPSEEK V4.1 FLASH的表現，所以還是沿用DEEPSEEK V4.1 FLASH最為模型美術視覺監督LANE的模型使用。

2.你必須完全朝「**一套真正成熟的、能夠直接用程式碼產生專業遊戲畫面的程序化圖形技術基礎**  」進行更深入的AI遊戲製作 深度研究分析+交叉比對+鑑定評估，整合前回合關於美術視覺相關的討論規劃，並再更加深度複用AES全棧與"**程序化圖形技術**"的相關能力，最後整合出完整可行、使用外界相關技術選型+工具鏈、不重覆自造/設計輪子的完整可行「CNPGP**程序化圖形技術+美術監督_重構**升級」方案。

3.本次方案，你必須再研究，是否要以製作複刻版的《Saltline》，為本次「CNPGP**程序化圖形技術+美術監督_重構**升級」的驗收標準?
"\
\
任務要求：\
你必須針對以上項目，進行網路搜索"2026年11月1日"以後的最新資料，搜索"**程序化圖形技術**"相關主題的「技術社群論壇(例如：GitHub 、ARXIV)、網站、影片、教學、專欄、部落格、專業研究」，並對「搜索資料」、「用戶原意、需求、痛點、要求、目標」、「本篇對話上傳的全部相關資料」、「REPO最新內容」進行「研究分析+交叉比對」，再對任務目標進行符合「技術社群成熟技術者共識、不自己重複造外部現有可用輪子、整合導入近2個月討論熱度高的開源工具/方案/教學」的"**程序化圖形技術**"工程評估 / 鑑定 / 規劃。
\
你必須針對任務目標，對全部相關資料進行「研究分析+交叉比對」，再進行客觀公正、不帶預設立場的鑑定、評估、高信心度裁決，不可用"如果、可能、須測試"的角度回答，最後以文字提出完整可行「CNPGP**程序化圖形技術+美術監督_重構**升級」方案。。

## Response:
2026/12/22 下午9:15:54 · gpt-6-2

> **⁨已搜尋⁩ ⁨⁨10⁩ 個網站⁩**
>
> 
>
> **檢視能力註冊表內容**
>
> 
>
> **整理 CNPGP 與 AES 文件並檢視能力及品質流程**
>
> 
>
> **⁨已使用⁩ ⁨GitHub⁩和⁨已使用⁩ ⁨Exec⁩**
>
> 
>
> **搜尋相關程式與資料檔案**
>
>
> **已執行工作**
>
> 
>
> **⁨已搜尋⁩ ⁨⁨13⁩ 個網站⁩**
>
> 
>
> **搜尋 Markdown 檔案中的關鍵字**
>
> 
>
> **搜尋 Markdown 檔案中的關鍵字**
>
>
> **已執行工作**
>
> 
>
> 處理時間為 1m

# CNPGP 程序化圖形技術＋美術監督重構升級方案

**研究基準：2026 年 12 月 22 日**

本輪升級應正式將 CNPGP 的美術生產重心，從「AI 如何生成、管理及審核大量美術資產」，轉向「AI 如何掌握、重用及組合成熟的程序化圖形技術，直接以程式碼產生專業遊戲畫面」。

這是生產能力層的重構，而不只是新增工具、模型、Skill 或美術審核流程。

依照本輪用戶明確指定的設計決策，後續方案統一採用 **DeepSeek V4.1 Flash 作為主力施工及獨立美術監督模型**，不再將 MiMo-Pro 設為必要依賴。保留模型 Provider 的可替換性，但不為尚未證明具有顯著美術能力優勢的模型增加常態成本。

## 一、三項核心架構裁決

| 用戶指定方向 | 工程裁決 |
|--------|--------|
| 美術監督統一採用 DeepSeek V4.1 Flash | 採納 |
| 建立成熟的程序化圖形技術基礎 | P0 核心重構 |
| 保留獨立美術監督 LANE | 保留，精簡為 JIT 能力 |
| 深度複用 AES 全棧 | 採納，不建立第二控制面 |
| 以 Saltline 為技術對標 | 採納 |
| 以 Saltline 複刻作為驗收 | 採納為重要對照驗收，但不能作為唯一驗收 |
| 成熟外部圖形技術及函數庫 | REUSE-FIRST |
| 重新自製完整圖形引擎 | 拒絕 |
| 新增常駐 Agent、Scheduler | 拒絕 |

其中，Saltline 驗收需要特別區分兩件事：**重現已知作品的技術能力，與自主生產未見過的原創遊戲的能力。**

前者證明 CNPGP 已掌握相關程序化圖形技術；後者才能證明 CNPGP 真正完成泛用遊戲生產引擎的升級。兩者都應納入本次工程驗收。

## 二、Saltline 技術研究的新發現：已有外部社群完成相當程度的逆向整理

本輪網路研究中，最有價值的發現不是另一套 AI 美術 Agent，而是已有開發者將 Saltline 的程序化幾何、數學公式、材質、音效及原始程式碼進行分類整理。

這些成果可以大幅縮短 CNPGP 的技術研究路徑。

### 2.1 Saltline Field Archive：優先研究對象

GitHub：[github.com](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)

這個專案提供可離線使用的技術研究目錄，包括原始遊戲、互動式物件檢視器、數學公式、可閱讀的函數及音效預覽。

其整理的技術包含：

| 技術 | 對 CNPGP 的價值 |
|--------|--------|
| 參數化幾何 | 建立可重用物件家族 |
| 重複幾何結構 | 機械、建築及工業細節 |
| 輪廓擠出 | 建築構件、機械零件 |
| 旋轉曲面 | 管件、容器及圓形構件 |
| Spline 曲線 | 管線、線纜及曲面結構 |
| 程序化 Shader | 表面細節及材質變化 |
| Canvas Texture | 標示、文字及程序化紋理 |
| Noise／Weathering | 鏽蝕、磨損及自然變異 |
| 程序化音訊 | 波形、包絡、濾波及聲音變體 |
| Seeded Variation | 可控制的物件變化 |

Archive 記錄的音效庫包含 79 種聲音及 136 種變體，並提供 WAV 匯出功能。\[[GitHub - TholeG/saltline-field-archive: Procedural 3D geometry, mathematical formulas and synthesized sound from Saltline / Claude Fable 5.2. Trilingual Three.js and Web Audio catalog with WAV export.](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)\]

**工程裁決：列為 P0 技術知識供體。**

但必須區分 Archive 自身新增的程式碼與其收錄的 Saltline 原始程式碼。公開可閱讀不代表原始作品已授權任意移植或重新發布。

### 2.2 Saltline 模組化版本：降低原始碼研究成本

GitHub：[github.com](https://github.com/realskyrin/fps3ademo-saltline?utm_source=chatgpt.com)

這個專案將原本的 Claude Artifact 恢復成可在本地運行、具有 `src`、`docs`、`scripts` 及 Vite 配置的工程結構。\[[GitHub - realskyrin/fps3ademo-saltline: A locally runnable, modularized procedural Three.js FPS game](https://github.com/realskyrin/fps3ademo-saltline?utm_source=chatgpt.com)\]

其價值是協助研究者理解原本集中在 HTML 中的程式碼，而不是從壓縮過的單檔程式重新開始分類。

**工程裁決：P0 研究候選，不直接作為 CNPGP 正式 Runtime。**

### 2.3 Meow Solo：更深入的 Saltline 圖形工程拆解

技術文章：[meowsolo.com](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)

文章分析公開遊戲 Bundle，指出 Saltline 使用 Three.js r180、WebGL2 及 JavaScript，並對幾何、材質與渲染進行靜態研究。

作者記錄了高畫質、1600×900 設定下的部分數據：

場景三角面

# 187 萬

Draw Calls

# 307

場景道具

# 298

Shader Programs

# 107

第三方文章記錄的特定版本及設定數據，並非本輪獨立 GPU 實測。

\[[How Saltline, a Three.js FPS, generates every asset in code](https://www.meowsolo.com/blog/saltline-threejs-fps-procedural-assets?utm_source=chatgpt.com)\]

這揭示一個重要事實：

**Saltline 的高品質並不是靠幾個簡單 Shader 把基礎方塊變漂亮，而是大量具有結構、功能及語義的程序化幾何，配合成熟材質及渲染技術所形成的結果。**

CNPGP 應學習其圖形構成方法，而不是模仿檔案大小或程式碼行數。

### 2.4 外部已有人嘗試以較低成本模型複刻 Saltline

2026 年 11 月 11 日，Bevy 社群有開發者公布使用 Codex、Rust 及 Bevy 0.20 重建 Saltline 的案例。

- [github.com](https://github.com/ianpurton/saltline?utm_source=chatgpt.com)
- [reddit.com](https://www.reddit.com/r/bevy/comments/1xtmqrt/i_rebuilt_the_anthropic_showcase_in_bevy/?utm_source=chatgpt.com)

開發者表示使用既有 ChatGPT 訂閱進行製作，但也承認其結果不及原版。後續討論確認該版本使用了 GLB 模型，只有部分物件採用程序化生成。\[[I rebuilt the Anthropic Showcase in Bevy.](https://www.reddit.com/r/bevy/comments/1xtmqrt/i_rebuilt_the_anthropic_showcase_in_bevy/?utm_source=chatgpt.com)\]

這是一項非常重要的反證。

它說明低成本模型重製相似遊戲具有實際案例，但不能把完成可玩複刻直接等同於達成原版的全程式碼圖形品質。

### 2.5 Saltline 已有跨關卡延伸案例

近期文章 [dliangthinks.me](https://www.dliangthinks.me/technology/saltline/?utm_source=chatgpt.com) 記錄了將原始遊戲延伸成四個任務場景的實驗，包含港口、抽水站、鐵路貨運場等。

作者報告延伸後的單檔遊戲約為 1.7 MB。\[[Saltline and the 1.4 MB World](https://www.dliangthinks.me/technology/saltline/?utm_source=chatgpt.com)\]

這對 CNPGP 的重要啟示是：應重用已建立的程序化世界構成能力，而不是每次建立新關卡都重新設計全部美術及遊戲系統。

---

## 三、近期程序化圖形技術研究與成熟工具選型

### 3.1 Blender Geometry Nodes：直接用 Python 產生完整程序化美術

本輪找到一個非常符合 CNPGP 原意的 2026 年 11 月社群案例。

GitHub：[github.com](https://github.com/yapitw/nodevember?utm_source=chatgpt.com)

該專案使用 Blender Geometry Nodes、Shader Nodes 及 Python 腳本建立程序化藝術作品，不使用外部圖片紋理或手工建模。前八日作品提供 Python 建造腳本及 Blender 檔案，後續作品提供逐節點教學及渲染成果。

其中包含家具、材質、環境光照及動畫等不同主題。\[[GitHub - yapitw/nodevember: Procedural art for Nodevember: Blender Geometry Nodes pieces, each built from a Python script](https://github.com/yapitw/nodevember?utm_source=chatgpt.com)\]

這證明 CNPGP 原有的 Blender Python 技術路線並沒有選錯。

真正需要修正的是：**不能只用 Blender Python 呼叫基本幾何體生成函數，而應充分使用 Blender 已經成熟的 Geometry Nodes、Shader Nodes、Modifier、Curve、BMesh 及材質系統。**

這些才是能讓 AI 用較少程式碼構成高品質美術的成熟技術輪子。

### 3.2 Material Maker：程序化材質生產工廠

GitHub：[github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com)

官方頁面：[rodzilla.itch.io](https://rodzilla.itch.io/material-maker?utm_source=chatgpt.com)

Material Maker 已具備程序化 PBR 材質、動態材質、Raymarching、SDF、Shader Node、材質圖及跨引擎匯出能力。其基礎函數庫約有 250 個節點。\[[Material Maker by RodZilla](https://rodzilla.itch.io/material-maker?utm_source=chatgpt.com)\]

2026 年 12 月近期技術文章亦將其列為適合 Agent 使用的程序化材質工具，並介紹 CLI 材質匯出方式。\[[17 Repos, 476K Stars: The Agent Creative Stack](https://agientry.com/en/articles/open-source-creative-pipeline-17-repos?utm_source=chatgpt.com)\]

建議 CNPGP 直接重用以下能力：

| 能力 | 生產用途 |
|--------|--------|
| Noise／Pattern Nodes | 石材、木材、布料及地面 |
| SDF Nodes | 標示、形狀及程序化圖案 |
| Mask／Blend | 鏽蝕、磨損、污漬 |
| Normal／Height | 表面凹凸及細節 |
| PBR Output | 完整材質通道 |
| Dynamic Shader | 水面、能量、動畫材質 |
| Material Graph | 可重用材質配方 |
| CLI Export | AES 可控的自動化施工 |

Material Maker 1.8 發布於 2026 年 10 月 25 日，早於本輪指定的日期，因此應將其列為**成熟技術基線**，而非 11 月以後的新發布工具。\[[Save 10% on Material Maker on Steam](https://store.steampowered.com/app/4110830/Material_Maker?utm_source=chatgpt.com)\]

### 3.3 Textureless Materials：已有直接面向 Godot 的純程式碼材質方案

2026 年 11 月 7 日發布的：

[ewer22.itch.io](https://ewer22.itch.io/procedural-surfaces-godot?utm_source=chatgpt.com)

這個材質包採用程式碼生成圖案，不使用第三方圖片素材，允許用於商業及免費遊戲，但不允許重新銷售或分發材質包本身。價格為 US\$4.99 起。\[[Procedural Surfaces: Textureless Material Shaders for Godot 4 by Ewer22](https://ewer22.itch.io/procedural-surfaces-godot?utm_source=chatgpt.com)\]

這個案例具有直接技術價值，但不應將其誤列為開源工具，也不能在未獲授權前購買或打包進 CNPGP。

**工程裁決：P1 候選。優先使用 Godot、Material Maker 及已授權 Shader 函數庫；只有出現具體能力缺口才考慮導入。**

### 3.4 GameAtlas：程序化圖形能力應獨立驗收

2026 年 11 月 26 日的 [arxiv.org](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com) 將專業遊戲製作拆解為八個階段、91 個獨立驗證任務，評估模型透過程式碼滿足精確視覺與空間要求的能力。\[[GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351?utm_source=chatgpt.com)\]

這項研究支持 CNPGP 採用可獨立執行及驗收的程序化圖形配方。

但不應把它誤解為每個 Shader 函數都要建立一套 Agent 工作流程。底層函數以確定性測試驗證，具備可見成果的配方才需要美術監督。

### 3.5 PlayCompass：支持統一使用同一模型的美術監督方案

2026 年 11 月 26 日的 [arxiv.org](https://arxiv.org/abs/2611.36378?utm_source=chatgpt.com) 研究，在所有角色使用同一模型的條件下，透過固定原始驗收要求、動態視覺改善目標及真實遊戲畫面進行迭代。

研究報告在 55 項任務中平均提升 14 分，相較固定驗收迴圈減少 32% Token 消耗。\[[PlayCompass: Recursive Self-Improvement for Game Generation with Visually Grounded Evolving Rubrics](https://arxiv.org/abs/2611.36378?utm_source=chatgpt.com)\]

這項研究直接支持本輪取消 MiMo 必要依賴的架構方向：**角色獨立並不要求模型品牌不同。**

但研究結果不等同於 DeepSeek V4.1 Flash 已完成同樣的美術能力驗證，也不能保證相同模型的兩個角色沒有共通盲點。

---

# 四、重新鑑定 CNPGP v0.2.2 的真實缺陷

本輪已再次直接讀取 [github.com](https://github.com/shw097-team/CNPGP?utm_source=chatgpt.com) 與 [github.com](https://github.com/shw097-team/AES?utm_source=chatgpt.com) 的現行相關檔案。

## 4.1 版本基線

| 項目 | 本輪讀取結果 |
|--------|--------|
| CNPGP | v0.2.2 |
| CNPGP AMBP | 2026.12.22-r7 |
| CNPGP GPCR | 23 項能力 |
| RFCC | 9/10 PASS |
| License Coverage | 63.64% |
| CNPGP 綁定 AES | v0.9.0/r10 |
| AES 現行發布 | v0.10.0/r11 |
| CKRS | v0.6.0 |
| PA Blueprint Compiler | v0.4.0 |
| PA FDE Stack | v0.2.0 |

來源：[github.com](https://github.com/shw097-team/CNPGP/blob/main/README.md?utm_source=chatgpt.com)、[github.com](https://github.com/shw097-team/AES/blob/main/README.md?utm_source=chatgpt.com)。

## 4.2 GPCR 已建立，但尚未證明程序化圖形能力達到專業品質

直接讀取：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/stack/capability-registry.json?utm_source=chatgpt.com)

Blob SHA：`623d2d30a1e121a4995737a26e51ce4045e8efbe`

目前已有下列能力映射：

| 現有 Capability | 現有證據 | 本輪鑑定 |
|--------|--------|--------|
| geometry.generate | Blender 原創 GLB、LOD、Validator | 技術生成已存在，專業造型未證明 |
| character.generate | 角色及敵人 Mesh、Rig | 基礎能力存在，角色美術不足 |
| material.generate | 兩種 Godot Shader | 需深度重構 |
| texture.generate | 程序化筆刷及墨紋 | 需擴充完整材質生成 |
| world.generate | 三區遊戲狀態及場景 | 不等同成熟場景美術生成 |
| terrain.generate | DEFER | 按新場景需求啟用 |
| animation.rig | Blender Rig 資料 | 保留並擴充 |
| animation.generate | 基礎動畫 | 強化自然動作及程序化動畫 |
| vfx.generate | Shader、Particle | 保留並提升品質 |
| audio.generate | 程序化 WAV | 保留 |

Registry 本身已明確標記為 `TEST_ENV_ONLY_LOCAL_STRUCTURAL`，並沒有將 Provider 提升為正式 Qualified／Active。

因此不應推翻 GPCR，而應修正其能力驗收深度。

## 4.3 現行美術 Oracle 仍然沒有修正

直接讀取：

[github.com](https://github.com/shw097-team/CNPGP/blob/main/scripts/qa_execution_runner.py?utm_source=chatgpt.com)

Blob SHA：`26a68296415e74e417796996f8093e27da9a4287`

| 行號 | 問題 |
|--------|--------|
| L105 | 以資產狀態及 Golden 數量判定無 Placeholder |
| L138 | 以 Contact Sheet 存在判定構圖 |
| L140 | 以 HUD 程式碼字串及截圖存在判定可讀性 |
| L195 | 以資產檢查及顏色數量判定 HG08 |

這個檔案與前次研究取得的 Blob SHA 相同。

因此可以高信心確認：**v0.2.2 的相關美術驗收程式尚未修正前回合已鑑定的語義缺陷。**

即使程序化圖形能力全面升級，也必須同步修正這個 Oracle，否則仍會發生畫面不符合原意、工程驗收卻宣告成功的情況。

## 4.4 原始設計原意的繼承

本輪重新檢索已掛載的原始專案文件，其中《AES × CNPGP\_E2E＋DOGFOOD+雙LOOP\_討論》L282 已將 Saltline 式 Code-Native 對應至 CN-0～CN-5 與 AAF-CN，並保留混合程序化、不強制全部 Runtime 生成的設計。

《AES × CNPGP\_E2E＋DOGFOOD＋雙LOOP 完整工程執行方案》L340 亦明確包含 Three.js／WebGL2、Blender Python 離線生成、程序化 Texture／Shader 及 WebAudio／DSP。

這說明本輪的重構並非完全改變原始技術方向，而是要將原先已選擇、卻未充分發揮的程序化圖形能力真正落地。

---

# 五、正式重構方向：Procedural Graphics Foundation（PGF）

建議將前回合提出的 PGF 正式定位為 CNPGP 的程序化圖形生產能力基礎。

PGF 不應是一套自製渲染引擎，而是將成熟圖形學算法、引擎原生功能、外部程序化工具、可重用配方及實際驗收成果組合起來的能力集合。

## 5.1 重新建立正確的技術分層

**L5 - Game Visual Composition**

完整遊戲場景、攝影機、構圖、風格、UI、動態表現

**L4 - Parametric Asset Families**

建築、機械、角色、植被、地形、道具家族

**L3 - Procedural Visual Recipes**

風化金屬、潮濕地面、手繪岩石、工業建築、自然環境

**L2 - Graphics Functions**

Bevel、Extrude、Sweep、Noise、SDF、IK、PBR、Scatter

**L1 - Mature Native &amp; External Providers**

Godot、Three.js、Blender、Material Maker、成熟函數庫

CNPGP 的工程價值應集中在 L3～L5。

L1～L2 已經存在大量成熟工具與算法，應盡量直接重用，只有必要的引擎適配及功能缺口才由 CNPGP 補充。

這是避免重新自造輪子的最重要原則。

## 5.2 不應將所有程序化生成強制放在 Runtime

Saltline 的特色是大量資產在瀏覽器內由程式碼生成，但這並不代表所有遊戲都必須採用相同生成時機。

| 生成方式 | 最適合的工作 |
|--------|--------|
| Build-time Procedural | 高細節模型、UV、Rig、材質烘焙 |
| Load-time Procedural | 場景建構、物件變體、關卡初始化 |
| Runtime Procedural | 天氣、動態材質、動畫、VFX |
| GPU Procedural | Noise、表面細節、光照、粒子 |
| Cached Procedural | 重複使用且生成成本較高的內容 |

例如一個由 Blender Python 及 Geometry Nodes 完全生成的角色，最終輸出為 GLB，仍然屬於 Code-Native 生產。

不必為了追求全程式碼理念，強制每次啟動遊戲都重新生成完整角色 Mesh。

本輪建議採用：

**Code-Native Production，Hybrid Generation Timing。**

也就是以程式碼為生產來源，依效能、品質及遊戲需求決定生成時機。

---

# 六、完整程序化圖形技術能力矩陣

以下是本輪建議納入 PGF 的 60 項邏輯能力。這不是要求安裝 60 套工具，也不是要求自製 60 個函數庫，而是建立 SBB、GPCR、AAF-CN 可搜尋、選用及驗收的技術能力範圍。

## 6.1 程序化幾何：PG01-PG10

| ID | 能力 | 優先重用技術 |
|--------|--------|--------|
| PG01 | 參數化基礎幾何 | Blender、Godot、Three.js |
| PG02 | 倒角及圓滑邊緣 | Blender Bevel Modifier |
| PG03 | 輪廓擠出 | Blender、Three.js ExtrudeGeometry |
| PG04 | 旋轉曲面 | Blender Screw、Three.js LatheGeometry |
| PG05 | 曲線掃掠 | Blender Curve、Three.js TubeGeometry |
| PG06 | Boolean／CSG | Blender Boolean、Godot CSG |
| PG07 | SDF 幾何 | 成熟 SDF 函數、Geometry Nodes |
| PG08 | 細分及曲面平滑 | Blender Subdivision |
| PG09 | 重複及模組化結構 | Geometry Nodes、Array Modifier |
| PG10 | Mesh 合併及最佳化 | Blender、meshoptimizer |

這一層是解決 Windforge 物件外觀過於簡陋的第一優先技術。

## 6.2 程序化材質：PG11-PG20

| ID | 能力 | 優先重用技術 |
|--------|--------|--------|
| PG11 | Perlin／Simplex Noise | FastNoiseLite、成熟 Shader 函數 |
| PG12 | Fractal Noise／FBM | LYGIA、Material Maker |
| PG13 | Voronoi／Cellular | Material Maker、Noise 函數 |
| PG14 | Domain Warping | 成熟 Noise 函數庫 |
| PG15 | PBR 材質 | Godot、Three.js、Blender |
| PG16 | Roughness／Metallic | Material Maker |
| PG17 | Normal／Height／Bump | Blender、Material Maker |
| PG18 | Weathering／Rust／Wear | 材質圖、程序化 Mask |
| PG19 | Triplanar Mapping | Godot、成熟 Shader |
| PG20 | 程序化 Texture／Decal | Canvas、Material Maker、Blender |

**不應再把全場景共用一個簡單色帶 Shader，當作完整程序化美術能力。**

## 6.3 程序化環境：PG21-PG30

| ID | 能力 | 優先重用技術 |
|--------|--------|--------|
| PG21 | 地形及高度場 | Godot、Terrain3D |
| PG22 | 地表材質分層 | Terrain3D、Shader |
| PG23 | 道路及曲線網路 | Curve3D、Blender Curve |
| PG24 | 建築模組化 | Geometry Nodes、參數化場景 |
| PG25 | 場景物件分布 | MultiMesh、Geometry Nodes |
| PG26 | Poisson／空間採樣 | 成熟採樣算法 |
| PG27 | 植被及樹木生成 | Sapling、Geometry Nodes |
| PG28 | 岩石及自然物件 | Noise、Mesh Modifier |
| PG29 | 水體及波浪 | 引擎原生 Shader、成熟水體方案 |
| PG30 | 空間布局及碰撞約束 | Godot Physics、導航及空間查詢 |

## 6.4 光照及渲染：PG31-PG40

| ID | 能力 | 優先重用技術 |
|--------|--------|--------|
| PG31 | 直接光照 | 引擎原生 Light |
| PG32 | 環境光及天空 | WorldEnvironment、Sky |
| PG33 | 陰影及接觸陰影 | 引擎原生 Shadow |
| PG34 | Ambient Occlusion | SSAO、材質 AO |
| PG35 | Reflection | ReflectionProbe、SSR |
| PG36 | Fog／Atmosphere | Godot Fog、成熟 Shader |
| PG37 | Bloom／Glow | 引擎原生 Post-processing |
| PG38 | Tone Mapping／曝光 | 引擎原生功能 |
| PG39 | 色彩分級 | Color Adjustment、LUT |
| PG40 | NPR／Painterly | Toon、Hatching、投影材質 |

其中 PG40 對 DuneCrawl 式原創手繪風格特別重要。

Saltline 的寫實工業材質能力不能直接代表手繪風格能力，兩者需要不同的 Visual Recipe，但可以共用大量幾何、光照、場景及材質底層技術。

## 6.5 動畫及動態視覺：PG41-PG50

| ID | 能力 | 優先重用技術 |
|--------|--------|--------|
| PG41 | Skeleton／Rig | Blender、Rigify、Godot |
| PG42 | FK／IK | 引擎及 Blender 原生能力 |
| PG43 | 程序化步態 | IK、曲線、動畫狀態 |
| PG44 | 動態關節及次級運動 | Skeleton、Spring 系統 |
| PG45 | Animation Blending | AnimationTree |
| PG46 | Animation Retarget | Blender、Godot |
| PG47 | Particle Effects | GPUParticles3D |
| PG48 | Trail／Ribbon | Curve、Mesh、Particle |
| PG49 | 動態 Shader Effects | Godot Shader、LYGIA |
| PG50 | 程序化環境動態 | Wind、Rain、Dust、Wave |

## 6.6 生產及品質技術：PG51-PG60

| ID | 能力 | 優先重用技術 |
|--------|--------|--------|
| PG51 | Instancing | MultiMesh、InstancedMesh |
| PG52 | LOD | Blender、Godot、meshoptimizer |
| PG53 | Frustum／Occlusion Culling | 引擎原生功能 |
| PG54 | Texture Atlas | Blender、Canvas、Pillow |
| PG55 | UV Generation | Blender |
| PG56 | Geometry Validation | glTF Validator、Trimesh |
| PG57 | Deterministic Seed | 現有 PRNG／引擎能力 |
| PG58 | Runtime Capture | Godot、Playwright、FFmpeg |
| PG59 | Visual Regression | Screenshot、影像差異工具 |
| PG60 | Procedural Recipe Reuse | AAF-CN、GPCR、AIKD |

這 60 項是候選能力分類，不是固定的全量施工義務。

實際任務應由 AES JIT 依遊戲類型選擇適用能力，並保留 `DEFER`、`NA` 及 `BLOCKED` 等真實狀態。

---

# 七、外部成熟技術與工具鏈選型

## 7.1 P0：直接重用的核心技術棧

| 工具 | 定位 | 整合方式 |
|--------|--------|--------|
| [github.com](https://github.com/godotengine/godot?utm_source=chatgpt.com) | 主要遊戲 Runtime | 沿用 |
| [blender.org](https://www.blender.org/?utm_source=chatgpt.com) | 程序化建模及離線生產 | 深度擴充既有能力 |
| [github.com](https://github.com/mrdoob/three.js?utm_source=chatgpt.com) | Saltline 對標及 Web Runtime | 沿用 Web Profile |
| [github.com](https://github.com/RodZill4/material-maker?utm_source=chatgpt.com) | 程序化材質 | 新增候選 Provider |
| [github.com](https://github.com/patriciogonzalezvivo/lygia?utm_source=chatgpt.com) | Shader 函數庫 | 選擇性重用及移植 |
| [github.com](https://github.com/Auburn/FastNoiseLite?utm_source=chatgpt.com) | Noise 算法 | 優先使用 Godot 內建版本 |
| [github.com](https://github.com/KhronosGroup/glTF-Validator?utm_source=chatgpt.com) | 3D 資產驗證 | 沿用 |
| [github.com](https://github.com/mikedh/trimesh?utm_source=chatgpt.com) | 幾何分析 | 沿用 |
| [github.com](https://github.com/bitwes/Gut?utm_source=chatgpt.com) | Godot 自動化測試 | 沿用 |
| [github.com](https://github.com/microsoft/playwright?utm_source=chatgpt.com) | Web 真實操作及畫面捕捉 | AES JIT |
| [ffmpeg.org](https://ffmpeg.org/?utm_source=chatgpt.com) | 動態畫面及音訊證據 | 沿用 |

其中 Material Maker、LYGIA 是本輪優先建議資格化的外部增量工具，其餘大量能力已能透過既有引擎及工具鏈提供。

Godot 官方亦已提供 ArrayMesh、SurfaceTool、MeshDataTool、ImmediateMesh 等程序化幾何 API，沒有必要另建通用 Mesh Engine。\[[godot-docs/tutorials/3d/procedural\_geometry/index.rst at master · godotengine/godot-docs](https://github.com/godotengine/godot-docs/blob/master/tutorials/3d/procedural_geometry/index.rst?utm_source=chatgpt.com)\]

## 7.2 P1：具體需求觸發的成熟工具

| 工具 | 適用情境 |
|--------|--------|
| [github.com](https://github.com/TokisanGames/Terrain3D?utm_source=chatgpt.com) | 大型地形及地表材質 |
| [github.com](https://github.com/HungryProton/scatter?utm_source=chatgpt.com) | 大量場景物件分布 |
| [github.com](https://github.com/zeux/meshoptimizer?utm_source=chatgpt.com) | 高密度 Mesh 最佳化 |
| [github.com](https://github.com/elalish/manifold?utm_source=chatgpt.com) | 複雜 Mesh Boolean |
| [github.com](https://github.com/princeton-vl/infinigen?utm_source=chatgpt.com) | 自然環境生成技術供體 |
| [github.com](https://github.com/opencv/opencv?utm_source=chatgpt.com) | 影像分析及回歸輔助 |
| [godotshaders.com](https://godotshaders.com/?utm_source=chatgpt.com) | 現成 Shader 配方搜尋 |
| [github.com](https://github.com/htdt/godogen?utm_source=chatgpt.com) | AI × Godot 工程方法 |
| [github.com](https://github.com/achimala/dream-loop?utm_source=chatgpt.com) | 視覺目標與實際成果修補方法 |

Infinigen 的程序化自然世界研究早在 CVPR 2023 就已展示 Blender Geometry Nodes、Shader Nodes 與 Python 的強大組合能力。\[[Infinite Photorealistic Worlds Using Procedural Generation](https://openaccess.thecvf.com/content/CVPR2023/papers/Raistrick_Infinite_Photorealistic_Worlds_Using_Procedural_Generation_CVPR_2023_paper.pdf?utm_source=chatgpt.com#page=4)\]

但其研究型世界生成與即時遊戲資產生產並不完全相同，且 GPL 等授權義務需要獨立處理，因此不建議整套強制導入。

Terrain3D v1.1.0 的社群發布討論取得超過千次正向投票，具有明確的社群關注度，但發布日期為 2026 年 10 月 30 日，早於本輪日期範圍。\[[Terrain3D v1.1.0 Released](https://www.reddit.com/r/godot/comments/1xjrkgv/terrain3d_v110_released/?utm_source=chatgpt.com)\]

以上 P1 工具是候選選型，不代表全部已完成本輪版本、授權、安全性及宿主相容性資格化。

## 7.3 不應新增的技術

| 技術 | 裁決 |
|--------|--------|
| 自製 Noise Library | 拒絕，已有成熟實作 |
| 自製 PBR Renderer | 拒絕 |
| 自製 Geometry Nodes Engine | 拒絕 |
| 自製 Shader Graph 系統 | 拒絕 |
| 自製通用 Rigging Engine | 拒絕 |
| 自製地形引擎 | 拒絕 |
| 自製通用視覺 Agent Framework | 拒絕 |
| 自製模型路由平台 | 拒絕 |
| 自製第二套工具 Registry | 拒絕 |
| 大規模訓練美術模型 | 不列入本輪 |

---

# 八、CNPGP 真正需要自行建立的是什麼？

答案不是更多底層圖形算法，而是**可重用、已驗收、具有美術語義的程序化圖形配方**。

例如成熟引擎已經提供 Box、Cylinder、Bevel、Noise、PBR 等能力，但這些工具本身不會自動知道如何構成一座具有可信工業結構的機械工坊。

CNPGP 的領域能力應將這些底層工具組合為：

| 配方家族 | 組成能力 |
|--------|--------|
| Industrial Machinery | Bevel、Extrude、Sweep、PBR、Wear |
| Modular Architecture | Boolean、Array、Instancing、材質 |
| Natural Rocks | Noise、Subdivision、Triplanar |
| Weathered Metal | FBM、Mask、Roughness、Normal |
| Wet Ground | Noise、Reflection、Roughness、Decal |
| Stylized Trees | Curve、Branching、Instancing |
| Painterly Environment | NPR、色彩分級、投影材質 |
| Procedural Character | Rig、Mesh、材質、動畫 |
| Atmospheric Scene | Sky、Fog、Light、Composition |
| Combat VFX | Particle、Trail、Emission、Shader |

## 8.1 首批工業機械配方的具體例子

程序化機械配方的概念示意。這不是 CNPGP 已生成的 3D 模型或實際 Runtime 截圖。

---

**成熟函數 → 語義結構 → 美術配方 → 資產家族**

同一個配方可以延伸為發電機、抽水機、冷卻設備、工坊機械及其他原創工業物件，而不必每次由模型重新設計所有幾何細節。

## 8.2 配方的最小工程契約

應沿用現有 AssetSpec／AAF-CN Recipe Schema，補足必要欄位：

```json
{
  "recipe_id": "industrial_machine_v1",
  "capability_refs": [
    "geometry.generate",
    "material.generate"
  ],
  "provider_refs": [
    "blender-python",
    "godot"
  ],
  "parameters": {
    "dimensions": [2.0, 1.5, 1.0],
    "detail_level": 2,
    "wear": 0.35,
    "seed": 12345
  },
  "generation_phase": "BUILD_TIME",
  "visual_target_ref": "approved-target",
  "acceptance_ref": "visual-family-case",
  "license_ref": "verified-source",
  "reuse_scope": "industrial-props"
}
```

以上只是候選結構，不應直接建立與現有 Schema 重複的第二套契約。

真正的施工應先讀取現有 AAF-CN／GPCR 欄位，再以最小差異擴充。

---

# 九、美術監督 AVD-LANE：統一採用 DeepSeek V4.1 Flash

## 9.1 新版模型架構

| 角色 | 模型／工具 |
|--------|--------|
| CNPGP Main | DeepSeek V4.1 Flash |
| 工程施工 | DeepSeek V4.1 Flash |
| 程序化技術美術設計 | DeepSeek V4.1 Flash |
| AVD 獨立視覺監督 | DeepSeek V4.1 Flash |
| CKRS 研究 | 宿主已授權模型及工具 |
| 確定性驗證 | 原生程式及測試工具 |
| 最終工程接受 | AES／Assure |
| 重大美術原意裁決 | Owner |

MiMo-Pro 不再列為預設 Provider，也不需要為它建立專用 Adapter。

用戶已經明確選定 DeepSeek V4.1 Flash，本輪應直接採納此決策。至於 MiMo 的視覺美術能力是否顯著優於 Flash，本輪沒有取得足以支持該結論的同條件專業美術 Benchmark，因此不再以這項未證明的優勢作為架構依賴。

## 9.2 同模型獨立監督的正確做法

同一模型可以執行不同角色，但必須隔離工作上下文。

| AVD-Design | AVD-Review |
|--------|--------|
| 讀取原意及研究資料 | 讀取固定美術目標 |
| 讀取圖形程式碼 | 讀取真實 Runtime 畫面 |
| 選擇成熟算法 | 不讀取施工者的自評 |
| 提出函數及配方 | 先獨立辨識畫面 |
| 提出 Patch | 判斷視覺缺陷 |
| 協助技術修補 | 提供獨立 Finding |

兩者使用同一模型，但不應讓 AVD-Review 直接繼承 AVD-Design 的推理歷史及自我評價。

這能降低自我確認偏差及交接污染，但不能消除同一模型的共同盲點。因此仍應保留 Owner 美術基線確認，以及確定性技術檢查。

## 9.3 AVD 不需要永久執行

AVD 只應在下列重要節點介入：

| 生產節點 | 審核義務 |
|--------|--------|
| 新遊戲 Art Direction | 必須 |
| 新視覺基線 | 必須 |
| 首個新程序化配方 | 必須 |
| 首個新資產家族 | 必須 |
| 已驗收範圍內的普通變體 | 不逐項觸發 |
| 超出已驗收參數範圍 | 重新審核 |
| 首個整合場景 | 必須 |
| Vertical Slice | 必須 |
| 視覺品質退化 | 必須 |
| 最終可玩交付版本 | 必須 |

這樣才能達成主人原本追求的低成本、自主、高品質生產，而不是將同一模型的每個工作重複執行兩遍。

---

# 十、深度複用 AES 全棧的完整工程架構

CNPGP 不應重新設計圖形能力研究、工具選型、施工計畫、預算、RCA、回歸及交付控制。

AES 已經提供這些能力。

**Owner**

遊戲原意、授權、美術目標、成本上限

**AES - 唯一工程控制面**

DOP · RCC · TRC · JIT · EDL · RoundGuard

**PA-ASES**

OIRP／AMBP

SBB／Execute

Assure／Deliver

**CKRS**

圖形技術研究

成熟算法檢索

RCA／AIKD

### CNPGP Domain Production

**PGF**

程序化圖形生產

AAF-CN／GPCR

**AVD**

DeepSeek Flash

技術美術／獨立審核

**成熟圖形工具鏈**

Godot／Three.js／Blender／Material Maker

**真實遊戲 Runtime**

畫面、動態、互動、效能及實際玩家旅程

LOOP A／LOOP B

**Observatory × AD-VQA × PDQS × Assure**

驗收、能力沉澱、回歸、LKG 交付

## 10.1 AES 能力的深度複用矩陣

| AES 能力 | CNPGP 新版用途 |
|--------|--------|
| OIRP | 保存美術原意、Saltline 對標及模型決策 |
| AMBP | 編譯圖形能力需求、工作包及驗收 |
| SBB | 先搜尋成熟算法、配方及工具 |
| CKRS Research | 圖形學及外部技術研究 |
| CKRS Knowledge Search | 搜尋既有程序化配方 |
| CKRS Technical Investigation | 圖形缺陷 RCA |
| TRC | 實際 Provider 資格化及使用證據 |
| JIT | 選擇必要圖形能力與 AVD 審核 |
| RCC | 工作包閉環及依賴驗證 |
| EDL | 真實缺陷、同 Oracle 紅綠證據 |
| FDE Execute | 程序化程式碼施工 |
| FDE Assure | 技術及美術驗收 |
| FDE Deliver | 封裝、回滾、版本交付 |
| AIKD | 圖形算法知識及經驗沉澱 |
| RoundGuard | 控制無效修補及模型成本 |

## 10.2 AES 版本升級

現行 CNPGP v0.2.2 仍綁定 AES v0.9.0，而 AES Repo 已發布 v0.10.0。

因此本輪應將 AES v0.10.0 整合列為 P0 工程工作包。

但不能只修改版本字串。必須完成實際版本鎖定、介面相容性、既有工作包回歸、工具鏈消費證據及 rollback，才算真正完成 AES 全棧升級。

---

# 十一、八個既有 Skills 的重構方案

本輪不新增第九個常駐美術 Skill，也不建立第四個 AES 核心外掛。

| 既有 Skill | 新版擴充內容 |
|--------|--------|
| `cnpgp` | PGF × AVD 生產路由 |
| `cnpgp-game-design` | 美術方向、攝影機、場景語義 |
| `cnpgp-ambp-domain` | 圖形能力、視覺基線及驗收契約 |
| `cnpgp-procedural-assets` | PGF 算法、配方及資產家族 |
| `cnpgp-game-runtime` | Runtime 圖形、光照、效能 |
| `cnpgp-experience` | AVD-Design／AVD-Review |
| `cnpgp-observatory-qa` | 真實畫面、動態驗收、AD-VQA |
| `cnpgp-evolution` | 圖形能力 LOOP B、配方重用 |

其中最重要的兩個施工入口為：

- `cnpgp-procedural-assets`：負責真正產生專業程序化圖形。
- `cnpgp-experience`：負責視覺原意、技術美術及獨立美術監督。

AES 仍然是唯一工程控制面。

---

# 十二、是否應以 Saltline 複刻版作為本輪驗收標準？

## 12.1 裁決：應納入，但採用三層驗收，而非單一複刻驗收

以 Saltline 作為對標具有極高工程價值，因為它正是主人最初要求 CNPGP 掌握的技術方向。

但單純複製原始程式碼、重新包裝遊戲或使用原始資產，不能證明 CNPGP 已掌握程序化圖形能力。

因此應建立三個不同的驗收作品。

| 驗收作品 | 驗收目的 |
|--------|--------|
| A：Saltline 技術複刻 | 證明已掌握全程式碼圖形技術 |
| B：Windforge 美術重製 | 證明已修補 CNPGP 現有真實缺陷 |
| C：全新未見原創遊戲 | 證明程序化能力具有泛用性 |

三者分別對應技術對標、既有產品修補及跨作品泛化。

## 12.2 驗收 A：Saltline 技術複刻

建議使用候選代號 `PGF-R1-Industrial`。

其目標是重現 Saltline 的程序化圖形技術層級，而非直接複製作品的名稱、品牌、關卡設計或受保護的程式碼。

**應採用原創工業港區場景、原創物件、原創遊戲設計，重建相同類型的圖形技術能力。**

可在取得明確權利授權後另行製作更忠實的私人複刻版；但不能將第三方鏡像的公開狀態視為完整授權。

建議以 Three.js 作為第一個對照 Runtime，原因是原版採用 Three.js，能減少跨引擎差異對技術鑑定造成的干擾。

| 驗收項目 | 必須交付的成果 |
|--------|--------|
| 程序化建築 | 可辨識、具功能結構的工業建築 |
| 程序化機械 | 具詳細幾何及材質的設備 |
| 場景道具 | 具變體及一致風格的資產家族 |
| 工業材質 | 金屬、鏽蝕、混凝土、地面 |
| 光照 | 具深度、層次及合理陰影 |
| 天氣 | 雨、霧、潮濕表面等效果 |
| 動態物件 | 可辨識的原創機械角色及動畫 |
| 遊戲 UI | 可讀、完整、與場景一致 |
| 互動 | 完整可玩的小型遊戲循環 |
| 資產來源 | 全部主要場景美術可由程式碼重建 |
| 效能 | 實際目標硬體及設定的效能證據 |

### 不應將以下項目設定為硬性驗收要求

原始 Saltline 的單檔 HTML、1.4 MB 體積、三角面數、Draw Calls、物件數量及八小時生成時間，均可作為研究參考，但不應直接轉化為 CNPGP 必須完全相同的數字。

不同公開版本本身已有不同檔案大小：原始實驗常見報告約 1.4 MB，而 Field Archive 收錄的完整發布檔約 3.55 MB。兩者並非同一統計口徑。\[[Saltline Game \| Free Browser FPS by Claude Fable 5.2](https://saltline.games/?utm_source=chatgpt.com); [GitHub - TholeG/saltline-field-archive: Procedural 3D geometry, mathematical formulas and synthesized sound from Saltline / Claude Fable 5.2. Trilingual Three.js and Web Audio catalog with WAV export.](https://github.com/TholeG/saltline-field-archive?utm_source=chatgpt.com)\]

**應比較品質、技術能力及總工程成本，而不是強制複製原作的封裝形式。**

## 12.3 驗收 B：Windforge Expedition 美術重製

這是不能省略的第二個驗收。

原有 Windforge 已具有完整遊戲循環、存檔、資源、升級、敵人、Boss 及雙 Art Profile。

應保留這些已完成的工程成果，集中重構：

| 項目 | 重構方向 |
|--------|--------|
| 機械工坊 | 高辨識度程序化幾何家族 |
| 玩家角色 | 具有明確造型及動作特徵 |
| 敵人及 Boss | 原創輪廓、材質及動畫 |
| 沙漠環境 | 地形、岩石、建築及場景構成 |
| Painted Frontier | 真正的 Painterly／NPR 配方 |
| Inked Myth | 獨立的墨繪風格配方 |
| 光照 | 空間層次、焦點及氛圍 |
| UI | 專業風格、清楚層級 |
| VFX | 與世界觀一致的動態效果 |

這一階段能證明 PGF 並不是只為寫實工業 FPS 特製，而能服務 CNPGP 原本的風格化遊戲需求。

## 12.4 驗收 C：未見原創遊戲

第三個驗收應在 PGF 配方及能力基線凍結後，才提供新的遊戲原意。

建議採用小型 3D 或 2.5D 自動戰鬥策略遊戲，使用與工業港區不同的視角、場景及美術需求。

這也能為主人先前提出的 DuneCrawl 式視覺、AI 自動作戰、肉鴿策略選擇 RTS 構想建立後續技術基礎。

但本輪不應直接擴張為完整大型 AI RTS，避免遊戲規模掩蓋程序化圖形能力的鑑定。

---

# 十三、Saltline 複刻的正式驗收方式

應建立五種互補證據。

| Oracle | 實際驗收 |
|--------|--------|
| Technical Oracle | Mesh、Shader、Rig、效能、來源 |
| Semantic Oracle | 無名稱提示的物件辨識 |
| Visual Oracle | 真實畫面的美術品質 |
| Comparative Oracle | 與固定 Saltline 技術參考比較 |
| Gameplay Oracle | 實際可玩及完整互動循環 |

## 13.1 比較的不是像素，而是圖形品質

不應使用 SSIM 或單純圖片相似度判定是否達成 Saltline 等級。

原創遊戲的攝影機、場景構成、物件及材質不需要完全相同。

應比較下列品質維度：

| 維度 | 建議權重 |
|--------|--------|
| 物件語義及辨識 | 15% |
| 幾何結構及細節 | 15% |
| 材質及表面品質 | 15% |
| 光照及陰影 | 15% |
| 場景構成及空間層次 | 15% |
| 風格一致性 | 10% |
| 動態視覺及 VFX | 10% |
| 遊戲畫面可讀性 | 5% |

以上為 Saltline 專項對標的候選子評分，不取代原有 PDQS 權重。

## 13.2 保留原有 PDQS 硬門檻

整體 PDQS

# ≥85

各領域最低

# ≥75

關鍵領域最低

# ≥80

保留現有全部 Hard Gates，不因程序化圖形重構而降低要求。

但必須修正評分的真實語義，尤其是 HG08、Q02、Q06、Q07、Q08 及 Q12 相關驗收。

## 13.3 建立三種不同的視覺基線

| 基線 | 定義 |
|--------|--------|
| Reference Art | Saltline 等合法觀察的外部參考 |
| Target Art | 用戶核准的原創目標 |
| Golden Art | 已通過實際驗收的 Runtime 畫面 |

Golden Art 不得在尚未通過美術審核前自動建立為品質標準。

這可以直接避免現行 CNPGP 將自身品質不足的畫面鎖成 Golden，再用 Golden 存在證明美術品質的循環論證。

---

# 十四、真正的雙 LOOP 強化方案

## 14.1 LOOP A：完成遊戲生產

```text
原創遊戲意圖
    ↓
核准美術目標
    ↓
CKRS／SBB 搜尋成熟圖形技術
    ↓
重用既有程序化配方
    ↓
Flash 施工及參數延伸
    ↓
真實 Runtime 畫面
    ↓
AVD 獨立審核
    ↓
具體缺陷修補
    ↓
AD-VQA／PDQS／Assure
    ↓
遊戲交付
```

## 14.2 LOOP B：提升泛用程序化生產能力

LOOP B 不應只累積 Prompt 或告訴模型「下次畫得更漂亮」。

應累積真正可執行的圖形能力。

| 發現的缺陷 | LOOP B 的正確產物 |
|--------|--------|
| 機械物件缺乏細節 | 可重用機械配方 |
| Mesh 接縫反覆出錯 | 幾何函數修補及回歸 |
| 材質總是過於平坦 | 成熟 PBR 材質圖 |
| 場景缺乏空間層次 | 場景構成配方及驗收 |
| 動畫關節不自然 | Rig／IK／Animation 修補 |
| Shader 跨引擎不相容 | 已驗證的引擎適配 |
| 美術 Oracle 錯誤 PASS | 真實語義 Oracle 修補 |

每次能力演化都應透過現有 AES EDL、RCC、Assure、LKG 及 CNPGP B0-B6 分類管理。

真正的成功標準是下一款遊戲可以直接消費這些能力，而不必重新進行同樣的研究與施工。

---

# 十五、完整工程施工工作包

建議下一個 AMBP Revision 採用以下 20 個候選工作包。

版本號暫不指定，待 Owner 正式核准後由現有版本治理決定。

| WP | 工程內容 | 依賴 |
|--------|--------|--------|
| WP00 | OIRP 原意及決策更新 | - |
| WP01 | AES v0.10.0 全棧整合 | WP00 |
| WP02 | Saltline 版本、來源、授權鎖定 | WP00 |
| WP03 | Saltline 技術逆向及函數分類 | WP02 |
| WP04 | GPCR／AAF-CN 能力差異分析 | WP00 |
| WP05 | SBB／TRC 圖形工具資格化 | WP01、03、04 |
| WP06 | 修補 AD-VQA／HG08 Oracle | WP00 |
| WP07 | 程序化幾何基礎 | WP05 |
| WP08 | 程序化材質基礎 | WP05 |
| WP09 | 程序化環境及場景 | WP07、08 |
| WP10 | 光照、渲染及後處理 | WP05 |
| WP11 | 動畫、VFX 及最佳化 | WP07、08 |
| WP12 | Flash AVD-Design／Review | WP01、06 |
| WP13 | 原創 Saltline 技術對標場景 | WP09、10、11、12 |
| WP14 | Saltline 級可玩 Vertical Slice | WP13 |
| WP15 | NPR／Painterly 配方 | WP07、08、10、12 |
| WP16 | Windforge 美術重製 | WP14、15 |
| WP17 | 真實 LOOP B 能力演化 | WP14、16 |
| WP18 | 凍結後未見原創遊戲 | WP17 |
| WP19 | 全棧回歸、封裝及交付 | WP18 |

這是候選工程 DAG，不代表所有工作包都需要獨立 Agent。

正式施工應由 PA-ASES Compiler 依既有 AMBP Schema 編譯，而非手動維護另一份與 AMBP 不一致的工作包資料庫。

---

# 十六、施工里程碑及階段驗收

最重要的施工管理原則是：**M2 必須盡早產生真正具備專業美術表現的場景。**

不應先花大量時間建立完整 Registry、所有 60 項能力、全部工具 Adapter、全部 AVD 工作流程，再到最後才首次看到真實畫面。

應以小型場景作為工程探針，及早驗證程序化圖形技術方向，再逐步擴充。

---

# 十七、模型及成本控制的最佳化方案

本輪統一使用 DeepSeek Flash 後，成本最佳化的重點應由模型選擇轉移至能力重用及調用次數。

| 方法 | 成本效益 |
|--------|--------|
| 重用已驗收配方 | 避免重新生成大量程式碼 |
| 引擎原生函數 | 減少底層算法施工 |
| Material Maker 材質圖 | 避免反覆手寫 Shader |
| Geometry Nodes | 減少複雜 Mesh 施工 |
| 家族級審核 | 減少重複圖片推理 |
| 固定美術基線 | 減少方向漂移 |
| 結構化 Finding | 減少冗長上下文交接 |
| 確定性測試優先 | 減少不必要 LLM 調用 |
| AES RoundGuard | 避免無效修補迴圈 |
| AIKD 經驗重用 | 降低下一款遊戲研究成本 |

不建議設定固定的 AVD 調用比例，也不建議以 Token 消耗最低作為單一成功指標。

應衡量：

$$
\text{單位合格能力成本}
=
\frac{\text{研究＋施工＋渲染＋驗收＋修補成本}}
{\text{成功驗收的可重用圖形能力}}
$$

真正理想的情況是，首次建立一個高品質程序化資產家族時投入較多成本，後續遊戲大量消費該家族時只需少量參數修改及必要審核。

這比單純追求更便宜的模型更具長期工程價值。

---

# 十八、應修改的現有 Repo 工程位置

以下是基於本輪已讀取的 Repo 結構提出的候選施工範圍。

| 現有位置 | 重構內容 |
|--------|--------|
| `AMBP/` | 更新需求、決策、工作包、驗收 |
| `stack/capability-registry.json` | 擴充 PGF 能力映射 |
| `stack/provider-registry.json` | 更新成熟圖形 Provider |
| `stack/toolchain.lock.json` | 真實工具及版本鎖定 |
| `contracts/domain/` | 最小化擴充配方及驗收契約 |
| `generators/blender/` | 深度使用 Geometry Nodes 等原生能力 |
| `generators/recipes/` | 可重用程序化圖形配方 |
| `profiles/production/` | 生成時機、工具鏈及風格 Profile |
| `profiles/games/` | 各遊戲圖形能力需求 |
| `games/windforge-expedition/` | 美術重製 |
| `games/` | 新增原創 Saltline 技術對標作品 |
| `scripts/qa_execution_runner.py` | 修補視覺 Oracle |
| `tests/` | 技術、語義及負向回歸 |
| `evidence/` | 真實畫面、調用、驗收及成本證據 |
| `verification/` | 新版驗收及跨遊戲泛化 |
| `src/cnpgp/` | 僅必要的泛用領域能力增量 |

應優先修改現有檔案及契約，只有現有結構確實缺乏承載能力時，才新增必要的實作模組。

---

# 十九、原始專案設計原意的完整繼承方向

本輪對掛載的十份 Markdown 文件進行了來源盤點及相關術語檢索。

| 原始文件 | 本輪繼承重點 |
|--------|--------|
| CNPGP\_討論 | Saltline 式全代碼 JIT 原意 |
| CNPGP\_藍圖 | CN-0～CN-5、AAF、生成時機 |
| CNPGP\_升級\_討論 | AD-VQA、Observatory、雙 Art Profile |
| CNPGP × AES 全域升級藍圖 | 八 Skills、100 項生命週期、PDQS |
| CNPGP 藍圖外部工具整合\_討論 | GPCR、成熟外部能力重用 |
| AES × CNPGP E2E 雙 LOOP 討論 | 真實生產、雙 LOOP |
| AES × CNPGP 完整工程執行方案 | E2E、Dogfood、驗收及回歸 |
| AES 全域藍圖 | 薄控制面及全棧工程治理 |
| AES-PA-ASES 升級藍圖 | OIRP、AMBP、SBB、FDE |
| AES-CKRS 升級藍圖 | 研究、證據、知識重用及 RCA |

其中幾項重要原始定位已重新確認：

《CNPGP\_討論》L863-867 明確要求以 Saltline 式全代碼 JIT 遊戲技術為主要技術選型，並搜尋外界已有工具及方法論。

《CNPGP\_藍圖》L77 保留 CN-2～CN-5 優先及混合生成，不要求每幀重建全部資產。

《CNPGP\_升級\_討論》L2993-2999 已提出 AD-VQA 應整合 Experience、Observatory、Multi-Oracle 及 Evolution，而不是獨立的簡單 AI 評分器。

《AES-PA-ASES\_升級藍圖》L260 明確保留 Search-Before-Build、Reuse-First、Capability-Before-Brand、Build-Minimum、Reuse-with-Exit 五項原則。

因此本輪 PGF × AVD 方案與上述原意具有直接的繼承關係。

但 CN-0／CN-1 的既有外部資產授權政策仍然有效。本輪不擅自放寬，不因重用外部成熟技術而取消原有權利審查。

---

# 二十、工程風險及避免再次走偏的設計

| 風險 | 對應處理 |
|--------|--------|
| 重新製作圖形引擎 | SBB 強制優先原生及成熟外部能力 |
| 只建立大量能力名稱 | 必須具備實際可執行配方及畫面 |
| 再次產生低品質幾何 | 語義辨識、代表性資產驗收 |
| AVD 只輸出主觀評論 | 結構化缺陷及技術修補定位 |
| 同模型共同盲點 | 獨立上下文、Owner 基線、確定性檢查 |
| Saltline 複刻過度擬合 | Windforge 及未見原創遊戲 |
| 過度依賴 Web Runtime | Godot 跨引擎能力驗收 |
| 工具鏈無限膨脹 | JIT／TRC／DEFER |
| 模型反覆無效修補 | RoundGuard、RCA、策略切換 |
| 視覺品質與效能衝突 | 實際硬體、畫質 Profile、LOD |
| 外部程式碼授權不明 | License Gate、原創重建 |
| Golden 循環論證 | Reference／Target／Golden 分離 |
| 為完成工作包降低品質 | 保留原始 PDQS 及 HG |

---

# 二十一、研究完成度與證據限制

本輪實際完成了 CKRS 三項相關 Skills 的讀取與使用、近期公開網路搜尋、CNPGP／AES Repo 相關原始檔案重新讀取，以及十份掛載文件的相關內容檢索。

但必須依 CKRS 的 Fail-Closed 規範誠實標記研究狀態。

(LIMITED)

| 研究義務 | 實際狀態 |
|--------|--------|
| CKRS Research | 已讀取並應用 |
| CKRS Technical Investigation | 已讀取並應用 |
| CKRS Knowledge Search | 已讀取並應用 |
| 2026-11-01 以後網路研究 | 已執行 |
| GitHub／arXiv／論壇／技術文章 | 已取得相關資料 |
| 近期影片及教學 | 部分取得；未建立完整近期影片證據 |
| CNPGP v0.2.2 相關程式碼 | 已直接讀取 |
| AES v0.10.0 相關架構 | 已直接讀取 |
| 十份 Markdown 來源盤點 | 已完成 |
| 全部附件逐行深度審查 | 未完成 |
| Saltline 完整原始碼逐函數分析 | 未完成 |
| 外部工具近兩個月 Stars／PR／Issue 增量 | 未完整取得 |
| CKRS CLI | 未找到可執行入口 |
| CKRS JIT／Evidence Verify／Report Audit | 未執行 |
| 新工具實際安裝及資格化 | 未執行 |
| Saltline／CNPGP GPU 對照實驗 | 未執行 |
| DeepSeek Flash 美術能力實測 | 未執行 |
| Repo 正式修改 | 未執行 |

因此，本輪可以對架構方向、現有 Oracle 缺陷、技術重用策略及驗收設計作出明確工程裁決，但不能宣稱已完成全部外部技術資格化，也不能將候選方案描述為已實作完成。

本輪自行提出的 60 項 PGF 能力分類、20 個工作包、三層驗收作品、專項評分權重及新增能力映射，均屬候選工程決策，尚未成為 Owner 正式核准的 AMBP。

---

# 二十二、最終綜合鑑定

| 鑑定問題 | 最終裁決 |
|--------|--------|
| CNPGP 原有程序化技術方向是否錯誤？ | 技術選型大致正確，但實作深度嚴重不足 |
| 是否需要重構程序化圖形生產能力？ | **必須，P0** |
| 是否需要保留美術監督？ | **必須，JIT 獨立能力** |
| 是否需要 MiMo-Pro？ | 不作必要依賴 |
| 是否採用 DeepSeek Flash 統一施工及監督？ | 採納 |
| 是否需要自製完整圖形技術棧？ | 不需要 |
| 是否應深度重用 Blender 原生能力？ | 必須 |
| 是否應優先導入成熟程序化材質能力？ | 必須 |
| 是否需要新增 Agent Framework？ | 不需要 |
| 是否需要重寫 AES？ | 不需要 |
| 是否需要整合 AES 最新發布？ | P0 |
| 是否應複刻 Saltline 技術？ | **應納入核心驗收** |
| 是否只用 Saltline 驗收？ | 不應 |
| 是否需要修補 Windforge？ | 必須 |
| 是否需要未見遊戲驗收？ | 必須 |

## 最終推薦架構

## CNPGP 新版核心生產模式

---

**PGF - 程序化圖形技術基礎**

成熟算法、函數庫、材質、幾何及可重用配方

---

**AVD - 獨立美術監督**

DeepSeek V4.1 Flash，按需技術美術及真實畫面審核

---

**AES × CKRS × PA-ASES**

研究、選型、重用、施工、驗收、回歸及交付

---

**雙 LOOP**

完成當前遊戲，持續累積下一款遊戲的生產能力

---

**三層真實驗收**

Saltline 技術對標＋Windforge 美術重製＋未見原創遊戲

**本輪最重要的設計修正，是讓 CNPGP 從「具備生成遊戲資產的 AI 工程流程」，真正升級為「掌握成熟程序化圖形技術、能直接以程式碼產生專業遊戲畫面，並持續累積可重用生產能力的 AI 遊戲引擎」。**

Saltline 應成為本輪重構的重要技術標竿，但 CNPGP 的最終價值不是成功複刻一款 Saltline，而是掌握其背後的程序化圖形生產方法，進而用低成本模型、成熟外部技術及 AES 全棧閉環，自主完成不同題材、不同視角、不同美術風格的原創遊戲。



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)