# 豆包講課 Label：軟件工程

呢個 Label 有 3 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## Lauren Tan 點樣由唔信 agent，走到俾 agent 自動 merge PR：pstack、verification 同硬約束

- 編號: #19
- 日期: 2026-12-16
- 時長: 12:53
- 分類: 信任、驗證與權限、方法論與工作流、平台與工具、人物與案例
- Labels: Lauren Tan, pstack, GrokBot, AI agents, Grok Bot, 軟件工程
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/19.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/19.md
- MP3: https://aka.doubaocdn.com/s/Jen0GKmSYV

約五十六分鐘嘅 workshop，表面賣點係「瞓覺都 ship code」，正片真正講嘅係信任點樣建立：先寫 verification skill 教 agent 真係跑起個 app、攞 trace 驗證，再用 skills 加 evals 管住行為，最後將規矩寫入架構同 CI，先敢放大到 cloud agents 同 auto-merge。最實用嘅兩條次序：一係「本地睇住驗證 → 上 cloud 接 bug report → 自動 merge」，未信得過本地 agent 就唔好一嚟 spawn 幾百個，只會燒 token；二係每次想喺 PR 留言糾正同一類問題，就唔好留言，改成 lint rule、CI failure 或者架構上令佢根本唔可能發生。作者亦老實講自己喺 AI lab 有近乎無限 token、重構用咗六百幾個 PR，普通團隊要自己計 ROI。

## 由 micromanage 一個 agent 到瞓覺都 merge：Lauren Tan（poteto）嘅 trust ladder、verification skill 同 full autopilot 深入教學

- 編號: #15
- 日期: 2026-12-16
- 時長: 21:07
- 分類: 信任、驗證與權限、方法論與工作流、深入教學與實作、人物與案例
- Labels: pstack, Lauren Tan, 深入教學, trust ladder, AI agent workflow, verification, 軟件工程
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/15.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/15.md
- MP3: https://aka.doubaocdn.com/s/GVKVFnRqUx

Matt Pocock 訪問 pstack 作者 Lauren Tan 約六十五分鐘，核心唔係開多啲 agent，而係先起好一個俾 agent 自己睇到結果、自己修正嘅環境，先有資格逐步放手。文章把佢嘅歷程歸納成六級 trust ladder：先做 verification 俾 agent 手同眼、再用 lint 同 type 令壞做法好難發生、再把機械步驟抽成 CLI、然後接 outer loop 同 coordinator，最後才敢 full autopilot；每一級都講明升級條件。最實用嘅 takeaway 係兩句：loop 嘅本質係 verification 唔係自動重試，同埋 review 由逐個把關變每日抽樣、見到重複壞 pattern 就修廚房而唔係鬧 agent——而不可逆嘅 one-way door 永遠要留人手批准。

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
