from fastapi import FastAPI

from app.api.routes import router as vision_router

app = FastAPI(title="PixelScribe API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(vision_router)
