# 跨領域餅乾論文：原梗與公式來源

這份範例把流傳笑話改寫成虛構的 AI 娘下午茶研究。人物台詞不是歷史紀錄，餅乾定價、白飯本位與食慾傳播也不是實證研究。各領域公式保留標準形式，跨領域對應和故事則是創作。

## 科學家串場笑話

- [海森堡、薛丁格與歐姆一起被攔車：2015 年流傳版本](https://www.reddit.com/r/Jokes/comments/2tm2ub/heisenberg_schrodinger_and_ohm_are_in_a_car/)。範例保留「位置／動量、開盒、抗拒」三個雙關，改為點心調查情境。
- [科羅拉多州立大學 CNS Learning Community 2014 年 10 月通訊](https://cnslc.colostate.edu/wp-content/uploads/sites/21/2012/02/Oct_2014_Newsletter.pdf)：收錄牛頓站在一平方公尺中、自稱帕斯卡的躲貓貓笑話。
- [Reed College 經濟課講義](https://www.reed.edu/economics/parker/201/lecture_pdfs/Econ_201_11-13.pdf)：包含經濟學家「先假設有開罐器」的笑話。範例另創作成餅乾與金融商品的對話。

上面是可查閱的流傳版本，不主張它們是笑話的最初出處。

## 公式與展示重點

| 領域 | LaTeX 中的內容 | 參考 |
| --- | --- | --- |
| 物理 | 壓力單位、位置與動量的不確定關係 | [科學家笑話的單位梗](https://cnslc.colostate.edu/wp-content/uploads/sites/21/2012/02/Oct_2014_Newsletter.pdf)；不確定關係使用位置與動量的標準差形式。 |
| 機率統計 | 取得率、貝氏後驗與全機率分母 | [MIT 18.600：Bayes' formula and independence](https://ocw.mit.edu/courses/18-600-probability-and-random-variables-fall-2019/e60dfbb84cabd6c7054ebed7e10975ab_MIT18_600F19_lec7.pdf)。取得率是比例，並非統計檢定的 p 值。 |
| 化學與熱力學 | 化合物編號、蔗糖完全氧化配平式、恆溫自由能關係 | [OpenStax Chemistry 2e：Free Energy](https://openstax.org/books/chemistry-2e/pages/16-4-free-energy)。反應式兩側各有 C=12、H=22、O=35，另以原子數核對配平。 |
| 金融 | 無股息 Black–Scholes PDE、歐式買權到期支付 | [Nicolas Privault：Black–Scholes PDE 課程講義](https://personal.ntu.edu.sg/nprivault/MA5182/black-scholes-pde.pdf)。模型中的 V 是買權價值，S 是標的現價，K 是履約價；白飯結算的故事為虛構。 |
| 生物與傳播 | 比例型 SIR 的三條常微分方程 | [MIT：Epidemic modeling II](https://computationalthinking.mit.edu/Fall24/homework/hw8/)。範例用小寫 s、i、r 表示比例；將它們重新命名為食慾狀態，是笑話設定。 |
| 資訊演算法 | 合併排序遞迴式與漸近複雜度 | [MIT 6.006 Recitation 3](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/1869dbf640ded6b31f1bd369d2001ef5_MIT6_006S20_r03.pdf)。範例取線性合併成本 n，並假設 n 為 2 的冪、基底成本為常數。 |
| 電機與控制 | 零初始電壓的 RC 步階響應、理想連續時間 PID | [MIT 控制課講義](https://ocw.mit.edu/courses/2-154-maneuvering-and-control-of-surface-and-underwater-vehicles-13-49-fall-2004/2609f8b1bdebe4566891080afe007f51_1349_notes.pdf)；RC 式以理想電阻、電容及振幅 V₀ 的步階輸入為前提。 |
| 化學結構與反應 | 乙醇鏈狀結構、苯的交替雙鍵環、離子電荷、沉澱式與酯化平衡 | [chemfig 官方套件](https://ctan.org/pkg/chemfig/)及 [Overleaf 化學排版文件](https://www.overleaf.com/learn/latex/Chemistry_formulae)。乙醇是 C₂H₆O、苯是 C₆H₆；酯化式兩側均為 C₄H₁₀O₃，沉澱式左右總電荷皆為零。 |
| 線性代數 | 帶數字的 2×2 矩陣乘法、4×4 置換矩陣乘餅乾向量、總數守恆 | 2×2 例題逐項核對，乘積為 [[4,4],[10,8]]。置換矩陣將 [D,G,C,M] 改為 [M,D,G,C]；輸入與輸出由同一份 CSV 生成，總數與片數多重集合不變。 |

式子之間沒有被推導成一套有效的「統一場論」。這個標題就是笑點；教學上用它們展示上下標、分數、希臘字母、偏導數、積分、化學式、分子結構、矩陣、自動編號和交叉引用。

第四頁另收錄六篇經典論文的公式，包含 Shannon、Transformer、GAN、VAE、DDPM 與 Sinkhorn；完整論文資料、原文式號與符號改寫見 [論文公式核對](CLASSIC-PAPERS.md)。
