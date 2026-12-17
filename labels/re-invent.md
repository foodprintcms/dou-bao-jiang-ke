# 豆包講課 Label：re:Invent

呢個 Label 有 2 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
