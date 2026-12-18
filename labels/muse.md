# 豆包講課 Label：Muse

呢個 Label 有 11 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 不要混了，趕快回：讓 Muse 當 ACP 的 outer layer 巡邏員

- 編號: #36
- 日期: 2026-11-19
- 時長: 12:02
- 分類: 方法論與工作流、平台與工具
- Labels: OpenAB, ACP, Outer Layer, Muse
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/36.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/36.md
- MP3: https://aka.doubaocdn.com/s/F5p64pFD4b

OpenAB 嘅 ACP group review 有個好安靜嘅故障模式：lead bot B0 收唔齊 reviewer 報告就一直等，verdict 永遠發唔出，而 thread 外觀同「仲審緊」一模一樣，冇人會發現。作者稽核最近二十四小時四十三條 thread，有三十一條 B0 從未發 verdict；解法唔係喺 B0 加 timeout 或 steering，而係喺體制外放一個 Muse 巡邏員，每十分鐘掃一次，B0 超過三十分鐘冇 verdict 就 mention 戳醒。實測十五條 pending 全部有回應、多條直接補發 verdict，但亦有七條回 Service Busy，證明巡邏解決「冇人發現」而唔係「冇容量」；後續再加去重（同一 PR 只留最新 thread）同驗證（PR 仲 open、真係召開過、靜置逾十五分鐘）兩個動作。

## 先按核准，才准送出：OpenAB 為 Muse 新增 gated passthrough mode

- 編號: #34
- 日期: 2026-11-22
- 時長: 13:34
- 分類: 信任、驗證與權限、平台與工具
- Labels: OpenAB, auth-proxy, Muse, Gated Passthrough, 核准閘門
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/34.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/34.md
- MP3: https://aka.doubaocdn.com/s/WM99hV9mvj

Muse 平台自己嘅敏感動作有原生核准 gate，但 custom connector 嘅流量唔在呢道 gate 範圍之內——connector 一授權，佢發嘅 API call 就當正常流量直接執行，即係 agent 經 connector 寫嘢出去，路徑上冇任何系統層檢查點。呢篇就係補呢個洞：auth-proxy 加 gated passthrough，請求先過 gate，寫入類一律 hold，owner 喺 Telegram 㩒 Approve 才轉送，拒絕回 423、逾時回 410、兩者都啟動六十秒 cooldown。兩個實測 takeaway 好值得記：第一，Muse 一個 connector 只可以放一個 secret，同一個請求帶兩份 surrogate 會喺 egress 換證層被 credential_ambiguity 拒，所以要用 option B——用 token 嘅 SHA-256 雜湊認人，gate 由頭到尾唔保管任何憑證；第二，核准管道由網頁登入改為 Telegram 掣之後，轉送時間由經常爆九十秒窗口變成約十二秒，證明瓶頸在人唔在 gate。最值錢反而係佢把限制寫得同功能一樣清楚：gate 約束嘅係 agent 唔係平台、舊直連 connector 一日唔移除都仲有繞路、token identity 只係 pilot、唔宣稱 exactly-once。

## Muse and GrokBot 的 Connector 到底有什麼不同

- 編號: #33
- 日期: 2026-11-23
- 時長: 15:59
- 分類: 平台與工具
- Labels: Muse, Grok Bot, MCP, Connector, 解讀
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/33.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/33.md
- MP3: https://aka.doubaocdn.com/s/ckpCzU8ASR

同一個詞，兩邊係兩件完全唔同形狀嘅嘢。Muse 嘅 custom connector 拆開只有三個部件——平台側一筆註冊紀錄（provider、auth scheme、placement、api_hosts 清單）、一份 CONNECTOR.md、一支跑喺 agent 機上嘅 helper script；冇 server 喺度 listen、冇 tool schema 登記，所以「冇程序就冇檢查點」。用作者嘅公式講：connector ＝ skill（文件＋script）＋ 一筆 vault 託管 ＋ 一條 egress 替換規則；實測到兩份 surrogate 放同一個請求會喺換證層被 403 credential_ambiguity 拒，證明換證層真係會碰流量。Grok 那邊嘅 custom connector 就係一台真 MCP server（Remote HTTPS 或 Command 裝法），Grok 主動 discover tool schema，邊界由被授權帳號權限決定；Muse 邊界只有託管同出口。Takeaway：核准、稽核、逐頻道授權呢啲平台結構上做唔到嘅事，唔會因為文件寫得清楚就成立——要嘛接受邊界，要嘛自己在路徑上補一台 server（OpenAB auth-proxy 嘅 gated passthrough 就係咁做）。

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
