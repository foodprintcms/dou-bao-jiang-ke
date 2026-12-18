# 豆包講課 Label：Grok Bot

呢個 Label 有 4 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 讓 Grok Bot 自動發布 HTML 筆記：cfdrop 與 Netlify 實戰

- 編號: #45
- 日期: 2026-11-08
- 時長: 14:03
- 分類: 平台與工具
- Labels: Grok Bot, HTML, cfdrop, Cloudflare, Netlify, 公開發布
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/45.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/45.md
- MP3: https://aka.doubaocdn.com/s/uFuWmzgt7F

文章講點樣用 Grok Bot 將做好嘅 HTML 筆記變成別人開得到嘅公開網址：短期分享用 cfdrop 臨時預覽，約六十分鐘未認領就刪；長期累積就用自己的 Netlify 固定站名同文章子路徑，兩邊都以免費方案額度為前提。最實用嘅 takeaway 係 Netlify 每次部署都係完整快照，只上新資料夾會令舊文消失，所以要先保留 production 全部檔案再合併發布，最後仲要驗證 HTTP 200、text/html 同舊頁 hash 無變。

## Muse and GrokBot 的 Connector 到底有什麼不同

- 編號: #33
- 日期: 2026-11-23
- 時長: 15:59
- 分類: 平台與工具
- Labels: Muse, Grok Bot, MCP, Connector, 解讀
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/33.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/33.md
- MP3: https://aka.doubaocdn.com/s/ckpCzU8ASR

同一個詞，兩邊係兩件完全唔同形狀嘅嘢。Muse 嘅 custom connector 拆開只有三個部件——平台側一筆註冊紀錄（provider、auth scheme、placement、api_hosts 清單）、一份 CONNECTOR.md、一支跑喺 agent 機上嘅 helper script；冇 server 喺度 listen、冇 tool schema 登記，所以「冇程序就冇檢查點」。用作者嘅公式講：connector ＝ skill（文件＋script）＋ 一筆 vault 託管 ＋ 一條 egress 替換規則；實測到兩份 surrogate 放同一個請求會喺換證層被 403 credential_ambiguity 拒，證明換證層真係會碰流量。Grok 那邊嘅 custom connector 就係一台真 MCP server（Remote HTTPS 或 Command 裝法），Grok 主動 discover tool schema，邊界由被授權帳號權限決定；Muse 邊界只有託管同出口。Takeaway：核准、稽核、逐頻道授權呢啲平台結構上做唔到嘅事，唔會因為文件寫得清楚就成立——要嘛接受邊界，要嘛自己在路徑上補一台 server（OpenAB auth-proxy 嘅 gated passthrough 就係咁做）。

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
