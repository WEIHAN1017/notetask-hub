# NoteTask Hub

## 專案簡介

NoteTask Hub 是一個結合筆記與待辦任務的全端網頁應用程式。使用者可以建立筆記，並在每篇筆記底下新增任務，適合用來管理學習紀錄、專題進度與待辦事項。

本專案主要用於練習全端 Web 開發流程，包含前端、後端、資料庫、Docker Compose 與 GitHub 版本控制。

---

## 技術棧

* Frontend: React + Vite
* Backend: FastAPI
* Database: PostgreSQL
* ORM: SQLAlchemy
* Package / Environment: uv, npm
* Container: Docker + Docker Compose
* Version Control: Git + GitHub
* Development Environment: Ubuntu 24.04 VM + VS Code Remote SSH

---

## 系統功能

* 建立筆記
* 查看筆記列表
* 刪除筆記
* 在筆記底下新增任務
* 切換任務完成 / 未完成狀態
* 刪除任務
* 使用 PostgreSQL 保存資料

---

## 專案架構

```text
Browser
  ↓
React Frontend
  ↓
FastAPI Backend
  ↓
PostgreSQL Database
```

---

## 資料夾結構

```text
notetask-hub/
├── backend/
│   └── app/
├── frontend/
│   └── src/
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

## 啟動方式

在專案根目錄執行：

```bash
docker compose up --build
```

如果要讓服務在背景執行：

```bash
docker compose up -d --build
```

---

## 開啟專案

如果是在 Ubuntu VM 內部瀏覽器開啟：

```text
http://localhost:5173
```

如果是在 Windows 瀏覽器開啟 Ubuntu VM 內的前端服務，請使用 VM 的 IP，例如：

```text
http://192.168.111.128:5173
```

---

## 後端 API 文件

FastAPI 會自動產生 API 文件。

Ubuntu VM 內部瀏覽器：

```text
http://localhost:8000/docs
```

Windows 瀏覽器連到 Ubuntu VM：

```text
http://192.168.111.128:8000/docs
```

---

## 停止服務

停止 containers：

```bash
docker compose down
```

如果要連資料庫 volume 一起刪除：

```bash
docker compose down -v
```

注意：`docker compose down -v` 會刪除 PostgreSQL volume，資料庫資料會被清空，請謹慎使用。

---

## 學習重點

本專案練習內容包含：

* Ubuntu VM 開發環境建置
* VS Code Remote SSH 遠端開發
* React 前端開發
* FastAPI 後端 API 開發
* PostgreSQL 資料庫串接
* SQLAlchemy ORM 操作資料庫
* Docker Compose 整合前端、後端與資料庫
* Git / GitHub 版本控制