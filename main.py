from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
import requests
import os
import uuid

app = FastAPI()

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

CARTESIA_API_KEY = "sk_car_h7PooTKEy6LnNyfwRSYTEj"  # 🔐 Replace with your new API key

# No Content-Type here — requests sets it automatically for multipart
BASE_HEADERS = {
    "X-API-Key": CARTESIA_API_KEY,
    "Cartesia-Version": "2024-06-10",
}

JSON_HEADERS = {
    "X-API-Key": CARTESIA_API_KEY,
    "Cartesia-Version": "2024-06-10",
    "Content-Type": "application/json"
}


@app.get("/", response_class=HTMLResponse)
def home():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/clone-voice")
async def clone_voice(file: UploadFile = File(...), text: str = Form(...)):
    try:
        # --- Validate inputs ---
        filename_lower = file.filename.lower()
        allowed = (".wav", ".mp3", ".webm", ".ogg", ".m4a")
        if not any(filename_lower.endswith(ext) for ext in allowed):
            return JSONResponse({"error": "Only .wav, .mp3, .webm, .ogg, .m4a allowed"}, status_code=400)

        if not text.strip():
            return JSONResponse({"error": "Text cannot be empty"}, status_code=400)

        file_id = str(uuid.uuid4())
        audio_bytes = await file.read()

        # Determine mime type
        if filename_lower.endswith(".mp3"):
            mime_type = "audio/mpeg"
        elif filename_lower.endswith(".webm"):
            mime_type = "audio/webm"
        elif filename_lower.endswith(".ogg"):
            mime_type = "audio/ogg"
        elif filename_lower.endswith(".m4a"):
            mime_type = "audio/mp4"
        else:
            mime_type = "audio/wav"

        # Save input file locally
        input_path = os.path.join(UPLOAD_FOLDER, f"{file_id}_input")
        with open(input_path, "wb") as f_out:
            f_out.write(audio_bytes)

        # --- Step 1: Clone voice using multipart upload ---
        print(f"Cloning voice... file={file.filename}, mime={mime_type}, size={len(audio_bytes)} bytes")

        clone_response = requests.post(
            "https://api.cartesia.ai/voices/clone",
            headers=BASE_HEADERS,
            data={
                "name": f"voice-{file_id[:8]}",
                "language": "en",
                "mode": "similarity",
                "enhance": "true"
            },
            files={
                "clip": (file.filename, audio_bytes, mime_type)
            }
        )

        print("CLONE STATUS:", clone_response.status_code)
        print("CLONE RESPONSE:", clone_response.text[:500])

        if clone_response.status_code not in (200, 201):
            return JSONResponse({"error": f"Voice cloning failed: {clone_response.text}"}, status_code=500)

        voice_data = clone_response.json()
        voice_id = voice_data.get("id")

        if not voice_id:
            return JSONResponse({"error": "No voice ID returned from Cartesia"}, status_code=500)

        print(f"✅ Voice cloned! voice_id = {voice_id}")

        # --- Step 2: Generate TTS with cloned voice ---
        print("Generating speech...")

        tts_response = requests.post(
            "https://api.cartesia.ai/tts/bytes",
            headers=JSON_HEADERS,
            json={
                "model_id": "sonic-2",
                "transcript": text.strip(),
                "voice": {
                    "mode": "id",
                    "id": voice_id
                },
                "output_format": {
                    "container": "mp3",
                    "encoding": "mp3",
                    "sample_rate": 44100
                },
                "language": "en"
            }
        )

        print("TTS STATUS:", tts_response.status_code)

        if tts_response.status_code != 200:
            requests.delete(
                f"https://api.cartesia.ai/voices/{voice_id}",
                headers=BASE_HEADERS
            )
            return JSONResponse({"error": f"TTS failed: {tts_response.text}"}, status_code=500)

        # Save output audio
        output_path = os.path.join(OUTPUT_FOLDER, f"{file_id}.mp3")
        with open(output_path, "wb") as f_out:
            f_out.write(tts_response.content)

        # Cleanup cloned voice
        del_resp = requests.delete(
            f"https://api.cartesia.ai/voices/{voice_id}",
            headers=BASE_HEADERS
        )
        print("Voice cleaned up:", del_resp.status_code)

        # ✅ Return audio URL + voice_id in response
        return {
            "audio_url": f"/output/{file_id}.mp3",
            "voice_id": voice_id,
            "message": "Voice cloned and audio generated successfully!"
        }

    except Exception as e:
        print("EXCEPTION:", str(e))
        return JSONResponse({"error": str(e)}, status_code=500)


@app.get("/output/{filename}")
def get_audio(filename: str):
    if ".." in filename or "/" in filename:
        return JSONResponse({"error": "Invalid filename"}, status_code=400)
    path = os.path.join(OUTPUT_FOLDER, filename)
    if not os.path.exists(path):
        return JSONResponse({"error": "File not found"}, status_code=404)
    return FileResponse(path, media_type="audio/mpeg")