# ============================================================
#   Advanced Random Password Generator with GUI
#   Oasis Infobyte Internship | Task 3
#   Author: Aditya Palve
#   Libraries: Tkinter, pyperclip, secrets
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
import secrets
import string
import pyperclip
import re
import json
import os
from datetime import datetime

# ─── CONSTANTS ───────────────────────────────────────────────
HISTORY_FILE = "password_history.json"

CHAR_SETS = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "digits":    string.digits,
    "symbols":   "!@#$%^&*()_+-=[]{}|;:,.<>?",
}

# ─── PASSWORD LOGIC ──────────────────────────────────────────
def generate_password(length, use_upper, use_lower, use_digits, use_symbols,
                       exclude_chars="", min_each=1):
    pool = ""
    required = []

    if use_upper:
        chars = ''.join(c for c in CHAR_SETS["uppercase"] if c not in exclude_chars)
        pool += chars
        if chars: required.append(secrets.choice(chars))
    if use_lower:
        chars = ''.join(c for c in CHAR_SETS["lowercase"] if c not in exclude_chars)
        pool += chars
        if chars: required.append(secrets.choice(chars))
    if use_digits:
        chars = ''.join(c for c in CHAR_SETS["digits"] if c not in exclude_chars)
        pool += chars
        if chars: required.append(secrets.choice(chars))
    if use_symbols:
        chars = ''.join(c for c in CHAR_SETS["symbols"] if c not in exclude_chars)
        pool += chars
        if chars: required.append(secrets.choice(chars))

    if not pool:
        return None, "Select at least one character type."

    if len(required) > length:
        return None, "Password too short for selected options."

    remaining = [secrets.choice(pool) for _ in range(length - len(required))]
    password_list = required + remaining
    secrets.SystemRandom().shuffle(password_list)
    return ''.join(password_list), None

def check_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:  score += 1
    else: feedback.append("Use at least 8 characters")

    if len(password) >= 12: score += 1
    if len(password) >= 16: score += 1

    if re.search(r'[A-Z]', password): score += 1
    else: feedback.append("Add uppercase letters")

    if re.search(r'[a-z]', password): score += 1
    else: feedback.append("Add lowercase letters")

    if re.search(r'\d', password): score += 1
    else: feedback.append("Add numbers")

    if re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]', password): score += 1
    else: feedback.append("Add symbols")

    if score <= 2:   return "Very Weak", "#e74c3c", score, feedback
    elif score <= 3: return "Weak",      "#e67e22", score, feedback
    elif score <= 4: return "Fair",      "#f1c40f", score, feedback
    elif score <= 5: return "Strong",    "#2ecc71", score, feedback
    else:            return "Very Strong","#1abc9c", score, feedback

# ─── HISTORY ─────────────────────────────────────────────────
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(entry):
    history = load_history()
    history.insert(0, entry)
    history = history[:50]  # keep last 50
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)

