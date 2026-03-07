# PixelScribe API

PixelScribe API is a redesigned backend-first accessibility platform for visually impaired users.
It exposes image understanding capabilities as HTTP APIs so any web app, Android/iOS app, or wearable client can integrate it.

## What this redesign solves

Your original script mixed GUI, camera capture, AI calls, and speech in one desktop process.
This redesign separates concerns into:

- **API layer** (FastAPI routes)
- **Service layer** (captioning, OCR, obstacle analysis, assistive chat)
- **Provider layer** (LLM / OCR / detection providers with fallback implementations)
- **Config layer** (environment-driven setup)

This makes PixelScribe:

- deployable on cloud/edge
- reusable by multiple client applications
- easier to test and maintain
- safer for secrets management

## Architecture

```text
Client App (mobile/web)
   -> FastAPI Gateway
      -> Caption Service  -> LLM Provider (Gemini/Mock)
      -> OCR Service      -> OCR Provider (EasyOCR/Mock)
      -> Navigation       -> Obstacle Detector (OpenCV baseline, YOLO-ready)
      -> Assistive Chat   -> LLM Provider
```

## Quick start

1. Install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

2. Configure environment:

```bash
cp .env.example .env
```

3. Start server:

```bash
uvicorn app.main:app --reload
```

4. Open docs:

- Swagger: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

## Endpoints

- `POST /v1/vision/describe` - concise scene description from image
- `POST /v1/vision/ocr` - text extraction from image
- `POST /v1/vision/obstacles` - obstacle warnings (left/right/center and severity)
- `POST /v1/vision/ask` - ask a question about an image

All endpoints accept `multipart/form-data` image uploads.

## Production notes

- Keep API keys in environment variables only.
- Put authentication/rate limiting in front of this API.
- For real-time navigation, stream camera frames from client and call `/obstacles` every N frames.
- Replace mock providers with Gemini + EasyOCR + YOLO in containerized deployments.
