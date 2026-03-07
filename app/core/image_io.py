from io import BytesIO
from PIL import Image
import numpy as np
from fastapi import HTTPException, UploadFile


async def upload_to_rgb_array(upload: UploadFile) -> np.ndarray:
    if not upload.content_type or not upload.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")

    payload = await upload.read()
    if not payload:
        raise HTTPException(status_code=400, detail="Empty image upload")

    try:
        image = Image.open(BytesIO(payload)).convert("RGB")
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Invalid image") from exc

    return np.array(image)
