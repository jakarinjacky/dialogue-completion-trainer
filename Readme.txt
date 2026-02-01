Dialogue Completion Trainer

เกมฝึกการคิดเชิงคำนวณ (Computational Thinking) และการแก้ปัญหา
ผ่านการเติมบทสนทนา (Dialogue Completion) ในสถานการณ์จริง

📌 วัตถุประสงค์

โปรเจกต์นี้พัฒนาขึ้นเพื่อฝึก

การคิดเชิงคำนวณ (Computational Thinking)

การตัดสินใจแก้ปัญหาในสถานการณ์จริง

ทักษะการสื่อสารภาษาอังกฤษเชิงสถานการณ์

ผ่านรูปแบบเกมที่มีระดับความยาก คะแนน และการปรับระดับอัตโนมัติ

🧩 ฟีเจอร์หลัก
1. ระบบผู้ใช้ (User System)

Register / Login / Logout

แสดงชื่อ, Level, Score, XP

บันทึก Accuracy และเวลาเฉลี่ย

2. ระบบระดับและคะแนน

Level: Easy → Medium → Hard

คะแนน / XP

Time Challenge (โบนัสเมื่อทำเร็ว)

3. Dialogue Completion Trainer

เติมบทสนทนาในสถานการณ์จริง เช่น

ร้านอาหาร

สัมภาษณ์งาน

แก้ปัญหาเฉพาะหน้า

Feedback พร้อมคำอธิบาย

ตัวเลือกหลอกตามระดับความยาก

4. Adaptive Difficulty

ตอบถูกต่อเนื่อง → เพิ่มระดับ

ผิดบ่อย → ลดระดับ / ให้คำใบ้

ใช้ Accuracy + เวลาในการตัดสิน

5. ความก้าวหน้าและรางวัล

Save/Load Progress

Badge เช่น

Beginner Thinker

Fast Solver

Accuracy Master

6. Leaderboard & Stats

ตารางคะแนนผู้เล่น

กราฟ Accuracy และเวลาเฉลี่ย

เก็บสถิติลง SQLite

7. จัดการคำถามจากเมนู

เพิ่มคำถาม / คำตอบ ผ่านหน้า Manage Questions

บันทึกลงไฟล์ dialogues.json อัตโนมัติ

🛠 เทคโนโลยีที่ใช้

Python 3.12+

CustomTkinter (UI)

SQLite (Database)

Matplotlib (กราฟ)

📂 โครงสร้างโปรเจกต์
dialogue_trainer/
│ app.py
│ database.db
│
├─ gui/
│   login_ui.py
│   register_ui.py
│   menu_ui.py
│   game_ui.py
│   leaderboard_ui.py
│   manage_dialogues_ui.py
│
├─ logic/
│   auth.py
│   scoring.py
│   adaptive.py
│   dialogue_engine.py
│
└─ data/
    dialogues.json

▶ วิธีรันโปรแกรม

เปิดโฟลเดอร์โปรเจกต์

เปิด Terminal

ติดตั้งไลบรารี

pip install customtkinter pillow matplotlib


รัน

python app.py