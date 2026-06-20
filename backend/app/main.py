# 匯入 FastAPI 主類別
from fastapi import Depends, FastAPI, HTTPException

# 匯入 CORS middleware
# 讓前端 React 可以呼叫後端 API
from fastapi.middleware.cors import CORSMiddleware

# 匯入資料庫 Session 型別
from sqlalchemy.orm import Session

# 匯入自己寫的模組
from . import crud, models, schemas

# 匯入資料庫相關設定
from .database import Base, SessionLocal, engine


# 根據 models.py 裡面的 Model 建立資料表
# 開發階段可以這樣做
# 正式大型專案通常會用 Alembic migration
Base.metadata.create_all(bind=engine)


# 建立 FastAPI app
app = FastAPI(
    title="NoteTask Hub API",
    description="A note and task management API built with FastAPI and PostgreSQL.",
    version="1.0.0"
)


# 設定 CORS
# 因為 React 前端跑在 5173 port
# FastAPI 後端跑在 8000 port
# 瀏覽器會把它們視為不同來源，所以需要允許跨來源請求
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://192.168.111.128:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 建立資料庫 Session dependency
# FastAPI 每次處理 API request 時會呼叫這個函式
def get_db():
    # 建立資料庫 Session
    db = SessionLocal()

    try:
        # yield 把 db 提供給 API function 使用
        yield db
    finally:
        # request 結束後關閉 db session
        db.close()


# 根路由，用來測試後端是否正常
@app.get("/")
def read_root():
    return {
        "message": "NoteTask Hub API is running"
    }


# 取得所有筆記
@app.get("/notes", response_model=list[schemas.NoteResponse])
def read_notes(db: Session = Depends(get_db)):
    # 呼叫 crud.py 的 get_notes
    return crud.get_notes(db)


# 建立新筆記
@app.post("/notes", response_model=schemas.NoteResponse)
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):
    # 呼叫 crud.py 的 create_note
    return crud.create_note(db, note)


# 取得單一筆記
@app.get("/notes/{note_id}", response_model=schemas.NoteResponse)
def read_note(note_id: int, db: Session = Depends(get_db)):
    # 根據 id 找筆記
    db_note = crud.get_note(db, note_id)

    # 如果找不到，回傳 404
    if db_note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    # 找到就回傳
    return db_note


# 更新筆記
@app.patch("/notes/{note_id}", response_model=schemas.NoteResponse)
def update_note(
    note_id: int,
    note: schemas.NoteUpdate,
    db: Session = Depends(get_db)
):
    # 呼叫 crud 更新筆記
    db_note = crud.update_note(db, note_id, note)

    # 找不到就回傳 404
    if db_note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    # 回傳更新後筆記
    return db_note


# 刪除筆記
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    # 呼叫 crud 刪除筆記
    db_note = crud.delete_note(db, note_id)

    # 找不到就回傳 404
    if db_note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    return {
        "message": "Note deleted successfully"
    }


# 在指定筆記底下新增任務
@app.post("/notes/{note_id}/tasks", response_model=schemas.TaskResponse)
def create_task_for_note(
    note_id: int,
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):
    # 先確認筆記存在
    db_note = crud.get_note(db, note_id)

    # 如果筆記不存在，不能新增任務
    if db_note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    # 建立任務
    return crud.create_task_for_note(db, note_id, task)


# 更新任務狀態
@app.patch("/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    task: schemas.TaskUpdate,
    db: Session = Depends(get_db)
):
    # 呼叫 crud 更新任務
    db_task = crud.update_task_status(db, task_id, task)

    # 找不到任務就回傳 404
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    # 回傳更新後任務
    return db_task


# 刪除任務
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    # 呼叫 crud 刪除任務
    db_task = crud.delete_task(db, task_id)

    # 找不到任務就回傳 404
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return {
        "message": "Task deleted successfully"
    }