# ─── MAIN APP ────────────────────────────────────────────────
class PasswordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator — Oasis Infobyte")
        self.root.geometry("820x680")
        self.root.configure(bg="#0f0f1a")
        self.root.resizable(True, True)
        self.generated_passwords = []
        self.build_ui()

    def build_ui(self):
        # ── Header ──
        header = tk.Frame(self.root, bg="#1a1a2e", pady=14)
        header.pack(fill="x")
        tk.Label(header, text="🔐  Password Generator",
                 font=("Segoe UI", 22, "bold"), bg="#1a1a2e", fg="#e94560").pack()
        tk.Label(header, text="Oasis Infobyte Internship | Task 3 | Aditya Palve",
                 font=("Segoe UI", 10), bg="#1a1a2e", fg="#666688").pack()

        # ── Notebook ──
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background="#0f0f1a", borderwidth=0)
        style.configure("TNotebook.Tab", background="#1a1a2e", foreground="#a0a0b0",
                        padding=[18, 8], font=("Segoe UI", 11))
        style.map("TNotebook.Tab", background=[("selected", "#e94560")],
                  foreground=[("selected", "white")])

        nb = ttk.Notebook(self.root)
        nb.pack(fill="both", expand=True, padx=10, pady=8)

        self.tab_gen  = tk.Frame(nb, bg="#0f0f1a")
        self.tab_bulk = tk.Frame(nb, bg="#0f0f1a")
        self.tab_hist = tk.Frame(nb, bg="#0f0f1a")

        nb.add(self.tab_gen,  text="  Generate  ")
        nb.add(self.tab_bulk, text="  Bulk Generate  ")
        nb.add(self.tab_hist, text="  History  ")

        self.build_generator_tab()
        self.build_bulk_tab()
        self.build_history_tab()

    # ── TAB 1: GENERATE ────────────────────────────────────────
    def build_generator_tab(self):
        left = tk.Frame(self.tab_gen, bg="#0f0f1a")
        left.pack(side="left", fill="y", padx=20, pady=15)

        right = tk.Frame(self.tab_gen, bg="#0f0f1a")
        right.pack(side="left", fill="both", expand=True, pady=15)

        # ── Options Panel ──
        panel = tk.Frame(left, bg="#1a1a2e", padx=20, pady=20)
        panel.pack(fill="both")

        tk.Label(panel, text="⚙️  Options", font=("Segoe UI", 13, "bold"),
                 bg="#1a1a2e", fg="#e94560").grid(row=0, column=0, columnspan=2,
                 sticky="w", pady=(0,12))

        # Length
        tk.Label(panel, text="Length:", font=("Segoe UI", 11),
                 bg="#1a1a2e", fg="#c0c0d0").grid(row=1, column=0, sticky="w", pady=5)
        self.length_var = tk.IntVar(value=16)
        length_frame = tk.Frame(panel, bg="#1a1a2e")
        length_frame.grid(row=1, column=1, sticky="w", padx=10)
        self.length_slider = tk.Scale(length_frame, from_=4, to=64,
                                       orient="horizontal", variable=self.length_var,
                                       bg="#1a1a2e", fg="white", troughcolor="#333355",
                                       highlightthickness=0, length=160,
                                       command=self.update_length_label)
        self.length_slider.pack(side="left")
        self.length_display = tk.Label(length_frame, text="16",
                                        font=("Segoe UI", 12, "bold"),
                                        bg="#1a1a2e", fg="#e94560", width=3)
        self.length_display.pack(side="left", padx=5)

        # Character types
        self.use_upper   = tk.BooleanVar(value=True)
        self.use_lower   = tk.BooleanVar(value=True)
        self.use_digits  = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)

        checks = [
            ("Uppercase (A-Z)",   self.use_upper),
            ("Lowercase (a-z)",   self.use_lower),
            ("Numbers (0-9)",     self.use_digits),
            ("Symbols (!@#...)",  self.use_symbols),
        ]
        for i, (text, var) in enumerate(checks):
            cb = tk.Checkbutton(panel, text=text, variable=var,
                                font=("Segoe UI", 11), bg="#1a1a2e",
                                fg="#c0c0d0", selectcolor="#e94560",
                                activebackground="#1a1a2e", activeforeground="white")
            cb.grid(row=i+2, column=0, columnspan=2, sticky="w", pady=3)

        # Exclude chars
        tk.Label(panel, text="Exclude chars:", font=("Segoe UI", 11),
                 bg="#1a1a2e", fg="#c0c0d0").grid(row=6, column=0, sticky="w", pady=8)
        self.exclude_entry = tk.Entry(panel, font=("Segoe UI", 11), width=18,
                                       bg="#0f0f1a", fg="white", insertbackground="white",
                                       relief="flat", highlightthickness=1,
                                       highlightcolor="#e94560", highlightbackground="#333355")
        self.exclude_entry.grid(row=6, column=1, padx=10)

        # Presets
        tk.Label(panel, text="Presets:", font=("Segoe UI", 11),
                 bg="#1a1a2e", fg="#c0c0d0").grid(row=7, column=0, sticky="w", pady=8)
        preset_frame = tk.Frame(panel, bg="#1a1a2e")
        preset_frame.grid(row=7, column=1, sticky="w", padx=10)
        for name, length, u, l, d, s in [("PIN", 6, False, False, True, False),
                                           ("Simple", 10, True, True, True, False),
                                           ("Strong", 16, True, True, True, True)]:
            tk.Button(preset_frame, text=name, font=("Segoe UI", 9),
                      bg="#333355", fg="white", relief="flat", cursor="hand2",
                      padx=8, pady=3,
                      command=lambda ln=length,u=u,l=l,d=d,s=s: self.apply_preset(ln,u,l,d,s)
                      ).pack(side="left", padx=2)

        # Generate button
        tk.Button(panel, text="  🔐 Generate Password  ",
                  font=("Segoe UI", 13, "bold"), bg="#e94560", fg="white",
                  relief="flat", cursor="hand2", padx=10, pady=10,
                  command=self.generate).grid(row=8, column=0, columnspan=2, pady=18)

        # ── Result Panel ──
        res = tk.Frame(right, bg="#1a1a2e", padx=20, pady=20)
        res.pack(fill="x", padx=10)

        tk.Label(res, text="Generated Password", font=("Segoe UI", 11),
                 bg="#1a1a2e", fg="#666688").pack(anchor="w")

        pw_frame = tk.Frame(res, bg="#0f0f1a", padx=10, pady=10)
        pw_frame.pack(fill="x", pady=8)

        self.pw_var = tk.StringVar()
        self.pw_entry = tk.Entry(pw_frame, textvariable=self.pw_var,
                                  font=("Courier New", 16, "bold"),
                                  bg="#0f0f1a", fg="#e94560",
                                  insertbackground="#e94560", relief="flat",
                                  width=28, state="readonly",
                                  readonlybackground="#0f0f1a")
        self.pw_entry.pack(side="left", fill="x", expand=True)

        tk.Button(pw_frame, text="👁", font=("Segoe UI", 12), bg="#0f0f1a",
                  fg="#666688", relief="flat", cursor="hand2",
                  command=self.toggle_show).pack(side="left", padx=5)

        # Action buttons
        btn_frame = tk.Frame(res, bg="#1a1a2e")
        btn_frame.pack(fill="x", pady=5)

        for text, cmd, color in [
            ("📋 Copy",    self.copy_password,    "#2ecc71"),
            ("🔄 Refresh", self.generate,          "#3498db"),
            ("💾 Save",    self.save_to_history,   "#9b59b6"),
        ]:
            tk.Button(btn_frame, text=text, font=("Segoe UI", 11),
                      bg=color, fg="white", relief="flat", cursor="hand2",
                      padx=15, pady=6, command=cmd).pack(side="left", padx=5)

        # Strength meter
        strength_frame = tk.Frame(right, bg="#1a1a2e", padx=20, pady=10)
        strength_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(strength_frame, text="🔒 Password Strength",
                 font=("Segoe UI", 11, "bold"), bg="#1a1a2e", fg="#c0c0d0").pack(anchor="w")

        self.strength_label = tk.Label(strength_frame, text="—",
                                        font=("Segoe UI", 14, "bold"),
                                        bg="#1a1a2e", fg="#666688")
        self.strength_label.pack(anchor="w", pady=4)

        self.strength_bar = tk.Canvas(strength_frame, height=12, bg="#333355",
                                       highlightthickness=0)
        self.strength_bar.pack(fill="x", pady=4)

        self.feedback_label = tk.Label(strength_frame, text="",
                                        font=("Segoe UI", 10), bg="#1a1a2e",
                                        fg="#a0a0b0", wraplength=350, justify="left")
        self.feedback_label.pack(anchor="w")

        self.show_password = False

    def update_length_label(self, val):
        self.length_display.config(text=str(val))

    def apply_preset(self, length, upper, lower, digits, symbols):
        self.length_var.set(length)
        self.length_display.config(text=str(length))
        self.use_upper.set(upper)
        self.use_lower.set(lower)
        self.use_digits.set(digits)
        self.use_symbols.set(symbols)
        self.generate()

    def generate(self):
        pw, err = generate_password(
            self.length_var.get(),
            self.use_upper.get(), self.use_lower.get(),
            self.use_digits.get(), self.use_symbols.get(),
            self.exclude_entry.get()
        )
        if err:
            messagebox.showerror("Error", err)
            return
        self.pw_var.set(pw)
        self.update_strength(pw)

    def update_strength(self, pw):
        label, color, score, feedback = check_strength(pw)
        self.strength_label.config(text=label, fg=color)
        w = self.strength_bar.winfo_width() or 400
        self.strength_bar.delete("all")
        bar_w = int((score / 7) * w)
        self.strength_bar.create_rectangle(0, 0, w, 12, fill="#222240", outline="")
        self.strength_bar.create_rectangle(0, 0, bar_w, 12, fill=color, outline="")
        tips = "  •  ".join(feedback) if feedback else "✅ Excellent password!"
        self.feedback_label.config(text=tips)

    def toggle_show(self):
        self.show_password = not self.show_password
        self.pw_entry.config(show="" if self.show_password else "")

    def copy_password(self):
        pw = self.pw_var.get()
        if not pw:
            messagebox.showinfo("Empty", "Generate a password first.")
            return
        try:
            pyperclip.copy(pw)
            messagebox.showinfo("Copied ✅", "Password copied to clipboard!")
        except:
            messagebox.showinfo("Password", f"Your password:\n{pw}\n\n(Copy manually — clipboard unavailable)")

    def save_to_history(self):
        pw = self.pw_var.get()
        if not pw:
            messagebox.showinfo("Empty", "Generate a password first.")
            return
        label, color, score, _ = check_strength(pw)
        entry = {
            "password": pw,
            "length": len(pw),
            "strength": label,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        save_history(entry)
        messagebox.showinfo("Saved ✅", "Password saved to history!")
        self.load_history_tab()

    # ── TAB 2: BULK GENERATE ───────────────────────────────────
    def build_bulk_tab(self):
        top = tk.Frame(self.tab_bulk, bg="#0f0f1a")
        top.pack(fill="x", padx=20, pady=15)

        tk.Label(top, text="Generate multiple passwords at once",
                 font=("Segoe UI", 12), bg="#0f0f1a", fg="#c0c0d0").pack(anchor="w")

        opts = tk.Frame(top, bg="#0f0f1a")
        opts.pack(fill="x", pady=10)

        tk.Label(opts, text="Count:", font=("Segoe UI", 11),
                 bg="#0f0f1a", fg="#c0c0d0").grid(row=0, column=0, padx=5)
        self.bulk_count = tk.IntVar(value=5)
        tk.Spinbox(opts, from_=1, to=50, textvariable=self.bulk_count,
                   width=5, font=("Segoe UI", 11), bg="#1a1a2e", fg="white",
                   buttonbackground="#333355", relief="flat").grid(row=0, column=1, padx=5)

        tk.Label(opts, text="Length:", font=("Segoe UI", 11),
                 bg="#0f0f1a", fg="#c0c0d0").grid(row=0, column=2, padx=10)
        self.bulk_length = tk.IntVar(value=16)
        tk.Spinbox(opts, from_=4, to=64, textvariable=self.bulk_length,
                   width=5, font=("Segoe UI", 11), bg="#1a1a2e", fg="white",
                   buttonbackground="#333355", relief="flat").grid(row=0, column=3, padx=5)

        tk.Button(opts, text="⚡ Generate All", font=("Segoe UI", 11, "bold"),
                  bg="#e94560", fg="white", relief="flat", cursor="hand2",
                  padx=15, pady=6, command=self.bulk_generate).grid(row=0, column=4, padx=20)

        tk.Button(opts, text="📋 Copy All", font=("Segoe UI", 11),
                  bg="#2ecc71", fg="white", relief="flat", cursor="hand2",
                  padx=15, pady=6, command=self.bulk_copy).grid(row=0, column=5, padx=5)

        self.bulk_text = tk.Text(self.tab_bulk, font=("Courier New", 12),
                                  bg="#1a1a2e", fg="#e94560", relief="flat",
                                  padx=15, pady=10, insertbackground="white",
                                  selectbackground="#e94560")
        self.bulk_text.pack(fill="both", expand=True, padx=20, pady=(0,15))

    def bulk_generate(self):
        self.bulk_text.delete("1.0", "end")
        passwords = []
        for i in range(self.bulk_count.get()):
            pw, err = generate_password(
                self.bulk_length.get(), True, True, True, True
            )
            if pw:
                label, color, score, _ = check_strength(pw)
                line = f"{i+1:>2}. {pw}  [{label}]\n"
                passwords.append(pw)
                self.bulk_text.insert("end", line)
        self.generated_passwords = passwords

    def bulk_copy(self):
        content = self.bulk_text.get("1.0", "end").strip()
        if not content:
            messagebox.showinfo("Empty", "Generate passwords first.")
            return
        try:
            pyperclip.copy(content)
            messagebox.showinfo("Copied ✅", "All passwords copied!")
        except:
            messagebox.showinfo("Info", "Copy from the text box manually.")

    # ── TAB 3: HISTORY ─────────────────────────────────────────
    def build_history_tab(self):
        top = tk.Frame(self.tab_hist, bg="#0f0f1a")
        top.pack(fill="x", padx=20, pady=10)

        tk.Button(top, text="🗑️ Clear History", font=("Segoe UI", 10),
                  bg="#e74c3c", fg="white", relief="flat", cursor="hand2",
                  padx=10, pady=5, command=self.clear_history).pack(side="right")

        tk.Button(top, text="🔄 Refresh", font=("Segoe UI", 10),
                  bg="#333355", fg="white", relief="flat", cursor="hand2",
                  padx=10, pady=5, command=self.load_history_tab).pack(side="right", padx=5)

        style = ttk.Style()
        style.configure("Treeview", background="#1a1a2e", foreground="white",
                        fieldbackground="#1a1a2e", rowheight=30, font=("Courier New", 11))
        style.configure("Treeview.Heading", background="#e94560", foreground="white",
                        font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", "#e94560")])

        cols = ("Password", "Length", "Strength", "Date")
        self.hist_tree = ttk.Treeview(self.tab_hist, columns=cols, show="headings", height=16)
        self.hist_tree.heading("Password", text="Password")
        self.hist_tree.heading("Length",   text="Len")
        self.hist_tree.heading("Strength", text="Strength")
        self.hist_tree.heading("Date",     text="Date")
        self.hist_tree.column("Password", width=280)
        self.hist_tree.column("Length",   width=50,  anchor="center")
        self.hist_tree.column("Strength", width=110, anchor="center")
        self.hist_tree.column("Date",     width=140, anchor="center")

        sb = ttk.Scrollbar(self.tab_hist, orient="vertical", command=self.hist_tree.yview)
        self.hist_tree.configure(yscrollcommand=sb.set)
        self.hist_tree.pack(side="left", fill="both", expand=True, padx=(20,0), pady=5)
        sb.pack(side="right", fill="y", pady=5, padx=(0,10))

        self.hist_tree.bind("<Double-1>", self.copy_from_history)
        self.load_history_tab()

    def load_history_tab(self):
        for row in self.hist_tree.get_children():
            self.hist_tree.delete(row)
        for entry in load_history():
            self.hist_tree.insert("", "end",
                values=(entry["password"], entry["length"],
                        entry["strength"], entry["date"]))

    def copy_from_history(self, event):
        item = self.hist_tree.selection()
        if item:
            pw = self.hist_tree.item(item[0])["values"][0]
            try:
                pyperclip.copy(str(pw))
                messagebox.showinfo("Copied ✅", "Password copied to clipboard!")
            except:
                messagebox.showinfo("Password", str(pw))

    def clear_history(self):
        if messagebox.askyesno("Confirm", "Clear all saved passwords?"):
            with open(HISTORY_FILE, "w") as f:
                json.dump([], f)
            self.load_history_tab()


# ─── MAIN ────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()
