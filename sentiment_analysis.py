import os
from transformers import pipeline
from huggingface_hub import login
from dotenv import load_dotenv

load_dotenv()

# authenticate Hugging Face so we can pull models
login(token=os.getenv("HF_TOKEN"))

# build pipeline once
classifier = pipeline("sentiment-analysis")

def analyze_sentiment(text: str):
    """
    Returns (label, score) for a single text string.
    """
    result = classifier(text)[0]
    return result["label"], float(result["score"])
