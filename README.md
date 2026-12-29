# AI 宿舍報修系統

宿舍住戶用一句話描述問題，系統請 AI 判斷問題類別、緊急程度和棟別，建立報修單存進 SQLite。管理員可以查詢報修單、更新處理狀態。

## 執行方式

1. 安裝套件：`pip install -r requirements.txt`
2. 把 `.env.example` 複製成 `.env`，填入自己的 `GROQ_API_KEY`。
3. 啟動：`python ui.py`，再用瀏覽器打開畫面上顯示的網址。

沒有 key 時，把 `.env` 裡的 `USE_FAKE_AI` 改成 `1`，就會改用假的 AI。

`.env` 已列在 `.gitignore`，絕對不能 commit。
