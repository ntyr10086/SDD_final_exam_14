# AI 宿舍報修系統

宿舍住戶用一句話描述問題，系統請 AI 判斷問題類別、緊急程度和棟別，建立報修單存進 SQLite。管理員可以查詢報修單、更新處理狀態。

## 執行方式

1. 安裝套件：`pip install -r requirements.txt`
2. 把 `.env.example` 複製成 `.env`，填入自己的 `GROQ_API_KEY`。
3. 啟動：`python ui.py`，再用瀏覽器打開畫面上顯示的網址。

沒有 key 時，把 `.env` 裡的 `USE_FAKE_AI` 改成 `1`，就會改用假的 AI。

`.env` 已列在 `.gitignore`，絕對不能 commit。
## 系統架構

| 檔案 | 職責 |
| --- | --- |
| `config.py` | 設定：各種清單、字數上限、模型名稱、資料庫檔名 |
| `ai_parser.py` | AI 呼叫與解讀：讀取 API key、呼叫 Groq、整理回覆、假的 AI |
| `repository.py` | 資料：所有 SQL |
| `service.py` | 應用邏輯：檢查與訊息、排序規則、「已完成不能再改」 |
| `ui.py` | 介面：Gradio 畫面 |