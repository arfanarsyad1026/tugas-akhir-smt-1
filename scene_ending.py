import tkinter as tk
from theme import Theme
from helpers import add_chat, create_chatbox, format_currency

def create_scene(root, navigator):
    frame = tk.Frame(root)
    Theme.apply_frame(frame)

    chatbox, _ = create_chatbox(frame)

    st = navigator.state
    result = st.get("ending", "bad")
    add_chat(chatbox, f"Senior: Penilaian akhir: {'GOOD' if result=='good' else 'BAD'}.", Theme)
    add_chat(chatbox, f"Senior: Saldo akhir: {format_currency(st.get('balance',0))}", Theme)
    add_chat(chatbox, f"Senior: Skor keputusan: {st.get('score',0)}", Theme)

    btns = tk.Frame(frame, bg=Theme.COLORS["panel"]); btns.pack(pady=10)
    btn_menu = tk.Button(btns, text="Kembali ke Menu", command=lambda: navigator.show_scene("menu"))
    Theme.apply_button(btn_menu, "primary"); btn_menu.pack()

    return frame
