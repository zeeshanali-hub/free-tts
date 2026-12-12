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
    
    # Auto-detect script & pick native human voice
    if re.search(r'[\u0D00-\u0D7F]', text):          # Malayalam
        voice = "ml-IN-SobhanaNeural"
    elif re.search(r'[\u0B80-\u0BFF]', text):        # Tamil
        voice = "ta-IN-PallaviNeural"
    elif re.search(r'[\u0400-\u04FF]', text):        # Russian / Cyrillic
        voice = "ru-RU-SvetlanaNeural"
    elif re.search(r'[\u0A00-\u0A7F]', text):        # Punjabi (Gurmukhi)
        voice = "pa-IN-GurpreetNeural"
    elif re.search(r'[\u0900-\u097F]', text):        # Hindi / Devanagari
        voice = "hi-IN-SwaraNeural"
    elif re.search(r'[\u067E\u0686\u0698\u06AF]', text) and not re.search(r'[\u0688\u0691\u06BA\u06D2]', text):  # Persian (Farsi)
        voice = "fa-IR-DilaraNeural"
    elif re.search(r'[\u067E\u0686\u0698\u0688\u0691\u06BA\u06D2\u06C1]', text):  # Urdu / Shahmukhi Punjabi
        voice = "ur-PK-UzmaNeural"
    elif re.search(r'[\u0600-\u06FF]', text):        # Arabic (UAE)
        voice = "ar-AE-FatimaNeural"
    else:                                            # English & Latin scripts
        voice = "en-US-AvaMultilingualNeural"

    communicate = edge_tts.Communicate(text, voice)
    audio = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio += chunk["data"]
    return Response(content=audio, media_type="audio/mpeg")
