import tkinter as tk
from theme import Theme

def create_scene(root, navigator):
    frame = tk.Frame(root)
    Theme.apply_frame(frame)

    chat_panel = tk.Frame(frame, bg=Theme.COLORS["panel"])
    chat_panel.pack(fill="x", padx=20, pady=(40, 20))

    chat_label = tk.Label(chat_panel, text="", wraplength=600, justify="left")
    Theme.apply_label(chat_label, "body")
    chat_label.pack(padx=12, pady=12)

    intro_lines = [
        "Halo Player! Selamat datang di simulasi investasi reksadana!",
        "Kamu baru dapet uang jajan bulanan sebesar Rp 1 juta kan? Jangan dihabisin buat jajan.",
        "Ada beberapa pilihan reksadana: Obligasi (konservatif), Campuran (moderat), Saham (agresif).",
        "Aku akan dampingi kamu selama simulasi ini berjalan.",
        "Siap? Yuk isi profilemu dulu sebelum mulai!"
    ]

    idx = {"val": 0}

    def next_chat():
        if idx["val"] < len(intro_lines):
            chat_label.config(text=f"Senior: {intro_lines[idx['val']]}")
            idx["val"] += 1
        else:
            navigator.show_scene("name")  # ← lanjut ke scene_name

    btn_next = tk.Button(frame, text="Next", command=next_chat)
    Theme.apply_button(btn_next, "primary")
    btn_next.pack(pady=20)

    frame.bind_all("<Return>", lambda e: next_chat())
    frame.bind_all("<Escape>", lambda e: root.quit())

    next_chat()  # tampilkan chat pertama langsung

    return frame
