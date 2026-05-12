from fastapi import APIRouter
from app.model_manager import get_model

router = APIRouter()

@router.post("/")
async def transcript():

    model = get_model("transcript")

    result = model("audio.mp3")

    return result