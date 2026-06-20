# 匯入 SQLAlchemy 欄位型別
from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Text

# 匯入 relationship，用來建立資料表之間的 ORM 關聯
from sqlalchemy.orm import relationship

# 匯入 Base，讓 Note 和 Task 可以成為資料表模型
from .database import Base


# Note 類別會對應到資料庫中的 notes 資料表
class Note(Base):
    # 指定資料表名稱
    __tablename__ = "notes"

    # id 是主鍵，Integer 是整數，primary_key=True 代表主鍵
    # index=True 代表建立索引，查詢會比較快
    id = Column(Integer, primary_key=True, index=True)

    # title 是筆記標題
    # String(100) 表示最多 100 字
    # nullable=False 表示不可為空
    title = Column(String(100), nullable=False)

    # content 是筆記內容
    # Text 適合存比較長的文字
    # nullable=True 表示可以為空
    content = Column(Text, nullable=True)

    # relationship 代表 Note 和 Task 的關係
    # 一篇 Note 可以有多個 Task
    # back_populates="note" 要和 Task 裡面的 note 對應
    # cascade="all, delete-orphan" 表示刪除 Note 時，底下 Task 也一起刪掉
    tasks = relationship(
        "Task",
        back_populates="note",
        cascade="all, delete-orphan"
    )


# Task 類別會對應到資料庫中的 tasks 資料表
class Task(Base):
    # 指定資料表名稱
    __tablename__ = "tasks"

    # 任務 id，主鍵
    id = Column(Integer, primary_key=True, index=True)

    # 任務標題
    title = Column(String(100), nullable=False)

    # 是否完成
    # 預設是 False，代表未完成
    is_done = Column(Boolean, default=False)

    # note_id 是外鍵，指向 notes.id
    # 代表這個 Task 屬於哪一篇 Note
    note_id = Column(Integer, ForeignKey("notes.id"), nullable=False)

    # 建立 Task 回到 Note 的關係
    # 讓我們可以 task.note 取得所屬筆記
    note = relationship("Note", back_populates="tasks")