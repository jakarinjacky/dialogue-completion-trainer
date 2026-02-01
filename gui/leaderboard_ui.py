import customtkinter as ctk
from logic.scoring import get_leaderboard, get_stats
import matplotlib.pyplot as plt

class LeaderboardUI:
    def __init__(self, root, user):
        self.root = root
        self.user = user

        for w in root.winfo_children():
            w.destroy()

        # เฟรมหลัก
        self.frame = ctk.CTkFrame(root)
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        # หัวข้อ
        ctk.CTkLabel(self.frame, text="🏆 Leaderboard", font=("Arial",22)).pack(pady=10)

        # เนื้อหา
        self.content = ctk.CTkFrame(self.frame)
        self.content.pack(expand=True, fill="both")

        rows = get_leaderboard()
        if not rows:
            ctk.CTkLabel(self.content, text="No scores yet.").pack(pady=10)
        else:
            for i, (u, s) in enumerate(rows, 1):
                ctk.CTkLabel(self.content, text=f"{i}. {u} - {s}").pack()

        # ปุ่มล่าง
        self.bottom = ctk.CTkFrame(self.frame)
        self.bottom.pack(fill="x")

        ctk.CTkButton(self.bottom, text="📊 My Stats", command=self.show_stats).pack(side="left", padx=10, pady=10)
        ctk.CTkButton(self.bottom, text="⬅ Back to Menu", command=self.back).pack(side="right", padx=10, pady=10)

    def show_stats(self):
        data = get_stats(self.user[1])
        if not data:
            return
        acc = [d[0] for d in data]
        t = [d[1] for d in data]
        plt.plot(acc, label="Accuracy")
        plt.plot(t, label="Avg Time")
        plt.legend()
        plt.show()

    def back(self):
        from gui.menu_ui import MenuUI
        MenuUI(self.root, self.user)
