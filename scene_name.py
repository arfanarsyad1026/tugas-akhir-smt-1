import tkinter as tk
from theme import Theme

def create_scene(root, navigator):
    frame = tk.Frame(root)
    Theme.apply_frame(frame)

    # Judul
    label = tk.Label(frame, text="Masukkan Nama Kamu", font=Theme.FONTS["h2"])
    Theme.apply_label(label, "h2")
    label.pack(pady=20)

    # Input field
    entry = tk.Entry(frame, font=Theme.FONTS["body"])
    entry.pack(pady=10)

    info = tk.Label(frame, text="Nama minimal 3 huruf", font=Theme.FONTS["mono"])
    Theme.apply_label(info, "mono")
    info.pack(pady=6)

    def confirm():
        name = entry.get().strip()
        if len(name) >= 3:
            st = navigator.state
            st.clear()
            st.update({
                "profile": {"name": name},
                "balance": 1_000_000.0,
                "score": 0,
                "timeline_idx": 0,
                "risk": "Saham",   # enforce SAHAM
                "ending": None,
                "start_ts": None,
                "event_pending": False,
            })
            navigator.show_scene("story")
        else:
            info.config(text="Nama terlalu pendek, minimal 3 huruf.")

    # Tombol konfirmasi
    btn = tk.Button(frame, text="Mulai Simulasi", command=confirm)
    Theme.apply_button(btn, "primary")
    btn.pack(pady=20)

    # Shortcut keyboard
    frame.bind_all("<Return>", lambda e: confirm())

    return frame
