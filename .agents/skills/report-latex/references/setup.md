# 首次設定：依 Luna 的乾淨 Linux 實測補充

本文件供 agent 在缺少編譯器、中文字型或首次編譯失敗時讀取。先依使用者的系統與既有工具選擇方法；以下具體路徑在 Linux x86_64、Tectonic 0.17.0 實測。Windows 與 macOS 請另依官方文件設定，不把本次 Linux 結果當成跨平台驗證。

## 編譯器先確認能執行

可由 [Tectonic 官方安裝頁](https://tectonic-typesetting.github.io/en-US/install.html) 或 [官方 releases](https://github.com/tectonic-typesetting/tectonic/releases) 取得合適版本。下載到使用者可寫位置並解壓後，先執行 `tectonic --version`，再進行完整文件編譯。

這次實測在較舊的 glibc 系統使用 GNU release 時出現 `GLIBC_2.36`、`GLIBC_2.38`、`GLIBC_2.39 not found`。同版的 `x86_64-unknown-linux-musl` binary 可在測試環境執行。遇到相同錯誤時，依系統架構選相容 release，無須為此升級系統的 libc。

安裝於使用者自己的工具目錄即可；確保啟動 Python 建置程式的同一個 process 能在 PATH 找到 binary。

## 繁體中文使用靜態字型

範例優先使用 Noto Serif CJK TC 與 Noto Sans CJK TC。沒有現成字型時，可從 [Noto CJK 官方專案](https://github.com/notofonts/noto-cjk) 安裝 TraditionalChinese 的靜態 OTF：

- `Serif/OTF/TraditionalChinese/NotoSerifCJKtc-Regular.otf`
- `Serif/OTF/TraditionalChinese/NotoSerifCJKtc-Bold.otf`
- `Sans/OTF/TraditionalChinese/NotoSansCJKtc-Regular.otf`
- `Sans/OTF/TraditionalChinese/NotoSansCJKtc-Bold.otf`

依平台放在使用者字型目錄。Linux 本次使用 `~/.local/share/fonts/`，安裝後以 `fc-cache` 更新並確認 family name 可被找到。取得檔案時保留官方專案的字型授權資訊；不要拿字型所在的 HTML 頁面當作字型檔下載。

這次實測中，`*-VF.otf` 變動字型被 fontconfig 找到，卻在 Tectonic 的 xdvipdfmx 階段出現 `PS OpenType but no CFF table`、`Invalid font`。改用上述靜態 Regular/Bold OTF 後成功。僅看到字型名稱，不代表 PDF 已能輸出。

無字型的回歸測試還發現：Fandol 即使以 `.otf` 檔名載入成功，本範例仍有多個繁體中文字缺字。因此範例在缺少 Noto Serif / Sans CJK TC 時會明確停止並指向本指引；請先安裝上述靜態字型，不能把缺字 PDF 當成完成。這是需要 agent 協助的環境設定，不需要使用者先懂字型套件。

## 首次下載與交付

範例第五頁會重跑 OLS。先確認執行建置的 Python 環境可載入 `statsmodels`；缺少時在使用者可寫的虛擬環境安裝 `scripts/requirements.txt`。例如 Linux／macOS：

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements.txt
.venv/bin/python scripts/build_demo.py --preview
```

Windows 使用對應的 `.venv\Scripts\python.exe`。依使用者現有 Python 環境調整，不覆寫系統 Python。原 AI 娘版不需 Python 統計套件，使用 `--example ai-girls`。

Tectonic 首次編譯可能下載格式檔、套件和字型，觀察 log 是否持續前進；已安裝後再次編譯可使用快取。將首次設定耗時和後續修改耗時分開記錄。

先用 `python scripts/build_demo.py` 產生 PDF；需要 README 圖片才加 `--preview`，後者另需 Poppler。交付前核對真正新產生的 PDF、內容與缺字，別把下載包附帶的 PDF 計為此次編譯成果。
