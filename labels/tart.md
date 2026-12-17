# 豆包講課 Label：Tart

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
