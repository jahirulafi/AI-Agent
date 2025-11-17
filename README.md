# Project README
**Author:** Md Jahirul Islam Afi

---
### Introduction:
# This project is a fully functional Desktop AI Agent built using Python.
# It uses Google Gemini AI, Voice Recognition, and a clean Tkinter GUI.
# Anyone can download it, install dependencies, and run it easily.


## 📘 Overview  
This project is a Python-based AI Chat Application built using:  
- **Gemini API** (Google Generative AI)  
- **Tkinter** (GUI)  
- **Speech Recognition**  
- **Sounddevice & Soundfile**  
- **JSON** for chat history  
- **Threading** for smooth UI  

The app allows users to interact with AI using **text input** or **voice commands**, and displays responses in a scrollable chat window.

---

## 🛠️ Technologies Used  
### ✔ Programming Language  
- **Python 3**

### ✔ Libraries  
- `google.generativeai`  
- `speech_recognition`  
- `sounddevice`  
- `soundfile`  
- `tkinter`  
- `threading`  
- `json`  
- `os`

---

## 🚀 Features  
- AI interaction using **Google Gemini API**  
- **Voice-to-text** input  
- **Text input**  
- Clean GUI built with Tkinter  
- Handles API errors smoothly  
- Saves chat history in JSON

---

## 📂 How the Project Works  

### 🔹 1. **Gemini Setup**  
You configure the Gemini API using:  
```python
genai.configure(api_key="YOUR_API_KEY")
```

### 🔹 2. Voice Input  
Your app records audio using **sounddevice**, saves it using **soundfile**,  
then converts it to text using **SpeechRecognition**.

### 🔹 3. Text Input  
Users type directly into the message box and send it.

### 🔹 4. AI Response  
The input (voice or text) is passed to the Gemini model, and the result is printed to the GUI.

### 🔹 5. Chat History  
All messages are saved inside `chat_history.json`.

---

## ▶️ How to Run the Project  

1. Install required libraries:
```
pip install google-generativeai speechrecognition sounddevice soundfile
```

2. Make sure your microphone is working.

3. Replace:
```
genai.configure(api_key="PUT_YOUR_KEY_HERE")
```
with your valid Gemini API key.

4. Run the main Python script:
```
python main.py
```

5. The app window will open.  
   - Press **1** for voice  
   - Press **2** for text input  

---

## 🖼️ Output Screenshot Placeholder  
Add your output screenshot below this line:

--------------------------------------------
( Add Screenshot Here )

<img width="160" height="496" alt="Screenshot 2025-11-17 185848" src="https://github.com/user-attachments/assets/7722e78c-ec6b-4b3d-9ec9-b42158f90e74" />
<img width="958" height="238" alt="Screenshot 2025-11-17 185713" src="https://github.com/user-attachments/assets/a4415314-43ec-4e67-80ce-5acd4d413589" />
<img width="955" height="155" alt="Screenshot 2025-11-17 185532" src="https://github.com/user-attachments/assets/277abaab-fcd8-419e-8ce0-f6b107762f5b" />
<img width="959" height="509" alt="Screenshot 2025-11-17 185231" src="https://github.com/user-attachments/assets/6d65cf1e-b5fc-45bc-8541-cfa2d63f45bd" />


--------------------------------------------

---

## © Author  
**Programmed by:** *Md Jahirul Islam Afi*  

---

## ✅ Notes  
- Make sure your API key is valid, otherwise you may face `404`, `409`, or `429` errors.  
- The app uses multi-threading, so the UI stays responsive.

---


