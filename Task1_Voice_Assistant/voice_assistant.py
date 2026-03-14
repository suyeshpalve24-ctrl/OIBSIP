# ============================================================
#   JARVIS - Advanced Python Voice Assistant
#   Oasis Infobyte Internship | Task 1
#   Author: Suyash Palve
# ============================================================

import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import webbrowser
import os
import smtplib
import json
import threading
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ─── CONFIG ──────────────────────────────────────────────────
# Put your details here
YOUR_NAME       = "Aditya"
EMAIL_ADDRESS   = "your_email@gmail.com"      # sender Gmail
EMAIL_PASSWORD  = "your_app_password"         # Gmail App Password (NOT your real password)
WEATHER_API_KEY = "your_openweathermap_key"   # Free from openweathermap.org
DEFAULT_CITY    = "Pune"

REMINDERS = []   # in-memory reminder list

# ─── ENGINE SETUP ────────────────────────────────────────────
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)   # 0 = male, 1 = female
engine.setProperty('rate', 175)
engine.setProperty('volume', 1.0)

# ─── SPEAK ───────────────────────────────────────────────────
def speak(text):
    print(f"\n🤖 JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()

# ─── LISTEN ──────────────────────────────────────────────────
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.pause_threshold = 1
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            return ""

    try:
        command = recognizer.recognize_google(audio).lower()
        print(f"👤 You said: {command}")
        return command
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Please repeat.")
        return ""
    except sr.RequestError:
        speak("Network error. Please check your connection.")
        return ""

# ─── GREET ───────────────────────────────────────────────────
def greet():
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        period = "Good morning"
    elif 12 <= hour < 17:
        period = "Good afternoon"
    else:
        period = "Good evening"
    speak(f"{period}, {YOUR_NAME}! I'm JARVIS, your personal assistant. How can I help you?")

# ─── TIME & DATE ─────────────────────────────────────────────
def tell_time():
    t = datetime.datetime.now().strftime('%I:%M %p')
    speak(f"The current time is {t}")

def tell_date():
    d = datetime.date.today().strftime('%B %d, %Y')
    speak(f"Today is {d}")

# ─── WEATHER (OpenWeatherMap API) ────────────────────────────
def get_weather(city=DEFAULT_CITY):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        data = requests.get(url).json()
        if data["cod"] != 200:
            speak(f"Could not find weather for {city}.")
            return
        desc    = data["weather"][0]["description"]
        temp    = data["main"]["temp"]
        feels   = data["main"]["feels_like"]
        humidity= data["main"]["humidity"]
        speak(f"Weather in {city}: {desc}. Temperature is {temp}°C, feels like {feels}°C with {humidity}% humidity.")
    except Exception as e:
        speak("I couldn't fetch weather data. Please check your API key.")
        print(e)

# ─── WIKIPEDIA ───────────────────────────────────────────────
def wiki_search(query):
    try:
        speak(f"Searching Wikipedia for {query}...")
        result = wikipedia.summary(query, sentences=2)
        print(f"\n📖 Wikipedia: {result}")
        speak(result)
    except wikipedia.exceptions.DisambiguationError as e:
        speak(f"There are multiple results. Try being more specific.")
    except Exception:
        speak("I couldn't find that on Wikipedia.")

# ─── WEB SEARCH ──────────────────────────────────────────────
def web_search(query):
    speak(f"Searching the web for {query}")
    pywhatkit.search(query)

# ─── OPEN APPS / WEBSITES ────────────────────────────────────
def open_app(command):
    apps = {
        "youtube"  : "https://youtube.com",
        "google"   : "https://google.com",
        "gmail"    : "https://mail.google.com",
        "github"   : "https://github.com",
        "linkedin" : "https://linkedin.com",
        "notepad"  : "notepad",
        "calculator": "calc",
        "file explorer": "explorer",
    }
    for key, val in apps.items():
        if key in command:
            if val.startswith("http"):
                webbrowser.open(val)
                speak(f"Opening {key}")
            else:
                os.system(val)
                speak(f"Opening {key}")
            return
    speak("I don't know how to open that.")

# ─── SEND EMAIL (Gmail SMTP) ──────────────────────────────────
def send_email():
    speak("Who should I send the email to?")
    recipient = listen()
    speak(f"What is the subject?")
    subject = listen()
    speak("What should the message say?")
    body = listen()

    try:
        msg = MIMEMultipart()
        msg['From']    = EMAIL_ADDRESS
        msg['To']      = recipient
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, recipient, msg.as_string())
        server.quit()
        speak(f"Email sent successfully to {recipient}!")
    except Exception as e:
        speak("Sorry, I couldn't send the email. Please check your credentials.")
        print(e)

