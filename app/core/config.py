from dataclasses import dataclass
import os


@dataclass(slots=True)
class Settings:
    env: str = os.getenv("PIXELSCRIBE_ENV", "dev")
    gemini_api_key: str | None = os.getenv("PIXELSCRIBE_GEMINI_API_KEY") or None
    gemini_model: str = os.getenv("PIXELSCRIBE_GEMINI_MODEL", "gemini-1.5-flash")
    use_mocks: bool = os.getenv("PIXELSCRIBE_USE_MOCKS", "true").lower() == "true"


settings = Settings()
