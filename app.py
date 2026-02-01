import customtkinter as ctk
from gui.login_ui import LoginUI

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app=ctk.CTk()
app.geometry("800x500")
LoginUI(app)
app.mainloop()
