# 豆包講課 Label：Claude Code

呢個 Label 有 3 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 問題與答案之間，只剩幾秒：Addy Osmani 談 agents 時代的批判思考

- 編號: #44
- 日期: 2026-11-28
- 時長: 16:18
- 分類: 方法論與工作流、平台與工具、人物與案例
- Labels: Addy Osmani, Claude Code, Agent 工作法, 批判思考
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/44.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/44.md
- MP3: https://drive.google.com/uc?id=1p5Vj9-tUdfsQaNwVlmx_MkX4IYFyywVA&export=download

Addy Osmani 指出，agent 即時俾出完整又自信嘅產出，令以前提問同答案之間用嚟思考嘅空檔消失，模型越強，人反而越容易由認知外包滑去順從、甚至認知投降。文章俾咗三段光譜、所有權界線、自問清單同驗證習慣，提醒人可以委派產出，但判斷同負責唔可以外包。作者再將呢套紀律落到自己嘅流程同核准界面：驗證要做成機制，價值判斷就留返俾人。

## 當 Claude 寫了 90% 的 Code，誰來讀？Claude Code 團隊如何重新設計 Code Review

- 編號: #38
- 日期: 2026-11-30
- 時長: 24:10
- 分類: 方法論與工作流、平台與工具、人物與案例
- Labels: Claude Code, Code Review, Agent 工作法, Addy Osmani
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/38.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/38.md
- MP3: https://drive.google.com/uc?id=1k-ptwzAvmZ1wg3YcDSrDrdkHPl88jYIT&export=download

Claude Code 約九成程式碼由 Claude 自己寫，團隊於是重新設計 code review，將大部分檢查搬到開 PR 之前，用六層自動檢查、風險分級同快速 revert 把關。文章最重要嘅 takeaway，係 review 唔應該再問「有冇人讀過」，而係問「呢個變更會出咩錯、邊種檢查最適合捉到」，人就留返做裁決、審危險路徑同負責。

## 信任唔係靠感覺：Anthropic 點樣逐步放手俾 Claude 做團隊 agent

- 編號: #17
- 日期: 2026-12-16
- 時長: 12:08
- 分類: 信任、驗證與權限、平台與工具、人物與案例
- Labels: Anthropic, Claude Code, 信任機制, evals, AI agent 信任, Claude Tag
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/17.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/17.md
- MP3: https://aka.doubaocdn.com/s/VHmjVPIHlC

AI Engineer 對談，Anthropic 嘅 Cat Wu 同 Thariq Shihipar 講嘅唔係新模型幾勁，而係信任點樣一步步賺返嚟：先有 evals、red-teaming 同 sandbox 證據，逐個檔案範圍確認自動 review 捉得晒問題，先至喺嗰啲範圍收起人手 review，核心改動照樣要 code owner 批。最實用嘅一件事係「閉環」——出事唔係加人，而係改 reviewer、將肇事 PR 塞入 eval set，確保下次捉到、之後改 reviewer 亦唔會 regress。第二個 takeaway 係 Auto Mode 唔係 YOLO：每個 tool call 都有 classifier 連對話上下文判斷，同一個 git push 喺「push 上去」同「唔好 push」兩種語境會得出相反結論；但 Anthropic 自己都認唔係捉到百分百，而片入面所有數字（六成半 PR、八成 system prompt 縮減）都係自述、範圍好窄，唔好照抄。
