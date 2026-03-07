from functools import lru_cache

from app.services.navigation import ObstacleDetector
from app.services.providers import build_llm_provider, build_ocr_provider
from app.services.vision import VisionService


@lru_cache
def get_vision_service() -> VisionService:
    return VisionService(
        llm=build_llm_provider(),
        ocr=build_ocr_provider(),
        detector=ObstacleDetector(),
    )
