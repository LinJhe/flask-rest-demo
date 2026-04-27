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

如果你的 MySQL root 沒有設定密碼，可以寫成：

```env
DATABASE_URL=mysql+pymysql://root:@localhost:3306/demo
```

> 注意：`.env.local` 不應該上傳到 GitHub。

---

## Database Setup

請先確認 MySQL 已經啟動。

如果你是 macOS 並使用 Homebrew 安裝 MySQL，可以使用：

```bash
brew services start mysql
```

進入 MySQL：

```bash
mysql -u root -p
```

如果 root 沒有密碼，可以使用：

```bash
mysql -u root
```

建立資料庫：

```sql
CREATE DATABASE IF NOT EXISTS demo DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

確認資料庫是否建立成功：

```sql
SHOW DATABASES;
```

離開 MySQL：

```sql
exit;
```

---

## Installation

### 1. 建立虛擬環境

```bash
python -m venv .env
```

### 2. 啟動虛擬環境

macOS / Linux：

```bash
source .env/bin/activate
```

Windows：

```bash
.env\Scripts\activate
```

### 3. 安裝套件

```bash
pip install -r requirements.txt
```

### 4. 建立 `.env.local`

在專案根目錄建立 `.env.local`：

```env
DATABASE_URL=mysql+pymysql://root:your_password@localhost:3306/demo
```

如果 MySQL root 沒有密碼：

```env
DATABASE_URL=mysql+pymysql://root:@localhost:3306/demo
```

### 5. 執行資料庫遷移

```bash
flask --app restdemo:create_app db upgrade
```

### 6. 啟動 Flask server

```bash
flask --app restdemo:create_app run
```

啟動成功後，終端機會顯示：

```text
Running on http://127.0.0.1:5000
```

---

## API Routes

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | 測試 API 是否正常 |
| GET | `/users` | 取得所有使用者 |
| GET | `/user/<username>` | 取得指定使用者 |
| POST | `/user/<username>` | 新增使用者 |
| PUT | `/user/<username>` | 更新使用者 |
| DELETE | `/user/<username>` | 刪除使用者 |

---

## Example Usage

### Check API status

```bash
curl http://127.0.0.1:5000/
```

### Get all users

```bash
curl http://127.0.0.1:5000/users
```

如果目前資料庫沒有使用者資料，可能會回傳：

```json
[]
```

### Create a user

```bash
curl -X POST http://127.0.0.1:5000/user/vance
```

> 實際是否需要額外傳入 password、email 等欄位，取決於 `restdemo/resource/user.py` 裡的 API 實作。

### Get a specific user

```bash
curl http://127.0.0.1:5000/user/vance
```

### Update a user

```bash
curl -X PUT http://127.0.0.1:5000/user/vance
```

### Delete a user

```bash
curl -X DELETE http://127.0.0.1:5000/user/vance
```

---

## Development Commands

查看 Flask routes：

```bash
flask --app restdemo:create_app routes
```

執行資料庫 migration：

```bash
flask --app restdemo:create_app db upgrade
```

啟動開發伺服器：

```bash
flask --app restdemo:create_app run
```

停止伺服器：

```text
Control + C
```

---

## Git Ignore Policy

本專案不應該上傳以下本機檔案或資料夾：

```text
.env/
.env.local
instance/
*.db
__pycache__/
*.pyc
.DS_Store
.vscode/
```

建議 `.gitignore` 至少包含：

```gitignore
# Python virtual environment
.env/
.venv/
venv/

# Environment variables
.env.local
.env.production

# Python cache
__pycache__/
*.pyc
*.pyo

# Flask / local database files
instance/
*.db

# macOS
.DS_Store

# VS Code
.vscode/
```

---

## Security Notes

請勿將以下資訊上傳到公開 GitHub Repository：

- MySQL 帳號密碼
- `.env.local`
- 本機資料庫檔案
- 虛擬環境資料夾
- 快取檔案

資料庫連線字串應使用環境變數管理，例如：

```python
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL",
    "sqlite:///demo.db"
)
```

---

## Project Purpose

此專案主要用於練習：

- Flask API 開發
- RESTful API 設計
- MySQL 資料庫連線
- SQLAlchemy ORM
- Flask-Migrate 資料庫遷移
- GitHub 專案整理與作品集呈現

---

## Notes

此專案為本機開發與學習用途，尚未針對正式 production deployment 進行完整設定。

若要部署到正式環境，建議進一步加入：

- Production WSGI server，例如 Gunicorn
- 更完整的錯誤處理
- API request validation
- Authentication / Authorization
- Logging
- Dockerfile
- CI/CD workflow# flask-rest-demo
