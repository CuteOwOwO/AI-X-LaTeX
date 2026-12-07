# 經濟統計：分析結果直接進表格

第五頁的三欄表格含係數、括號內標準誤、顯著性星號、觀測數與 R²。每次建置都從該版的 `data/snack-study.csv` 重跑 OLS，並產生 `regression-table.tex` 與保留未四捨五入數值的 `regression-results.json`。

```text
請讀 .agents/skills/report-latex/SKILL.md。
保留修改前結果，把 snack-study.csv 第一筆的 satisfaction 增加 1。
重新跑分析並編譯 PDF，確認係數、標準誤、p 值、星號與 R²
都是同一次分析的結果，不要手改表格數字。
再換回原資料，確認可以重現原表。
```

範例用 48 筆合成資料，三個模型都含截距，依序加入等待時間、價格、現烤指標。使用傳統 OLS 標準誤與雙尾 Student t 檢定；`* p<0.10`、`** p<0.05`、`*** p<0.01`，星號依未四捨五入的 p 值判定。這是模型比較練習，沒有真實受試者，也沒有因果結論。

預設路徑使用 Python [statsmodels OLS](https://www.statsmodels.org/stable/examples/notebooks/generated/ols.html)。先在虛擬環境安裝 `scripts/requirements.txt`，再執行建置。已使用 R 或 Stata 的人可以保留原分析流程，讓 LaTeX 載入匯出的表格。

## 已經用 R：stargazer

以下程式在 repo 根目錄執行，輸出到 `work/`，供你自己的報告載入；它不取代預設 Python 建置。

```r
d <- read.csv("examples/pokemon/data/snack-study.csv")
m1 <- lm(satisfaction ~ wait_minutes, data = d)
m2 <- lm(satisfaction ~ wait_minutes + price, data = d)
m3 <- lm(satisfaction ~ wait_minutes + price + fresh, data = d)
stargazer::stargazer(
  m1, m2, m3, type = "latex", header = FALSE, float = FALSE,
  out = "work/regression-r.tex", digits = 3,
  star.cutoffs = c(0.10, 0.05, 0.01)
)
```

## 已經用 Stata：esttab

需要先安裝提供 `esttab`、`eststo` 的 `estout` 套件。

```stata
import delimited "examples/pokemon/data/snack-study.csv", clear
eststo clear
eststo m1: regress satisfaction wait_minutes
eststo m2: regress satisfaction wait_minutes price
eststo m3: regress satisfaction wait_minutes price fresh
esttab m1 m2 m3 using "work/regression-stata.tex", replace ///
    booktabs se r2 b(3) se(3) star(* 0.10 ** 0.05 *** 0.01)
```

本次實際執行與核對的是 Python 路徑；上面兩段是依官方文件整理的 R／Stata 接法，尚未在此環境執行。真實研究若使用穩健或叢集標準誤，應從原模型匯出相同設定，並更新表下注解。

官方參考：[stargazer 手冊](https://cran.r-project.org/web/packages/stargazer/stargazer.pdf)、[esttab 文件](https://repec.sowi.unibe.ch/stata/estout/esttab.html)。
