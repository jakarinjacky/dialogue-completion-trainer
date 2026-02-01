import customtkinter as ctk
import time
from logic.dialogue_engine import load_dialogues
from logic.scoring import calculate, badge, save_progress
from logic.adaptive import adjust

class GameUI:
    def __init__(self, root, user):
        self.root = root
        self.user = user
        self.correct = 0
        self.total = 0
        self.score = 0
        self.level = user[3]

        for w in root.winfo_children():
            w.destroy()

        self.frame = ctk.CTkFrame(root)
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Top bar
        self.top = ctk.CTkFrame(self.frame)
        self.top.pack(fill="x")

        self.info = ctk.CTkLabel(self.top, text="")
        self.info.pack(side="left", padx=10)

        ctk.CTkButton(self.top, text="⬅ Back", command=self.back).pack(side="right", padx=10)

        # Content
        self.content = ctk.CTkFrame(self.frame)
        self.content.pack(expand=True, fill="both")

        self.load_new()

    def update_info(self):
        acc = (self.correct/self.total)*100 if self.total else 0
        self.info.configure(text=f"Level: {self.level} | Score: {self.score} | Accuracy: {acc:.1f}%")

    def load_new(self):
        for w in self.content.winfo_children():
            w.destroy()

        self.start = time.time()
        self.update_info()

        self.data = load_dialogues(self.level)

        ctk.CTkLabel(self.content, text=self.data["situation"], font=("Arial",18)).pack(pady=5)
        ctk.CTkLabel(self.content, text=self.data["question"]).pack(pady=10)

        for c in self.data["choices"]:
            ctk.CTkButton(self.content, text=c, command=lambda x=c:self.answer(x)).pack(pady=5)

    def answer(self, choice):
        self.total += 1
        t = time.time() - self.start
        correct = choice == self.data["answer"]

        if correct:
            self.correct += 1
            msg = "✔ Correct!"
        else:
            msg = f"❌ Wrong!\n{self.data['explain']}"

        pts, xp = calculate(correct, t)
        self.score += pts

        acc = (self.correct/self.total)*100
        self.level = adjust(acc, t)

        b = badge(acc, t)
        self.update_info()

        ctk.CTkLabel(self.content, text=msg).pack(pady=10)
        ctk.CTkLabel(self.content, text=f"🏆 Badge: {b}").pack(pady=5)
        ctk.CTkButton(self.content, text="Next", command=self.load_new).pack(pady=10)

    def back(self):
        try:
            acc = (self.correct/self.total)*100 if self.total else 0
            avg_time = (time.time() - self.start) if self.total else 0
            save_progress(self.user[1], self.score, acc, avg_time)
        except:
            pass

        for w in self.root.winfo_children():
            w.destroy()

        from gui.menu_ui import MenuUI
        self.root.after(10, lambda: MenuUI(self.root, self.user))

