# 豆包講課 Label：解讀

呢個 Label 有 2 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
