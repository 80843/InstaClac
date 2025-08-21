import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------- Main App ----------
app = ctk.CTk()
app.title("InstaCalc – Smart Calculator")
app.geometry("700x500")

# ---------- Sidebar ----------
sidebar = ctk.CTkFrame(app, width=150, corner_radius=0)
sidebar.pack(side="left", fill="y")

ctk.CTkLabel(sidebar, text="📂 Menu", font=("Arial", 16, "bold")).pack(pady=10)

def show_calculator():
    calculator_frame.pack(fill="both", expand=True)
    reels_frame.pack_forget()

def show_reels():
    reels_frame.pack(fill="both", expand=True)
    calculator_frame.pack_forget()

ctk.CTkButton(sidebar, text="🧮 Calculator", command=show_calculator).pack(pady=10)
ctk.CTkButton(sidebar, text="📹 Instagram Reels", command=show_reels).pack(pady=10)
ctk.CTkButton(sidebar, text="⚙️ Settings", command=lambda: messagebox.showinfo("Settings", "Coming soon...")).pack(pady=10)

# ---------- Calculator Frame ----------
calculator_frame = ctk.CTkFrame(app)
calculator_frame.pack(fill="both", expand=True)

entry_var = ctk.StringVar()
entry = ctk.CTkEntry(calculator_frame, textvariable=entry_var, font=("Arial", 24), justify="right", width=400)
entry.pack(pady=20)

def click(text):
    if text == "=":
        try:
            result = str(eval(entry_var.get()))
            entry_var.set(result)
        except:
            entry_var.set("Error")
    elif text == "C":
        entry_var.set("")
    elif text == "←":
        entry_var.set(entry_var.get()[:-1])
    else:
        entry_var.set(entry_var.get() + text)

buttons = [
    ["MC", "MR", "M+", "MS"],
    ["%", "CE", "C", "←"],
    ["1/x", "x²", "√x", "+"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "/"],
    ["±", "0", ".", "="]
]

for row in buttons:
    row_frame = ctk.CTkFrame(calculator_frame)
    row_frame.pack(pady=2)
    for btn_text in row:
        btn = ctk.CTkButton(row_frame, text=btn_text, width=80, command=lambda t=btn_text: click(t))
        btn.pack(side="left", padx=2)

# ---------- Reels Frame ----------
reels_frame = ctk.CTkFrame(app)

ctk.CTkLabel(reels_frame, text="🎥 Monu ne ek reel bheji hai!", font=("Arial", 18, "bold")).pack(pady=10)
ctk.CTkLabel(reels_frame, text="[Thumbnail Placeholder]", width=300, height=100, fg_color="#333").pack(pady=5)

chat_box = ctk.CTkTextbox(reels_frame, width=500, height=200)
chat_box.pack(pady=10)
chat_box.insert("end", "Monu: Dekh bhai ye reel mast hai!\n")
chat_box.insert("end", "Raj: Nice reel bhai! ❤️\n")

def reply():
    chat_box.insert("end", "Raj: Aur bhejo bhai, maza aa gaya! 🔥\n")

ctk.CTkButton(reels_frame, text="▶️ Play", command=lambda: messagebox.showinfo("Playing", "Video chal raha hai...")).pack(pady=5)
ctk.CTkButton(reels_frame, text="💬 Reply", command=reply).pack(pady=5)

app.mainloop()