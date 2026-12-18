# 豆包講課 Label：Credential Broker

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 當 AWS 也開始做 Credential Broker：agent 不該再碰你的 secret

- 編號: #37
- 日期: 2026-11-30
- 時長: 23:10
- 分類: 信任、驗證與權限、平台與工具、產業生態與趨勢
- Labels: AWS, IAM, Credential Broker, Agent 安全
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/37.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/37.md
- MP3: https://drive.google.com/uc?export=download&id=1uRAOGkQx_SsIri3jA6f1OPuCz7i91O-_

AWS 將「agent 唔應該持有長期憑證」做成 IAM 嘅 Credential Broker：secret 集中保管喺 Broker，workload 只領短效 token，三種 flow 令權限同稽核返到 user 身上。作者同時指出佢仲差 per-call 人類核准、token 仍然交到 workload 手上等四個缺口，判準係 AWS 上嘅標準場景直接用官方，要核准或者連短效 token 都唔經手就要自建 gate。
