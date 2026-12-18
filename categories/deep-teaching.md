# 豆包講課分類：深入教學與實作

跟住做得到嘅長教學、直播實作同 FAQ 入門。

呢個分類有 4 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## Muse FAQ：台灣用戶最常問的問題，一次講清楚

- 編號: #23
- 日期: 2026-12-05
- 時長: 27:15
- 分類: 平台與工具、深入教學與實作
- Labels: AI Agent, Muse, Muse Charm, FAQ, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/23.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/23.md
- MP3: https://aka.doubaocdn.com/s/1KBU7AHH1M

作者將 Threads 上面台灣朋友最常問嘅 Muse 問題整理成一篇會持續更新嘅入口頁：Muse 係咩、同 Meta AI 咩分別、點樣結合 WhatsApp 同 IG、三種瀏覽器同自建 Mac mini 玩法、Security by Design 三層信任（Privacy／Discretion／Control，附 Alexandr Wang 訪談字幕），仲有台灣開放進度同 Muse Charm 專題。最實用嘅 takeaway 有三個：一是 Muse 嘅價值唔在模型能力而在分寸——真憑證唔入 agent 手、要問你先問、全程有紀錄；二是 Charm 有三條上網路徑（5G、Wi-Fi、藍牙），所以就算 5G 免費期滿或者離開美國都唔會變磚；三是作者自己實測只用藍牙經手機上網一樣連得上。文中亦老實標明幾個未經證實嘅推測（eSIM、改地區啟用嘅風險）。

## 由 micromanage 一個 agent 到瞓覺都 merge：Lauren Tan（poteto）嘅 trust ladder、verification skill 同 full autopilot 深入教學

- 編號: #15
- 日期: 2026-12-16
- 時長: 21:07
- 分類: 信任、驗證與權限、方法論與工作流、深入教學與實作、人物與案例
- Labels: pstack, Lauren Tan, 深入教學, trust ladder, AI agent workflow, verification, 軟件工程
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/15.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/15.md
- MP3: https://aka.doubaocdn.com/s/GVKVFnRqUx

Matt Pocock 訪問 pstack 作者 Lauren Tan 約六十五分鐘，核心唔係開多啲 agent，而係先起好一個俾 agent 自己睇到結果、自己修正嘅環境，先有資格逐步放手。文章把佢嘅歷程歸納成六級 trust ladder：先做 verification 俾 agent 手同眼、再用 lint 同 type 令壞做法好難發生、再把機械步驟抽成 CLI、然後接 outer loop 同 coordinator，最後才敢 full autopilot；每一級都講明升級條件。最實用嘅 takeaway 係兩句：loop 嘅本質係 verification 唔係自動重試，同埋 review 由逐個把關變每日抽樣、見到重複壞 pattern 就修廚房而唔係鬧 agent——而不可逆嘅 one-way door 永遠要留人手批准。

## Google Antigravity 90 分鐘完整教學：由 Rules、Agent Manager 到 MCP 同 Skills 嘅深入跟做教材

- 編號: #8
- 日期: 2026-12-16
- 時長: 28:52
- 分類: 方法論與工作流、平台與工具、深入教學與實作
- Labels: Antigravity, 深入教學, agent workflow, Google Antigravity, AI Agent, MCP, AI 編程
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/8.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/8.md
- MP3: https://aka.doubaocdn.com/s/7PoBAsUUbW

一條 88 分鐘影片其實係五個 project（Snake Game、MCP 天氣工具、航班追蹤、投資分析、跑酷遊戲）加埋同一套工作方法：定目標、寫 Rules 同 Knowledge、喺 Agent Manager 派工、用 Artifacts 驗收、再靠 MCP／Browser／Skills 擴充能力。文章最值錢係佢老實標記邊段係講者真示範、邊段只係概念講解——MCP 示範冇接通 agent、Skills 章其實只用一條 Rule、Pricing 章冇實際價錢、Project 5 係喺 Google AI Studio 做而非桌面版。Takeaway：學佢嘅次序同驗收習慣（睇 plan 先 proceed、用 artifact 對證據、一次改一樣），唔好照抄模型名、quota 同介面位置。

## Lauren Tan 用 GrokBot 起 pop-up 店：34 分鐘直播實作，同標題講嘅「24/7 Agent Graph」唔同

- 編號: #7
- 日期: 2026-12-16
- 時長: 9:28
- 分類: 平台與工具、深入教學與實作、人物與案例
- Labels: Lauren Tan, AI agent, GrokBot, 直播實作
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/7.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/7.md
- MP3: https://aka.doubaocdn.com/s/UuhC2VUdNk

條片掛住「Ultimate 5-Step Guide」招牌，實際係一段 34 分鐘直播工作坊嘅截斷片段：幾個人用 GrokBot 邊傾邊試起一間 pop-up 店，傾 merch、門票同場地，冇五步曲、冇 agent graph 架構圖。真正有料嘅係「bot 當員工」嘅分工示範——growth engineer、founding engineer、creative director、chief of staff 各一個 bot，臨時任務另開一個，prototyper bot 更直接控制瀏覽器入繪圖工具畫低保真 mock-up。Takeaway：bot 可以照人類組織圖切角色；判斷 scope 太大嘅訊號係輸出開始唔連貫，就要收窄範圍或清 context。
