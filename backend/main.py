import os
import tempfile
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response

app = FastAPI(title="LumiKey Free Transcription API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"ok": True, "service": "LumiKey Free transcription", "engine": "Spotify Basic Pitch"}

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    allowed = {".wav", ".mp3", ".m4a", ".ogg", ".flac", ".mp4", ".webm"}
    suffix = Path(file.filename or "audio.wav").suffix.lower()
    if suffix not in allowed:
        raise HTTPException(400, "Upload an audio file (WAV, MP3, M4A, OGG, FLAC, MP4 or WEBM).")

    data = await file.read()
    if not data:
        raise HTTPException(400, "The uploaded file is empty.")
    if len(data) > 40 * 1024 * 1024:
        raise HTTPException(413, "File is too large. Maximum size is 40 MB.")

    try:
        from basic_pitch.inference import predict
        with tempfile.TemporaryDirectory() as tmp:
            source = os.path.join(tmp, "input" + suffix)
            midi_path = os.path.join(tmp, "practice.mid")
            with open(source, "wb") as f:
                f.write(data)
            _, midi_data, _ = predict(source)
            midi_data.write(midi_path)
            with open(midi_path, "rb") as f:
                midi = f.read()
        return Response(
            content=midi,
            media_type="audio/midi",
            headers={"Content-Disposition": 'attachment; filename="practice.mid"'}
        )
    except Exception as exc:
        raise HTTPException(500, "Transcription failed. Try a shorter, clearer audio file.") from exc
