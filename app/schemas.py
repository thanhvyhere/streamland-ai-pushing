from pydantic import BaseModel

class PredictionResponse(BaseModel):
    result: list