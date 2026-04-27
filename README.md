# Flask REST Demo

這是一個使用 **Flask** 建立的 RESTful API 練習專案，整合 **Flask-RESTful、SQLAlchemy、Flask-Migrate、MySQL**，主要用來練習後端 API 設計、資料庫連線、資料表遷移與基本 CRUD 流程。

本專案適合作為 Python Flask 後端開發的入門作品，可展示基本的 API 開發、ORM 操作與 MySQL 整合能力。

---

## Features

- 使用 Flask 建立 Web API
- 使用 Flask-RESTful 管理 API Resource
- 使用 SQLAlchemy ORM 操作資料庫
- 使用 Flask-Migrate / Alembic 管理資料庫遷移
- 使用 MySQL 作為資料庫
- 使用 `.env.local` 管理本機資料庫連線字串
- 提供 User API 基本 CRUD 路由

---

## Tech Stack

- Python
- Flask
- Flask-RESTful
- SQLAlchemy
- Flask-Migrate
- Alembic
- MySQL
- PyMySQL
- python-dotenv

---

## Project Structure

```text
flask-rest-demo/
├── migrations/
│   ├── versions/
│   ├── alembic.ini
│   ├── env.py
│   └── README
├── restdemo/
│   ├── model/
│   │   ├── __init__.py
│   │   ├── demo.py
│   │   └── user.py
│   ├── resource/
│   │   ├── __init__.py
│   │   ├── hello.py
│   │   └── user.py
│   └── __init__.py
├── requirements.txt
├── README.md
└── .gitignore
```
---

## Environment Variables

請在專案根目錄建立 `.env.local` 檔案，用來存放本機資料庫連線設定。

```env
DATABASE_URL=mysql+pymysql://root:your_password@localhost:3306/demo
```