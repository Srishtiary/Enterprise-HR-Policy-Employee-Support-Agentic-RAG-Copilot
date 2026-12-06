from app.core.config import get_settings

settings = get_settings()

print(f"App Name: {settings.app_name}")
print(f"GEMINI API Key: {settings.gemini_api_key}")