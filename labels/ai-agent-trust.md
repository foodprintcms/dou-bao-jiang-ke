# 豆包講課 Label：AI agent 信任

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
