import tkinter as tk
from theme import Theme

def create_scene(root, navigator):
    frame = tk.Frame(root)
    Theme.apply_frame(frame)

    label = tk.Label(frame, text="Welcome to the Investment Simulation Game!", font=Theme.FONTS["h2"])
    Theme.apply_label(label, "h2")
    label.pack(pady=18)

    desc = tk.Label(
        frame,
        text="Tujuan: kelola saldo awal, pilih aset, dan lihat hasil harian.\n"
             "Setiap aset punya risiko dan return berbeda.\nKlik Next untuk mulai simulasi.",
        font=Theme.FONTS["body"], justify="center"
    )
    Theme.apply_label(desc, "body")
    desc.pack(pady=10)

    tips = tk.Label(
        frame,
        text="- Enter: Next   - Esc: Back\n- Di Game: Enter=Hitung, R=Reset, Esc=Kembali",
        font=Theme.FONTS["mono"]
    )
    Theme.apply_label(tips, "mono")
    tips.pack(pady=6)

    next_btn = tk.Button(frame, text="Next", command=lambda: navigator.show_scene("game"))
    Theme.apply_button(next_btn, "primary")
    next_btn.pack(pady=10)

    back_btn = tk.Button(frame, text="Back", command=lambda: navigator.show_scene("start"))
    Theme.apply_button(back_btn)
    back_btn.pack(pady=6)

    frame.bind_all("<Return>", lambda e: navigator.show_scene("game"))
    frame.bind_all("<Escape>", lambda e: navigator.show_scene("start"))

    return frame