# ─── REMINDERS ───────────────────────────────────────────────
def set_reminder():
    speak("What should I remind you about?")
    task = listen()
    speak("In how many minutes?")
    try:
        mins = int(''.join(filter(str.isdigit, listen())))
    except:
        speak("I didn't catch the time. Reminder not set.")
        return
    REMINDERS.append({"task": task, "time": mins})
    speak(f"Reminder set! I'll remind you about '{task}' in {mins} minutes.")

    def reminder_trigger():
        import time
        time.sleep(mins * 60)
        speak(f"⏰ Reminder: {task}")

    threading.Thread(target=reminder_trigger, daemon=True).start()

def list_reminders():
    if not REMINDERS:
        speak("You have no reminders set.")
    else:
        speak(f"You have {len(REMINDERS)} reminder(s).")
        for i, r in enumerate(REMINDERS, 1):
            speak(f"Reminder {i}: {r['task']} in {r['time']} minutes.")

# ─── JOKES ───────────────────────────────────────────────────
def tell_joke():
    try:
        res = requests.get("https://official-joke-api.appspot.com/random_joke").json()
        speak(res["setup"])
        import time; time.sleep(1.5)
        speak(res["punchline"])
    except:
        speak("Why don't scientists trust atoms? Because they make up everything!")

# ─── MAIN COMMAND PROCESSOR ──────────────────────────────────
def process_command(command):
    if not command:
        return True

    # Greetings
    if any(w in command for w in ["hello", "hi", "hey", "good morning", "good evening"]):
        speak(f"Hello {YOUR_NAME}! How can I assist you?")

    # Time & Date
    elif "time" in command:
        tell_time()
    elif "date" in command or "today" in command:
        tell_date()

    # Weather
    elif "weather" in command:
        if "in" in command:
            city = command.split("in")[-1].strip()
            get_weather(city)
        else:
            get_weather()

    # Wikipedia
    elif "who is" in command:
        query = command.replace("who is", "").strip()
        wiki_search(query)
    elif "what is" in command:
        query = command.replace("what is", "").strip()
        wiki_search(query)
    elif "tell me about" in command:
        query = command.replace("tell me about", "").strip()
        wiki_search(query)

    # Web Search
    elif "search" in command or "google" in command:
        speak("What do you want to search?")
        query = listen()
        if query:
            web_search(query)

    # Open apps / websites
    elif "open" in command:
        open_app(command)

    # Play music on YouTube
    elif "play" in command:
        song = command.replace("play", "").strip()
        speak(f"Playing {song} on YouTube")
        pywhatkit.playonyt(song)

    # Email
    elif "send email" in command or "email" in command:
        send_email()

    # Reminders
    elif "remind" in command or "set reminder" in command:
        set_reminder()
    elif "my reminders" in command or "list reminders" in command:
        list_reminders()

    # Joke
    elif "joke" in command:
        tell_joke()

    # System info
    elif "your name" in command:
        speak("I am JARVIS, your advanced Python voice assistant.")

    elif "how are you" in command:
        speak("I'm running at full capacity, thank you for asking!")

    # Exit
    elif any(w in command for w in ["exit", "quit", "goodbye", "bye", "stop"]):
        speak(f"Goodbye {YOUR_NAME}! Have a great day!")
        return False

    else:
        speak(f"I heard '{command}' but I'm not sure how to help with that yet.")

    return True

# ─── MAIN LOOP ───────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("   🤖 JARVIS - Advanced Python Voice Assistant")
    print("   Oasis Infobyte Internship | Task 1")
    print("=" * 55)
    greet()

    running = True
    while running:
        command = listen()
        running = process_command(command)

    print("\n✅ Assistant stopped.")
