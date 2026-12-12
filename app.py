from fastapi import FastAPI
from fastapi.responses import Response
import edge_tts

app = FastAPI()

@app.post("/tts")
async def tts(data: dict):
    text = data.get("text", "")
    voice = data.get("voice", "ur-PK-UzmaNeural")
    communicate = edge_tts.Communicate(text, voice)
    audio = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio += chunk["data"]
    return Response(content=audio, media_type="audio/mpeg")
