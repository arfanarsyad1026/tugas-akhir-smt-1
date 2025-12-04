def create_scene(root, navigator):
    frame = tk.Frame(root)
    Theme.apply_frame(frame)

    news = tk.Label(frame, text=(
        "📢 Kondisi Dunia Saat Ini:\n"
        "- Bursa Asia flat\n"
        "- Regulasi baru disiapkan\n"
        "- Sektor energi volatile\n\n"
        "Gunakan informasi ini sebelum berinvestasi!"
    ), wraplength=420, justify="left")
    Theme.apply_label(news, "body"); news.pack(padx=20, pady=20)

    btn_start = tk.Button(frame, text="Mulai Simulasi", command=lambda: navigator.show_scene("story"))
    Theme.apply_button(btn_start, "primary"); btn_start.pack(pady=10)

    return frame
