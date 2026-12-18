# 豆包講課 Label：Devin

呢個 Label 有 2 課。主索引：https://foodprintcms.github.io/dou-bao-jiang-ke/index.md

## 轉換歸 Transform，落地歸 Devin：Devin in AWS Transform 的三個訊號

- 編號: #28
- 日期: 2026-12-02
- 時長: 6:51
- 分類: 平台與工具、產業生態與趨勢
- Labels: AWS, AI Agents, Devin, 現代化
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/28.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/28.md
- MP3: https://aka.doubaocdn.com/s/OtfMrTP4qt

Cognition 喺 re:Invent 期間把 Devin 嵌進 AWS Transform 嘅 job chat，作者唔當呢個係「又多一個 AI 寫程式」嘅整合，而係拆出三個訊號：分工（平台做機械轉換、agent 做需要判斷嘅落地工作，中間用「計畫先核准」做交接面）、證據（每個 PR 變 review task，附 diff、CI、測試同實際運行截圖或錄影，merge 同部署決定權留喺工程師手）、邊界（orchestrator 跑喺你帳號嘅 AgentCore Runtime，Devin 由頭到尾唔持有 AWS 憑證，走 OIDC）。最實用嘅 takeaway 係開場嗰三關：legacy 現代化唔止 migration，build 綠燈同 unit test 全過證明唔到你登入得到，好多專案係死在搬過去之後冇人敢上線、冇人治理得到——瓶頸由「轉換」移到「落地」，而落地正被重新定義。文內亦老實標明官方口徑、未實測，同 Devin 未驗到真 Cognito 登入時會標 unverified。

## 當聰明不再稀缺：Scott Wu 談 Devin、資本護城河與總經理制

- 編號: #12
- 日期: 2026-12-08
- 時長: 16:23
- 分類: 平台與工具、人物與案例、產業生態與趨勢
- Labels: AI Agent, Devin, Cognition, 產業觀察
- HTML: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/12.html
- Markdown: https://foodprintcms.github.io/dou-bao-jiang-ke/tracks/12.md
- MP3: https://aka.doubaocdn.com/s/RI9e2UsKY0

Cognition 創辦人 Scott Wu 拆兩件事。第一，AI 改造軟件嘅主戰場唔係矽谷而係慢機構——花旗四萬五千名工程師只導入三成、每家 Fortune 500 都有上萬名工程師，佢用「監理站辦事順暢、查病歷輕而易舉、登入網銀係好體驗」做『做完』嘅標準。第二係資本論：公司＝資本＋勞動，當人人都有智商三百嘅天才，勞動變成可以用資本買到，差異就收斂到品牌、通路同資金，所以 AI 公司只有死掉、被收購、或長成 hyperscale 三種結局，中間地帶最唔穩定。最實用係組織那一層：GM 制把整條產品線交俾一個人（500–600 人裡面 140 幾人創辦過公司），因為「聽指令把活幹好」Devin 已經做得夠好，人只剩判斷同承擔。Takeaway：短期照樣要打贏別人，長期護城河押存量——窗口期之內用執行換資本。
