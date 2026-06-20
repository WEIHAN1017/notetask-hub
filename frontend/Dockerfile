# 使用 Node.js Alpine 版本
# Alpine 版本比較小
FROM node:22-alpine

# 設定工作目錄
WORKDIR /app

# 複製 package.json 和 package-lock.json
COPY package*.json ./

# 安裝 Node 套件
RUN npm install

# 複製前端程式碼
COPY . .

# 啟動 Vite 開發伺服器
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]