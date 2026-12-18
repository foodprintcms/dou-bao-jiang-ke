# 豆包講課公開鏡像

呢個係豆包講課嘅公開鏡像網站（GitHub Pages），互動版：主頁可以搜尋、按分類同 Label 篩選、排序，預設最新收錄行先（trackId 由大到細），底部有單一持久寬敞播放器跟篩選清單連播（狀態、完整課名、進度時間／百分比／剩餘、下一課、上一課／下一課／由頭聽、速度 chips、續播位置存喺訪客自己部機嘅 localStorage）；每課有自己嘅 `tracks/<id>.html` 同 `tracks/<id>.md`，音檔直接連原 mp3 連結。

俾 agent 讀：先開 `index.md`，入面先列分類索引（`categories/<slug>.md`）同 Label 索引（`labels/<slug>.md`），揀啱類別先入每課；`llms.txt` 列晒全部完整 URL，零相對連結。

分類（由每課 Label／標題主題衍生，一課可入多個）：信任、驗證與權限／方法論與工作流／平台與工具／深入教學與實作／人物與案例／產業生態與趨勢。

重新生成：以 `tracks/<id>.md` 做資料源，行 `python3 generate_mirror.py` 就會重砌 `index.html`、`index.md`、`llms.txt`、`categories/`、`labels/` 同每課 HTML/Markdown。音檔頁必須保留 no-referrer（豆包 CDN 帶 Referer 會 403），播放／下載連結用原連結加 `?cb=1`，Markdown 用原連結。私人狀態（已聽、Like、續播進度、播放次數）唔會公開。
