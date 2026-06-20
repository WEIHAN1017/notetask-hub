// 從 React 匯入 useEffect 和 useState
// useState：管理畫面狀態
// useEffect：在元件載入時執行某些動作，例如取得資料
import { useEffect, useState } from "react";

// 匯入 axios，用來呼叫後端 API
import axios from "axios";

// 匯入 CSS
import "./App.css";


// 後端 API 網址
// 如果你在 VM 裡面開瀏覽器，可以用 localhost
// 如果你在 Windows 開瀏覽器連 VM，請改成 http://你的VM_IP:8000
const API_URL = "http://192.168.111.128:8000";


function App() {
  // notes 用來存放所有筆記
  const [notes, setNotes] = useState([]);

  // selectedNote 用來存放目前選到的筆記
  const [selectedNote, setSelectedNote] = useState(null);

  // noteTitle 用來綁定新增筆記的標題輸入框
  const [noteTitle, setNoteTitle] = useState("");

  // noteContent 用來綁定新增筆記的內容輸入框
  const [noteContent, setNoteContent] = useState("");

  // taskTitle 用來綁定新增任務的輸入框
  const [taskTitle, setTaskTitle] = useState("");


  // 從後端取得所有筆記
  const fetchNotes = async () => {
    // 呼叫 GET /notes
    const response = await axios.get(`${API_URL}/notes`);

    // 把後端回傳的資料存進 notes state
    setNotes(response.data);

    // 如果目前有選到筆記，就更新 selectedNote
    // 這樣新增任務或更新狀態後，右側畫面會同步刷新
    if (selectedNote) {
      const updatedSelectedNote = response.data.find(
        (note) => note.id === selectedNote.id
      );

      setSelectedNote(updatedSelectedNote || null);
    }
  };


  // 新增筆記
  const createNote = async () => {
    // 檢查標題是否為空
    if (noteTitle.trim() === "") {
      alert("請輸入筆記標題");
      return;
    }

    // 呼叫 POST /notes
    await axios.post(`${API_URL}/notes`, {
      title: noteTitle,
      content: noteContent,
    });

    // 清空輸入框
    setNoteTitle("");
    setNoteContent("");

    // 重新取得筆記列表
    fetchNotes();
  };


  // 刪除筆記
  const deleteNote = async (noteId) => {
    // 呼叫 DELETE /notes/{note_id}
    await axios.delete(`${API_URL}/notes/${noteId}`);

    // 如果刪除的是目前選到的筆記，就清空 selectedNote
    if (selectedNote && selectedNote.id === noteId) {
      setSelectedNote(null);
    }

    // 重新取得筆記列表
    fetchNotes();
  };


  // 新增任務
  const createTask = async () => {
    // 必須先選擇筆記
    if (!selectedNote) {
      alert("請先選擇一篇筆記");
      return;
    }

    // 任務標題不可為空
    if (taskTitle.trim() === "") {
      alert("請輸入任務名稱");
      return;
    }

    // 呼叫 POST /notes/{note_id}/tasks
    await axios.post(`${API_URL}/notes/${selectedNote.id}/tasks`, {
      title: taskTitle,
    });

    // 清空輸入框
    setTaskTitle("");

    // 重新取得筆記資料
    fetchNotes();
  };


  // 切換任務完成狀態
  const toggleTask = async (task) => {
    // 呼叫 PATCH /tasks/{task_id}
    await axios.patch(`${API_URL}/tasks/${task.id}`, {
      is_done: !task.is_done,
    });

    // 重新取得筆記資料
    fetchNotes();
  };


  // 刪除任務
  const deleteTask = async (taskId) => {
    // 呼叫 DELETE /tasks/{task_id}
    await axios.delete(`${API_URL}/tasks/${taskId}`);

    // 重新取得筆記資料
    fetchNotes();
  };


  // useEffect 會在 App 第一次載入時執行
  useEffect(() => {
    fetchNotes();
  }, []);


  return (
    <div className="app">
      <header className="header">
        <h1>NoteTask Hub</h1>
        <p>把學習筆記與待辦任務整合在一起</p>
      </header>

      <main className="layout">
        <section className="sidebar">
          <h2>新增筆記</h2>

          <input
            type="text"
            placeholder="筆記標題，例如：Linux 環境建置"
            value={noteTitle}
            onChange={(event) => setNoteTitle(event.target.value)}
          />

          <textarea
            placeholder="筆記內容，例如：記錄 SSH、Docker、FastAPI 的學習重點"
            value={noteContent}
            onChange={(event) => setNoteContent(event.target.value)}
          />

          <button onClick={createNote}>新增筆記</button>

          <h2>筆記列表</h2>

          <div className="note-list">
            {notes.map((note) => (
              <div
                key={note.id}
                className={
                  selectedNote && selectedNote.id === note.id
                    ? "note-card active"
                    : "note-card"
                }
                onClick={() => setSelectedNote(note)}
              >
                <h3>{note.title}</h3>
                <p>{note.content || "沒有內容"}</p>
                <small>任務數量：{note.tasks.length}</small>

                <button
                  className="danger"
                  onClick={(event) => {
                    event.stopPropagation();
                    deleteNote(note.id);
                  }}
                >
                  刪除
                </button>
              </div>
            ))}
          </div>
        </section>

        <section className="content">
          {selectedNote ? (
            <>
              <h2>{selectedNote.title}</h2>
              <p className="note-content">
                {selectedNote.content || "這篇筆記目前沒有內容"}
              </p>

              <div className="task-form">
                <input
                  type="text"
                  placeholder="新增任務，例如：完成 Docker Compose"
                  value={taskTitle}
                  onChange={(event) => setTaskTitle(event.target.value)}
                />

                <button onClick={createTask}>新增任務</button>
              </div>

              <h3>任務列表</h3>

              {selectedNote.tasks.length === 0 ? (
                <p>目前沒有任務</p>
              ) : (
                <div className="task-list">
                  {selectedNote.tasks.map((task) => (
                    <div key={task.id} className="task-card">
                      <label>
                        <input
                          type="checkbox"
                          checked={task.is_done}
                          onChange={() => toggleTask(task)}
                        />

                        <span className={task.is_done ? "done" : ""}>
                          {task.title}
                        </span>
                      </label>

                      <button
                        className="danger"
                        onClick={() => deleteTask(task.id)}
                      >
                        刪除
                      </button>
                    </div>
                  ))}
                </div>
              )}
            </>
          ) : (
            <div className="empty">
              <h2>請選擇一篇筆記</h2>
              <p>左側新增或點選筆記後，可以在右側管理任務。</p>
            </div>
          )}
        </section>
      </main>
    </div>
  );
}


export default App;