from fastapi import FastAPI
from fastapi.responses import Response
import edge_tts
import re

app = FastAPI()

@app.get("/")
async def health():
    return {"status": "awake"}

@app.post("/tts")
async def tts(data: dict):
    text = data.get("text", "")
    # Check Urdu-specific letters (پ چ ژ ڈ ڑ ں ے ہ) vs Arabic vs English
    if re.search(r'[\u067E\u0686\u0698\u0688\u0691\u06BA\u06D2\u06C1]', text):
        voice = "ur-PK-UzmaNeural"
    elif re.search(r'[\u0600-\u06FF]', text):
        voice = "ar-AE-FatimaNeural"
    else:
        voice = "en-US-AvaMultilingualNeural"
    communicate = edge_tts.Communicate(text, voice)
    audio = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio += chunk["data"]
    return Response(content=audio, media_type="audio/mpeg")
