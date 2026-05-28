import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Meta / WhatsApp
    WHATSAPP_PHONE_NUMBER_ID: str = ""
    WHATSAPP_ACCESS_TOKEN: str = ""
    WEBHOOK_VERIFY_TOKEN: str = "whatsapp_ai_verify_token"
    ALLOWED_TESTERS: str = ""  # Comma-separated list of whitelisted numbers (e.g., '919876543210,919999999999')

    # OpenAI
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4o"

    # App
    DEBUG: bool = True
    PORT: int = 8002

    model_config = SettingsConfigDict(env_file=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), ".env"))

settings = Settings()
