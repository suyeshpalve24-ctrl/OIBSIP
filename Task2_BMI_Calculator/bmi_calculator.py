# ============================================================
#   Advanced BMI Calculator with GUI
#   Oasis Infobyte Internship | Task 2
#   Author: Aditya Palve
#   Libraries: Tkinter, Matplotlib, SQLite3
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import datetime
import os

# ─── DATABASE SETUP ──────────────────────────────────────────
DB_FILE = "bmi_data.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS bmi_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def save_record(name, weight, height, bmi, category):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    c.execute("INSERT INTO bmi_records (name, weight, height, bmi, category, date) VALUES (?,?,?,?,?,?)",
              (name, weight, height, bmi, category, date))
    conn.commit()
    conn.close()

def get_records(name=None):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    if name:
        c.execute("SELECT * FROM bmi_records WHERE name=? ORDER BY date DESC", (name,))
    else:
        c.execute("SELECT * FROM bmi_records ORDER BY date DESC")
    rows = c.fetchall()
    conn.close()
    return rows

def get_all_names():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT DISTINCT name FROM bmi_records ORDER BY name")
    names = [row[0] for row in c.fetchall()]
    conn.close()
    return names

def delete_record(record_id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM bmi_records WHERE id=?", (record_id,))
    conn.commit()
    conn.close()

# ─── BMI LOGIC ───────────────────────────────────────────────
def calculate_bmi(weight, height):
    return round(weight / (height ** 2), 2)

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight", "#3498db"
    elif bmi < 25:
        return "Normal Weight", "#2ecc71"
    elif bmi < 30:
        return "Overweight", "#f39c12"
    else:
        return "Obese", "#e74c3c"

def get_health_tip(category):
    tips = {
        "Underweight": "💡 Tip: Consider a nutrient-rich diet with more calories. Consult a dietitian.",
        "Normal Weight": "✅ Great! Maintain your healthy weight with balanced diet and regular exercise.",
        "Overweight": "⚠️ Tip: Try reducing processed foods and increasing physical activity.",
        "Obese": "🚨 Tip: Please consult a healthcare professional for a personalized weight loss plan."
    }
    return tips.get(category, "")

# ─── MAIN APP ────────────────────────────────────────────────
class BMIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced BMI Calculator — Oasis Infobyte")
        self.root.geometry("900x700")
        self.root.configure(bg="#1a1a2e")
        self.root.resizable(True, True)

        init_db()
        self.build_ui()

    def build_ui(self):
        # ── Header ──
        header = tk.Frame(self.root, bg="#16213e", pady=15)
        header.pack(fill="x")
        tk.Label(header, text="⚖️  BMI Calculator", font=("Segoe UI", 22, "bold"),
                 bg="#16213e", fg="#e94560").pack()
        tk.Label(header, text="Oasis Infobyte Internship | Task 2 | Aditya Palve",
                 font=("Segoe UI", 10), bg="#16213e", fg="#a0a0b0").pack()

        # ── Notebook (Tabs) ──
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background="#1a1a2e", borderwidth=0)
        style.configure("TNotebook.Tab", background="#16213e", foreground="#a0a0b0",
                        padding=[20, 8], font=("Segoe UI", 11))
        style.map("TNotebook.Tab", background=[("selected", "#e94560")],
                  foreground=[("selected", "white")])

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_calc    = tk.Frame(self.notebook, bg="#1a1a2e")
        self.tab_history = tk.Frame(self.notebook, bg="#1a1a2e")
        self.tab_trend   = tk.Frame(self.notebook, bg="#1a1a2e")

        self.notebook.add(self.tab_calc,    text="  Calculate BMI  ")
        self.notebook.add(self.tab_history, text="  History  ")
        self.notebook.add(self.tab_trend,   text="  Trend Analysis  ")

        self.build_calculator_tab()
        self.build_history_tab()
        self.build_trend_tab()

    # ── TAB 1: CALCULATOR ──────────────────────────────────────
    def build_calculator_tab(self):
        frame = tk.Frame(self.tab_calc, bg="#1a1a2e")
        frame.pack(expand=True, pady=20)

        def label(text):
            return tk.Label(frame, text=text, font=("Segoe UI", 12),
                            bg="#1a1a2e", fg="#c0c0d0", anchor="w")
        def entry():
            e = tk.Entry(frame, font=("Segoe UI", 13), bg="#16213e", fg="white",
                         insertbackground="white", relief="flat",
                         highlightthickness=2, highlightcolor="#e94560",
                         highlightbackground="#333355", width=28)
            return e

        # Name
        label("👤  Your Name").grid(row=0, column=0, sticky="w", pady=6, padx=10)
        self.name_entry = entry()
        self.name_entry.grid(row=0, column=1, pady=6, padx=10)

        # Weight
        label("⚖️  Weight (kg)").grid(row=1, column=0, sticky="w", pady=6, padx=10)
        self.weight_entry = entry()
        self.weight_entry.grid(row=1, column=1, pady=6, padx=10)

        # Height
        label("📏  Height (m)").grid(row=2, column=0, sticky="w", pady=6, padx=10)
        self.height_entry = entry()
        self.height_entry.grid(row=2, column=1, pady=6, padx=10)
        tk.Label(frame, text="e.g. 1.75 for 175 cm", font=("Segoe UI", 9),
                 bg="#1a1a2e", fg="#666688").grid(row=3, column=1, sticky="w", padx=10)

        # Calculate Button
        calc_btn = tk.Button(frame, text="  Calculate BMI  ", font=("Segoe UI", 13, "bold"),
                             bg="#e94560", fg="white", relief="flat", cursor="hand2",
                             padx=20, pady=10, command=self.calculate)
        calc_btn.grid(row=4, column=0, columnspan=2, pady=20)

        # Result area
        self.result_frame = tk.Frame(self.tab_calc, bg="#16213e", padx=30, pady=20)
        self.result_frame.pack(fill="x", padx=40)

        self.bmi_label      = tk.Label(self.result_frame, text="", font=("Segoe UI", 36, "bold"),
                                        bg="#16213e", fg="white")
        self.bmi_label.pack()
        self.category_label = tk.Label(self.result_frame, text="", font=("Segoe UI", 16),
                                        bg="#16213e", fg="white")
        self.category_label.pack()
        self.tip_label      = tk.Label(self.result_frame, text="", font=("Segoe UI", 11),
                                        bg="#16213e", fg="#a0a0b0", wraplength=500)
        self.tip_label.pack(pady=8)

        # BMI Scale bar
        self.scale_canvas = tk.Canvas(self.result_frame, height=40, bg="#16213e",
                                       highlightthickness=0, width=500)
        self.scale_canvas.pack(pady=5)

    def calculate(self):
        name   = self.name_entry.get().strip()
        weight = self.weight_entry.get().strip()
        height = self.height_entry.get().strip()

        if not name:
            messagebox.showwarning("Missing", "Please enter your name.")
            return
        try:
            w = float(weight)
            h = float(height)
            if w <= 0 or h <= 0:
                raise ValueError
            if w > 500 or h > 3:
                raise ValueError("Unrealistic values")
        except ValueError:
            messagebox.showerror("Invalid Input", "Enter valid weight (kg) and height (m).\nHeight example: 1.75")
            return

        bmi = calculate_bmi(w, h)
        category, color = get_category(bmi)
        tip = get_health_tip(category)

        self.bmi_label.config(text=f"BMI: {bmi}", fg=color)
        self.category_label.config(text=f"Category: {category}", fg=color)
        self.tip_label.config(text=tip)

        # Draw scale
        self.draw_scale(bmi, color)

        # Save to DB
        save_record(name, w, h, bmi, category)
        messagebox.showinfo("Saved ✅", f"BMI recorded for {name}!\nBMI: {bmi} ({category})")

    def draw_scale(self, bmi, color):
        c = self.scale_canvas
        c.delete("all")
        w = 500
        # Draw gradient bar segments
        segments = [
            (0, 18.5,  "#3498db", "Underweight"),
            (18.5, 25, "#2ecc71", "Normal"),
            (25, 30,   "#f39c12", "Overweight"),
            (30, 40,   "#e74c3c", "Obese"),
        ]
        total_range = 40
        for (lo, hi, col, lbl) in segments:
            x1 = int((lo / total_range) * w)
            x2 = int((hi / total_range) * w)
            c.create_rectangle(x1, 8, x2, 30, fill=col, outline="")
            c.create_text((x1+x2)//2, 38, text=lbl, fill="#a0a0b0",
                          font=("Segoe UI", 8))

        # Marker
        bmi_clamped = min(bmi, 40)
        mx = int((bmi_clamped / total_range) * w)
        c.create_polygon(mx, 2, mx-6, 8, mx+6, 8, fill="white", outline="")

    # ── TAB 2: HISTORY ─────────────────────────────────────────
    def build_history_tab(self):
        top = tk.Frame(self.tab_history, bg="#1a1a2e")
        top.pack(fill="x", padx=20, pady=10)

        tk.Label(top, text="Filter by Name:", font=("Segoe UI", 11),
                 bg="#1a1a2e", fg="#c0c0d0").pack(side="left", padx=5)

        self.filter_var = tk.StringVar(value="All")
        self.filter_combo = ttk.Combobox(top, textvariable=self.filter_var,
                                          font=("Segoe UI", 11), width=20, state="readonly")
        self.filter_combo.pack(side="left", padx=5)

        tk.Button(top, text="🔄 Refresh", font=("Segoe UI", 10), bg="#e94560",
                  fg="white", relief="flat", cursor="hand2",
                  command=self.load_history).pack(side="left", padx=10)

        tk.Button(top, text="🗑️ Delete Selected", font=("Segoe UI", 10), bg="#333355",
                  fg="white", relief="flat", cursor="hand2",
                  command=self.delete_selected).pack(side="left", padx=5)

        # Treeview
        cols = ("ID", "Name", "Weight(kg)", "Height(m)", "BMI", "Category", "Date")
        style = ttk.Style()
        style.configure("Treeview", background="#16213e", foreground="white",
                        fieldbackground="#16213e", rowheight=28,
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background="#e94560", foreground="white",
                        font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", "#e94560")])

        self.tree = ttk.Treeview(self.tab_history, columns=cols, show="headings", height=15)
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=110, anchor="center")
        self.tree.column("ID", width=40)
        self.tree.column("Date", width=140)

        scrollbar = ttk.Scrollbar(self.tab_history, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(20,0), pady=5)
        scrollbar.pack(side="right", fill="y", pady=5, padx=(0,10))

        self.load_history()

    def load_history(self):
        # Update filter dropdown
        names = ["All"] + get_all_names()
        self.filter_combo["values"] = names

        selected = self.filter_var.get()
        if selected == "All":
            records = get_records()
        else:
            records = get_records(selected)

        for row in self.tree.get_children():
            self.tree.delete(row)

        for r in records:
            tag = r[5].lower().replace(" ", "")
            self.tree.insert("", "end", values=r, tags=(tag,))

        self.tree.tag_configure("normalweight", foreground="#2ecc71")
        self.tree.tag_configure("underweight",  foreground="#3498db")
        self.tree.tag_configure("overweight",   foreground="#f39c12")
        self.tree.tag_configure("obese",        foreground="#e74c3c")

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Select", "Please select a record to delete.")
            return
        if messagebox.askyesno("Confirm", "Delete selected record(s)?"):
            for item in selected:
                record_id = self.tree.item(item)["values"][0]
                delete_record(record_id)
            self.load_history()

    # ── TAB 3: TREND ANALYSIS ──────────────────────────────────
    def build_trend_tab(self):
        top = tk.Frame(self.tab_trend, bg="#1a1a2e")
        top.pack(fill="x", padx=20, pady=10)

        tk.Label(top, text="Select User:", font=("Segoe UI", 11),
                 bg="#1a1a2e", fg="#c0c0d0").pack(side="left", padx=5)

        self.trend_var = tk.StringVar()
        self.trend_combo = ttk.Combobox(top, textvariable=self.trend_var,
                                         font=("Segoe UI", 11), width=20, state="readonly")
        self.trend_combo.pack(side="left", padx=5)

        tk.Button(top, text="📈 Show Trend", font=("Segoe UI", 10), bg="#e94560",
                  fg="white", relief="flat", cursor="hand2",
                  command=self.show_trend).pack(side="left", padx=10)

        tk.Button(top, text="🔄 Refresh Users", font=("Segoe UI", 10), bg="#333355",
                  fg="white", relief="flat", cursor="hand2",
                  command=self.refresh_trend_users).pack(side="left", padx=5)

        self.trend_frame = tk.Frame(self.tab_trend, bg="#1a1a2e")
        self.trend_frame.pack(fill="both", expand=True, padx=20, pady=5)

        self.refresh_trend_users()

    def refresh_trend_users(self):
        names = get_all_names()
        self.trend_combo["values"] = names
        if names:
            self.trend_combo.set(names[0])

    def show_trend(self):
        name = self.trend_var.get()
        if not name:
            messagebox.showinfo("Select", "Please select a user.")
            return

        records = get_records(name)
        if len(records) < 1:
            messagebox.showinfo("No Data", f"No records found for {name}.")
            return

        records = list(reversed(records))  # oldest first
        dates = [r[6] for r in records]
        bmis  = [r[4] for r in records]
        cats  = [r[5] for r in records]
        colors= [get_category(b)[1] for b in bmis]

        # Clear old chart
        for widget in self.trend_frame.winfo_children():
            widget.destroy()

        fig = Figure(figsize=(8, 4.5), facecolor="#1a1a2e")
        ax  = fig.add_subplot(111)
        ax.set_facecolor("#16213e")

        # BMI zones
        ax.axhspan(0,    18.5, alpha=0.15, color="#3498db", label="Underweight")
        ax.axhspan(18.5, 25,   alpha=0.15, color="#2ecc71", label="Normal")
        ax.axhspan(25,   30,   alpha=0.15, color="#f39c12", label="Overweight")
        ax.axhspan(30,   50,   alpha=0.15, color="#e74c3c", label="Obese")

        ax.plot(range(len(bmis)), bmis, color="white", linewidth=2, zorder=3)
        ax.scatter(range(len(bmis)), bmis, c=colors, s=80, zorder=4)

        for i, (b, c) in enumerate(zip(bmis, cats)):
            ax.annotate(f"{b}", (i, b), textcoords="offset points",
                        xytext=(0, 10), ha='center', color="white", fontsize=8)

        ax.set_xticks(range(len(dates)))
        ax.set_xticklabels([d[:10] for d in dates], rotation=30, ha="right",
                           color="#a0a0b0", fontsize=8)
        ax.set_ylabel("BMI", color="#a0a0b0")
        ax.set_title(f"BMI Trend for {name}", color="white", fontsize=13, fontweight="bold")
        ax.tick_params(colors="#a0a0b0")
        ax.spines[:].set_color("#333355")
        ax.legend(loc="upper right", fontsize=8, facecolor="#16213e",
                  labelcolor="white", edgecolor="#333355")
        ax.set_ylim(10, max(max(bmis)+5, 35))

        # Stats summary
        avg_bmi = round(sum(bmis)/len(bmis), 2)
        min_bmi = min(bmis)
        max_bmi = max(bmis)
        fig.text(0.01, 0.01,
                 f"Records: {len(bmis)}  |  Avg BMI: {avg_bmi}  |  Min: {min_bmi}  |  Max: {max_bmi}",
                 color="#a0a0b0", fontsize=9)

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=self.trend_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)


# ─── MAIN ────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = BMIApp(root)
    root.mainloop()
