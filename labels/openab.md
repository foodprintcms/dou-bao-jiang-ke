# 豆包講課 Label：OpenAB

呢個 Label 有 8 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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

## 先按核准，才准送出：OpenAB 為 Muse 新增 gated passthrough mode

- 編號: #34
- 日期: 2026-11-22
- 時長: 13:34
- 分類: 信任、驗證與權限、平台與工具
- Labels: OpenAB, auth-proxy, Muse, Gated Passthrough, 核准閘門
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/34.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/34.md
- MP3: https://aka.doubaocdn.com/s/WM99hV9mvj

Muse 平台自己嘅敏感動作有原生核准 gate，但 custom connector 嘅流量唔在呢道 gate 範圍之內——connector 一授權，佢發嘅 API call 就當正常流量直接執行，即係 agent 經 connector 寫嘢出去，路徑上冇任何系統層檢查點。呢篇就係補呢個洞：auth-proxy 加 gated passthrough，請求先過 gate，寫入類一律 hold，owner 喺 Telegram 㩒 Approve 才轉送，拒絕回 423、逾時回 410、兩者都啟動六十秒 cooldown。兩個實測 takeaway 好值得記：第一，Muse 一個 connector 只可以放一個 secret，同一個請求帶兩份 surrogate 會喺 egress 換證層被 credential_ambiguity 拒，所以要用 option B——用 token 嘅 SHA-256 雜湊認人，gate 由頭到尾唔保管任何憑證；第二，核准管道由網頁登入改為 Telegram 掣之後，轉送時間由經常爆九十秒窗口變成約十二秒，證明瓶頸在人唔在 gate。最值錢反而係佢把限制寫得同功能一樣清楚：gate 約束嘅係 agent 唔係平台、舊直連 connector 一日唔移除都仲有繞路、token identity 只係 pilot、唔宣稱 exactly-once。

## 去客廳打 GTA，Agent 叫你再回來：oab-nearpush 如何支援 Apple Watch 推送

- 編號: #31
- 日期: 2026-11-26
- 時長: 6:35
- 分類: 平台與工具
- Labels: OpenAB, nearpush, Web Push, Apple Watch
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/31.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/31.md
- MP3: https://aka.doubaocdn.com/s/YfCuVHuxn2

nearpush 本來只係枱面狀態牌（display 唔係 notifier，手機鎖屏或喺背景就收唔到），所以作者用 24 小時 merge 六個 PR（PR #5–#10，PR #8 正式實作 +3,902 行），走 Web Push（VAPID）→ iPhone Web App 訂閱 → Apple Watch 鏡像通知，令你離開書房都收得到「your turn」。最實用嘅 takeaway 係三個設計：推播只掛單一出口 commit()（三條事件來源一個出口、try_send 非阻塞、ttl 過舊唔推）；隱私先設計（只有 state 過界，標題／內文／URL／sender／host 永不序列化，payload pad 到 1,024 bytes，點開只回根路徑）；不吵（dedupe 令重複 all_set 只震一次但照樣入 store、每訂閱獨立 lane、60 秒 20 次上限、失敗只重試一次）。作者亦老實標明：實作已 merge、215 個 test passed，但 Apple／實機驗收同部署未完成。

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
