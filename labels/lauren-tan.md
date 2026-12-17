# 豆包講課 Label：Lauren Tan

呢個 Label 有 4 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## Bot 有自己 login、入 Slack、慢慢賺權限：Grok Bot 團隊講 AI coworker 點入公司

- 編號: #18
- 日期: 2026-12-16
- 時長: 8:45
- 分類: 信任、驗證與權限、平台與工具、人物與案例
- Labels: Lauren Tan, GrokBot, AI coworker, bot 身份, Grok Bot, 權限與信任
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/18.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/18.md
- MP3: https://aka.doubaocdn.com/s/fVRlJPh05P

Y Combinator Lightcone 訪問 Grok Bot 核心團隊 Lauren Tan 同 Roman Ugarte，講嘅唔再係個人點用幾十個 agent ship code，而係公司點樣接納一班 bot 做同事：bot 要有自己嘅 Slack identity、自己嘅 login 同預算，工作單位係 bot 唔係 chat。最實用嘅係「信任三步」框架——先 read-only 冇真 access、再可以 end-to-end 完成任務、最後才擁有成個 job responsibility，Roman 自己都話第三步仲好遠；佢哋嘅捷徑係先問「如果係真人，你會點做？」，按角色同年資 scope credentials，唔好一開始俾晒。第二個 takeaway 係目標同權限要同步升級：task 升 objective 升 job 嗰條梯，另一面就係權力有幾大，兩邊唔同步就會出事。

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

## Lauren Tan 用 GrokBot 起 pop-up 店：34 分鐘直播實作，同標題講嘅「24/7 Agent Graph」唔同

- 編號: #7
- 日期: 2026-12-16
- 時長: 9:28
- 分類: 平台與工具、深入教學與實作、人物與案例
- Labels: Lauren Tan, AI agent, GrokBot, 直播實作
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/7.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/7.md
- MP3: https://aka.doubaocdn.com/s/UuhC2VUdNk

條片掛住「Ultimate 5-Step Guide」招牌，實際係一段 34 分鐘直播工作坊嘅截斷片段：幾個人用 GrokBot 邊傾邊試起一間 pop-up 店，傾 merch、門票同場地，冇五步曲、冇 agent graph 架構圖。真正有料嘅係「bot 當員工」嘅分工示範——growth engineer、founding engineer、creative director、chief of staff 各一個 bot，臨時任務另開一個，prototyper bot 更直接控制瀏覽器入繪圖工具畫低保真 mock-up。Takeaway：bot 可以照人類組織圖切角色；判斷 scope 太大嘅訊號係輸出開始唔連貫，就要收窄範圍或清 context。
