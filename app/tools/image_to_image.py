# app/tools/image_to_image.py

from app.core.config import settings
import requests

def image_to_image_generation(prompt: str, image_url: str):
    headers = {
        "Authorization": f"Bearer {settings.COZE_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "bot_id": settings.COZE_BOT_ID,
        "query": prompt,
        "stream": False
    }

    resp = requests.post(
        settings.COZE_API_URL,
        headers=headers,
        json=payload,
        timeout=60
    )

    return resp.json()