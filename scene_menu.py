import tkinter as tk
from theme import Theme
from navigator import save_state   # load_state tidak dipakai langsung di sini

def create_scene(root, navigator):
    frame = tk.Frame(root)
    Theme.apply_frame(frame)

    # Judul
    title = tk.Label(frame, text="Reksadana Invest Simulation for Beginner", font=Theme.FONTS["h1"])
    Theme.apply_label(title, "h1")
    title.pack(pady=20)

    subtitle = tk.Label(frame, text="Lobby Menu", font=Theme.FONTS["h2"])
    Theme.apply_label(subtitle, "h2")
    subtitle.pack(pady=10)

    info = tk.Label(frame, text="Produk: SAHAM saja. Bot akan membimbing langkah demi langkah.",
                    font=Theme.FONTS["body"])
    Theme.apply_label(info, "body")
    info.pack(pady=6)

    # Tombol menu
    btns = tk.Frame(frame, bg=Theme.COLORS["panel"])
    btns.pack(pady=16)

    def start_new():
        st = navigator.state
        st.clear()
        st.update({
            "profile": {"name": "junior"},
            "balance": 1_000_000.0,
            "score": 0,
            "timeline_idx": 0,
            "risk": "Saham",   # enforce SAHAM
            "ending": None,
            "start_ts": None,
            "event_pending": False,
        })
        navigator.show_scene("intro")

    def load_save():
        # langsung buka scene load (pilih profile tersimpan)
        navigator.show_scene("load")

    def save_game():
        save_state(navigator.state)
        info.config(text="Game berhasil disimpan.")

    def exit_game():
        root.quit()

    btn_start = tk.Button(btns, text="Start New Game", command=start_new)
    btn_load  = tk.Button(btns, text="Load Save Game", command=load_save)
    btn_save  = tk.Button(btns, text="Save Game", command=save_game)
    btn_exit  = tk.Button(btns, text="Exit", command=exit_game)

    for b in (btn_start, btn_load, btn_save, btn_exit):
        Theme.apply_button(b, "primary")
        b.pack(pady=6, fill="x")

    tips = tk.Label(frame, text="Tip: Senior akan menjelaskan arti Allocate, Rebalance, dan Hold sebelum kamu menekan apapun.",
                    font=Theme.FONTS["mono"])
    Theme.apply_label(tips, "mono")
    tips.pack(pady=10)

    return frame
