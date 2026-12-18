# 豆包講課 Label：Kiro

呢個 Label 有 2 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## 當 agent 寫得比人看得快：Kiro 把 software factory 建在人類注意力上

- 編號: #32
- 日期: 2026-11-26
- 時長: 19:07
- 分類: 方法論與工作流、平台與工具
- Labels: Kiro, Software Factory, Agent, 解讀
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/32.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/32.md
- MP3: https://aka.doubaocdn.com/s/V60nMcMAfK

Kiro 團隊年半實戰後發現，agent 寫 code 變快的速度已經超過團隊 review 變快的速度，所以他們的定性係「可交俾 agent 嘅工作量，上限由 human attention 決定」，factory 要設計嘅唔係 agent 做更多，而係注意力花喺邊。做法係六步 lifecycle（Discover／Triage／Design／Implement／Release／Monitor）加一個外圈 Learn，把每個決策喺自己嗰步先定一部分，PR 唔再係第一個問「呢個值唔值得做」嘅地方；每一步內建 verification loop，永遠產出一頁帶 checks 證據嘅 reviewable artifact，人往往只讀嗰頁。最值得帶走嘅一條規則係升級規則：可逆嘅選擇 factory 自己決、喺 PR 頂部註明選咗咩同替代方案，只有不可逆（persisted data、public interface、security behavior）才 escalate。數字：約八成半 open items 已有 PR 自己推進、約一成四等 factory 標記嘅人決策；坦承兩個未解——決策總量變多（自嘲「人類作業產生器」）、context 同 memory 仲未解。
