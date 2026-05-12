from fastapi import APIRouter
from app.model_manager import get_model

router = APIRouter()

@router.post("/")
async def summarize(content: str):

    model = get_model("summarizer")

    result = model(
        content,
        max_length=100,
        min_length=30
    )

    return result