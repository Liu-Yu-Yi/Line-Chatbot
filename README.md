# LINE Bot 3C 購物助手「3C 傑利鼠」

課堂團隊專題（5 人）｜開發期間：2025/06

> 本 repo 為個人整理的精簡版，保留核心架構：LINE Webhook、OpenAI 產品問答、願望清單。
> 完整版由 5 人團隊共同開發，功能列於下方供參考。

## 完整版功能（團隊專題）

使用者透過 6 格圖文選單點選功能，Bot 會引導輸入（例如選「查詢價格」後，再請使用者輸入裝置型號）。

| 圖文選單 | 指令 | 說明 |
| --- | --- | --- |
| 產品規格查詢 | 查詢裝置 | 查詢指定裝置的規格 |
| 產品價格查詢 | 查詢價格 | 查詢指定裝置的價格 |
| 產品比較 | 大車拼 | 比較多款產品 |
| 推薦產品 | 求推薦 | 依需求推薦產品 |
| 熱門排行 | 金榜題名 | 顯示熱門產品排行 |
| 產品評價 | 評價大師 | 彙整產品評價 |

- 購物車：「查看我的車車」、「移除＋產品名稱」、「清空購物車」
- 其他：「說明」顯示功能說明、「離開」終止目前流程

## 我的負責項目

- 設計 LINE 圖文選單：規劃 6 格版面與按鈕，每格對應一個查詢指令，讓使用者不用記指令就能操作
- 系統測試：於手機實測 6 項選單功能、購物車加入／查看／移除／清空、錯誤輸入及「說明」「離開」指令，共 13 個情境
- 問題回報與驗證：發現 4 項問題並回報後端組員，修正後重新測試
  - 回覆中的 Markdown 符號與連結語法未轉換，直接顯示在 LINE 上
  - 功能說明訊息重複發送
  - 等待使用者輸入型號時，誤把指令當成型號查詢
  - 查無產品時仍詢問是否加入清單

## 本 repo 內容（精簡版）

- 接收 LINE Webhook 並驗證簽章
- 一般問題交給 OpenAI（含網路搜尋）回答 3C 產品問題
- 願望清單：輸入「加入清單:產品名稱」加入、輸入「查看願望清單」查看

## 技術架構

| 項目 | 使用技術 |
| --- | --- |
| 後端框架 | Python Flask |
| 訊息串接 | LINE Messaging API（line-bot-sdk） |
| 自然語言回覆 | OpenAI API |
| 資料儲存 | JSON 檔案（每位使用者一份願望清單） |
| 部署 | Render + gunicorn |

## 專案結構

```
app.py                 # Flask 主程式，接收 LINE Webhook 並分派訊息
wsgi.py                # 部署進入點
modules/
  product_query.py     # 呼叫 OpenAI 回答產品問題
  wishlist.py          # 願望清單讀寫
  user_state.py        # 使用者對話狀態
data/wishlists/        # 願望清單資料
```

## 本地執行

1. 安裝套件：`pip install -r requirements.txt`
2. 建立 `.env`，填入下方三個環境變數
3. 啟動：`python app.py`
4. 用 ngrok 等工具將 `https://<網址>/callback` 設為 LINE Developers 的 Webhook URL

## 部署（Render）

- Build Command：`pip install -r requirements.txt`
- Start Command：`gunicorn wsgi:app`

## 環境變數

- `LINE_CHANNEL_SECRET`
- `LINE_CHANNEL_ACCESS_TOKEN`
- `OPENAI_API_KEY`
