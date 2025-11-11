import tkinter as tk
import re

def strength_score(pw: str) -> int:
    score = 0
    if len(pw) >= 8: score += 20
    if re.search(r"[A-Z]", pw): score += 20
    if re.search(r"[a-z]", pw): score += 20
    if re.search(r"\d", pw): score += 20
    if re.search(r"[^A-Za-z0-9]", pw): score += 20
    return score

def check():
    pw = entry.get()
    score = strength_score(pw)

    if score == 100: status = "Very Strong"
    elif score >= 80: status = "Strong"
    elif score >= 60: status = "Medium"
    elif score >= 40: status = "Weak"
    else: status = "Very Weak"

    result_label.config(text=f"Strength: {status}  ({score}%)")

# GUI
root = tk.Tk()
root.title("Password Strength Checker")

tk.Label(root, text="Enter Password:").pack(pady=5)

entry = tk.Entry(root, width=40, show="*")
entry.pack()

tk.Button(root, text="Check Strength", command=check).pack(pady=10)

result_label = tk.Label(root, text="Strength: ")
result_label.pack()

root.mainloop()

