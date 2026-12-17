# 豆包講課 Label：安全設計

呢個 Label 有 4 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## 入場券不是領取權：oab-client 的兩段式秘密交付

- 編號: #13
- 日期: 2026-12-15
- 時長: 5:59
- 分類: 信任、驗證與權限、平台與工具
- Labels: OpenAB, 安全設計, oab-client, 閱讀筆記
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/13.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/13.md
- MP3: https://aka.doubaocdn.com/s/7NZAV9ke5T

oab-client 要上線就要一把 Discord bot token，但 token 一落盤就隨時被 log、備份或者誤操作帶走，所以佢哋做咗「秘密販賣機」：token 只住喺 Cloudflare 秘密儲存，每個部署用一把只可以換 token 嘅專屬 client key 現領現用，v0.2.0 已經上線。文章老實承認呢個只係第一段——client key 本質仍然係「拿到就開得」嘅鑰匙，所以第二段把領取改成申請制：販賣機先建 pending 申請，經 Cloudflare Access 驗身、owner 按核准之後 token 才釋放恰好一次，nonce 即場作廢，外洩嘅後果由「隨意領」降級成「按門鈴」。Takeaway：預設唔放行、放行要加一道人身分嘅門——入站 trusted-sender 同出站秘密發放，其實係同一個原則。

## 當 Muse 幫你主動做事時，攔截器（Gate）是如何運作的？

- 編號: #2
- 日期: 2026-12-14
- 時長: 12:15
- 分類: 信任、驗證與權限、平台與工具
- Labels: AI Agent, Muse, 安全設計, OpenAB
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/2.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/2.md
- MP3: https://aka.doubaocdn.com/s/zTVyYrE4Bb

拆開 Muse 主動做事時嘅兩道閘門——taint 守「由外而內」嘅意圖、steering 守「由內而外」，而兩者之間嗰條縫就係 Authorization Creep（授權蠕變）。作者示範點樣將閘門搬出模型、做入 connector（OpenAB auth-proxy 嘅 pass-through gate），代價係 approval fatigue。Takeaway：寫喺 prompt 嘅叫政策，放喺通道上嘅才叫機制。

## 用完即毀的隔離：Tart self-hosted CI 的安全模型

- 編號: #5
- 日期: 2026-12-11
- 時長: 13:36
- 分類: 信任、驗證與權限、平台與工具
- Labels: CI, Tart, OpenAB, 安全設計
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/5.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/5.md
- MP3: https://aka.doubaocdn.com/s/ASS9M52UvN

由「GitHub hosted 排隊十幾分鐘、跑到一半被 cancel、偶爾 flake」講起，作者的結論係先設計隔離、再談速度。核心三層好清楚：特權 dispatcher 只跑 base branch 程式碼、永不 checkout PR head；不可信程式碼只進單次 Tart VM，冇 secrets、唔入內網、只得 egress 白名單；run 一完 VM 即刪。再加 Gate A 身分閘門 fail-closed（OWNER／MEMBER／COLLABORATOR 且非 fork），12-12 正式翻轉成 self-hosted 預設、GitHub hosted 降為反向 fallback。仲有三個好安靜嘅坑：token 貼嘅 label 唔觸發 workflow、私有 membership 讀唔到身分、org 政策預設擋 pull_request_target。Takeaway：速度只係附贈，真正要設計嘅係信任邊界同故障域。
