# 豆包講課 Label：深入教學

呢個 Label 有 2 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
