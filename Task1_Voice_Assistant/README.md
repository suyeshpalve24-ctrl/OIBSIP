# 🤖 JARVIS – Advanced Python Voice Assistant

**Oasis Infobyte Python Developer Internship | Task 1**

---

## 📌 Project Description

JARVIS is an advanced voice-controlled personal assistant built with Python. It uses Natural Language Processing to understand spoken commands and respond intelligently using Text-to-Speech.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎤 Voice Recognition | Listens and understands natural speech |
| 🔊 Text-to-Speech | Responds with a human-like voice |
| ⏰ Time & Date | Tells current time and date |
| 🌦️ Weather Updates | Real-time weather via OpenWeatherMap API |
| 📧 Send Emails | Sends emails via Gmail SMTP |
| ⏳ Reminders | Sets timed reminders using threading |
| 📖 Wikipedia Search | Fetches summaries from Wikipedia |
| 🌐 Web Search | Google search via PyWhatKit |
| ▶️ Play Music | Plays YouTube videos by voice |
| 🖥️ Open Apps | Opens Notepad, Calculator, GitHub, LinkedIn etc. |
| 😂 Tell Jokes | Fetches random jokes from an API |

---

## 🛠️ Tech Stack

- **Python 3.x**
- `SpeechRecognition` – Voice input
- `pyttsx3` – Text to speech
- `PyAudio` – Microphone access
- `Wikipedia` – Knowledge search
- `PyWhatKit` – Web & YouTube search
- `Requests` – Weather & Joke APIs
- `smtplib` – Email sending
- `threading` – Background reminders

---

## ⚙️ Setup Instructions (Windows)

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/OIBSIP.git
cd OIBSIP/Task1_Voice_Assistant
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

> ⚠️ If `pyaudio` fails:
> ```bash
> pip install pipwin
> pipwin install pyaudio
> ```

### 3. Configure API Keys
Open `voice_assistant.py` and update these lines:
```python
EMAIL_ADDRESS   = "your_email@gmail.com"
EMAIL_PASSWORD  = "your_gmail_app_password"
WEATHER_API_KEY = "your_openweathermap_api_key"
DEFAULT_CITY    = "Pune"
```

> 🔑 Get free weather API key: https://openweathermap.org/api
> 🔑 Gmail App Password: Google Account → Security → 2FA → App Passwords

### 4. Run the Assistant
```bash
python voice_assistant.py
```

---

## 🗣️ Voice Commands

| Say This | What Happens |
|---|---|
| "Hello" | Greets you |
| "What time is it?" | Tells current time |
| "What's today's date?" | Tells today's date |
| "What's the weather?" | Weather for default city |
| "What's the weather in Mumbai?" | Weather for specific city |
| "Who is Elon Musk?" | Wikipedia summary |
| "What is machine learning?" | Wikipedia summary |
| "Search Python tutorials" | Google search |
| "Play Bollywood songs" | YouTube playback |
| "Open YouTube" | Opens YouTube |
| "Open GitHub" | Opens GitHub |
| "Send email" | Guided email sending |
| "Set reminder" | Sets a timed reminder |
| "Tell me a joke" | Random joke |
| "Exit" | Stops the assistant |

---

## 📁 Project Structure

```
OIBSIP/
└── Task1_Voice_Assistant/
    ├── voice_assistant.py   ← Main program
    ├── requirements.txt     ← Dependencies
    └── README.md            ← Documentation
```

---

## 👤 Author

**Aditya Palve**
Python Developer Intern – Oasis Infobyte

---

## 📄 License
This project is part of the Oasis Infobyte Internship Program.
