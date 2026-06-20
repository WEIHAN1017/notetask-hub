# 使用 Python 3.12 slim 版本作為基底 image
# slim 比完整版本小，適合部署
FROM python:3.12-slim

# 設定 container 內的工作目錄
WORKDIR /app

# 安裝 uv
RUN pip install uv

# 複製 pyproject.toml 和 uv.lock
# 這樣 Docker 可以先安裝依賴，利用快取加速 build
COPY pyproject.toml uv.lock ./

# 安裝 Python 套件
RUN uv sync --frozen

# 複製 app 程式碼到 container
COPY ./app ./app

# container 啟動時執行 FastAPI
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]