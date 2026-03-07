from __future__ import annotations

from dataclasses import dataclass
import numpy as np

from app.services.providers import LLMProvider, OCRProvider
from app.services.navigation import ObstacleDetector


@dataclass(slots=True)
class VisionService:
    llm: LLMProvider
    ocr: OCRProvider
    detector: ObstacleDetector

    def describe(self, image: np.ndarray) -> str:
        return self.llm.describe(image)

    def ask(self, image: np.ndarray, question: str) -> str:
        return self.llm.ask(image, question)

    def read_text(self, image: np.ndarray) -> list[str]:
        return self.ocr.extract(image)

    def detect_obstacles(self, image: np.ndarray) -> list[dict[str, str]]:
        return self.detector.detect(image)
