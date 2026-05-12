from fastapi import APIRouter
from app.model_manager import get_model

router = APIRouter()

@router.post("/")
async def chatbot(message: str):

    model = get_model("chatbot")

    result = model(
        message,
        max_new_tokens=500
    )

    return result