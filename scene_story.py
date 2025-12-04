import tkinter as tk
from tkinter import ttk
import time, random
from theme import Theme
from helpers import format_currency, create_chatbox
from navigator import save_state

TIMELINE = [
    {"key": "1m",  "label": "1 Bulan"},
    {"key": "2m",  "label": "2 Bulan"},
    {"key": "5m",  "label": "5 Bulan"},
    {"key": "8m",  "label": "8 Bulan"},
    {"key": "1y",  "label": "1 Tahun"},
    {"key": "2y",  "label": "2 Tahun"},
    {"key": "5y",  "label": "5 Tahun"},
    {"key": "10y", "label": "10 Tahun"},
    {"key": "20y", "label": "20 Tahun"},
]

def create_scene(root, navigator):
    frame = tk.Frame(root)
    Theme.apply_frame(frame)

    # --- STATE ---
    st = navigator.state or {}
    navigator.state = st
    st.setdefault("profile", {"name": "junior"})
    st.setdefault("balance", 1_000_000.0)
    st.setdefault("score", 0)
    st.setdefault("timeline_idx", 0)
    st.setdefault("risk", "Saham")
    st.setdefault("ending", None)
    if st.get("start_ts") is None:
        st["start_ts"] = time.time()

    # --- LAYOUT ---
    monitor = tk.Frame(frame, bg=Theme.COLORS["panel"])
    monitor.pack(side="left", fill="both", expand=True, padx=10, pady=10)
    phone = tk.Frame(frame, bg=Theme.COLORS["panel"])
    phone.pack(side="right", fill="y", padx=10, pady=10)

    # Header
    m_title = tk.Label(monitor, text="Monitor: Chat Senior & Status", font=Theme.FONTS["h2"])
    Theme.apply_label(m_title, "h2"); m_title.pack(pady=6)

    status = tk.Label(monitor, text="", font=Theme.FONTS["mono"])
    Theme.apply_label(status, "mono"); status.pack(pady=4)

    chatbox, canvas = create_chatbox(monitor)

    # Log
    logbox = tk.Text(monitor, height=8, bg=Theme.COLORS["panel"], fg=Theme.COLORS["fg"])
    logbox.pack(fill="x", padx=8, pady=8)
    logbox.insert(tk.END, "Log:\n")

    # Grafik kondisi
    graph = tk.Frame(monitor, bg=Theme.COLORS["panel"])
    graph.pack(fill="x", pady=8)

    saldo_row = tk.Frame(graph, bg=Theme.COLORS["panel"]); saldo_row.pack(fill="x", pady=2)
    saldo_label = tk.Label(saldo_row, text="Saldo (target Rp 2.000.000):", font=Theme.FONTS["mono"])
    Theme.apply_label(saldo_label, "mono"); saldo_label.pack(side="left", padx=6)
    saldo_bar = ttk.Progressbar(saldo_row, length=260, maximum=2_000_000); saldo_bar.pack(side="left", padx=6)
    saldo_val = tk.Label(saldo_row, text="", font=Theme.FONTS["mono"])
    Theme.apply_label(saldo_val, "mono"); saldo_val.pack(side="left")

    skor_row = tk.Frame(graph, bg=Theme.COLORS["panel"]); skor_row.pack(fill="x", pady=2)
    skor_label = tk.Label(skor_row, text="Skor keputusan (0–10):", font=Theme.FONTS["mono"])
    Theme.apply_label(skor_label, "mono"); skor_label.pack(side="left", padx=6)
    skor_bar = ttk.Progressbar(skor_row, length=260, maximum=10); skor_bar.pack(side="left", padx=6)
    skor_val = tk.Label(skor_row, text="", font=Theme.FONTS["mono"])
    Theme.apply_label(skor_val, "mono"); skor_val.pack(side="left")

    timeline_row = tk.Frame(graph, bg=Theme.COLORS["panel"]); timeline_row.pack(fill="x", pady=2)
    timeline_label = tk.Label(timeline_row, text="Timeline (1 Bulan → 20 Tahun):", font=Theme.FONTS["mono"])
    Theme.apply_label(timeline_label, "mono"); timeline_label.pack(side="left", padx=6)
    timeline_bar = ttk.Progressbar(timeline_row, length=260, maximum=len(TIMELINE)-1); timeline_bar.pack(side="left", padx=6)
    timeline_val = tk.Label(timeline_row, text="", font=Theme.FONTS["mono"])
    Theme.apply_label(timeline_val, "mono"); timeline_val.pack(side="left")

    # --- PHONE: Manager & Produk ---
    p_title = tk.Label(phone, text="HP: Manager & Aksi", font=Theme.FONTS["h2"])
    Theme.apply_label(p_title, "h2"); p_title.pack(pady=6)

    bal_label = tk.Label(phone, text="", font=Theme.FONTS["body"])
    Theme.apply_label(bal_label, "body"); bal_label.pack(pady=4)

    risk_var = tk.StringVar(value=st["risk"])
    risk_menu = ttk.Combobox(phone, textvariable=risk_var,
                             values=["Saham", "Obligasi", "Pasar Uang"],
                             state="readonly")
    risk_menu.pack(pady=4)

    def update_risk():
        st["risk"] = risk_var.get()
        burst_chat([f"Produk investasi dipilih: {st['risk']}"])
        save_state(st)

    btn_risk = tk.Button(phone, text="Pilih Produk", command=update_risk)
    Theme.apply_button(btn_risk, "default"); btn_risk.pack(pady=4)

    # --- CHAT QUEUE ---
    chat_queue = []
    chat_animating = {"active": False}

    def type_chat(text, on_done=None):
        bubble = tk.Label(chatbox, text="", wraplength=520, justify="left")
        Theme.apply_label(bubble, "body")
        bubble.pack(side="left", padx=6, pady=2, anchor="w")

        def animate(i=0):
            winfo_exists()
            if not bubble.winfo_exists():
              return
            if i <= len(text):
                bubble.config(text="Senior: " + text[:i])
                canvas.xview_moveto(1.0)
                frame.after(18, lambda: animate(i+1))
            else:
             if on_done:
                on_done()
        animate()

    def run_chat_queue():
        if chat_animating["active"]: return
        if not chat_queue: return
        chat_animating["active"] = True
        line = chat_queue.pop(0)
        type_chat(line, on_done=lambda: (chat_animating.update({"active": False}), run_chat_queue()))

    def burst_chat(lines, clear_existing=False):
        if clear_existing:
            for w in chatbox.pack_slaves():
                w.destroy()
        chat_queue.extend(lines)
        run_chat_queue()

    # --- Growth model ---
    def base_growth(idx):
        seq = [0.012, 0.015, 0.018, 0.020, 0.022, 0.025, 0.028]
        return seq[min(idx, len(seq)-1)]

    def noise():
        return (random.random() * 2 - 1) * 0.012

    # --- UI Refresh ---
    def refresh_ui():
        idx = st.get("timeline_idx", 0)
        stage = TIMELINE[min(idx, len(TIMELINE)-1)]
        status.config(text=f"Profile: {st['profile'].get('name','junior')} | "
                           f"Saldo: {format_currency(st['balance'])} | "
                           f"Posisi: {stage['label']}")
        bal_label.config(text=f"Saldo saat ini: {format_currency(st['balance'])}")
        saldo_bar["value"] = st["balance"]; saldo_val.config(text=format_currency(st["balance"]))
        skor_bar["value"] = st["score"]; skor_val.config(text=str(st["score"]))
        timeline_bar["value"] = idx; timeline_val.config(text=stage["label"])

    # --- Actions ---
    def decide(action):
        idx = st["timeline_idx"]
        g = base_growth(idx) + noise()

        if action == "allocate":
            st["balance"] *= max(0.01, (1 + g + 0.010))
            st["score"] += 1
        elif action == "rebalance":
            st["balance"] *= max(0.01, (1 + g + 0.006))
            st["score"] += 1
        elif action == "hold":
            st["balance"] *= max(0.01, (1 + g))
        elif action == "sell":
            st["balance"] *= max(0.01, (1 + g * 0.5))
            st["score"] -= 1

        burst_chat([f"Aksi {action.capitalize()} diterapkan.",
                    f"Saldo sekarang: {format_currency(st['balance'])}"])
        logbox.insert(tk.END, f"- Aksi: {action} → Growth {g:+.2%}\n")
        save_state(st)
        refresh_ui()

    # --- Timeskip ---
    def advance():
        st["timeline_idx"] += 1
        idx = st["timeline_idx"]
        stage = TIMELINE[min(idx, len(TIMELINE)-1)]
        key = stage["key"]

        world_events = {
            "1m":  ["Bursa Asia flat, investor menunggu laporan kuartal."],
            "2m":  ["Sektor teknologi rebound tipis."],
            "5m":  ["Volatilitas meningkat—berita campur aduk."],
            "8m":  ["Rumor simpang siur—cek data, bukan drama."],
            "1y":  ["Ekonomi melambat—perhatikan arus kas pribadi."],
            "2y":  ["Regulasi baru, beberapa manajer disorot."],
            "5y":  ["Pajak produk berubah, sektor energi terguncang."],
            "10y": ["Krisis global: likuiditas ketat, volatilitas tinggi."],
            "20y": ["Dua dekade berlalu: evaluasi strategi dan disiplin."]
        }

        if key in world_events:
            burst_chat([f"World Update: {msg}" for msg in world_events[key]], clear_existing=True)
        else:
            burst_chat([f"Timeskip: {stage['label']}"], clear_existing=True)

        g = base_growth(idx) + noise()
        st["balance"] *= max(0.01, (1 + g))
        logbox.insert(tk.END, f"- Stage: {stage['label']} → Base {g:+.2%}\n")

        refresh_ui()
        save_state(st)

        if key == "20y":
            style = "disiplin" if st["score"] >= 7 else ("agresif" if st["score"] >= 4 else "pasif")
            outcome = "good" if (st["balance"] >= 2_000_000 and st["score"] >= 5) else "bad"
            eval_text = (
                f"Hasil akhir 20 Tahun:\n\n"
                f"- Saldo: {format_currency(st['balance'])}\n"
                f"- Skor: {st['score']} (gaya: {style})\n\n"
                f"Kesimpulan: {'Strategi berhasil, bagus!' if outcome=='good' else 'Perlu lebih disiplin dan konsisten.'}"
            )

            popup = tk.Toplevel(frame)
            popup.title("Evaluasi Akhir")
            Theme.apply_frame(popup)
            lbl = tk.Label(popup, text=eval_text, wraplength=420, justify="left")
            Theme.apply_label(lbl, "body"); lbl.pack(padx=20, pady=20)

            btn = tk.Button(popup, text="Lanjut ke Ending",
                            command=lambda: (popup.destroy(), navigator.show_scene("ending")))
            Theme.apply_button(btn, "primary"); btn.pack(pady=10)

            st["ending"] = outcome

    # --- Tombol aksi ---
    actions = tk.Frame(phone, bg=Theme.COLORS["panel"]); actions.pack(pady=8)
    btn_allocate = tk.Button(actions, text="Allocate", command=lambda: decide("allocate"))
    btn_rebalance = tk.Button(actions, text="Rebalance", command=lambda: decide("rebalance"))
    btn_hold = tk.Button(actions, text="Hold", command=lambda: decide("hold"))
    btn_sell = tk.Button(actions, text="Sell", command=lambda: decide("sell"))

    for b in (btn_allocate, btn_rebalance, btn_hold, btn_sell):
        Theme.apply_button(b, "primary")

    btn_allocate.grid(row=0, column=0, padx=4)
    btn_rebalance.grid(row=0, column=1, padx=4)
    btn_hold.grid(row=0, column=2, padx=4)
    btn_sell.grid(row=0, column=3, padx=4)

    aksi_info = tk.Label(
        phone,
        text=(
            "🔹 Allocate: Menanam dana baru ke portofolio. Tambah pertumbuhan + skor.\n"
            "🔹 Rebalance: Menata ulang komposisi agar sesuai rencana. Stabilitas + skor.\n"
            "🔹 Hold: Menahan posisi tanpa perubahan. Ikut pasar, tanpa skor tambahan.\n"
            "🔹 Sell: Jual sebagian/seluruh posisi. Saldo naik, skor turun bila timing buruk."
        ),
        font=Theme.FONTS["mono"], justify="left", wraplength=300
    )
    Theme.apply_label(aksi_info, "mono"); aksi_info.pack(pady=6)

    btn_next = tk.Button(phone, text="Next Timeskip", command=advance)
    Theme.apply_button(btn_next, "default"); btn_next.pack(pady=10)

    frame.bind_all("<Return>", lambda e: advance())
    frame.bind_all("<Escape>", lambda e: navigator.show_scene("menu"))
    frame.bind_all("a", lambda e: decide("allocate"))
    frame.bind_all("r", lambda e: decide("rebalance"))
    frame.bind_all("h", lambda e: decide("hold"))
    frame.bind_all("s", lambda e: decide("sell"))

    refresh_ui()
    return frame
