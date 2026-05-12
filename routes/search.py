from fastapi import APIRouter
from app.services.search_service import get_embedding

router = APIRouter()

@router.post("/")
async def search(text: str):

    embedding = get_embedding(text)

    return {
        "embedding": embedding
    }