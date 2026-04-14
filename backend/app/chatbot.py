from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class Message(BaseModel):
    message: str

@router.post("/chat")
def chat(msg: Message):
    # simple AI response (for now)
    return {
        "response": f"You said: {msg.message} 🚀"
    }