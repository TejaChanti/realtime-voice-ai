from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from services.agent import process_intent
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"status": "Realtime Voice AI running"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    try:

        while True:

            text = await websocket.receive_text()

            # process intent
            response, language = process_intent(text)

            # send structured data
            await websocket.send_text(json.dumps({
                "response": response,
                "language": language
            }))

    except WebSocketDisconnect:
        print("Client disconnected")