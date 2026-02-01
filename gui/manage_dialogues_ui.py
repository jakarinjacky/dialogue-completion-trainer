import customtkinter as ctk
import json

FILE = "data/dialogues.json"

class ManageDialoguesUI:
    def __init__(self, root, user):
        self.root=root
        self.user=user
        for w in root.winfo_children(): w.destroy()

        self.frame = ctk.CTkFrame(root)
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(self.frame,text="➕ Manage Dialogues",font=("Arial",22)).pack(pady=10)

        self.level = ctk.CTkOptionMenu(self.frame, values=["Easy","Medium","Hard"])
        self.level.pack(pady=5)

        self.sit = ctk.CTkEntry(self.frame, placeholder_text="Situation")
        self.q = ctk.CTkTextbox(self.frame, height=80)
        self.c1 = ctk.CTkEntry(self.frame, placeholder_text="Choice 1")
        self.c2 = ctk.CTkEntry(self.frame, placeholder_text="Choice 2")
        self.c3 = ctk.CTkEntry(self.frame, placeholder_text="Choice 3")
        self.ans = ctk.CTkEntry(self.frame, placeholder_text="Correct Answer")
        for w in [self.sit,self.q,self.c1,self.c2,self.c3,self.ans]:
            w.pack(pady=3)

        ctk.CTkButton(self.frame,text="Save Question",command=self.save).pack(pady=10)
        ctk.CTkButton(self.frame,text="⬅ Back",command=self.back).pack()

    def save(self):
        with open(FILE,encoding="utf8") as f:
            data=json.load(f)

        obj={
            "situation": self.sit.get(),
            "question": self.q.get("1.0","end").strip(),
            "choices": [self.c1.get(), self.c2.get(), self.c3.get()],
            "answer": self.ans.get(),
            "explain": "Added from menu"
        }

        data[self.level.get()].append(obj)

        with open(FILE,"w",encoding="utf8") as f:
            json.dump(data,f,ensure_ascii=False,indent=2)

        ctk.CTkLabel(self.frame,text="✔ Saved!").pack()

    def back(self):
        from gui.menu_ui import MenuUI
        MenuUI(self.root,self.user)
