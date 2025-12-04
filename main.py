import tkinter as tk
from navigator import Navigator
from theme import Theme

def center_window(root, width=1024, height=640):
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    x, y = (sw - width) // 2, (sh - height) // 2
    root.geometry(f"{width}x{height}+{x}+{y}")

def main():
    root = tk.Tk()
    root.title("Investment Story Simulation")
    nav = Navigator(root)
    nav.init_scenes()
    nav.show_scene("menu")  # ← mulai dari intro
    root.mainloop()

if __name__ == "__main__":
    main()
