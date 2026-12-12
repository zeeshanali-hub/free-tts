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
    # Auto-detect script: Urdu/Arabic vs English
    if re.search(r'[\u0600-\u06FF]', text):
        voice = "ur-PK-UzmaNeural"
    else:
        voice = data.get("voice", "en-US-AvaMultilingualNeural")
    communicate = edge_tts.Communicate(text, voice)
    audio = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio += chunk["data"]
    return Response(content=audio, media_type="audio/mpeg")
