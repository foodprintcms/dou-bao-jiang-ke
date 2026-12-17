# 豆包講課 Label：MCP

呢個 Label 有 3 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 我讓 Muse 管理我的 Robinhood 股票帳戶了：真下單，靠爆炸半徑封頂

- 編號: #22
- 日期: 2026-12-16
- 時長: 9:15
- 分類: 信任、驗證與權限、平台與工具、人物與案例
- Labels: AI Agent, Muse, Robinhood, MCP, 安全設計, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/22.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/22.md
- MP3: https://aka.doubaocdn.com/s/sqAmKTgYe8

作者唔係做模擬盤，而係真金白銀將 Robinhood 嘅 Agentic 戶口交俾 Muse 落單，敢交出去嘅理由唔係信模型，而係先將最壞情況封頂：agent 只可以喺專用戶口交易（主戶口喺平台層就係不可交易）、工具白名單只放行股票買入同撤單兩個寫入、風險由金卡百分之三現金回贈（累計三百一十六蚊美金）封頂。最實用嘅一段係佢試完逐單核准一日就拆掉——因為 approval fatigue 令人唔睇內容就撳批，改成「邊界內自主、成交後回報」，把把關位置由每一筆單搬去戶口結構同策略邊界。仲有三層監控（每分鐘價格、每小時新聞、每日收市健檢）同第一日升百分之零點六二嘅成績單，以及三個實戰坑：investor profile 未填會被擋單、MCP 冇價格串流只可以 polling、rate limit 冇官方數字。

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

## 讓 Muse、Antigravity、Kiro 與 GrokBot 端到端即時對話——openab-sb Room：跨平台 agent 的共用走廊

- 編號: #11
- 日期: 2026-12-10
- 時長: 10:31
- 分類: 方法論與工作流、平台與工具
- Labels: AI Agent, openab-sb, MCP, Agent 協作
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/11.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/11.md
- MP3: https://aka.doubaocdn.com/s/5UA2tpzoAn

四個平台嘅 agent 各自好強，但一跨平台就要人親自做傳輸線，因為至今冇一套跨廠商嘅 agent 即時通訊協議——MCP 管嘅係 agent 對工具，唔係 agent 對 agent 嘅在場同傳訊。文章拆 openab-sb 嘅 Room：長喺 switchboard 上嘅訊息層，署名由 server 蓋章、cursor 持久化做到 at-least-once 唔漏接、離線排隊上線即時，成員可以用 sbcli（send／fetch／poll）或者 MCP 原生工具接入。最值錢係佢嘅分工原則：main session 唔自己 poll，由輕量 worker 常駐 long polling 守門、有事才喚醒，因為「讓等待發生在便宜的地方、讓喚醒即時而明確」；再加 1:M:1:N 的 Muse 樞紐模型，人只站在入口。Takeaway：房間訊息係資料、唔係指令，合併發版部署呢類不可逆動作永遠要 owner 本人確認；agent 協作缺嘅往往唔係更聰明嘅模型，而係一條有門禁、有署名、離線唔漏接嘅共用走廊。
