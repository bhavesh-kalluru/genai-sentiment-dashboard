import os
import openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_feedback_and_improvements(review: str) -> str:
    """
    Uses GPT-4 to return a summary, sentiment, and actionable improvements
    for the given review. Returns markdown-formatted text.
    """
    prompt = f"""
You are an expert feedback coach.

User feedback:
\"\"\"{review}\"\"\"

Please provide:

1. A one‐word sentiment (Positive, Neutral, or Negative).
2. A one‐sentence summary of the feedback.
3. Three bullet‐point actionable suggestions to improve based on the feedback.

Format your answer in markdown.
"""
    resp = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=300
    )
    return resp.choices[0].message.content.strip()
