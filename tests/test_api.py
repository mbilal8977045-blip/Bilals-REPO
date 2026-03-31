from io import BytesIO

import numpy as np
from fastapi.testclient import TestClient
from PIL import Image

from app.main import app

client = TestClient(app)


def sample_image_bytes() -> bytes:
    arr = np.full((64, 64, 3), 255, dtype=np.uint8)
    arr[40:, 20:44, :] = 0
    image = Image.fromarray(arr)
    buf = BytesIO()
    image.save(buf, format="PNG")
    return buf.getvalue()


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_describe() -> None:
    files = {"image": ("frame.png", sample_image_bytes(), "image/png")}
    response = client.post("/v1/vision/describe", files=files)
    assert response.status_code == 200
    assert "description" in response.json()


def test_ocr() -> None:
    files = {"image": ("frame.png", sample_image_bytes(), "image/png")}
    response = client.post("/v1/vision/ocr", files=files)
    assert response.status_code == 200
    assert "lines" in response.json()


def test_obstacles() -> None:
    files = {"image": ("frame.png", sample_image_bytes(), "image/png")}
    response = client.post("/v1/vision/obstacles", files=files)
    assert response.status_code == 200
    assert "warnings" in response.json()


def test_ask() -> None:
    files = {"image": ("frame.png", sample_image_bytes(), "image/png")}
    data = {"question": "What is in front of me?"}
    response = client.post("/v1/vision/ask", files=files, data=data)
    assert response.status_code == 200
    assert "answer" in response.json()
