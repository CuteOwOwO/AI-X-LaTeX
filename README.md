[![卡拉卡拉、騎拉帝納、沼王與盾甲龍的田野調查](assets/report-page-1.png)](examples/pokemon/main.pdf)

[開啟完整 PDF（5 頁）](examples/pokemon/main.pdf) · [查看 LaTeX 原始碼](examples/pokemon/main.tex)

# 用 AI，把你的報告排成這樣

四隻寶可夢分好了十片樹果餅乾的配額，卻等不到外送。卡拉卡拉封存證物，騎拉帝納懷疑送錯維度，沼王和盾甲龍也加入調查。五頁之後，化學式、矩陣、句法樹、迴歸表都有了，午餐還沒有。

這個 repo 讓你拿一份舊報告，試著請 AI 幫忙排版。有 VS Code 之類的編輯器，再加上能讀寫檔案、跑指令的 agent，就可以開始。先做一兩頁，看看效果。

## 先做測試

1. 下載並開啟這個 repo，把舊報告放進 `input/`。PDF、Word、文字或 LaTeX 專案都可以；原始圖片也一起放進來。
2. 貼給 agent：

```text
請讀取 .agents/skills/report-latex/SKILL.md。
用 input/ 裡的舊報告，先選 1～2 頁做成 LaTeX 並編譯 PDF。
先保留內容，讓我看過結果；環境設定和編譯請協助處理。
如果我還沒放報告，就先編譯 examples/pokemon/main.tex 給我看。
```

打開新 PDF，跟原文比一比：字有沒有漏、數字有沒有變、公式對不對。先看這一兩頁，就知道值不值得繼續。

## 再用一句話改改看

「兩張圖並排。」「標題小一點。」「把表格調整到一頁內。」

請 agent 依你的要求修改並重新產生 PDF。成功修改一次後，再試自動化：

- **公式**：插入一條公式，讓編號與內文引用一起更新。
- **化學**：在範例第二頁的下午茶成分中插入一個化合物，檢查各處編號。另有 [化學小測試](guides/chemistry.md)。
- **數據**：修改餅乾分配數據，重新產生表格與圖表。
- **矩陣**：修改餅乾數據，再看第三頁的輸入向量和乘法結果是否一起更新。
- **論文公式**：第四頁包含 Attention、GAN、VAE、DDPM 與最優傳輸；Shannon 熵也會隨餅乾資料更新。
- **語言學**：在第五頁的例句前插入一句，檢查句法樹、逐詞註解和例句引用。另有 [語言學小測試](guides/linguistics.md)。
- **經濟統計**：修改合成資料，重跑分析，檢查三欄係數、標準誤、星號和 R²。另有 [迴歸表小測試](guides/regression.md)，含 R `stargazer` 與 Stata `esttab` 的入口。

最後再把確認過的版面套用到整份報告，留下自己的模板。

原始報告放 `input/`，做好的檔案放 `work/`。這兩個資料夾裡的使用者檔案不會跟著 Git 上傳。

<details>
<summary>看另外四頁：化學、矩陣、水文、經典公式、語言學與迴歸表</summary>

[![第 2 頁](assets/report-page-2.png)](examples/pokemon/main.pdf)

[![第 3 頁](assets/report-page-3.png)](examples/pokemon/main.pdf)

[![第 4 頁](assets/report-page-4.png)](examples/pokemon/main.pdf)

[![第 5 頁](assets/report-page-5.png)](examples/pokemon/main.pdf)

</details>

<details>
<summary>範例如何重新建置？</summary>

請 agent 在 Python 環境安裝 `scripts/requirements.txt`，再執行 `python scripts/build_demo.py --preview`。需要 Tectonic 或 XeLaTeX，以及用來產生預覽的 Poppler。

預設編譯 `examples/pokemon/`。`data/cookies.csv` 控制餅乾表格、圖表、矩陣與熵；`data/snack-study.csv` 控制第五頁的迴歸表。程式會重跑分析、編譯 PDF，再把頁面渲染到 `assets/`。

原 AI 娘版保留在 `examples/ai-girls/`，可用 `--example ai-girls` 編譯，預覽存於 `assets/ai-girls/`。

</details>

<details>
<summary>範例來源與測試紀錄</summary>

角色分工、台詞與數據均為教學創作。角色圖引自台灣寶可夢官方圖鑑，來源見 [素材紀錄](examples/pokemon/IMAGE-PROMPTS.md)。

各領域公式與展示功能見 [來源說明](examples/pokemon/SOURCES.md)。

第四頁的六篇經典論文、原文式號與符號對照見 [論文公式核對](examples/pokemon/CLASSIC-PAPERS.md)。

舊版曾請 Luna 小 agent 從下載開始測過一次：[實測與前後對照](docs/validation/luna-20261205.md)。這次的寶可夢版另外做了[編譯、例句編號與資料重算檢查](docs/validation/pokemon-20261208.md)。

採用 [ICLR 2026 官方模板](https://iclr.cc/Conferences/2026/AuthorGuide)的版式。

</details>
