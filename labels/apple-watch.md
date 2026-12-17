# 豆包講課 Label：Apple Watch

呢個 Label 有 1 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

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
