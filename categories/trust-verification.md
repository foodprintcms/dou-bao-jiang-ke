# 豆包講課分類：信任、驗證與權限

點樣逐步放手俾 agent：權限邊界、verification、evals 同安全架構。

呢個分類有 16 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 規則在 agent 外面：AWS Greenlight 如何用數學證明 agent 不越界

- 編號: #43
- 日期: 2026-12-01
- 時長: 21:03
- 分類: 信任、驗證與權限、產業生態與趨勢
- Labels: AWS, re:Invent, AI Agents, 治理
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/43.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/43.md
- MP3: https://drive.google.com/uc?id=1UkAs5mO0NKuIWchc3NQ4qRp45ypmOT2U&export=download

AWS Greenlight 將 agent 嘅規則先起草、再用 automated reasoning 數學驗證有冇缺口同衝突，最後部署喺 agent 體外嘅 enforcement engine 逐個動作事前檢查，令 agent 改唔到亦繞唔過。文章同時對照作者自己嘅 octobroker 同 auth-proxy，指出數學驗證正係自建 gate 缺咗嗰一格，而證明只保證唔違反寫明嘅規則，規則係咪寫啱仍然要人負責。

## 是誰做的？IAM for Agents 讓每個 agent 有自己的身分

- 編號: #42
- 日期: 2026-12-01
- 時長: 24:00
- 分類: 信任、驗證與權限、平台與工具、產業生態與趨勢
- Labels: AWS, IAM, AI Agents, 身分
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/42.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/42.md
- MP3: https://drive.google.com/uc?id=1xArazQzROrcPXpZQq3kNvQFb9Nx-GQlC&export=download

文章講 IAM for Agents 點樣俾每隻 agent 一個可驗證嘅身分：role 管做到啲乜、身分管係邊個，身分由運算環境 attestation 之後先發，policy 可以點名、CloudTrail 可以記名。Takeaway 係治理拼圖入面身分係地基——先有 who，先講得上管行為同發鑰匙。不過而家仲係 Preview，文件有矛盾、X.509 要另外計費，採用要先 pilot。

## credentials 再也不存本地了：credsd 的密封、縮權限與稽核

- 編號: #40
- 日期: 2026-12-01
- 時長: 12:37
- 分類: 信任、驗證與權限、產業生態與趨勢
- Labels: AWS, re:Invent, AI Agents, 安全
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/40.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/40.md
- MP3: https://drive.google.com/uc?id=1GAzAlsb5OrljC2uhP5rMEMBvDU67eHmI&export=download

文章講 AWS credsd 點樣將憑證由明文檔案搬入硬件 keystore 密封，caller 只借到短效、縮咗權限嘅憑證，而且筆筆有 audit log。Takeaway 係憑證問題由「放喺邊」變成「邊個攞、攞幾多、用幾耐」嘅發放治理。不過鎖屏停運作同無人值守長跑之間嘅張力，Preview 階段仲未解決。

## 控制平面之戰：re:Invent 2026 CEO Keynote 全記錄

- 編號: #39
- 日期: 2026-12-01
- 時長: 20:53
- 分類: 信任、驗證與權限、產業生態與趨勢
- Labels: AWS, re:Invent, AI Agents, 治理
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/39.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/39.md
- MP3: https://drive.google.com/uc?id=1cEmwsHGqqIOp_9cNgziE4ArDQNS22rkw&export=download

文章跟住 Matt Garman 嘅 CEO Keynote 發表次序，拆解 AWS 點樣由晶片成本、模型同 Bedrock 路由，一路疊到資料、身分、安全同 agent 改唔到嘅規則，砌出六層控制平面。Takeaway 係信任唔係靠模型自律，而係靠 agent 體外嘅工程控制，咁先敢俾 agent 做更大嘅任務。

## 當 AWS 也開始做 Credential Broker：agent 不該再碰你的 secret

- 編號: #37
- 日期: 2026-11-30
- 時長: 23:10
- 分類: 信任、驗證與權限、平台與工具、產業生態與趨勢
- Labels: AWS, IAM, Credential Broker, Agent 安全
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/37.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/37.md
- MP3: https://drive.google.com/uc?export=download&id=1uRAOGkQx_SsIri3jA6f1OPuCz7i91O-_

AWS 將「agent 唔應該持有長期憑證」做成 IAM 嘅 Credential Broker：secret 集中保管喺 Broker，workload 只領短效 token，三種 flow 令權限同稽核返到 user 身上。作者同時指出佢仲差 per-call 人類核准、token 仍然交到 workload 手上等四個缺口，判準係 AWS 上嘅標準場景直接用官方，要核准或者連短效 token 都唔經手就要自建 gate。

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

## Lauren Tan 點樣由唔信 agent，走到俾 agent 自動 merge PR：pstack、verification 同硬約束

