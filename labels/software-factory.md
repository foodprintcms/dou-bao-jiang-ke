# 豆包講課 Label：Software Factory

呢個 Label 有 2 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## 先唔好起工廠：AI agent 時代，工程師嘅槓桿去咗邊？

- 編號: #6
- 日期: 2026-12-16
- 時長: 10:36
- 分類: 方法論與工作流、人物與案例
- Labels: AI agent, Software Factory, 軟件工程, 研發團隊
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/6.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/6.md
- MP3: https://aka.doubaocdn.com/s/J9U4xVVCVY

React Compiler 核心團隊 Lauren Tan 同 Matt Palmer 嘅直播濃縮成五點：工程師嘅槓桿要上移到 framework／library／語言，將團隊品味預先寫入工具；「software factory」其實只係觸發器加迴圈，未修好高信任迴圈就自動化，只會換嚟一千個差 pull request。最實用係 poteto 金字塔——code、靜態分析、測試、文字規則、人手 review，逐層往上推，文字規則同 skills 會靜靜燒 context。Takeaway：品味係犯錯一千次累積返嚟；先有產品、有人用，先好講起工廠。
