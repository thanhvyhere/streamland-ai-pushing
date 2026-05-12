from fastapi import FastAPI
from app.routes.predict import router

app = FastAPI(
    title="Multi Model AI Service"
)

@app.get("/")
def home():

    return {
        "status": "running"
    }

app.include_router(
    router,
    prefix="/predict",
    tags=["Prediction"]
)