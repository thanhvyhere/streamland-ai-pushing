from dotenv import load_dotenv
import os

load_dotenv()

HF_USERNAME = os.getenv("HF_USERNAME")
HF_TOKEN = os.getenv("HF_TOKEN")

MODEL_TASK = os.getenv(
    "MODEL_TASK",
    "image-classification"
)