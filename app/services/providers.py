from __future__ import annotations

from dataclasses import dataclass
import numpy as np

from app.core.config import settings


@dataclass(slots=True)
class LLMProvider:
    def describe(self, image: np.ndarray) -> str:
        raise NotImplementedError

    def ask(self, image: np.ndarray, question: str) -> str:
        raise NotImplementedError


@dataclass(slots=True)
class MockLLMProvider(LLMProvider):
    def describe(self, image: np.ndarray) -> str:
        h, w, _ = image.shape
        return f"Scene captured at {w}x{h}. Objects likely present ahead."

    def ask(self, image: np.ndarray, question: str) -> str:
        return f"Mock answer for question: {question}"


@dataclass(slots=True)
class GeminiProvider(LLMProvider):
    api_key: str
    model: str

    def _client(self):
        import google.generativeai as genai

        genai.configure(api_key=self.api_key)
        return genai.GenerativeModel(self.model)

    def describe(self, image: np.ndarray) -> str:
        model = self._client()
        response = model.generate_content([
            "Describe what is directly in front in one short sentence under 15 words.",
            image,
        ])
        return response.text.strip()

    def ask(self, image: np.ndarray, question: str) -> str:
        model = self._client()
        response = model.generate_content([f"Answer briefly: {question}", image])
        return response.text.strip()


@dataclass(slots=True)
class OCRProvider:
    def extract(self, image: np.ndarray) -> list[str]:
        raise NotImplementedError


@dataclass(slots=True)
class MockOCRProvider(OCRProvider):
    def extract(self, image: np.ndarray) -> list[str]:
        return ["No OCR engine configured. Enable EasyOCR provider."]


@dataclass(slots=True)
class EasyOCRProvider(OCRProvider):
    def __post_init__(self):
        import easyocr

        self.reader = easyocr.Reader(["en"], gpu=False)

    def extract(self, image: np.ndarray) -> list[str]:
        results = self.reader.readtext(image)
        return [text for _, text, prob in results if prob > 0.5]


def build_llm_provider() -> LLMProvider:
    if settings.use_mocks or not settings.gemini_api_key:
        return MockLLMProvider()
    return GeminiProvider(api_key=settings.gemini_api_key, model=settings.gemini_model)


def build_ocr_provider() -> OCRProvider:
    if settings.use_mocks:
        return MockOCRProvider()
    return EasyOCRProvider()
