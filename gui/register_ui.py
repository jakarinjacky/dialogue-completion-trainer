import customtkinter as ctk
from logic.auth import register

class RegisterUI:
    def __init__(self, root):
        self.root = root
        for w in root.winfo_children():
            w.destroy()

        frame = ctk.CTkFrame(root)
        frame.pack(expand=True)

        ctk.CTkLabel(frame, text="Register", font=("Arial", 22)).pack(pady=10)

        self.u = ctk.CTkEntry(frame, placeholder_text="Username")
        self.p = ctk.CTkEntry(frame, placeholder_text="Password", show="*")
        self.u.pack(pady=5)
        self.p.pack(pady=5)

        ctk.CTkButton(frame, text="Create Account", command=self.do_register).pack(pady=10)
        ctk.CTkButton(frame, text="Back to Login", command=self.back).pack()

    def do_register(self):
        try:
            register(self.u.get(), self.p.get())
            ctk.CTkLabel(self.root, text="✔ Registered!").pack()
        except:
            ctk.CTkLabel(self.root, text="❌ Username already exists").pack()

    def back(self):
        from gui.login_ui import LoginUI
        LoginUI(self.root)
