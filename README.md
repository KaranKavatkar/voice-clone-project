# 🎙️ VoiceCraft — AI Voice Cloning

> Clone any voice in seconds using AI. Upload a sample or record live, type your text, and hear it spoken back in the cloned voice — instantly.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Cartesia](https://img.shields.io/badge/Cartesia-Sonic--2-8B5CF6?style=for-the-badge&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-Server-FF6B35?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)

---

## 📌 Overview

**VoiceCraft** is a full-stack AI voice cloning web app built with **FastAPI** and **Cartesia AI**.  
Upload a voice sample or record live in the browser, type any text, and get it spoken back in your exact cloned voice.

---

## ✨ Features

| Feature | Description |
|--------|-------------|
| 🎤 Upload Audio | Supports `.wav` `.mp3` `.webm` `.ogg` `.m4a` |
| 🔴 Record Live | Record directly in browser with waveform + timer |
| 🧠 AI Voice Cloning | Powered by Cartesia `sonic-2` model |
| 🔑 Voice ID Output | Displays the Cartesia Voice ID after cloning |
| 📋 Copy Voice ID | One-click copy button for the Voice ID |
| ▶️ Instant Playback | Listen to cloned audio in the browser |
| ⬇️ Download MP3 | Save the generated audio to your device |
| 🌙 Dark UI | Clean modern dark-themed interface |

---

## 🗂️ Project Structure

```
Voice-clone-project/
│
├── 📄 main.py                  # FastAPI backend — all API logic
├── 📄 requirements.txt         # Python dependencies
├── 📄 .gitignore               # Ignores uploads/, output/
│
├── 📁 templates/
│   └── 📄 index.html           # Frontend UI
│
├── 📁 uploads/                 # Incoming voice samples (auto-created)
└── 📁 output/                  # Generated MP3 files (auto-created)
```

---

## 🚀 Getting Started

### Step 1 — Clone the repository

```bash
git clone https://github.com/KaranKavatkar/Voice-clone-project.git
cd Voice-clone-project
```

### Step 2 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3 — Add your Cartesia API Key

Open `main.py` and find this line near the top:

```python
CARTESIA_API_KEY = "your_cartesia_api_key_here"
```

Replace it with your actual key from 👉 [play.cartesia.ai](https://play.cartesia.ai)

```python
CARTESIA_API_KEY = "sk_car_xxxxxxxxxxxxxxxx"  # ← paste your key here
```

> 🔑 You need a **paid Cartesia account** to use voice cloning.  
> Get your API key at [play.cartesia.ai → API Keys](https://play.cartesia.ai)

### Step 4 — Run the server

```bash
python -m uvicorn main:app --reload --port 8000
```

### Step 5 — Open in browser

```
http://localhost:8000
```

---

## 🔧 How It Works

```
1. User uploads audio sample OR records live in browser
            ↓
2. POST /voices/clone  →  Cartesia clones the voice → returns voice_id
            ↓
3. POST /tts/bytes     →  Cartesia speaks the text using cloned voice
            ↓
4. DELETE /voices/{id} →  Auto-cleanup after generation
            ↓
5. Browser shows Voice ID, plays & downloads the MP3 🎉
```

---

## ⚙️ API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Serves the frontend UI |
| `POST` | `/clone-voice` | Clones voice + generates speech + returns voice_id |
| `GET` | `/output/{filename}` | Streams the generated MP3 |

### Sample API Response

```json
{
  "audio_url": "/output/abc123.mp3",
  "voice_id": "cartesia-voice-id-here",
  "message": "Voice cloned and audio generated successfully!"
}
```

---

## 📦 Tech Stack

| Layer | Technology |
|-------|------------|
| 🐍 Backend | FastAPI (Python 3.11) |
| 🤖 AI Model | Cartesia Sonic-2 |
| 🎨 Frontend | HTML5 + CSS3 + Vanilla JavaScript |
| 🎙️ Recording | Web Audio API (MediaRecorder) |
| ⚡ Server | Uvicorn |

---

## 🎙️ Tips for Best Voice Cloning Quality

- ✅ Use at least **10–30 seconds** of clear audio
- ✅ **No background noise**, music, or echo
- ✅ Prefer **`.wav` format** over `.mp3`
- ✅ Only **one speaker** in the recording
- ✅ Speak naturally at a normal pace

---

## 🔒 Security Notes

- **Never share your Cartesia API key publicly**
- The `.gitignore` already excludes `uploads/` and `output/` folders
- If your key gets exposed, rotate it at [play.cartesia.ai](https://play.cartesia.ai)

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙌 Built With

- [Cartesia AI](https://cartesia.ai) — Sonic-2 voice cloning model
- [FastAPI](https://fastapi.tiangolo.com) — Python web framework
- [Uvicorn](https://www.uvicorn.org) — ASGI server

---

> ⚠️ **Disclaimer:** This tool is intended for **personal and creative use only**.  
> Do not use voice cloning to impersonate others without their consent.
