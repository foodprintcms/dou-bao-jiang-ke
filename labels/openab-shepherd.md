# 豆包講課 Label：openab-shepherd

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 不用模型的牧羊人：openab-shepherd 的極簡，與它的三個功課

- 編號: #30
- 日期: 2026-12-01
- 時長: 9:47
- 分類: 方法論與工作流、平台與工具
- Labels: OpenAB, openab-shepherd, Orchestrator, Floor Control
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/30.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/30.md
- MP3: https://aka.doubaocdn.com/s/Cjb97y2Whh

作者用 Erwin Wu 一篇 orchestrator 拆解文（四個問題：capability injection、agent 之間點溝通、狀態同容錯、context handoff）做鏡，照自己個 openab-shepherd——冇 model、共用單一 PTY、只信 OSC 7501 自報狀態、人類同 session 都 idle 才接手。最實用嘅 takeaway 係三個要補嘅功課：一、floor control 要 fencing 唔止優先序（遲到嘅 nudge 就係殭屍寫入，用 epoch 驗過期才放行）；二、狀態落盤要用 outbox 思維（計數器係結果，意圖同執行紀錄才係事實）；三、帳本要同 session 脫鉤（session 可以死，帳唔可以死）。作者亦老實講：極簡嘅代價係能力上限，報酬係整類故障模式根本不存在。
