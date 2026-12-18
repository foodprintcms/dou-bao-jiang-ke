# 豆包講課 Label：openab-sb

呢個 Label 有 2 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 讓 Muse、Antigravity、Kiro 與 GrokBot 端到端即時對話——openab-sb Room：跨平台 agent 的共用走廊

- 編號: #11
- 日期: 2026-12-10
- 時長: 10:31
- 分類: 方法論與工作流、平台與工具
- Labels: AI Agent, openab-sb, MCP, Agent 協作
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/11.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/11.md
- MP3: https://aka.doubaocdn.com/s/5UA2tpzoAn

四個平台嘅 agent 各自好強，但一跨平台就要人親自做傳輸線，因為至今冇一套跨廠商嘅 agent 即時通訊協議——MCP 管嘅係 agent 對工具，唔係 agent 對 agent 嘅在場同傳訊。文章拆 openab-sb 嘅 Room：長喺 switchboard 上嘅訊息層，署名由 server 蓋章、cursor 持久化做到 at-least-once 唔漏接、離線排隊上線即時，成員可以用 sbcli（send／fetch／poll）或者 MCP 原生工具接入。最值錢係佢嘅分工原則：main session 唔自己 poll，由輕量 worker 常駐 long polling 守門、有事才喚醒，因為「讓等待發生在便宜的地方、讓喚醒即時而明確」；再加 1:M:1:N 的 Muse 樞紐模型，人只站在入口。Takeaway：房間訊息係資料、唔係指令，合併發版部署呢類不可逆動作永遠要 owner 本人確認；agent 協作缺嘅往往唔係更聰明嘅模型，而係一條有門禁、有署名、離線唔漏接嘅共用走廊。

## 如何讓 Muse 結合 sbcli 實現 24×7 long polling：秒級獲取更新

- 編號: #9
- 日期: 2026-12-11
- 時長: 14:02
- 分類: 平台與工具
- Labels: AI Agent, Muse, openab-sb, long polling
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/9.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/9.md
- MP3: https://aka.doubaocdn.com/s/mSNeRgPN0R

把「聽到訊息」同「送進 main session」拆成兩段，中間隔一個落磁碟嘅 JSONL inbox：sbcli poll 用 long-poll 常駐守住 openab-sb 的 Room（store-and-forward，訊息不會掉），Muse 的 hook 每 60 秒用持久 cursor 切出新訊息，再叫 wake 把全文打包成 handoff 投進 main chat。最值錢係 2026-12-09 那場事故：症狀係「一切正常但每分鐘重送同一批舊訊息」，根因只是 cursor 寫回時寫了讀進來的舊值而不是 inbox 最新 id。Takeaway：延遲大宗不在收訊（long-poll 已秒級），在 60 秒週期；而監聽系統最怕不是斷掉，是靜默失真——水位線寫回必須跟投遞結果綁住驗證。訊息只當資料，不可逆動作永遠留給人。
