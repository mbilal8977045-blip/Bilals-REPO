from fastapi import APIRouter, Depends, File, Form, UploadFile

from app.api.deps import get_vision_service
from app.core.image_io import upload_to_rgb_array
from app.core.schemas import AskResponse, DescribeResponse, OCRResponse, ObstaclesResponse
from app.services.vision import VisionService

router = APIRouter(prefix="/v1/vision", tags=["vision"])


@router.post("/describe", response_model=DescribeResponse)
async def describe_image(
    image: UploadFile = File(...),
    service: VisionService = Depends(get_vision_service),
) -> DescribeResponse:
    frame = await upload_to_rgb_array(image)
    return DescribeResponse(description=service.describe(frame))


@router.post("/ocr", response_model=OCRResponse)
async def ocr_image(
    image: UploadFile = File(...),
    service: VisionService = Depends(get_vision_service),
) -> OCRResponse:
    frame = await upload_to_rgb_array(image)
    lines = service.read_text(frame)
    return OCRResponse(lines=lines, combined_text=" ".join(lines))


@router.post("/obstacles", response_model=ObstaclesResponse)
async def detect_obstacles(
    image: UploadFile = File(...),
    service: VisionService = Depends(get_vision_service),
) -> ObstaclesResponse:
    frame = await upload_to_rgb_array(image)
    warnings = service.detect_obstacles(frame)
    return ObstaclesResponse(warnings=warnings)


@router.post("/ask", response_model=AskResponse)
async def ask_about_image(
    image: UploadFile = File(...),
    question: str = Form(...),
    service: VisionService = Depends(get_vision_service),
) -> AskResponse:
    frame = await upload_to_rgb_array(image)
    return AskResponse(answer=service.ask(frame, question))
