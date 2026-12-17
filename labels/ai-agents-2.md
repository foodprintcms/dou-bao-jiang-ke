# 豆包講課 Label：AI agents

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