- 編號: #19
- 日期: 2026-12-16
- 時長: 12:53
- 分類: 信任、驗證與權限、方法論與工作流、平台與工具、人物與案例
- Labels: Lauren Tan, pstack, GrokBot, AI agents, Grok Bot, 軟件工程
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/19.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/19.md
- MP3: https://aka.doubaocdn.com/s/Jen0GKmSYV

約五十六分鐘嘅 workshop，表面賣點係「瞓覺都 ship code」，正片真正講嘅係信任點樣建立：先寫 verification skill 教 agent 真係跑起個 app、攞 trace 驗證，再用 skills 加 evals 管住行為，最後將規矩寫入架構同 CI，先敢放大到 cloud agents 同 auto-merge。最實用嘅兩條次序：一係「本地睇住驗證 → 上 cloud 接 bug report → 自動 merge」，未信得過本地 agent 就唔好一嚟 spawn 幾百個，只會燒 token；二係每次想喺 PR 留言糾正同一類問題，就唔好留言，改成 lint rule、CI failure 或者架構上令佢根本唔可能發生。作者亦老實講自己喺 AI lab 有近乎無限 token、重構用咗六百幾個 PR，普通團隊要自己計 ROI。

## Bot 有自己 login、入 Slack、慢慢賺權限：Grok Bot 團隊講 AI coworker 點入公司

- 編號: #18
- 日期: 2026-12-16
- 時長: 8:45
- 分類: 信任、驗證與權限、平台與工具、人物與案例
- Labels: Lauren Tan, GrokBot, AI coworker, bot 身份, Grok Bot, 權限與信任
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/18.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/18.md
- MP3: https://aka.doubaocdn.com/s/fVRlJPh05P

Y Combinator Lightcone 訪問 Grok Bot 核心團隊 Lauren Tan 同 Roman Ugarte，講嘅唔再係個人點用幾十個 agent ship code，而係公司點樣接納一班 bot 做同事：bot 要有自己嘅 Slack identity、自己嘅 login 同預算，工作單位係 bot 唔係 chat。最實用嘅係「信任三步」框架——先 read-only 冇真 access、再可以 end-to-end 完成任務、最後才擁有成個 job responsibility，Roman 自己都話第三步仲好遠；佢哋嘅捷徑係先問「如果係真人，你會點做？」，按角色同年資 scope credentials，唔好一開始俾晒。第二個 takeaway 係目標同權限要同步升級：task 升 objective 升 job 嗰條梯，另一面就係權力有幾大，兩邊唔同步就會出事。

## 信任唔係靠感覺：Anthropic 點樣逐步放手俾 Claude 做團隊 agent

- 編號: #17
- 日期: 2026-12-16
- 時長: 12:08
- 分類: 信任、驗證與權限、平台與工具、人物與案例
- Labels: Anthropic, Claude Code, 信任機制, evals, AI agent 信任, Claude Tag
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/17.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/17.md
- MP3: https://aka.doubaocdn.com/s/VHmjVPIHlC

AI Engineer 對談，Anthropic 嘅 Cat Wu 同 Thariq Shihipar 講嘅唔係新模型幾勁，而係信任點樣一步步賺返嚟：先有 evals、red-teaming 同 sandbox 證據，逐個檔案範圍確認自動 review 捉得晒問題，先至喺嗰啲範圍收起人手 review，核心改動照樣要 code owner 批。最實用嘅一件事係「閉環」——出事唔係加人，而係改 reviewer、將肇事 PR 塞入 eval set，確保下次捉到、之後改 reviewer 亦唔會 regress。第二個 takeaway 係 Auto Mode 唔係 YOLO：每個 tool call 都有 classifier 連對話上下文判斷，同一個 git push 喺「push 上去」同「唔好 push」兩種語境會得出相反結論；但 Anthropic 自己都認唔係捉到百分百，而片入面所有數字（六成半 PR、八成 system prompt 縮減）都係自述、範圍好窄，唔好照抄。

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

## 用完即毀的隔離：Tart self-hosted CI 的安全模型

- 編號: #5
- 日期: 2026-12-11
- 時長: 13:36
- 分類: 信任、驗證與權限、平台與工具
- Labels: CI, Tart, OpenAB, 安全設計
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/5.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/5.md
- MP3: https://aka.doubaocdn.com/s/ASS9M52UvN

由「GitHub hosted 排隊十幾分鐘、跑到一半被 cancel、偶爾 flake」講起，作者的結論係先設計隔離、再談速度。核心三層好清楚：特權 dispatcher 只跑 base branch 程式碼、永不 checkout PR head；不可信程式碼只進單次 Tart VM，冇 secrets、唔入內網、只得 egress 白名單；run 一完 VM 即刪。再加 Gate A 身分閘門 fail-closed（OWNER／MEMBER／COLLABORATOR 且非 fork），12-12 正式翻轉成 self-hosted 預設、GitHub hosted 降為反向 fallback。仲有三個好安靜嘅坑：token 貼嘅 label 唔觸發 workflow、私有 membership 讀唔到身分、org 政策預設擋 pull_request_target。Takeaway：速度只係附贈，真正要設計嘅係信任邊界同故障域。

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
