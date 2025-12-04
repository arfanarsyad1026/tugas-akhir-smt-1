class Theme:
    COLORS = {
        "bg": "#1e1e2f",
        "fg": "#ffffff",
        "panel": "#2e2e3f",
        "button": "#3e3e5f",
    }

    FONTS = {
        "h1": ("Arial", 24, "bold"),
        "h2": ("Arial", 18, "bold"),
        "body": ("Arial", 12),
        "mono": ("Consolas", 10),
    }

    @staticmethod
    def apply_frame(frame):
        frame.configure(bg=Theme.COLORS["panel"])

    @staticmethod
    def apply_label(label, style="body"):
        label.configure(bg=Theme.COLORS["panel"],
                        fg=Theme.COLORS["fg"],
                        font=Theme.FONTS.get(style, Theme.FONTS["body"]))

    @staticmethod
    def apply_button(button, style="default"):
        button.configure(bg=Theme.COLORS["button"],
                         fg=Theme.COLORS["fg"],
                         font=Theme.FONTS["body"])
