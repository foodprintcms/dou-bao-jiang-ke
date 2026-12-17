# 豆包講課 Label：Hook

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## Muse 如何在背景工作：排程、監看與事件鉤子

- 編號: #14
- 日期: 2026-12-06
- 時長: 13:16
- 分類: 平台與工具
- Labels: AI Agent, Muse, 排程, Hook, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/14.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/14.md
- MP3: https://aka.doubaocdn.com/s/huKgUIdyHs

Muse 關掉 app 之後仲可以早上寄簡報、盯住狀態變化，底層只有三種機制輪班：Cron 按時間叫醒完整 agent、Hook 用便宜腳本先睇有事才 wake、systemd 常駐服務給唔可以斷的程式。文章最值錢係一句選型標準——先問「邊個負責睇」：時間到就該做而且需要判斷就用 Cron，判斷條件便宜到腳本都決定得到就用 Hook，程式離開就漏接東西才養 systemd。第二個 takeaway 係組合技：hook 單輪上限 600 秒，正好可以把 30 秒 long-poll 藏進偵測腳本，事件一到數秒內 wake，即時性買在腳本層而唔係 agent 層。而文件老實承認三者本質都係 poll、會漏會遲、冇 push webhook 入口，所以驗證要分三層查：設定存在、真係跑過、結果真係回到對話。
