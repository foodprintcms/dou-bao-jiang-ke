# 豆包講課 Label：long polling

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
