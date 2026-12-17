# 豆包講課 Label：least privilege

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
