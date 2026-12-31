"""Settings for the app, read from the .env file."""

from dotenv import dotenv_values

settings = dotenv_values(".env")

API_KEY = settings.get("OPENROUTER_API_KEY", "")
BASE_URL = settings.get("BASE_URL", "https://openrouter.ai/api/v1")
MODEL = settings.get("MODEL", "")
