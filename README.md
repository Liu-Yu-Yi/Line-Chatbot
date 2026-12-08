# LINE Bot 3C 購物助手

課堂團隊專題（5 人）｜開發期間：2025/06｜2026/05 整理上傳至 GitHub

透過 LINE 與使用者對話，提供 3C 產品諮詢與個人願望清單。

## 功能

- **3C 產品諮詢**：直接輸入問題（規格、價格、產品比較），由 OpenAI API 搭配網路搜尋回答
- **願望清單**：輸入「加入清單:產品名稱」加入，輸入「查看願望清單」查看
- **LINE 圖文選單**：常用功能以按鈕呈現，點選即可使用

## 我的負責項目

- 設計並建置 LINE 圖文選單（Rich Menu），將常用功能整理成按鈕入口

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
