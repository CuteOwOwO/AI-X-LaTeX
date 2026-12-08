[![寶可夢研究員的餅乾調查](assets/report-page-1.png)](examples/pokemon/main.pdf)

[![語言學例句、句法樹與迴歸表](assets/report-page-5.png)](examples/pokemon/main.pdf)

[完整 PDF（5 頁）](examples/pokemon/main.pdf) · [原始碼](examples/pokemon/main.tex)

# 別再用word打報告啦 試試看LaTeX吧

下載這個 repo，用 VS Code 之類的編輯器打開，接著把下面的話貼給你的 agent。

1. **裝好環境，先做個小範例**

   ```text
   請讀 .agents/skills/report-latex/SKILL.md，幫我裝好環境，
   先做一份簡單的中文 LaTeX 報告，編譯成 PDF 給我看。
   ```

2. **拿自己的舊報告改改看**

   把舊報告放進 `input/`，再說：

   ```text
   用我放進去的報告，先挑一兩頁改成 LaTeX，保留原本內容。
   ```

   看過 PDF 後，可以接著說：「兩張圖並排」「把表格縮到一頁」「公式幫我自動編號」。

3. **開始真正寫**

   ```text
   我要寫一份關於＿＿的報告。先幫我列大綱，再逐節寫成 LaTeX。
   ```

做好的檔案放在 `work/`。詳細步驟交給 [agent 指引](.agents/skills/report-latex/SKILL.md)。

範例是寶可夢同人創作，資料為合成。[插圖來源](examples/pokemon/ARTWORK.md) · [公式與資料來源](examples/pokemon/SOURCES.md)
