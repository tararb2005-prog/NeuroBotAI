from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat(data: dict):
    message = data.get("message")

    try:
        res = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "tinyllama",
                "prompt": message,
                "stream": False
            },
            timeout=60
        )

        result = res.json()
        return {"response": result.get("response", "No response")}

    except Exception as e:
        return {"response": f"Error: {str(e)}"}