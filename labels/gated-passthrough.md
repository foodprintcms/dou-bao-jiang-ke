# 豆包講課 Label：Gated Passthrough

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
