# 寶可夢田野調查：角色、公式與資料來源

本範例是同人教學創作。角色的研究分工、台詞、餅乾調查和所有資料均為虛構，並非寶可夢官方設定或科學實驗。

## 角色與官方圖鑑

- [卡拉卡拉 No.0104](https://tw.portal-pokemon.com/pokedex/0104/)
- [騎拉帝納 No.0487，別種形態](https://tw.portal-pokemon.com/pokedex/0487/)
- [沼王 No.0195](https://tw.portal-pokemon.com/pokedex/0195/)
- [盾甲龍 No.0410](https://tw.portal-pokemon.com/pokedex/0410/)

圖檔取自上述官方圖鑑，下載連結與 SHA-256 保存於 `assets/sources.json`。角色權利屬於原權利人，素材未宣稱為自有或生成作品；詳見 [素材紀錄](IMAGE-PROMPTS.md)。

## 公式

數學、化學、航太、氣候、語言學及迴歸資料來源，見 [公式與資料核對](../shared/SOURCES.md)。第四頁的六篇原論文與符號對照見 [CLASSIC-PAPERS.md](CLASSIC-PAPERS.md)。

本版另有平均正應力 `σ_n=F_n/A_s` 與固定控制體水量守恆 `dV_w/dt=Q_in-Q_out`：前者是截面平均值，不能當成任意盾牌局部應力的有限元素解；後者以不可壓縮流體、Q 為體積流率、其他來源匯項忽略為前提。參考 [MIT 2.001 Mechanics and Materials](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/)及 [MIT 1.061 Transport Processes](https://ocw.mit.edu/courses/1-061-transport-processes-in-the-environment-fall-2008/)。

餅乾代號 [C,G,Q,S] 依序為卡拉卡拉、騎拉帝納、沼王、盾甲龍；矩陣輸出順序 [S,C,G,Q]。滿意度資料是 48 筆合成教學資料，可修改並重算；沒有真實受試者或因果結論。
