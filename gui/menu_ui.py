import customtkinter as ctk
from gui.leaderboard_ui import LeaderboardUI
from gui.manage_dialogues_ui import ManageDialoguesUI

class MenuUI:
    def __init__(self, root, user):
        self.root = root
        self.user = user

        for w in root.winfo_children():
            w.destroy()

        self.frame = ctk.CTkFrame(root)
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(self.frame, text=f"Welcome {user[1]}", font=("Arial",24)).pack(pady=10)
        ctk.CTkLabel(
            self.frame,
            text=f"Level: {user[3]}  |  Score: {user[4]}  | XP: {user[5]}"
        ).pack(pady=5)

        ctk.CTkButton(self.frame, text="▶ Play Game", command=self.play).pack(pady=10)
        ctk.CTkButton(self.frame, text="🏆 Leaderboard",
                      command=lambda: LeaderboardUI(self.root, self.user)).pack(pady=5)
        ctk.CTkButton(self.frame, text="➕ Manage Questions",
                      command=lambda: ManageDialoguesUI(self.root, self.user)).pack(pady=5)

        ctk.CTkButton(self.frame, text="Logout", command=self.logout).pack(pady=15)

    def play(self):
        from gui.game_ui import GameUI
        GameUI(self.root, self.user)

    def logout(self):
        from gui.login_ui import LoginUI
        LoginUI(self.root)
