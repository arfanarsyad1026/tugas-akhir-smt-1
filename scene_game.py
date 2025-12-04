import tkinter as tk
import random, time
from theme import Theme
from helpers import format_currency, TIMELINE
from save_manager import save_profile

TARGET_DURATION_SEC = 10 * 60  # ~10 menit

SPECIAL_EVENTS = [
    {"key": "market_dip", "prob": 0.25, "tip": "Pasar anjlok sementara: fokus jangka panjang.",
     "impact": lambda s: s.update(balance=s["balance"] * 0.98)},
    {"key": "bonus_income", "prob": 0.15, "tip": "Bonus kerja: alokasikan ke reksadana.",
     "impact": lambda s: s.update(balance=s["balance"] + 250_000)},
    {"key": "emergency_fund", "prob": 0.20, "tip": "Dana darurat penting: jangan all-in.",
     "impact": lambda s: s.update(flags={**s.get("flags", {}), "needs_emergency": True})},
    {"key": "fee_increase", "prob": 0.15, "tip": "Biaya naik: cek manajer & diversifikasi.",
     "impact": lambda s: s.update(score=s["score"] - 1)},
]

def chance(prob): return random.random() < prob

def create_scene(root, navigator):
    frame = tk.Frame(root); Theme.apply_frame(frame)

    # --- Fallback state ---
    st = navigator.state
    if st is None or not isinstance(st, dict):
        st = {
            "profile": {"name": "default"},
            "elapsed_sec": 0,
            "timeskip_idx": 0,
            "flags": {},
            "score": 0,
            "balance": 1_000_000.0,
        }
        navigator.state = st
    if st.get("profile") is None:
        st["profile"] = {"name": "default"}

    # Layout: Monitor + HP
    layout = tk.Frame(frame, bg=Theme.COLORS["bg"])
    layout.pack(fill="both", expand=True, padx=12, pady=12)

    monitor = tk.Frame(layout, bg=Theme.COLORS["panel"])
    phone   = tk.Frame(layout, bg=Theme.COLORS["panel"])
    monitor.pack(side="left", fill="both", expand=True, padx=8, pady=8)
    phone.pack(side="right", fill="y", padx=8, pady=8)

    # Monitor
    m_title = tk.Label(monitor, text="Monitor: Status & Info", font=Theme.FONTS["h2"])
    Theme.apply_label(m_title, "h2"); m_title.pack(pady=8)

    status = tk.Label(monitor, text="", font=Theme.FONTS["mono"])
    Theme.apply_label(status, "mono"); status.pack(pady=6)

    timeline = tk.Label(monitor, text="", font=Theme.FONTS["body"], justify="left")
    Theme.apply_label(timeline, "body"); timeline.pack(pady=6)

    tips = tk.Label(monitor, text="Tips akan muncul di sini.", font=Theme.FONTS["body"], justify="left")
    Theme.apply_label(tips, "body"); tips.pack(pady=6)

    event_log = tk.Text(monitor, height=8, bg=Theme.COLORS["panel"], fg=Theme.COLORS["fg"])
    event_log.pack(fill="x", padx=8, pady=6)
    event_log.insert(tk.END, "Log event:\n")

    # Phone
    p_title = tk.Label(phone, text="HP: Manager Investasi", font=Theme.FONTS["h2"])
    Theme.apply_label(p_title, "h2"); p_title.pack(pady=8)

    bal_label = tk.Label(phone, text="", font=Theme.FONTS["body"])
    Theme.apply_label(bal_label, "body"); bal_label.pack(pady=4)

    # Actions
    btns = tk.Frame(phone, bg=Theme.COLORS["panel"]); btns.pack(pady=8)
    def decide(action): apply_market_effect(action); refresh_ui(); save_quick(); tips.config(text=f"Aksi: {action.capitalize()} diterapkan.")
    alloc_btn = tk.Button(btns, text="Allocate", command=lambda: decide("allocate"))
    rebalance_btn = tk.Button(btns, text="Rebalance", command=lambda: decide("rebalance"))
    hold_btn = tk.Button(btns, text="Hold", command=lambda: decide("hold"))
    for b in (alloc_btn, rebalance_btn, hold_btn): Theme.apply_button(b, "primary")
    alloc_btn.grid(row=0, column=0, padx=6); rebalance_btn.grid(row=0, column=1, padx=6); hold_btn.grid(row=0, column=2, padx=6)

    next_btn = tk.Button(phone, text="Next Timeskip", command=lambda: advance())
    Theme.apply_button(next_btn, "default"); next_btn.pack(pady=10)

    esc_hint = tk.Label(phone, text="Esc: Keluar ke Menu", font=Theme.FONTS["mono"])
    Theme.apply_label(esc_hint, "mono"); esc_hint.pack(pady=4)

    # Keyboard
    frame.bind_all("<Return>", lambda e: advance())
    frame.bind_all("<Escape>", lambda e: navigator.show_scene("menu"))
    frame.bind_all("a", lambda e: decide("allocate"))
    frame.bind_all("r", lambda e: decide("rebalance"))
    frame.bind_all("h", lambda e: decide("hold"))

    # --- Helpers ---
    if st.get("start_ts") is None: st["start_ts"] = time.time()

    def refresh_ui():
        idx = st.get("timeskip_idx", 0)
        tl = TIMELINE[idx] if idx < len(TIMELINE) else TIMELINE[-1]
        elapsed = int(time.time() - st["start_ts"])
        st["elapsed_sec"] = elapsed

        status.config(text=f"Profile: {st.get('profile', {}).get('name', 'unknown')} | "
                           f"Saldo: {format_currency(st['balance'])} | "
                           f"Durasi: {elapsed//60}m {elapsed%60}s")
        timeline.config(text=f"Tahap: {tl['label']} — {tl['hint']}")
        bal_label.config(text=f"Saldo saat ini: {format_currency(st['balance'])}")

        if elapsed >= TARGET_DURATION_SEC:
            tips.config(text="Durasi 10 menit tercapai. Menuju ending…")
            to_ending()
        else:
            tips.config(text="Gunakan Allocate/Rebalance/Hold sesuai kondisi.")

    def apply_market_effect(decision):
        idx = st.get("timeskip_idx", 0)
        base_growth = [0.01, 0.02, 0.03, 0.04, 0.05, 0.06][min(idx, 5)]
        noise = (random.random() * 2 - 1) * 0.02
        decision_mod = {"allocate": 0.015, "rebalance": 0.01, "hold": 0.0}.get(decision, 0.0)
        growth = base_growth + decision_mod + noise
        st["balance"] *= (1 + growth)
        st["score"] += 1 if decision in ("allocate", "rebalance") else 0

    def maybe_event():
        idx = st.get("timeskip_idx", 0)
        scale = 0.8 if idx >= 3 else 1.0
        for ev in SPECIAL_EVENTS:
            if chance(ev["prob"] * scale):
                ev["impact"](st)
                event_log.insert(tk.END, f"- Event: {ev['key']}\n")
                tips.config(text=f"Event: {ev['tip']}")

    def advance():
        st["timeskip_idx"] += 1
        maybe_event()
        refresh_ui()
        save_quick()
        if st["timeskip_idx"] >= len(TIMELINE): to_ending()

    def save_quick():
        prof = st.get("profile", {}).get("name", "player")
        try: save_profile(prof, st)
        except Exception: pass

    def to_ending():
        st["ending"] = "good" if (st["balance"] >= 2_000_000 and st["score"] >= 5) else "bad"
        save_quick()
        navigator.show_scene("ending")

    refresh_ui()
    return frame
