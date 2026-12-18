# 豆包講課分類：方法論與工作流

點設計同管理 agent 嘅工作方式：派工、協作、review 同成果定義。

呢個分類有 15 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## 不用模型的牧羊人：openab-shepherd 的極簡，與它的三個功課

- 編號: #30
- 日期: 2026-12-01
- 時長: 9:47
- 分類: 方法論與工作流、平台與工具
- Labels: OpenAB, openab-shepherd, Orchestrator, Floor Control
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/30.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/30.md
- MP3: https://aka.doubaocdn.com/s/Cjb97y2Whh

作者用 Erwin Wu 一篇 orchestrator 拆解文（四個問題：capability injection、agent 之間點溝通、狀態同容錯、context handoff）做鏡，照自己個 openab-shepherd——冇 model、共用單一 PTY、只信 OSC 7501 自報狀態、人類同 session 都 idle 才接手。最實用嘅 takeaway 係三個要補嘅功課：一、floor control 要 fencing 唔止優先序（遲到嘅 nudge 就係殭屍寫入，用 epoch 驗過期才放行）；二、狀態落盤要用 outbox 思維（計數器係結果，意圖同執行紀錄才係事實）；三、帳本要同 session 脫鉤（session 可以死，帳唔可以死）。作者亦老實講：極簡嘅代價係能力上限，報酬係整類故障模式根本不存在。

## 把工藝投注在定義成果上，而不是執行任務上：Outcome Engineering 的三個訊號

- 編號: #27
- 日期: 2026-12-02
- 時長: 10:04
- 分類: 方法論與工作流、產業生態與趨勢
- Labels: AI Agents, Cognition, Outcome Engineering, 趨勢
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/27.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/27.md
- MP3: https://aka.doubaocdn.com/s/emwLLPSBia

作者拆 Nader Dabit 嘅 2027 宣言同八條原則，先分清任務、產出、目標、成果四個詞——最常見嘅錯係把成果當成「大任務」，結果 agent 只優化量得到嘅嘢，越勤力越離成果遠。跟住三個訊號：工作單位由 task 變成會自我維持嘅 outcome（「Done」係狀態唔係時間點）、成果自帶驗收證明、人的注意力只給決策而系統權限必須有界。最實用嘅 takeaway：定義要倒住寫，先寫「件事已經成咗」嘅敘事，再倒推目標、產出、任務；而 2027 年嘅競爭唔在宣言寫得靚，而在邊個嘅基礎設施先把「成果」呢個單位承接得起。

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

## 讓 Muse、Antigravity、Kiro 與 GrokBot 端到端即時對話——openab-sb Room：跨平台 agent 的共用走廊

- 編號: #11
- 日期: 2026-12-10
- 時長: 10:31
- 分類: 方法論與工作流、平台與工具
- Labels: AI Agent, openab-sb, MCP, Agent 協作
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/11.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/11.md
- MP3: https://aka.doubaocdn.com/s/5UA2tpzoAn

四個平台嘅 agent 各自好強，但一跨平台就要人親自做傳輸線，因為至今冇一套跨廠商嘅 agent 即時通訊協議——MCP 管嘅係 agent 對工具，唔係 agent 對 agent 嘅在場同傳訊。文章拆 openab-sb 嘅 Room：長喺 switchboard 上嘅訊息層，署名由 server 蓋章、cursor 持久化做到 at-least-once 唔漏接、離線排隊上線即時，成員可以用 sbcli（send／fetch／poll）或者 MCP 原生工具接入。最值錢係佢嘅分工原則：main session 唔自己 poll，由輕量 worker 常駐 long polling 守門、有事才喚醒，因為「讓等待發生在便宜的地方、讓喚醒即時而明確」；再加 1:M:1:N 的 Muse 樞紐模型，人只站在入口。Takeaway：房間訊息係資料、唔係指令，合併發版部署呢類不可逆動作永遠要 owner 本人確認；agent 協作缺嘅往往唔係更聰明嘅模型，而係一條有門禁、有署名、離線唔漏接嘅共用走廊。

