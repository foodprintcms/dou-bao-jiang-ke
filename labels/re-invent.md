# 豆包講課 Label：re:Invent

呢個 Label 有 5 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
