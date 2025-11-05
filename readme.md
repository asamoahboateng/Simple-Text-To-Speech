# 🗣️ Text-to-Speech Script (Natural Pausing with gTTS)

This project converts text into natural-sounding speech using **Google Text-to-Speech (gTTS)**.  
It automatically detects **full stops, exclamation marks, and question marks**, and adds short pauses between sentences to make speech more natural.

---

## 🚀 Features

- ✅ Converts any text input into speech
- 🧠 Detects sentence endings (., !, ?)
- ⏸️ Adds short pauses between sentences
- 🎧 Plays speech automatically using `ffplay`
- 🧩 Lightweight — no external APIs or keys needed

---

## Demo
https://tts.asamoahboateng.com

---
## 🧰 Requirements

- Python **3.8+**
- Internet connection (for gTTS)
- FFmpeg (for audio playback)

### 🐍 Python Libraries
Install all Python dependencies using:

```bash
pip install -r requirements.txt
```

## 🎵 System Dependency

Install FFmpeg (required by ffplay):
```bash
sudo apt install ffmpeg
```

## ⚙️ Usage
You can run the script directly from the command line:
```bash
python gtts_speak.py "Hello there. I am Kwame. This script adds pauses naturally!"
```

## 🪄 Optional Improvements
You can enhance the project by:
- Adding shorter pauses after commas
- Saving generated speech to a file
- Supporting multiple languages or accents
- Integrating into chatbots or desktop apps


## 🧑‍💻 Author
Kwame Boateng <kwame@asamoahbaoteng.com>

## 📄 License

MIT License
