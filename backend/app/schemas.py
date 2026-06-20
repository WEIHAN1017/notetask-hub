# 匯入 Pydantic 的 BaseModel
# Pydantic 用來定義 API 的輸入與輸出格式
from pydantic import BaseModel


# TaskBase 是 Task 共用欄位
class TaskBase(BaseModel):
    # 任務標題，必填
    title: str


# 建立任務時使用的 Schema
class TaskCreate(TaskBase):
    # 目前和 TaskBase 一樣，所以 pass
    pass


# 更新任務狀態時使用
class TaskUpdate(BaseModel):
    # 是否完成
    is_done: bool


# API 回傳任務資料時使用
class TaskResponse(TaskBase):
    # 任務 id
    id: int

    # 任務是否完成
    is_done: bool

    # 所屬筆記 id
    note_id: int

    # from_attributes=True 讓 Pydantic 可以從 SQLAlchemy ORM 物件轉成 JSON
    class Config:
        from_attributes = True


# NoteBase 是 Note 共用欄位
class NoteBase(BaseModel):
    # 筆記標題
    title: str

    # 筆記內容，可以是字串，也可以是 None
    content: str | None = None


# 建立筆記時使用
class NoteCreate(NoteBase):
    pass


# 更新筆記時使用
class NoteUpdate(BaseModel):
    # 更新時允許 title 不填
    title: str | None = None

    # 更新時允許 content 不填
    content: str | None = None


# API 回傳筆記資料時使用
class NoteResponse(NoteBase):
    # 筆記 id
    id: int

    # 該筆記底下的任務列表
    tasks: list[TaskResponse] = []

    # 允許從 ORM 物件轉換
    class Config:
        from_attributes = True