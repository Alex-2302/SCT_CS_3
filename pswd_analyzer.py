import tkinter as tk
import re

BAR_LENGTH = 15
SPINNER_FRAMES = ["|", "/", "-", "\\"]

CRITERIA = [
    ("At least 8 characters", lambda s: len(s) >= 8),
    ("Uppercase letter (A-Z)", lambda s: bool(re.search(r"[A-Z]", s))),
    ("Lowercase letter (a-z)", lambda s: bool(re.search(r"[a-z]", s))),
    ("Number (0-9)", lambda s: bool(re.search(r"\d", s))),
    ("Special character", lambda s: bool(re.search(r"[^A-Za-z0-9]", s))),
]

class App:
    def __init__(self, root):
        self.root = root
        root.title("Password Strength Checker")

        tk.Label(root, text="Enter Password:").pack(pady=(10, 0))

        self.entry = tk.Entry(root, width=40, show="*")
        self.entry.pack(pady=5)
        self.entry.bind("<KeyRelease>", self.on_type)
        self.entry.bind("<Return>", self.on_submit)

        self.bar_label = tk.Label(root, text="-" * BAR_LENGTH, font=("Consolas", 16))
        self.bar_label.pack(pady=10)

        tk.Button(root, text="Check Strength", command=self.on_submit).pack(pady=10)

        self.spinner_running = False
        self.spinner_index = 0
        self.stop_animation = False
        self.spinner_after_id = None

    def evaluate(self, pw):
        return [fn(pw) for _, fn in CRITERIA]

    def percent(self, reqs):
        return int((sum(reqs) / len(reqs)) * 100)

    def update_bar(self, pw):
        reqs = self.evaluate(pw)
        met = sum(reqs)

        
        filled = int((met / 5) * BAR_LENGTH)

        bar = "#" * filled + "-" * (BAR_LENGTH - filled)
        return bar, filled

    def animate_spinner(self):
        if self.stop_animation:
            return

        pw = self.entry.get()
        reqs = self.evaluate(pw)

        met = sum(reqs)
        filled = int((met / 5) * BAR_LENGTH)

        
        if filled == BAR_LENGTH:
            self.bar_label.config(text="#" * BAR_LENGTH)
            return

        frame = SPINNER_FRAMES[self.spinner_index % len(SPINNER_FRAMES)]
        self.spinner_index += 1

        bar = "#" * filled + "-" * (BAR_LENGTH - 1 - filled)
        bar = bar[:filled] + frame + bar[filled + 1:]

        self.bar_label.config(text=bar)

        self.spinner_after_id = self.root.after(120, self.animate_spinner)

    def on_type(self, event=None):
        self.stop_animation = False

        pw = self.entry.get()
        bar, _ = self.update_bar(pw)
        self.bar_label.config(text=bar)

        if not self.spinner_running:
            self.spinner_running = True
            self.animate_spinner()

    def on_submit(self, event=None):
        self.stop_animation = True

        if self.spinner_after_id:
            self.root.after_cancel(self.spinner_after_id)

        pw = self.entry.get()
        reqs = self.evaluate(pw)
        pct = self.percent(reqs)

        self.show_popup(reqs, pct)

    def show_popup(self, reqs, pct):
        popup = tk.Toplevel(self.root)
        popup.title("Password Result")
        popup.geometry("300x260")

        tk.Label(popup, text=f"Strength: {pct}%", font=("Arial", 12, "bold")).pack(pady=10)

        for (text, _), met in zip(CRITERIA, reqs):
            if met:
                lbl = tk.Label(popup, text=f"✓ {text}", fg="green", font=("Arial", 10, "bold"))
            else:
                lbl = tk.Label(popup, text=f"✗ {text}", fg="red", font=("Arial", 10))
            lbl.pack(anchor="w", padx=15)


root = tk.Tk()
App(root)
root.mainloop()

