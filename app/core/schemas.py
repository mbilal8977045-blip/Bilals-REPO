from pydantic import BaseModel, Field


class DescribeResponse(BaseModel):
    description: str = Field(..., description="Short scene description")


class OCRResponse(BaseModel):
    lines: list[str]
    combined_text: str


class ObstacleWarning(BaseModel):
    label: str
    direction: str
    severity: str
    message: str


class ObstaclesResponse(BaseModel):
    warnings: list[ObstacleWarning]


class AskResponse(BaseModel):
    answer: str
