# 豆包講課 Label：ACP

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 不要混了，趕快回：讓 Muse 當 ACP 的 outer layer 巡邏員

- 編號: #36
- 日期: 2026-11-19
- 時長: 12:02
- 分類: 方法論與工作流、平台與工具
- Labels: OpenAB, ACP, Outer Layer, Muse
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/36.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/36.md
- MP3: https://aka.doubaocdn.com/s/F5p64pFD4b

OpenAB 嘅 ACP group review 有個好安靜嘅故障模式：lead bot B0 收唔齊 reviewer 報告就一直等，verdict 永遠發唔出，而 thread 外觀同「仲審緊」一模一樣，冇人會發現。作者稽核最近二十四小時四十三條 thread，有三十一條 B0 從未發 verdict；解法唔係喺 B0 加 timeout 或 steering，而係喺體制外放一個 Muse 巡邏員，每十分鐘掃一次，B0 超過三十分鐘冇 verdict 就 mention 戳醒。實測十五條 pending 全部有回應、多條直接補發 verdict，但亦有七條回 Service Busy，證明巡邏解決「冇人發現」而唔係「冇容量」；後續再加去重（同一 PR 只留最新 thread）同驗證（PR 仲 open、真係召開過、靜置逾十五分鐘）兩個動作。
