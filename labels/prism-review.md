# 豆包講課 Label：PRism Review

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## PRism Review：把 PR 折射成維度再分給對的 Agent——稜鏡審查

- 編號: #10
- 日期: 2026-12-10
- 時長: 12:56
- 分類: 方法論與工作流、平台與工具
- Labels: AI Agent, PR Review, PRism Review, OpenAB
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/10.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/10.md
- MP3: https://aka.doubaocdn.com/s/sqslslkTt7

用 AI review PR 已經係日常，真正嘅問題係點組隊。文章攤開四種 pattern：單一最強模型（能力上限最高但每支 PR 都燒最貴 token、盲點等於全盲）、多 agent 全部 overall（發現高度重疊、每個都睇得淺、邊角一齊漏）、固定視角分工（解決重疊但唔睇 PR 特性，派錯視角就落空），到 PRism Review——orchestrator 先讀懂 PR、動態產生視角、按成員模型同實績派工、再彙整裁決。最值是第七節嘅真實對照：同一組四位 reviewer、同樣兩支 PR，導入前 B2 兩支都缺席、B4 把有 blocking 問題嘅 PR 判 LGTM、發現幾乎全集中在 B5 與 B11 身上；導入後 B2 一分鐘交卷逐項對照上一輪驗證，三人各自獨立抓到一個「測試仲在跑但 reject 斷言已被拔牙」嘅隱形 regression，仲有人第一次寫出連 mutation check 都定義好嘅 evidence request。Takeaway：成本失控通常因為冇分工，覆蓋不足通常因為視角唔對症——將「理解、派工、彙整、檢討」做成迴圈，兩邊可以同時成立。
