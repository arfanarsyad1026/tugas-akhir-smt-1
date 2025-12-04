import tkinter as tk
from theme import Theme

def create_scene(root, navigator):
    frame = tk.Frame(root)
    Theme.apply_frame(frame)

    title = tk.Label(frame, text="Investment Simulation Game", font=Theme.FONTS["title"])
    Theme.apply_label(title, "title")
    title.pack(pady=24)

    start_btn = tk.Button(frame, text="Start", command=lambda: navigator.show_scene("welcome"))
    Theme.apply_button(start_btn, "primary")
    start_btn.pack(pady=12)

    exit_btn = tk.Button(frame, text="Exit", command=root.quit)
    Theme.apply_button(exit_btn, "danger")
    exit_btn.pack(pady=8)

    # Shortcuts
    frame.bind_all("<Return>", lambda e: navigator.show_scene("welcome"))
    frame.bind_all("<Escape>", lambda e: root.quit)

    return frame
