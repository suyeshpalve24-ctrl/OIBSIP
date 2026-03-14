# ⚖️ Advanced BMI Calculator with GUI

**Oasis Infobyte Python Developer Internship | Task 2**

---

## 📌 Project Description

A fully-featured graphical BMI Calculator built with Python. It includes a modern dark-themed GUI, SQLite database storage, and Matplotlib trend analysis charts.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎨 Modern Dark GUI | Beautiful Tkinter interface with 3 tabs |
| ⚖️ BMI Calculator | Calculate & classify BMI instantly |
| 📊 Visual BMI Scale | Color-coded scale bar showing your position |
| 💡 Health Tips | Personalized advice based on your BMI |
| 🗄️ Data Storage | SQLite database stores all records |
| 👥 Multi-User | Track BMI for multiple people |
| 📜 History Tab | View, filter & delete past records |
| 📈 Trend Analysis | Line chart showing BMI over time |
| ✅ Input Validation | Handles all invalid inputs gracefully |

---

## 🏷️ BMI Categories

| BMI Range | Category | Color |
|---|---|---|
| Below 18.5 | Underweight | 🔵 Blue |
| 18.5 – 24.9 | Normal Weight | 🟢 Green |
| 25.0 – 29.9 | Overweight | 🟡 Orange |
| 30.0 and above | Obese | 🔴 Red |

---

## 🛠️ Tech Stack

- **Python 3.x**
- `Tkinter` – GUI framework
- `Matplotlib` – Charts & trend graphs
- `SQLite3` – Local database (built into Python)
- `ttk` – Styled widgets

---

## ⚙️ Setup Instructions

### 1. Install Dependencies
```bash
pip install matplotlib
```
> Tkinter and SQLite3 come built-in with Python — no extra install needed!

### 2. Run the App
```bash
python bmi_calculator.py
```

---

## 🗂️ Tabs Guide

### Tab 1 — Calculate BMI
- Enter your name, weight (kg), height (m)
- Click "Calculate BMI"
- See result, category, health tip, and color-coded scale
- Record is saved automatically

### Tab 2 — History
- View all saved BMI records
- Filter by user name
- Delete records
- Color-coded by category

### Tab 3 — Trend Analysis
- Select a user
- View BMI trend line chart over time
- See stats: avg, min, max BMI

---

## 📁 Project Structure

```
OIBSIP/
└── Task2_BMI_Calculator/
    ├── bmi_calculator.py    ← Main program
    ├── bmi_data.db          ← Auto-created database
    └── README.md
```

---

## 👤 Author
**Aditya Palve**
Python Developer Intern – Oasis Infobyte
