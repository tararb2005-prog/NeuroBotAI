from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class ImageRequest(BaseModel):
    prompt: str

@router.post("/image")
def generate_image(req: ImageRequest):
    return {
        "image_url": f"https://source.unsplash.com/600x400/?{req.prompt}"
    }