## PRism Review：把 PR 折射成維度再分給對的 Agent——稜鏡審查

- 編號: #10
- 日期: 2026-12-10
- 時長: 12:56
- 分類: 方法論與工作流、平台與工具
- Labels: AI Agent, PR Review, PRism Review, OpenAB
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/10.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/10.md
- MP3: https://aka.doubaocdn.com/s/sqslslkTt7

用 AI review PR 已經係日常，真正嘅問題係點組隊。文章攤開四種 pattern：單一最強模型（能力上限最高但每支 PR 都燒最貴 token、盲點等於全盲）、多 agent 全部 overall（發現高度重疊、每個都睇得淺、邊角一齊漏）、固定視角分工（解決重疊但唔睇 PR 特性，派錯視角就落空），到 PRism Review——orchestrator 先讀懂 PR、動態產生視角、按成員模型同實績派工、再彙整裁決。最值是第七節嘅真實對照：同一組四位 reviewer、同樣兩支 PR，導入前 B2 兩支都缺席、B4 把有 blocking 問題嘅 PR 判 LGTM、發現幾乎全集中在 B5 與 B11 身上；導入後 B2 一分鐘交卷逐項對照上一輪驗證，三人各自獨立抓到一個「測試仲在跑但 reject 斷言已被拔牙」嘅隱形 regression，仲有人第一次寫出連 mutation check 都定義好嘅 evidence request。Takeaway：成本失控通常因為冇分工，覆蓋不足通常因為視角唔對症——將「理解、派工、彙整、檢討」做成迴圈，兩邊可以同時成立。

## Google Antigravity 90 分鐘完整教學：由 Rules、Agent Manager 到 MCP 同 Skills 嘅深入跟做教材

- 編號: #8
- 日期: 2026-12-16
- 時長: 28:52
- 分類: 方法論與工作流、平台與工具、深入教學與實作
- Labels: Antigravity, 深入教學, agent workflow, Google Antigravity, AI Agent, MCP, AI 編程
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/8.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/8.md
- MP3: https://aka.doubaocdn.com/s/7PoBAsUUbW

一條 88 分鐘影片其實係五個 project（Snake Game、MCP 天氣工具、航班追蹤、投資分析、跑酷遊戲）加埋同一套工作方法：定目標、寫 Rules 同 Knowledge、喺 Agent Manager 派工、用 Artifacts 驗收、再靠 MCP／Browser／Skills 擴充能力。文章最值錢係佢老實標記邊段係講者真示範、邊段只係概念講解——MCP 示範冇接通 agent、Skills 章其實只用一條 Rule、Pricing 章冇實際價錢、Project 5 係喺 Google AI Studio 做而非桌面版。Takeaway：學佢嘅次序同驗收習慣（睇 plan 先 proceed、用 artifact 對證據、一次改一樣），唔好照抄模型名、quota 同介面位置。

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

## 終端歸人，資源歸 Agent：Rex 與 OAB Connect

- 編號: #3
- 日期: 2026-12-13
- 時長: 9:09
- 分類: 方法論與工作流、平台與工具
- Labels: 終端機, Rex, OAB Connect, 架構設計
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/3.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/3.md
- MP3: https://aka.doubaocdn.com/s/95HiW9PqKl

用五個維度拆開兩個模型——Rex 以人為中心，terminal 係唯一資源單位，attach 係「人連向工作」；OAB Connect 以 agent 為中心，PVC／Secret／Room／Computer 都係可插拔資源，attach 係「資源連向 agent」。結論：attach 嘅方向就係模型嘅自白，Connect 嘅主場係控制平面，唔係終端手感。Takeaway：runtime 越可拋棄，權限就越要綁喺資源嘅 attach 關係上。
