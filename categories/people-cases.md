# 豆包講課分類：人物與案例

Lauren Tan、Felix Rieseberg、Alexandr Wang 等人物訪談同真實案例。

呢個分類有 12 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## 信任比能力更重要：Alexandr Wang 談 Muse 的三層信任問題

- 編號: #24
- 日期: 2026-12-04
- 時長: 10:18
- 分類: 信任、驗證與權限、平台與工具、人物與案例、產業生態與趨勢
- Labels: AI Agent, Muse, AI 安全, AWS, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/24.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/24.md
- MP3: https://aka.doubaocdn.com/s/h5Pqhhy20q

作者逐段整理 Cleo Abram 訪問 Meta AI 主管 Alexandr Wang 嘅 68 分鐘原片，把「一個會讀你資料、連外部服務、仲會花錢嘅 agent，憑咩信得過」拆成三層：Privacy（Secure VM、Sentinel、surrogate，憑證唔入模型手）、Discretion（冇寫喺指令入面嘅分寸，靠核准而唔係只靠訓練）、Control（scalable oversight，用 AI 盯 AI）。最大 takeaway 係一句：三層入面冇一層係「模型本身」，全部係模型外面嘅架構——訓練負責教分寸，架構負責喺分寸被突破之前攔落嚟。文章仲逐層對照 AWS 喺 re:Invent 2026 出嘅 Credential Broker、Greenlight、Continuum，指出兩邊答案形狀驚人一致，並老實標明 Confidential VM 未落地前，Privacy 有一半仍係「相信政策」而唔係「架構保證」。

## 我讓 Muse 管理我的 Robinhood 股票帳戶了：真下單，靠爆炸半徑封頂

- 編號: #22
- 日期: 2026-12-16
- 時長: 9:15
- 分類: 信任、驗證與權限、平台與工具、人物與案例
- Labels: AI Agent, Muse, Robinhood, MCP, 安全設計, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/22.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/22.md
- MP3: https://aka.doubaocdn.com/s/sqAmKTgYe8

作者唔係做模擬盤，而係真金白銀將 Robinhood 嘅 Agentic 戶口交俾 Muse 落單，敢交出去嘅理由唔係信模型，而係先將最壞情況封頂：agent 只可以喺專用戶口交易（主戶口喺平台層就係不可交易）、工具白名單只放行股票買入同撤單兩個寫入、風險由金卡百分之三現金回贈（累計三百一十六蚊美金）封頂。最實用嘅一段係佢試完逐單核准一日就拆掉——因為 approval fatigue 令人唔睇內容就撳批，改成「邊界內自主、成交後回報」，把把關位置由每一筆單搬去戶口結構同策略邊界。仲有三層監控（每分鐘價格、每小時新聞、每日收市健檢）同第一日升百分之零點六二嘅成績單，以及三個實戰坑：investor profile 未填會被擋單、MCP 冇價格串流只可以 polling、rate limit 冇官方數字。

## 唔好再叫 Claude 摘要一封信：工程主管 Felix Rieseberg 講點樣交出真正目標

- 編號: #21
- 日期: 2026-12-16
- 時長: 9:11
- 分類: 方法論與工作流、平台與工具、人物與案例
- Labels: Claude, AI 工作流程, Prompt 技巧, AI Agent
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/21.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/21.md
- MP3: https://aka.doubaocdn.com/s/8p3WxbHghI

Anthropic 負責 Claude.ai、Cowork 同 Claude Code Desktop 工程嘅 Felix Rieseberg 喺訪談度診斷：好多人用緊最強嘅模型，做緊嘅卻係二零二四年嗰種細任務。佢提出三招——唔做 AI 嘅輸送帶（俾 AI 直接接觸成批原始資料）、用對抗式審查開幾條新線程去「證明份成品係錯」再加裁判篩選、同埋將角色扮演 prompt 換成真係用專家嘅工具。最實用嘅 takeaway 係佢嗰個自我檢查問題：你份工入面，邊度你只係一條輸送帶？仲有一句好中：將目標一直推到撞天花板為止，撞到唔算失敗，係證明你企喺最前線。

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

## 當聰明不再稀缺：Scott Wu 談 Devin、資本護城河與總經理制

- 編號: #12
- 日期: 2026-12-08
- 時長: 16:23
- 分類: 平台與工具、人物與案例、產業生態與趨勢
- Labels: AI Agent, Devin, Cognition, 產業觀察
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/12.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/12.md
- MP3: https://aka.doubaocdn.com/s/RI9e2UsKY0

Cognition 創辦人 Scott Wu 拆兩件事。第一，AI 改造軟件嘅主戰場唔係矽谷而係慢機構——花旗四萬五千名工程師只導入三成、每家 Fortune 500 都有上萬名工程師，佢用「監理站辦事順暢、查病歷輕而易舉、登入網銀係好體驗」做『做完』嘅標準。第二係資本論：公司＝資本＋勞動，當人人都有智商三百嘅天才，勞動變成可以用資本買到，差異就收斂到品牌、通路同資金，所以 AI 公司只有死掉、被收購、或長成 hyperscale 三種結局，中間地帶最唔穩定。最實用係組織那一層：GM 制把整條產品線交俾一個人（500–600 人裡面 140 幾人創辦過公司），因為「聽指令把活幹好」Devin 已經做得夠好，人只剩判斷同承擔。Takeaway：短期照樣要打贏別人，長期護城河押存量——窗口期之內用執行換資本。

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
