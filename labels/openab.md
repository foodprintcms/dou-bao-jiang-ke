# 豆包講課 Label：OpenAB

呢個 Label 有 4 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
