import tkinter as tk
from theme import Theme

def format_currency(value):
    s = f"{value:,.2f}"
    s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"Rp {s}"

def add_chat(frame, text, Theme, align="w"):
    bubble = tk.Label(frame, text=text, wraplength=320, justify="left")
    Theme.apply_label(bubble, "body")
    # left/right alignment if needed
    if align == "e":
        bubble.pack(side="right", padx=6, pady=2, anchor="e")
    else:
        bubble.pack(side="left",  padx=6, pady=2, anchor="w")

def create_chatbox(parent):
    chat_container = tk.Frame(parent, bg=Theme.COLORS["panel"], height=220)

    canvas = tk.Canvas(chat_container, bg=Theme.COLORS["panel"], highlightthickness=0)
    chatbox = tk.Frame(canvas, bg=Theme.COLORS["panel"])
    scrollbar = tk.Scrollbar(chat_container, orient="horizontal", command=canvas.xview)

    canvas.configure(xscrollcommand=scrollbar.set)
    canvas.create_window((0, 0), window=chatbox, anchor="nw")

    chatbox.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

    chat_container.pack(fill="x", expand=True, padx=8, pady=8)
    canvas.pack(side="top", fill="x", expand=True)
    scrollbar.pack(side="bottom", fill="x")

    return chatbox, canvas
