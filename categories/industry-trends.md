# 豆包講課分類：產業生態與趨勢

AWS re:Invent、夥伴生態、資本同產業格局嘅觀察。

呢個分類有 13 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## 不是新模型，是新地基：Data & AI Keynote 的三個訊號

- 編號: #29
- 日期: 2026-12-02
- 時長: 10:23
- 分類: 產業生態與趨勢
- Labels: AWS, re:Invent, AI Agents, 資料
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/29.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/29.md
- MP3: https://aka.doubaocdn.com/s/f4xbt9fSS5

Swami Sivasubramanian 主講嘅 re:Invent 2026 Data & AI Keynote 全場冇新模型，作者拆成三個訊號：第一站 Aurora（database branching 用 copy-on-write 一分鐘拉隔離可寫副本、data groups 令單 cluster 裝上千個各自加密嘅 group、加 S3 Tables 零 ETL 進湖倉）解決「唔敢俾 agent 碰 production」；第二站分析引擎（Athena powered by DuckDB＋DuckDB Scales 分散式版，2027 進 EMR／內建 Redshift）解決「查詢嘅物理學變了」；第三站 AWS Context GA（把企業語義做成有 IAM、可溯源嘅 context graph，agent 透過 MCP 只取任務相關子圖）解決「agent 唔識你嘅業務語言」。最實用嘅 takeaway 係短評嗰句：同前一晚 CEO Keynote 合起來才完整——Garman 管控制平面（規則放 agent 體外），Swami 管地基（資料、引擎、語義），agent 做唔好問題唔在模型。文章逐段標明官方口徑同未經核實數字，證據分級做得老實。

## 轉換歸 Transform，落地歸 Devin：Devin in AWS Transform 的三個訊號

- 編號: #28
- 日期: 2026-12-02
- 時長: 6:51
- 分類: 平台與工具、產業生態與趨勢
- Labels: AWS, AI Agents, Devin, 現代化
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/28.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/28.md
- MP3: https://aka.doubaocdn.com/s/OtfMrTP4qt

Cognition 喺 re:Invent 期間把 Devin 嵌進 AWS Transform 嘅 job chat，作者唔當呢個係「又多一個 AI 寫程式」嘅整合，而係拆出三個訊號：分工（平台做機械轉換、agent 做需要判斷嘅落地工作，中間用「計畫先核准」做交接面）、證據（每個 PR 變 review task，附 diff、CI、測試同實際運行截圖或錄影，merge 同部署決定權留喺工程師手）、邊界（orchestrator 跑喺你帳號嘅 AgentCore Runtime，Devin 由頭到尾唔持有 AWS 憑證，走 OIDC）。最實用嘅 takeaway 係開場嗰三關：legacy 現代化唔止 migration，build 綠燈同 unit test 全過證明唔到你登入得到，好多專案係死在搬過去之後冇人敢上線、冇人治理得到——瓶頸由「轉換」移到「落地」，而落地正被重新定義。文內亦老實標明官方口徑、未實測，同 Devin 未驗到真 Cognito 登入時會標 unverified。

## 把工藝投注在定義成果上，而不是執行任務上：Outcome Engineering 的三個訊號

- 編號: #27
- 日期: 2026-12-02
- 時長: 10:04
- 分類: 方法論與工作流、產業生態與趨勢
- Labels: AI Agents, Cognition, Outcome Engineering, 趨勢
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/27.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/27.md
- MP3: https://aka.doubaocdn.com/s/emwLLPSBia

作者拆 Nader Dabit 嘅 2027 宣言同八條原則，先分清任務、產出、目標、成果四個詞——最常見嘅錯係把成果當成「大任務」，結果 agent 只優化量得到嘅嘢，越勤力越離成果遠。跟住三個訊號：工作單位由 task 變成會自我維持嘅 outcome（「Done」係狀態唔係時間點）、成果自帶驗收證明、人的注意力只給決策而系統權限必須有界。最實用嘅 takeaway：定義要倒住寫，先寫「件事已經成咗」嘅敘事，再倒推目標、產出、任務；而 2027 年嘅競爭唔在宣言寫得靚，而在邊個嘅基礎設施先把「成果」呢個單位承接得起。

## 賣軟體的方式變了：Partner Keynote 的三個訊號

- 編號: #26
- 日期: 2026-12-02
- 時長: 25:50
- 分類: 產業生態與趨勢
- Labels: AWS, re:Invent, Marketplace, 夥伴生態
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/26.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/26.md
- MP3: https://aka.doubaocdn.com/s/yR8oLhatJ0

作者逐段拆 AWS re:Invent 2026 Partner Keynote（Ruba Borno 主講，Garman、Yanchyshyn、Marriott 嘅 Drew Pinto、Presidio 嘅 Bob Cagnazzi 同台），指全場冇新產品，講嘅係生意規則重寫：Marketplace agent mode 令採購者開始係 agent、FDE 由 AWS 內部打法變成生態系認證、Agentic MAP 令補助改綁即時營收。最實用嘅 takeaway 係「customer zero」——Marriott 先做 process design 再寫 code、Presidio 先改造自己再賣改造、Garman 明講要 partners 先改造自己，三個人從三個位置講同一件事：呢套規則第一個適用對象係 partner 自己。文章仲老實分級證據，把台上口徑（二十家以上已取得 FDE Competency）同部落格口徑（五十五家 partners／三百六十二家客戶交付足跡）分開，唔混寫。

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

## Muse AI 熱潮同 GTA 家務 App：方便到令人驚，定係懶到冇晒自己？

- 編號: #20
- 日期: 2026-12-16
- 時長: 12:50
- 分類: 平台與工具、產業生態與趨勢
- Labels: Muse AI, AI agent, 香港花生, GTA
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/20.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/20.md
- MP3: https://aka.doubaocdn.com/s/dBku8rHsCV

香港花生《大君伐》用大半節傾 Meta 旗下 Muse AI 點解突然洗版 Threads、IG 同連登，再用一個將家務變成 GTA 地圖任務嘅 App 收尾。主持唔係反科技，佢認同 Muse 真係幫到手——訂枱、格價、規劃行程、二十四小時睇住優惠都做埋，但最擔心係權限同資料：俾咗 Facebook、IG 權限之後，佢可以代你出 post，錯咗都係你自己授權。最實用嘅 takeaway 係「免費 token 係養習慣嘅餌」同「等吓先買第一批」，另外一段講 AI 剪片將新手由零拉到五十分、反而夾死苦練多年嘅中間層，好值得聽。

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
