from datetime import datetime

from pydantic import BaseModel, ConfigDict


class PredictionCandidate(BaseModel):
    label: str
    confidence: float


class RecommendationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    action_level: str
    summary: str
    guidance: str


class DiagnosisResponse(BaseModel):
    id: int
    field_id: int
    farm_id: int
    crop_name: str
    original_filename: str
    content_type: str
    predicted_label: str
    confidence: float
    severity: str
    model_version: str
    top_predictions: list[PredictionCandidate]
    recommendation: RecommendationResponse
    created_at: datetime


class DiagnosisHistoryResponse(BaseModel):
    items: list[DiagnosisResponse]
