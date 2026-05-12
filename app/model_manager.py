from transformers import pipeline
from app.ai_registry import AI_MODELS

loaded_models = {}

def get_model(ai_name: str):

    if ai_name in loaded_models:
        return loaded_models[ai_name]

    config = AI_MODELS[ai_name]

    model = pipeline(
        task=config["task"],
        model=config["repo"]
    )

    loaded_models[ai_name] = model

    return model