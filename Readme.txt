# 🎮 Dialogue Completion Trainer

เกมฝึก **Computational Thinking & Problem Solving**  
ผ่านการเติมบทสนทนา (Dialogue Completion) ในสถานการณ์จริง  
พัฒนาเป็น Desktop App ด้วย Python + CustomTkinter

---

## ✨ Highlights
- 🔐 Register / Login / Profile
- 🎯 Level: Easy → Medium → Hard
- ⏱ Time Challenge + Adaptive Difficulty
- 🧠 Feedback พร้อมเหตุผล
- 🏆 Badge & Leaderboard
- 📊 กราฟ Accuracy / Avg Time
- 💾 Save/Load Progress (SQLite)
- ➕ เพิ่มคำถามจากหน้าเมนู (ไม่ต้องแก้โค้ด)

---

## 🧩 Core Features
| Feature | Status |
|---|---|
| User System | ✅ |
| Dialogue Completion | ✅ |
| Adaptive Difficulty | ✅ |
| Scoring / XP | ✅ |
| Badge / Achievement | ✅ |
| Leaderboard | ✅ |
| Stats Graph | ✅ |
| Manage Questions (UI) | ✅ |

---

## 🛠 Tech Stack
- Python 3.12+
- CustomTkinter (UI)
- SQLite (Database)
- Matplotlib (Graphs)

---

## 📂 Project Structure
dialogue_trainer/
│ app.py
│ database.db
├─ gui/
├─ logic/
└─ data/dialogues.json

---

## ▶ Run
```bash
pip install customtkinter pillow matplotlib
python app.py

