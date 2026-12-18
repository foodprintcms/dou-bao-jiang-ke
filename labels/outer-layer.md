# 豆包講課 Label：Outer Layer

呢個 Label 有 2 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## 只動口，不動手：Kiro Crew 的 conductor mode

- 編號: #35
- 日期: 2026-11-20
- 時長: 12:12
- 分類: 方法論與工作流、平台與工具
- Labels: Kiro, Kiro Crew, Conductor Mode, Outer Layer
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/35.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/35.md
- MP3: https://aka.doubaocdn.com/s/hhY6xuVUbV

Kiro Crew 十一月五號以 Ultra Mode 預覽推出、十五日後改名 conductor mode 並預設開啟——佢補嘅係 chat（單一任務）同 Kiro bot（無期限責任）之間嗰格：有終點、但大到一個 session 做唔完、可以拆成平行工作嘅目標。做法可以壓成一句「一本帳、一隊 worker、一道驗收」：目標拆成 task 加完成條件寫入 work ledger，worker 各自喺自己 session 做工、用 work_report 報 progress／done／blocked／question，conductor 一次 work_ledger_read 讀完整塊 Board；worker 話 done 唔算數，要 accept_eval 拿證據逐項對完成條件，同一 task 驗收三次失敗直接 rejected，出錯只重規劃出錯嗰一項。最值錢係官方自曝嘅五個教訓：conductor 唔寫 code（落場踢球就冇人睇全場）、回報走結構化紀錄唔讀 transcript、計畫同狀態放 chat 之外、硬規則由系統強制唔靠 prompt、放寬安全邊界唔歸協調者簽。
