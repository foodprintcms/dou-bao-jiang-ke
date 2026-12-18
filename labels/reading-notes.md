# 豆包講課 Label：閱讀筆記

呢個 Label 有 6 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## Hermes Desktop 全面改版，下一步面臨大廠夾殺：Hermes 將何去何從

- 編號: #25
- 日期: 2026-12-03
- 時長: 17:07
- 分類: 平台與工具、產業生態與趨勢
- Labels: AI Agent, Hermes, Managed Agents, 開源, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/25.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/25.md
- MP3: https://aka.doubaocdn.com/s/qyb5XUCpfj

作者拆解 Hermes Desktop 今次入 main 分支嘅全面改版，指出八點改動全部係「控制面」——統一側邊欄、每個 agent 專屬頁、對話自帶 workspace、routines 入 app 管理、Bot Screen 可接管——重點係工作台已經由「同一個 agent 聊天」變成「同時管理一隊 agent」。跟住把鏡頭拉低一層，講真正戰場：Managed Agents 成預設值、企業要嘅身分／憑證／審計正被 AWS AgentCore 等 hyperscaler 收編成 infra，令 agent 層被模型與 infra 兩頭擠壓。最實用 takeaway：Hermes 用「自架核心 × Nous Portal 託管、共用同一個 Desktop／Webapp」雙軌回應，並以資料主權做最硬一張牌，但託管軌的代價是模型與帳務綁定；文章亦老實列出五個挑戰（身分憑證無對應物、合規、免維運變預設、價值離開 agent 層、分發不對等）同三條活路（中立層、主權市場、被收購或成生態零件）。

## 信任比能力更重要：Alexandr Wang 談 Muse 的三層信任問題

- 編號: #24
- 日期: 2026-12-04
- 時長: 10:18
- 分類: 信任、驗證與權限、平台與工具、人物與案例、產業生態與趨勢
- Labels: AI Agent, Muse, AI 安全, AWS, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/24.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/24.md
- MP3: https://aka.doubaocdn.com/s/h5Pqhhy20q

作者逐段整理 Cleo Abram 訪問 Meta AI 主管 Alexandr Wang 嘅 68 分鐘原片，把「一個會讀你資料、連外部服務、仲會花錢嘅 agent，憑咩信得過」拆成三層：Privacy（Secure VM、Sentinel、surrogate，憑證唔入模型手）、Discretion（冇寫喺指令入面嘅分寸，靠核准而唔係只靠訓練）、Control（scalable oversight，用 AI 盯 AI）。最大 takeaway 係一句：三層入面冇一層係「模型本身」，全部係模型外面嘅架構——訓練負責教分寸，架構負責喺分寸被突破之前攔落嚟。文章仲逐層對照 AWS 喺 re:Invent 2026 出嘅 Credential Broker、Greenlight、Continuum，指出兩邊答案形狀驚人一致，並老實標明 Confidential VM 未落地前，Privacy 有一半仍係「相信政策」而唔係「架構保證」。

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

## Muse 如何在背景工作：排程、監看與事件鉤子

- 編號: #14
- 日期: 2026-12-06
- 時長: 13:16
- 分類: 平台與工具
- Labels: AI Agent, Muse, 排程, Hook, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/14.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/14.md
- MP3: https://aka.doubaocdn.com/s/huKgUIdyHs

Muse 關掉 app 之後仲可以早上寄簡報、盯住狀態變化，底層只有三種機制輪班：Cron 按時間叫醒完整 agent、Hook 用便宜腳本先睇有事才 wake、systemd 常駐服務給唔可以斷的程式。文章最值錢係一句選型標準——先問「邊個負責睇」：時間到就該做而且需要判斷就用 Cron，判斷條件便宜到腳本都決定得到就用 Hook，程式離開就漏接東西才養 systemd。第二個 takeaway 係組合技：hook 單輪上限 600 秒，正好可以把 30 秒 long-poll 藏進偵測腳本，事件一到數秒內 wake，即時性買在腳本層而唔係 agent 層。而文件老實承認三者本質都係 poll、會漏會遲、冇 push webhook 入口，所以驗證要分三層查：設定存在、真係跑過、結果真係回到對話。

## 入場券不是領取權：oab-client 的兩段式秘密交付

- 編號: #13
- 日期: 2026-12-15
- 時長: 5:59
- 分類: 信任、驗證與權限、平台與工具
- Labels: OpenAB, 安全設計, oab-client, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/13.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/13.md
- MP3: https://aka.doubaocdn.com/s/7NZAV9ke5T

oab-client 要上線就要一把 Discord bot token，但 token 一落盤就隨時被 log、備份或者誤操作帶走，所以佢哋做咗「秘密販賣機」：token 只住喺 Cloudflare 秘密儲存，每個部署用一把只可以換 token 嘅專屬 client key 現領現用，v0.2.0 已經上線。文章老實承認呢個只係第一段——client key 本質仍然係「拿到就開得」嘅鑰匙，所以第二段把領取改成申請制：販賣機先建 pending 申請，經 Cloudflare Access 驗身、owner 按核准之後 token 才釋放恰好一次，nonce 即場作廢，外洩嘅後果由「隨意領」降級成「按門鈴」。Takeaway：預設唔放行、放行要加一道人身分嘅門——入站 trusted-sender 同出站秘密發放，其實係同一個原則。
