# 部署到 Render

## 方式一：一鍵部署（推薦）

點擊此連結：
https://render.com/deploy?repo=https://github.com/ottobeetw/mbti-tinder

系統會自動讀取 `render.yaml` 配置並部署。

## 方式二：手動部署

1. 前往 https://dashboard.render.com/
2. 點擊 "New" → "Web Service"
3. 連接 GitHub 帳號並選擇 `mbti-tinder` repo
4. 配置如下：
   - **Name:** mbti-tinder
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Python Version:** 3.14（在 Environment Variables 設定）
5. 點擊 "Create Web Service"

## 部署時間

首次部署約需 3-5 分鐘。完成後會獲得類似以下的 URL：
- `https://mbti-tinder.onrender.com`
- `https://mbti-tinder-xxxx.onrender.com`

## 檢查狀態

部署完成後測試端點：
- 主頁：`https://your-app.onrender.com/`
- API 文檔：`https://your-app.onrender.com/docs`

## 疑難排解

如果部署失敗，檢查 Render logs：
- Dashboard → 你的服務 → Logs

常見問題：
- Python 版本不符：確認 Render 支援 Python 3.14（可能需要降到 3.12）
- Port 錯誤：確保使用 `$PORT` 環境變數
