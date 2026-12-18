# 豆包講課 Label：OpenAB 共享記憶

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 從 Kiro Memory 的產品設計思考 OAB Memory 的路線圖

- 編號: #41
- 日期: 2026-11-29
- 時長: 44:25
- 分類: 平台與工具
- Labels: Kiro Memory, 實測, OpenAB 共享記憶
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/41.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/41.md
- MP3: https://drive.google.com/uc?id=1w9VeY1omsh7rNRl0nESXJ-glMDiB2gUs&export=download

呢篇由實測 Kiro Memory 嘅本機 SQLite 資料庫出發，拆解佢嘅 schema、載入同寫入行為，指出真正嘅介面唔喺文件入面，而係藏喺儲存細節入面。作者將第一次搬遷失敗嘅教訓，轉化成 OpenAB 共享記憶嘅路線圖：照 Kiro 語義自製相容嘅 MCP 工具，補上出處憑據同寫入治理。Takeaway 係評估記憶系統要先問行為問題——邊個讀邊個儲存、幾時載入、寫入算邊個——先至再傾 API。
