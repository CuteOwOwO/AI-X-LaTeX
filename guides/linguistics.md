# 語言學：讓例句、逐詞註解與句法樹一起維護

範例第五頁有可修改的句法樹和語言學例句。請 agent：

```text
請讀 .agents/skills/report-latex/SKILL.md。
在範例第五頁的第一個例句之前，插入另一個完整例句與逐詞註解。
重新編譯，檢查原本兩個例句的編號和內文引用是否一起更新。
再把原句的名詞片語換成另一個，對應更新句法樹，讓我比較兩版。
```

現成範例在 `examples/pokemon/fields.tex`：`forest` 管理樹的節點與枝線，`gb4e` 管理例句環境與逐詞對齊，`\label`、`\ref` 管理編號與引用。`\noautomath` 關閉 gb4e 對底線等符號的全域自動數學處理，以免干擾其他公式。

範例採簡化的 S、NP、VP 分析；它不是唯一可用的句法理論。請依使用者的分析更新結構，別只換葉節點的字。逐詞註解應核對詞序、形態切分與縮寫；DEF 是定冠詞，PST 是過去式，不能把不同語言的形態硬湊成相同欄數。

共用頁面在 `examples/pokemon/fields.tex`，由主文件的 `\input` 載入；複製範例到自己的專案時，這個來源檔也要一起帶過去。

官方參考：[forest](https://ctan.org/pkg/forest)、[gb4e](https://ctan.org/pkg/gb4e)。
