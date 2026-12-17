# 豆包講課 Label：Connector

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
