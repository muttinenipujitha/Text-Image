from fastapi import FastAPI, WebSocket, Request, UploadFile, File
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
from pathlib import Path
import asyncio
import base64
import os
from generate import generate_image_bytes

app = FastAPI()
BASE = Path(__file__).resolve().parent
app.mount('/static', StaticFiles(directory=BASE / 'static'), name='static')

@app.get('/')
async def index():
    return FileResponse(BASE / 'static' / 'index.html')

@app.post('/generate')
async def generate(request: Request):
    data = await request.json()
    prompt = data.get('prompt','')
    image_bytes = await asyncio.get_event_loop().run_in_executor(None, generate_image_bytes, prompt)
    # return base64 image data
    return {'image_b64': base64.b64encode(image_bytes).decode('ascii')}

# Simple WebSocket endpoint for realtime usage
@app.websocket("/ws/generate")
async def ws_generate(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            msg = await ws.receive_json()
            prompt = msg.get('prompt','')
            # run generator in executor so uvicorn loop isn't blocked
            loop = asyncio.get_event_loop()
            image_bytes = await loop.run_in_executor(None, generate_image_bytes, prompt)
            b64 = base64.b64encode(image_bytes).decode('ascii')
            await ws.send_json({'image_b64': b64})
    except Exception as e:
        await ws.close()
        print('WebSocket closed:', e)

if __name__ == '__main__':
    uvicorn.run('app:app', host='0.0.0.0', port=8000, reload=True)
