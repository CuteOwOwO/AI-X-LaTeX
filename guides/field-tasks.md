# 從你的真實麻煩，選一個小測試

以下是候選任務。先對照使用者原本的工作方式，選一個可驗證的改善，完成後再擴大範圍。

| 任務 | 可以對 agent 說 | 怎麼驗證 |
| --- | --- | --- |
| 公式編號 | 插入一條公式後，更新後面的編號與內文引用。 | 比較插入前後 PDF，核對每個引用。 |
| 化學編號 | 幫我的化合物或反應式建立自動編號。 | 依 [化學任務](chemistry.md) 做插入測試。 |
| 數字與單位 | 統一這張表的單位與小數呈現，保留原始數據。 | 對照原值；格式造成的四捨五入要說明。 |
| 分析結果表格 | 用這份實際分析輸出產生報告表格。 | 改一個輸入值或提供新版輸出，重跑並比對表格。 |
| 語言學例句 | 對齊這幾個例句的逐詞註解，並加入自動編號與引用。 | 中間插入例句，核對編號與註解對齊。 |
| 句法樹 | 依我的句法分析畫出樹，修改名詞片語後同步更新例句。 | 核對節點、支配關係與葉節點詞序；見 [語言學測試](linguistics.md)。 |
| 經濟統計迴歸表 | 直接用模型結果產生係數、標準誤、星號與 R²。 | 改資料後重跑，與未四捨五入結果核對；見 [迴歸表測試](regression.md)。 |
| 文獻格式 | 使用我提供的文獻資料建立引用與書目。 | 新增、移除引用後重新編譯，核對資料與格式。 |

## 給 agent 的工具索引

按需要查閱目前官方文件，選擇環境可用的工具：

- [LaTeX 官方入門](https://www.latex-project.org/get/)
- [chemnum：化合物編號](https://ctan.org/pkg/chemnum)
- [chemmacros：化學排版與反應式環境](https://ctan.org/pkg/chemmacros)
- [siunitx：數字、單位與表格對齊](https://ctan.org/pkg/siunitx)
- [ExPex：語言學例句與逐詞註解](https://ctan.org/pkg/expex)
- [forest：句法樹](https://ctan.org/pkg/forest)、[gb4e：例句與逐詞註解](https://ctan.org/pkg/gb4e)
- [stargazer：R 迴歸表](https://cran.r-project.org/web/packages/stargazer/stargazer.pdf)、[esttab：Stata 迴歸表](https://repec.sowi.unibe.ch/stata/estout/esttab.html)
- [biblatex：書目與引用](https://ctan.org/pkg/biblatex)

使用者不必先選套件。你要根據需求完成最小範例、實際編譯並檢查結果；需要配合的分析程式、資料來源與圖片來源一併記錄。
