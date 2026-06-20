# 匯入 Session 型別，代表資料庫操作 session
from sqlalchemy.orm import Session

# 匯入 models 和 schemas
from . import models, schemas


# 取得所有筆記
def get_notes(db: Session):
    # 查詢 Note 資料表中的所有資料
    return db.query(models.Note).all()


# 根據 id 取得單一筆記
def get_note(db: Session, note_id: int):
    # filter 設定條件：Note.id 必須等於 note_id
    # first() 代表取第一筆
    return db.query(models.Note).filter(models.Note.id == note_id).first()


# 建立新筆記
def create_note(db: Session, note: schemas.NoteCreate):
    # 建立 Note ORM 物件
    db_note = models.Note(
        title=note.title,
        content=note.content
    )

    # 把物件加入 session
    db.add(db_note)

    # 寫入資料庫
    db.commit()

    # 重新整理 db_note，讓它拿到資料庫產生的 id
    db.refresh(db_note)

    # 回傳建立好的筆記
    return db_note


# 更新筆記
def update_note(db: Session, note_id: int, note: schemas.NoteUpdate):
    # 先找出要更新的筆記
    db_note = get_note(db, note_id)

    # 如果找不到，回傳 None
    if db_note is None:
        return None

    # 如果使用者有傳 title，就更新 title
    if note.title is not None:
        db_note.title = note.title

    # 如果使用者有傳 content，就更新 content
    if note.content is not None:
        db_note.content = note.content

    # 寫入資料庫
    db.commit()

    # 重新整理物件
    db.refresh(db_note)

    # 回傳更新後的筆記
    return db_note


# 刪除筆記
def delete_note(db: Session, note_id: int):
    # 先找出筆記
    db_note = get_note(db, note_id)

    # 如果找不到，回傳 None
    if db_note is None:
        return None

    # 刪除筆記
    db.delete(db_note)

    # commit 後才真的刪除
    db.commit()

    # 回傳被刪除的筆記
    return db_note


# 在指定筆記底下建立任務
def create_task_for_note(db: Session, note_id: int, task: schemas.TaskCreate):
    # 建立 Task ORM 物件
    db_task = models.Task(
        title=task.title,
        note_id=note_id
    )

    # 加入 session
    db.add(db_task)

    # 寫入資料庫
    db.commit()

    # 重新整理，取得 id
    db.refresh(db_task)

    # 回傳新任務
    return db_task


# 更新任務完成狀態
def update_task_status(db: Session, task_id: int, task: schemas.TaskUpdate):
    # 找出指定任務
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()

    # 找不到就回傳 None
    if db_task is None:
        return None

    # 更新完成狀態
    db_task.is_done = task.is_done

    # 寫入資料庫
    db.commit()

    # 重新整理
    db.refresh(db_task)

    # 回傳更新後任務
    return db_task


# 刪除任務
def delete_task(db: Session, task_id: int):
    # 找出指定任務
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()

    # 找不到就回傳 None
    if db_task is None:
        return None

    # 刪除任務
    db.delete(db_task)

    # 寫入資料庫
    db.commit()

    # 回傳被刪除的任務
    return db_task