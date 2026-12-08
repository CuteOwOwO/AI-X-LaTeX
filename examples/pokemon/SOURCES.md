# 寶可夢田野調查：角色、公式與資料來源

本範例是同人教學創作。角色的研究分工、台詞、餅乾調查和所有資料均為虛構，並非寶可夢官方設定或科學實驗。

## 角色與官方圖鑑

- [卡拉卡拉 No.0104](https://tw.portal-pokemon.com/pokedex/0104/)
- [騎拉帝納 No.0487，別種形態](https://tw.portal-pokemon.com/pokedex/0487/)
- [沼王 No.0195](https://tw.portal-pokemon.com/pokedex/0195/)
- [盾甲龍 No.0410](https://tw.portal-pokemon.com/pokedex/0410/)

圖檔取自上述官方圖鑑，下載連結與 SHA-256 保存於 `assets/sources.json`。角色權利屬於原權利人，素材未宣稱為自有或生成作品；詳見 [素材紀錄](ARTWORK.md)。

## 公式

各領域的公式與合成資料見下方核對表。第四頁的六篇原論文與符號對照見 [CLASSIC-PAPERS.md](CLASSIC-PAPERS.md)。

本版另有平均正應力 `σ_n=F_n/A_s` 與固定控制體水量守恆 `dV_w/dt=Q_in-Q_out`：前者是截面平均值，不能當成任意盾牌局部應力的有限元素解；後者以不可壓縮流體、Q 為體積流率、其他來源匯項忽略為前提。參考 [MIT 2.001 Mechanics and Materials](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/)及 [MIT 1.061 Transport Processes](https://ocw.mit.edu/courses/1-061-transport-processes-in-the-environment-fall-2008/)。

餅乾代號 [C,G,Q,S] 依序為卡拉卡拉、騎拉帝納、沼王、盾甲龍；矩陣輸出順序 [S,C,G,Q]。滿意度資料是 48 筆合成教學資料，可修改並重算；沒有真實受試者或因果結論。

## 公式與展示重點

| 領域 | LaTeX 中的內容 | 參考 |
| --- | --- | --- |
| 物理 | 壓力單位、位置與動量的不確定關係 | [科學家笑話的單位梗](https://cnslc.colostate.edu/wp-content/uploads/sites/21/2012/02/Oct_2014_Newsletter.pdf)；不確定關係使用位置與動量的標準差形式。 |
| 機率統計 | 分配比例、貝氏後驗與全機率分母 | [MIT 18.600：Bayes' formula and independence](https://ocw.mit.edu/courses/18-600-probability-and-random-variables-fall-2019/e60dfbb84cabd6c7054ebed7e10975ab_MIT18_600F19_lec7.pdf)。分配比例是比例，並非統計檢定的 p 值。 |
| 化學與熱力學 | 化合物編號、蔗糖完全氧化配平式、恆溫自由能關係 | [OpenStax Chemistry 2e：Free Energy](https://openstax.org/books/chemistry-2e/pages/16-4-free-energy)。反應式兩側各有 C=12、H=22、O=35，另以原子數核對配平。 |
| 金融 | 無股息 Black–Scholes PDE、歐式買權到期支付 | [Nicolas Privault：Black–Scholes PDE 課程講義](https://personal.ntu.edu.sg/nprivault/MA5182/black-scholes-pde.pdf)。模型中的 V 是買權價值，S 是標的現價，K 是履約價；餅乾買權與公共治理對話為虛構。 |
| 生物與傳播 | 比例型 SIR 的三條常微分方程 | [MIT：Epidemic modeling II](https://computationalthinking.mit.edu/Fall24/homework/hw8/)。範例用小寫 s、i、r 表示比例；將它們重新命名為食慾狀態，是笑話設定。 |
| 資訊演算法 | 合併排序遞迴式與漸近複雜度 | [MIT 6.006 Recitation 3](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/1869dbf640ded6b31f1bd369d2001ef5_MIT6_006S20_r03.pdf)。範例取線性合併成本 n，並假設 n 為 2 的冪、基底成本為常數。 |
| 電機與控制 | 零初始電壓的 RC 步階響應、理想連續時間 PID | [MIT 控制課講義](https://ocw.mit.edu/courses/2-154-maneuvering-and-control-of-surface-and-underwater-vehicles-13-49-fall-2004/2609f8b1bdebe4566891080afe007f51_1349_notes.pdf)；RC 式以理想電阻、電容及振幅 V₀ 的步階輸入為前提。 |
| 化學結構與反應 | 乙醇鏈狀結構、苯的交替雙鍵環、離子電荷、沉澱式與酯化平衡 | [chemfig 官方套件](https://ctan.org/pkg/chemfig/)及 [Overleaf 化學排版文件](https://www.overleaf.com/learn/latex/Chemistry_formulae)。乙醇是 C₂H₆O、苯是 C₆H₆；酯化式兩側均為 C₄H₁₀O₃，沉澱式左右總電荷皆為零。 |
| 線性代數 | 帶數字的 2×2 矩陣乘法、4×4 置換矩陣乘餅乾向量、總數守恆 | 2×2 例題逐項核對，乘積為 [[4,4],[10,8]]。置換矩陣將 [C,G,Q,S] 改為 [S,C,G,Q]；輸入與輸出由同一份 CSV 生成，總數與片數多重集合不變。 |

式子之間沒有被推導成一套有效的「統一場論」。這個標題就是笑點；教學上用它們展示上下標、分數、希臘字母、偏導數、積分、化學式、分子結構、矩陣、自動編號和交叉引用。

第四頁另收錄六篇經典論文的公式，包含 Shannon、Transformer、GAN、VAE、DDPM 與 Sinkhorn；完整論文資料、原文式號與符號改寫見 [論文公式核對](CLASSIC-PAPERS.md)。

## 航太、氣候、語言學與迴歸

| 項目 | 來源與適用範圍 |
| --- | --- |
| 航太 | [MIT Strang Calculus：Motion Along a Curve](https://ocw.mit.edu/ans7870/textbooks/Strang/Edited/Calculus/12.3-12.4.pdf)。用 μ=GM、r 為中心到軌道的半徑，v=√(μ/r)、週期 2π√(r³/μ)。假設測試物質量遠小於中心質量、圓軌道、牛頓引力。 |
| 地科與氣候 | [MIT 12.007，Lecture 12，第 15 張投影片](https://ocw.mit.edu/courses/12-007-geobiology-spring-2013/7dcf987693d82894e2d4f1da1184d4d6_MIT12_007S13_Lec12.pdf)、[UCAR energy budget](https://scied.ucar.edu/learning-zone/how-climate-works/energy-budget)。全球平均吸收短波 (1-α)S₀/4 與有效黑體放射平衡；T_eff 是有效輻射溫度，不是地表溫度。σ_B 是 Stefan–Boltzmann 常數，與金融波動率 σ 區分。 |
| 語言學 | [forest](https://ctan.org/pkg/forest)、[gb4e](https://ctan.org/pkg/gb4e)。簡化 S/NP/VP 分析；DEF 為定冠詞、PST 為過去式。實作包含樹、逐詞註解、兩個例句與交叉引用。 |
| 經濟統計 | [statsmodels OLS](https://www.statsmodels.org/stable/examples/notebooks/generated/ols.html)。三個含截距模型，同樣 48 筆合成資料；傳統 OLS 標準誤、雙尾 t 檢定、p 值與 R² 由程式計算，星號不是手填。R／Stata 接法見下方文件。 |

### 合成資料與重算

`data/snack-study.csv` 以 Python Random 種子 20261208 產生 48 筆教學資料：等待分鐘均勻取整數 1–25、價格從 2–7 取值、現烤指標為 0／1；滿意度由 `7.5 - 0.07*wait - 0.20*price + 0.60*fresh + Normal(0,0.65²)` 產生並記錄到小數第三位。這些不是實際問卷，也不是為真實政策提供證據。

`scripts/build_regression.py` 每次讀取已保存的 CSV 重新估計，產生表格、觀測數巨集與未四捨五入的 JSON 結果。三欄依序為：等待時間；等待＋價格；等待＋價格＋現烤。`* p<.10`、`** p<.05`、`*** p<.01`，使用未四捨五入 p 值判定。

R [stargazer 手冊](https://cran.r-project.org/web/packages/stargazer/stargazer.pdf)與 Stata [esttab 官方文件](https://repec.sowi.unibe.ch/stata/estout/esttab.html)可接回既有分析流程；具體片段見 [迴歸表任務](../../guides/regression.md)。本次驗證的是 Python 路徑，沒有宣稱已執行 R 或 Stata。
