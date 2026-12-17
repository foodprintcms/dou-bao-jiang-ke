# 豆包講課 Label：AI Agent

呢個 Label 有 13 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## 唔好再叫 Claude 摘要一封信：工程主管 Felix Rieseberg 講點樣交出真正目標

- 編號: #21
- 日期: 2026-12-16
- 時長: 9:11
- 分類: 方法論與工作流、平台與工具、人物與案例
- Labels: Claude, AI 工作流程, Prompt 技巧, AI Agent
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/21.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/21.md
- MP3: https://aka.doubaocdn.com/s/8p3WxbHghI

Anthropic 負責 Claude.ai、Cowork 同 Claude Code Desktop 工程嘅 Felix Rieseberg 喺訪談度診斷：好多人用緊最強嘅模型，做緊嘅卻係二零二四年嗰種細任務。佢提出三招——唔做 AI 嘅輸送帶（俾 AI 直接接觸成批原始資料）、用對抗式審查開幾條新線程去「證明份成品係錯」再加裁判篩選、同埋將角色扮演 prompt 換成真係用專家嘅工具。最實用嘅 takeaway 係佢嗰個自我檢查問題：你份工入面，邊度你只係一條輸送帶？仲有一句好中：將目標一直推到撞天花板為止，撞到唔算失敗，係證明你企喺最前線。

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

## 當 Muse 幫你主動做事時，攔截器（Gate）是如何運作的？

- 編號: #2
- 日期: 2026-12-14
- 時長: 12:15
- 分類: 信任、驗證與權限、平台與工具
- Labels: AI Agent, Muse, 安全設計, OpenAB
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/2.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/2.md
- MP3: https://aka.doubaocdn.com/s/zTVyYrE4Bb

拆開 Muse 主動做事時嘅兩道閘門——taint 守「由外而內」嘅意圖、steering 守「由內而外」，而兩者之間嗰條縫就係 Authorization Creep（授權蠕變）。作者示範點樣將閘門搬出模型、做入 connector（OpenAB auth-proxy 嘅 pass-through gate），代價係 approval fatigue。Takeaway：寫喺 prompt 嘅叫政策，放喺通道上嘅才叫機制。

## 如何讓 Muse 結合 sbcli 實現 24×7 long polling：秒級獲取更新

- 編號: #9
- 日期: 2026-12-11
- 時長: 14:02
- 分類: 平台與工具
- Labels: AI Agent, Muse, openab-sb, long polling
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/9.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/9.md
- MP3: https://aka.doubaocdn.com/s/mSNeRgPN0R

把「聽到訊息」同「送進 main session」拆成兩段，中間隔一個落磁碟嘅 JSONL inbox：sbcli poll 用 long-poll 常駐守住 openab-sb 的 Room（store-and-forward，訊息不會掉），Muse 的 hook 每 60 秒用持久 cursor 切出新訊息，再叫 wake 把全文打包成 handoff 投進 main chat。最值錢係 2026-12-09 那場事故：症狀係「一切正常但每分鐘重送同一批舊訊息」，根因只是 cursor 寫回時寫了讀進來的舊值而不是 inbox 最新 id。Takeaway：延遲大宗不在收訊（long-poll 已秒級），在 60 秒週期；而監聽系統最怕不是斷掉，是靜默失真——水位線寫回必須跟投遞結果綁住驗證。訊息只當資料，不可逆動作永遠留給人。

## 共用路徑撞 429，我用 Custom Connector 造了自己的 Threads 發佈工具

- 編號: #4
- 日期: 2026-12-11
- 時長: 14:49
- 分類: 平台與工具
- Labels: AI Agent, Muse, Threads API, Custom Connector
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/4.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/4.md
- MP3: https://aka.doubaocdn.com/s/0GH5senMm5

內建 Threads 發佈路徑嘅每日寫入額度太細，一日十來次就觸頂，一支短片卡幾個鐘只能排隊重試。作者查證後改用 Meta 官方 Threads API 自建 app：滾動 24 小時 250 篇、有 quota 端點可查；憑證由本人親手貼入 Secure Vault，助理全程只經手 surrogate、API host 鎖死 graph.threads.net。CLI 只有 profile／quota／publish-post 三個命令，堅持先讀後寫，媒體走 container 兩段式、等到 FINISHED 才 publish，片要先放上託管站拿公開 URL。Takeaway：共用路徑嘅額度係別人嘅，撞牆嘅時間都係；把出口握回自己手裡，發佈才配得上叫生產線。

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

## PRism Review：把 PR 折射成維度再分給對的 Agent——稜鏡審查

- 編號: #10
- 日期: 2026-12-10
- 時長: 12:56
- 分類: 方法論與工作流、平台與工具
- Labels: AI Agent, PR Review, PRism Review, OpenAB
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/10.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/10.md
- MP3: https://aka.doubaocdn.com/s/sqslslkTt7

用 AI review PR 已經係日常，真正嘅問題係點組隊。文章攤開四種 pattern：單一最強模型（能力上限最高但每支 PR 都燒最貴 token、盲點等於全盲）、多 agent 全部 overall（發現高度重疊、每個都睇得淺、邊角一齊漏）、固定視角分工（解決重疊但唔睇 PR 特性，派錯視角就落空），到 PRism Review——orchestrator 先讀懂 PR、動態產生視角、按成員模型同實績派工、再彙整裁決。最值是第七節嘅真實對照：同一組四位 reviewer、同樣兩支 PR，導入前 B2 兩支都缺席、B4 把有 blocking 問題嘅 PR 判 LGTM、發現幾乎全集中在 B5 與 B11 身上；導入後 B2 一分鐘交卷逐項對照上一輪驗證，三人各自獨立抓到一個「測試仲在跑但 reject 斷言已被拔牙」嘅隱形 regression，仲有人第一次寫出連 mutation check 都定義好嘅 evidence request。Takeaway：成本失控通常因為冇分工，覆蓋不足通常因為視角唔對症——將「理解、派工、彙整、檢討」做成迴圈，兩邊可以同時成立。

## 當聰明不再稀缺：Scott Wu 談 Devin、資本護城河與總經理制

- 編號: #12
- 日期: 2026-12-08
- 時長: 16:23
- 分類: 平台與工具、人物與案例、產業生態與趨勢
- Labels: AI Agent, Devin, Cognition, 產業觀察
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/12.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/12.md
- MP3: https://aka.doubaocdn.com/s/RI9e2UsKY0

Cognition 創辦人 Scott Wu 拆兩件事。第一，AI 改造軟件嘅主戰場唔係矽谷而係慢機構——花旗四萬五千名工程師只導入三成、每家 Fortune 500 都有上萬名工程師，佢用「監理站辦事順暢、查病歷輕而易舉、登入網銀係好體驗」做『做完』嘅標準。第二係資本論：公司＝資本＋勞動，當人人都有智商三百嘅天才，勞動變成可以用資本買到，差異就收斂到品牌、通路同資金，所以 AI 公司只有死掉、被收購、或長成 hyperscale 三種結局，中間地帶最唔穩定。最實用係組織那一層：GM 制把整條產品線交俾一個人（500–600 人裡面 140 幾人創辦過公司），因為「聽指令把活幹好」Devin 已經做得夠好，人只剩判斷同承擔。Takeaway：短期照樣要打贏別人，長期護城河押存量——窗口期之內用執行換資本。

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
