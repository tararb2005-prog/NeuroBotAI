from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class User(BaseModel):
    username: str
    password: str

# TEMP DATABASE (in memory)
users = {}

@router.post("/signup")
def signup(user: User):
    if user.username in users:
        return {"success": False}

    users[user.username] = user.password
    return {"success": True}


@router.post("/login")
def login(user: User):
    if user.username in users and users[user.username] == user.password:
        return {"success": True}

    return {"success": False}