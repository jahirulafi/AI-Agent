import google.generativeai as genai
import speech_recognition as sr
import sounddevice as sd
import soundfile as sf
import tkinter as tk
from tkinter import scrolledtext
from threading import Thread
import json
import os
from PIL import Image

# ==============================
# Gemini API Setup
# ==============================
genai.configure(api_key="AIzaSyAxCsiv1jSTV4QSm2WRWTlYfRp6k8Ngw6M")
recognizer = sr.Recognizer()

# ==============================
# File to store chats
# ==============================
CHAT_FILE = "chat_history.json"
if not os.path.exists(CHAT_FILE):
    with open(CHAT_FILE, "w") as f:
        json.dump([], f)

# ==============================
# Functions for chat memory
# ==============================
def load_chats():
    with open(CHAT_FILE, "r") as f:
        return json.load(f)

def save_chats(chats):
    with open(CHAT_FILE, "w") as f:
        json.dump(chats, f, indent=4)

chats = load_chats()
current_chat = None

# ==============================
# Gemini AI Chat
# ==============================
def chat_with_gemini(prompt, context=""):
    try:
        model = genai.GenerativeModel("gemini-2.0-flash-lite")
        if context:
            prompt = f"{context}\nUser: {prompt}"
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {e}"

# ==============================
# Voice input
# ==============================
def listen(duration=5, filename="temp.wav"):
    chat_window_insert("🎤 Listening...\n")
    recording = sd.rec(int(duration * 44100), samplerate=44100, channels=1)
    sd.wait()
    sf.write(filename, recording, 44100)

    with sr.AudioFile(filename) as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio)
        chat_window_insert(f"You (voice): {text}\n")
        return text
    except sr.UnknownValueError:
        chat_window_insert("❌ Could not understand audio.\n")
        return None

# ==============================
# Insert text in chat
# ==============================
def chat_window_insert(message, sender="AI"):
    chat_window.config(state=tk.NORMAL)
    if sender == "You":
        chat_window.insert(tk.END, f"You: {message}\n\n")
    elif sender == "AI":
        chat_window.insert(tk.END, f"AI: {message}\n\n")
    else:
        chat_window.insert(tk.END, f"{message}\n")
    chat_window.yview(tk.END)
    chat_window.config(state=tk.DISABLED)

# ==============================
# Send text input
# ==============================
def send_text():
    global current_chat
    user_input = text_entry.get().strip()
    if not user_input or current_chat is None:
        return
    chat_window_insert(user_input, sender="You")
    text_entry.delete(0, tk.END)

    def process():
        context = "\n".join([f"You: {q['user']}\nAI: {q['ai']}" for q in current_chat['conversation']])
        ai_reply = chat_with_gemini(user_input, context)

        chat_window_insert(ai_reply, sender="AI")

        current_chat["conversation"].append({
            "user": user_input,
            "ai": ai_reply
        })

        # ✅ Set title if empty (first user message)
        if not current_chat.get("title"):
            current_chat["title"] = user_input[:50]
            update_chat_list()

        save_chats(chats)

    Thread(target=process).start()

# ==============================
# Voice input
# ==============================
def send_voice():
    def process_voice():
        text = listen(duration=5)
        if text:
            text_entry.insert(0, text)
            send_text()
    Thread(target=process_voice).start()

# ==============================
# New Chat
# ==============================
def new_chat():
    global current_chat
    current_chat = {"title": "", "conversation": []}  # Title empty initially
    chats.append(current_chat)
    save_chats(chats)
    chat_window.config(state=tk.NORMAL)
    chat_window.delete(1.0, tk.END)
    chat_window_insert("🆕 New chat started.\n")
    chat_window.config(state=tk.DISABLED)
    update_chat_list()

# ==============================
# Load selected chat
# ==============================
def load_chat(index):
    global current_chat
    current_chat = chats[index]
    chat_window.config(state=tk.NORMAL)
    chat_window.delete(1.0, tk.END)
    for q in current_chat["conversation"]:
        chat_window.insert(tk.END, f"You: {q['user']}\nAI: {q['ai']}\n\n")
    chat_window.config(state=tk.DISABLED)

# ==============================
# Update chat list in sidebar
# ==============================
def update_chat_list():
    chat_listbox.delete(0, tk.END)
    for chat in chats:
        title = chat.get("title", "Untitled Chat")
        chat_listbox.insert(tk.END, title)

# ==============================
# Tkinter GUI Setup
# ==============================
root = tk.Tk()
root.title("Personal AI Agent")

# ==============================
# ICON (PNG + JPG Support)
# ==============================
icon_path = None
if os.path.exists("image.png"):
    icon_path = "image.png"
elif os.path.exists("image.jpg"):
    icon_path = "image.jpg"

if icon_path:
    try:
        icon_img = Image.open(icon_path)
        icon_img = icon_img.resize((32, 32))
        icon_img.save("app_icon.ico")
        root.iconbitmap("app_icon.ico")
    except Exception as e:
        print("❌ Icon loading error:", e)
else:
    print("⚠️ No icon found! Add image.png or image.jpg")

root.geometry("950x600")
root.configure(bg="#FFFFFF")

# ===== Left Sidebar (Chat History) =====
sidebar = tk.Frame(root, bg="#F7F7F7", width=250)
sidebar.pack(side=tk.LEFT, fill=tk.Y)

tk.Label(sidebar, text="💬 Chat History", font=("Helvetica", 14, "bold"), bg="#F7F7F7").pack(pady=10)

chat_listbox = tk.Listbox(sidebar, font=("Helvetica", 12), bg="#FFFFFF", fg="#000000")
chat_listbox.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)
chat_listbox.bind("<<ListboxSelect>>", lambda e: load_chat(chat_listbox.curselection()[0]) if chat_listbox.curselection() else None)

new_chat_btn = tk.Button(sidebar, text="+ New Chat", command=new_chat, bg="#D3D3D3", fg="#000000", font=("Helvetica", 12, "bold"))
new_chat_btn.pack(pady=10)

# ===== Main Chat Area =====
main_frame = tk.Frame(root, bg="#FFFFFF")
main_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

chat_window = scrolledtext.ScrolledText(
    main_frame,
    wrap=tk.WORD,
    bg="#FFFFFF",
    fg="#000000",
    font=("Helvetica", 12),
    state=tk.DISABLED
)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

frame = tk.Frame(main_frame, bg="#FFFFFF")
frame.pack(padx=10, pady=5, fill=tk.X)

text_entry = tk.Entry(frame, font=("Helvetica", 12), bg="#F0F0F0", fg="#000000", insertbackground="#000000")
text_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5), ipady=6)

send_button = tk.Button(frame, text="Send", command=send_text, bg="#D3D3D3", fg="#000000", font=("Helvetica", 12, "bold"))
send_button.pack(side=tk.LEFT)

voice_button = tk.Button(main_frame, text="🎤 Voice Input", command=send_voice, bg="#D3D3D3", fg="#000000", font=("Helvetica", 12, "bold"))
voice_button.pack(pady=5)

# ==============================
# Start the app
# ==============================
update_chat_list()  # ✅ Load old chats

root.mainloop()
