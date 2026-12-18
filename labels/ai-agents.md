# 豆包講課 Label：AI Agents

呢個 Label 有 7 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
