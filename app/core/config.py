import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_ENV: str = os.getenv("APP_ENV", "development")
    APP_HOST: str = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT: int = int(os.getenv("APP_PORT", 8000))

    COZE_API_KEY: str = os.getenv("COZE_API_KEY")
    COZE_BOT_ID: str = os.getenv("COZE_BOT_ID")
    COZE_API_URL: str = os.getenv(
        "COZE_API_URL",
        "https://api.coze.cn/open_api/v2/chat"
    )

settings = Settings()