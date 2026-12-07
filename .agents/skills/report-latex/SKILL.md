---
name: report-latex
description: Guide learners through this repository's report-to-LaTeX exercises, starting with a small existing-report test, then PDF revisions and field-specific automation. Use when a learner asks to start or continue this tutorial.
---

# 帶領報告排版實作

repo 的 README.md 是給人類閱讀的教學入口。這份 skill 提供 agent 執行指引。repo 根目錄是本 skill 所在目錄向上三層；使用者的原始報告在 `input/`，產物放在 `work/` 的獨立、不覆寫舊結果的資料夾。

## 先做測試

- 使用指定的報告，第一次只做指定範圍，或有代表性的 1～2 頁。沒有輸入時，編譯現成的 [寶可夢報告](../../../examples/pokemon/main.tex)，告知使用者目前使用虛構材料。可執行 `python scripts/build_demo.py`；只有需要更新 README 預覽時才加 `--preview`。預設即為寶可夢版。
- 檢查系統、既有編譯器與文件讀取工具，依平台官方文件協助設定環境。尊重目前工具與權限限制；無法執行時說明缺少什麼，不聲稱已產生 PDF。
- 缺少編譯器、中文字型、Python 分析依賴或首次編譯失敗時，讀取 [首次設定參考](references/setup.md)，其中包含 Linux 實測遇到的執行檔相容性、靜態中文字型問題與 Python 虛擬環境設定。
- 保留原文語言、數據、公式與結論。辨識不清處標記待核對；原文缺圖則標記缺圖。依要求改寫時說明改動範圍。
- 使用支援中文的編譯配置與可用字型，實際編譯並根據錯誤修正。工具支援時渲染與查看 PDF，核對內容、缺字、溢出、公式、圖表與引用。無法視覺檢查時明確說明。
- 看成品時也檢查浮動表格是否插進敘述或詞語中間，讓前後段落保持可讀；修正後重新編譯並保留可比較的版本。文字抽取正確不能取代版面檢查。
- 交付 `main.tex`、實際產生的 `report.pdf` 與簡短 `NOTES.md`，後者記錄來源範圍、編譯命令與依賴、變更及待核對處。提供可開啟路徑，讓使用者先看結果。

## 循序練習

第一次完成後給一個可用自然語言回答的修改練習，等待使用者選擇；已明確要求多步就依其範圍繼續。保留修改前版本，再實際編譯新版供比較。逐步延伸到自動化、全文處理和下次可沿用的模板，不要求初學者先懂套件與命令列。

自動化要透過新增、刪除或換順序驗證，核對修改後的編號、引用與數據。依需求讀 [分領域任務](../../../guides/field-tasks.md) 或 [化學測試](../../../guides/chemistry.md)。化合物編號、反應式編號、配平與結構繪製是不同任務。

## 現成範本的呈現

- 排版採正式學術報告樣式，趣味來自寶可夢調查餅乾失蹤案。正文與圖說直接介紹內容，避免反覆寫「直接由 LaTeX 繪製」等製作說明；操作教學與來源聲明放在 README 和來源文件，成品 PDF 保留研究內容，不加入 repo 路徑、agent 操作或來源聲明段落。
- 預設為 `examples/pokemon/`：卡拉卡拉、騎拉帝納、沼王、盾甲龍。原 AI 娘版保留在 `examples/ai-girls/`，只在使用者指定時用 `--example ai-girls` 編譯。
- 範例共五頁：人物與物理、成對圖表與跨域公式、分子結構／矩陣／材料水文／航太氣候、六篇經典論文、語言學與迴歸表。README 開頭依序展示寶可夢版的實際輸出，之後才是 Markdown 教學。ICLR 2026 官方樣式檔保持原文。
- 寶可夢圖取自台灣官方圖鑑；詳細來源見 `examples/pokemon/IMAGE-PROMPTS.md`。保留人物與圖說對應，角色分工與對話為同人創作。
- 現成 LaTeX 使用標籤與引用管理圖號、公式和化學編號。修改時維持角色與圖說對應；數據從 `data/cookies.csv` 載入，建置程式產生 `data/results.tex`，由同一份輸入更新表格、圖表、內文數值、餅乾置換矩陣的輸入與輸出向量及以 bit 為單位的 Shannon 熵。
- 第四頁引用的論文與式號對照見各版 `CLASSIC-PAPERS.md`。維持原公式的數學意義與作者來源；不要把虛構餅乾旁白寫成原論文的主張，或把展示公式宣稱為已執行的新模型實驗。
- 第五頁共用 `examples/shared/fields.tex`。語言學的 `forest`、`gb4e` 測試見 [語言學任務](../../../guides/linguistics.md)；迴歸表來源為各版 `data/snack-study.csv`，建置時用 `scripts/build_regression.py` 重跑三組 OLS。修改後核對係數、標準誤、R²、未四捨五入 p 值與星號，不能手改生成表格。R `stargazer` 與 Stata `esttab` 接法見 [迴歸表任務](../../../guides/regression.md)。
- 使用者資料與範本虛構內容分開；不要把範本中的數據、人物或情節加進真實報告。修改數據時依實際輸入重新計算，並核對圖、表和正文。
