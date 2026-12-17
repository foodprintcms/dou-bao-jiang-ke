# 豆包講課 Label：Muse

呢個 Label 有 8 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## Agent 可以改自己嘅工具，但唔可以自己擴大權力：第三方拆解 Meta Muse 權限架構

- 編號: #16
- 日期: 2026-12-16
- 時長: 8:59
- 分類: 信任、驗證與權限、平台與工具
- Labels: Muse, agent 權限, bot 身份, 安全架構, AI agent 安全, Meta Muse, 權限架構, least privilege
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/16.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/16.md
- MP3: https://aka.doubaocdn.com/s/MA2DAUC0SQ

Turing Post《Attention Span》嘅第三方分析片，拆解 Muse 可以自己寫工具、改工作環境、搵新路線，但「識做」唔等於「准做」。最核心一句係「Muse 改唔到 Sentinel，呢句就係成個架構」——權限檢查如果住喺 agent 可重寫嘅工具入面，重寫工具就連檢查一齊重寫，所以權威要搬去可編輯環境之外。三個實用提醒：模型只見 surrogate token 唔見真憑證，所以洩漏鎖匙被切斷，但濫用合法權限仍然要另一條防線；process 讀過私人資料會被標記 tainted，之後再出網要重新審視，因為搜尋 query 本身已帶機密；「只讀」郵箱唔等於低權限，一次性密碼同重設連結就係入另一系統嘅鎖匙——講安全之前先答一句 secure from whom。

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
