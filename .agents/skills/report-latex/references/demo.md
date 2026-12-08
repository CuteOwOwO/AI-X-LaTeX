# 維護完整寶可夢展示

這是使用者指定查看、重建或修改完整範例時的參考。第一次裝環境用 `examples/minimal/main.tex` 即可，無須先跑這份五頁展示。

## 重建

在有 Python 的虛擬環境安裝 `scripts/requirements.txt`，於 repo 根目錄執行：

```sh
python scripts/build_demo.py
```

程式重算資料並產生 `examples/pokemon/main.pdf`。需要更新 README 的兩張預覽時才加 `--preview`，另需 Poppler；輸出為 `assets/report-page-1.png`、`assets/report-page-5.png`。

## 檔案對應

- `examples/pokemon/main.tex`：五頁主文件；最後一頁載入同資料夾的 `fields.tex`。
- `data/cookies.csv`：C、G、Q、S 依序是卡拉卡拉、騎拉帝納、沼王、盾甲龍的預定配額。建置程式產生 `data/results.tex`，一起更新表格、圖、正文、置換矩陣和 Shannon 熵。
- `data/snack-study.csv`：合成滿意度資料；`scripts/build_regression.py` 重跑三組 OLS，輸出表格、觀測數巨集和未四捨五入的 JSON 結果。係數、標準誤、p 值、星號、R² 必須來自同次分析。
- [公式與資料來源](../../../../examples/pokemon/SOURCES.md)、[經典論文對照](../../../../examples/pokemon/CLASSIC-PAPERS.md)、[插圖來源](../../../../examples/pokemon/ARTWORK.md)。

保留角色分工、訂單未送出的故事主線與正式論文版式。公式維持數學意義，不把創作旁白歸為原作者的主張，也不把展示式子說成已做的新模型實驗。官方樣式檔保持原文；角色插圖保留來源。

PDF 不放 repo／agent 操作說明，來源集中放 Markdown。README 只放封面和語言學／迴歸頁，再接三步驟教學；其餘內容從完整 PDF 查看。
