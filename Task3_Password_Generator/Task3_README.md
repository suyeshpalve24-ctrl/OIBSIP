# 🔐 Advanced Random Password Generator with GUI

**Oasis Infobyte Python Developer Internship | Task 3**

---

## 📌 Project Description

A fully-featured graphical Password Generator with a modern dark-themed GUI. Includes real-time strength analysis, clipboard integration, bulk generation, history tracking, and security presets.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎨 Modern Dark GUI | 3-tab Tkinter interface |
| 🔐 Secure Generation | Uses Python `secrets` module (cryptographically secure) |
| ⚙️ Full Customization | Length, char types, excluded characters |
| 🎯 Presets | PIN, Simple, Strong — one-click setups |
| 💪 Strength Meter | Real-time score with animated bar & tips |
| 📋 Clipboard Copy | One-click copy to clipboard |
| 👁️ Show/Hide | Toggle password visibility |
| ⚡ Bulk Generate | Generate up to 50 passwords at once |
| 💾 History | Save & view past passwords with strength info |
| 🗑️ Clear History | Delete saved passwords anytime |

---

## 🏷️ Strength Levels

| Score | Level | Color |
|---|---|---|
| 1–2 | Very Weak | 🔴 Red |
| 3 | Weak | 🟠 Orange |
| 4 | Fair | 🟡 Yellow |
| 5 | Strong | 🟢 Green |
| 6–7 | Very Strong | 💚 Teal |

---

## 🛠️ Tech Stack

- **Python 3.x**
- `Tkinter` + `ttk` – GUI & styled widgets
- `secrets` – Cryptographically secure randomness
- `pyperclip` – Clipboard integration
- `json` – Password history storage
- `re` – Strength analysis with regex

---

## ⚙️ Setup Instructions

### 1. Install Dependencies
```bash
pip install pyperclip
```
> Tkinter comes built-in with Python!

### 2. Run the App
```bash
python password_generator.py
```

---

## 🗂️ Tabs Guide

### Tab 1 — Generate
- Set length (4–64) with slider
- Choose character types
- Exclude specific characters
- Use presets: PIN / Simple / Strong
- See strength bar with live feedback
- Copy to clipboard or save to history

### Tab 2 — Bulk Generate
- Set count (1–50) and length
- Generate all at once with strength tags
- Copy all passwords together

### Tab 3 — History
- View all saved passwords
- Double-click any row to copy it
- Clear entire history

---

## 📁 Project Structure

```
OIBSIP/
└── Task3_Password_Generator/
    ├── password_generator.py    ← Main program
    ├── password_history.json    ← Auto-created history file
    └── README.md
```

---

## 👤 Author
**Aditya Palve**
Python Developer Intern – Oasis Infobyte
