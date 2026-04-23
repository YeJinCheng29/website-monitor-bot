# Website Monitor Bot

Website Monitor Bot 是一個網站監測專案，目標是透過 Telegram Bot 操作網站掃描功能，並在後續整合 PostgreSQL、排程任務、測試流程與 AI 報告摘要。

## Current Version

目前版本完成第一階段：FastAPI 網站掃描 API。

## Features

- Health check API
- Website scan API
- 回傳 HTTP status code
- 回傳 response time
- 擷取 HTML title
- 錯誤處理
- pytest 測試

## Tech Stack

- Python
- FastAPI
- Uvicorn
- httpx
- BeautifulSoup4
- pytest

## Project Structure

```text
website-monitor-bot/
├── app/
│   ├── main.py
│   ├── schemas/
│   │   └── scan_schema.py
│   └── services/
│       └── scan_service.py
├── tests/
│   ├── test_health_api.py
│   └── test_scan_service.py
├── .gitignore
├── README.md
└── requirements.txt