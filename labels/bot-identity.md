# 豆包講課 Label：bot 身份

呢個 Label 有 2 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
