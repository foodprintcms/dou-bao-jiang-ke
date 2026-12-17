# 豆包講課 Label：Custom Connector

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 共用路徑撞 429，我用 Custom Connector 造了自己的 Threads 發佈工具

- 編號: #4
- 日期: 2026-12-11
- 時長: 14:49
- 分類: 平台與工具
- Labels: AI Agent, Muse, Threads API, Custom Connector
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/4.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/4.md
- MP3: https://aka.doubaocdn.com/s/0GH5senMm5

內建 Threads 發佈路徑嘅每日寫入額度太細，一日十來次就觸頂，一支短片卡幾個鐘只能排隊重試。作者查證後改用 Meta 官方 Threads API 自建 app：滾動 24 小時 250 篇、有 quota 端點可查；憑證由本人親手貼入 Secure Vault，助理全程只經手 surrogate、API host 鎖死 graph.threads.net。CLI 只有 profile／quota／publish-post 三個命令，堅持先讀後寫，媒體走 container 兩段式、等到 FINISHED 才 publish，片要先放上託管站拿公開 URL。Takeaway：共用路徑嘅額度係別人嘅，撞牆嘅時間都係；把出口握回自己手裡，發佈才配得上叫生產線。
