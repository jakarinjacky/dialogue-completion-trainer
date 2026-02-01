import customtkinter as ctk
from gui.register_ui import RegisterUI
from logic.auth import login

class LoginUI:
    def __init__(self, root):
        self.root = root

        for w in root.winfo_children():
            w.destroy()

        frame = ctk.CTkFrame(root)
        frame.pack(expand=True)

        # หัวข้อเกม
        ctk.CTkLabel(frame, text="Dialogue Completion",
                     font=("Arial", 28, "bold")).pack(pady=15)

        self.u = ctk.CTkEntry(frame, placeholder_text="Username")
        self.p = ctk.CTkEntry(frame, placeholder_text="Password", show="*")
        self.u.pack(pady=10)
        self.p.pack(pady=10)

        ctk.CTkButton(frame, text="Login", command=self.do_login).pack(pady=5)
        ctk.CTkButton(frame, text="Register",
                      command=lambda: RegisterUI(self.root)).pack(pady=5)

    def do_login(self):
        user = login(self.u.get(), self.p.get())
        if user:
            from gui.menu_ui import MenuUI
            MenuUI(self.root, user)
        else:
            ctk.CTkLabel(self.root, text="❌ Wrong username or password").pack()
