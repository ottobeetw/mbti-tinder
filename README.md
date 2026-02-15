# MBTI Tinder 🎯

一個基於 MBTI 人格類型的配對應用，使用 FastAPI 構建。

## 快速部署到 Render

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/ottobeetw/mbti-tinder)

點擊上方按鈕即可一鍵部署！

## 本地開發

1. 安裝依賴：
```bash
pip install -r requirements.txt
```

2. 啟動應用：
```bash
uvicorn app.main:app --reload
```

3. 訪問：http://localhost:8000

## 技術棧

- **Backend:** FastAPI
- **Template Engine:** Jinja2
- **Static Files:** CSS
- **Python Version:** 3.12+

## API 文檔

部署後訪問 `/docs` 查看自動生成的 API 文檔。

## 部署指南

詳細部署步驟請參考 [DEPLOY_RENDER.md](DEPLOY_RENDER.md)
