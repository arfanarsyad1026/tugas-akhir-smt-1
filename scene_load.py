import tkinter as tk
from theme import Theme
from helpers import format_currency
from navigator import list_saves, delete_save

def create_scene(root, navigator):
    frame = tk.Frame(root)
    Theme.apply_frame(frame)

    title = tk.Label(frame, text="Pilih Profile Tersimpan", font=Theme.FONTS["h2"])
    Theme.apply_label(title, "h2")
    title.pack(pady=10)

    saves = list_saves()
    if not saves:
        lbl = tk.Label(frame, text="Belum ada save game.", font=Theme.FONTS["body"])
        Theme.apply_label(lbl, "body")
        lbl.pack(pady=10)
    else:
        for name, state in saves.items():
            row = tk.Frame(frame, bg=Theme.COLORS["panel"])
            row.pack(pady=4, fill="x")

            # Tombol Load
            btn_load = tk.Button(
                row,
                text=f"▶ {name} — Saldo: {format_currency(state['balance'])}",
                command=lambda s=state: (navigator.state.clear(), navigator.state.update(s), navigator.show_scene("story"))
            )
            Theme.apply_button(btn_load, "default")
            btn_load.pack(side="left", padx=4)

            # Tombol Delete
            btn_del = tk.Button(
                row,
                text="🗑",
                command=lambda n=name: (delete_save(n), navigator.show_scene("load"))
            )
            Theme.apply_button(btn_del, "danger")
            btn_del.pack(side="left", padx=4)

    # Tombol kembali ke menu
    btn_back = tk.Button(frame, text="⬅ Kembali", command=lambda: navigator.show_scene("menu"))
    Theme.apply_button(btn_back, "secondary")
    btn_back.pack(pady=10)

    return frame
