import os

# load_dotenv 可以讀取 .env 檔案中的設定
from dotenv import load_dotenv

# create_engine 用來建立資料庫連線引擎
from sqlalchemy import create_engine

# declarative_base 用來建立 ORM Model 的基底類別
# sessionmaker 用來建立資料庫 Session
from sqlalchemy.orm import declarative_base, sessionmaker


# 讀取 .env 檔案
load_dotenv()


# 從環境變數取得 DATABASE_URL
# 如果沒有設定，就使用後面的預設值
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://notetask_user:notetask_password@localhost:5432/notetask_db"
)


# 建立 SQLAlchemy Engine
# Engine 可以理解成「Python 程式與資料庫之間的連線管理器」
engine = create_engine(DATABASE_URL)


# 建立 SessionLocal 類別
# 每次 API request 需要操作資料庫時，就建立一個 Session
SessionLocal = sessionmaker(
    autocommit=False,   # 不要自動 commit，避免不小心寫入資料
    autoflush=False,    # 不要自動 flush，讓我們自己控制資料寫入時機
    bind=engine         # 綁定前面建立的 engine
)


# 建立 Base 類別
# 之後所有資料表 Model 都會繼承 Base
Base = declarative_base()