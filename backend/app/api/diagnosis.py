import json

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.config import get_settings
from app.db import get_db
from app.models import Farm, Field, ImageUpload, Prediction, Recommendation, User
from app.schemas.diagnosis import (
    DiagnosisHistoryResponse,
    DiagnosisResponse,
    PredictionCandidate,
    RecommendationResponse,
)
from app.services.inference import run_baseline_inference
from app.services.recommendations import build_recommendation
from app.services.storage import save_upload_file

router = APIRouter()


def _build_diagnosis_response(upload: ImageUpload) -> DiagnosisResponse:
    prediction = upload.prediction
    recommendation = prediction.recommendation
    field = upload.field
    candidates = [
        PredictionCandidate(**candidate)
        for candidate in json.loads(prediction.raw_top_predictions)
    ]
    return DiagnosisResponse(
        id=prediction.id,
        field_id=upload.field_id,
        farm_id=upload.farm_id,
        crop_name=field.crop_name,
        original_filename=upload.original_filename,
        content_type=upload.content_type,
        predicted_label=prediction.predicted_label,
        confidence=prediction.confidence,
        severity=prediction.severity,
        model_version=prediction.model_version,
        top_predictions=candidates,
        recommendation=RecommendationResponse.model_validate(recommendation),
        created_at=prediction.created_at,
    )


@router.post("/predict", response_model=DiagnosisResponse, status_code=status.HTTP_201_CREATED)
async def create_diagnosis(
    farm_id: int = Form(...),
    field_id: int = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> DiagnosisResponse:
    farm = db.scalar(select(Farm).where(Farm.id == farm_id, Farm.owner_id == current_user.id))
    if not farm:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Farm not found.")

    field = db.scalar(select(Field).where(Field.id == field_id, Field.farm_id == farm.id))
    if not field:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Field not found.")

    settings = get_settings()
    allowed_types = {
        item.strip()
        for item in settings.allowed_image_types.split(",")
        if item.strip()
    }
    if image.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only JPEG and PNG leaf images are allowed.",
        )

    file_bytes = await image.read()
    max_size = settings.max_upload_size_mb * 1024 * 1024
    if not file_bytes:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Image file is empty.")
    if len(file_bytes) > max_size:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="Image exceeds the maximum allowed size.",
        )

    stored_filename, file_path = save_upload_file(
        file_bytes=file_bytes,
        original_filename=image.filename or "leaf-upload",
        user_id=current_user.id,
    )

    upload = ImageUpload(
        original_filename=image.filename or "leaf-upload",
        stored_filename=stored_filename,
        content_type=image.content_type or "application/octet-stream",
        file_size_bytes=len(file_bytes),
        file_path=file_path,
        uploader_id=current_user.id,
        farm_id=farm.id,
        field_id=field.id,
    )
    db.add(upload)
    db.flush()

    inference = run_baseline_inference(field.crop_name)
    prediction = Prediction(
        image_upload_id=upload.id,
        model_version=settings.model_version,
        predicted_label=inference.predicted_label,
        confidence=inference.confidence,
        severity=inference.severity,
        raw_top_predictions=json.dumps(
            [{"label": item.label, "confidence": item.confidence} for item in inference.candidates]
        ),
    )
    db.add(prediction)
    db.flush()

    action_level, summary, guidance = build_recommendation(inference)
    recommendation = Recommendation(
        prediction_id=prediction.id,
        action_level=action_level,
        summary=summary,
        guidance=guidance,
    )
    db.add(recommendation)
    db.commit()

    upload_with_prediction = db.scalar(select(ImageUpload).where(ImageUpload.id == upload.id))
    assert upload_with_prediction is not None
    return _build_diagnosis_response(upload_with_prediction)


@router.get("/history", response_model=DiagnosisHistoryResponse)
def list_diagnosis_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> DiagnosisHistoryResponse:
    uploads = db.scalars(
        select(ImageUpload)
        .join(Field, ImageUpload.field_id == Field.id)
        .join(Farm, ImageUpload.farm_id == Farm.id)
        .where(ImageUpload.uploader_id == current_user.id, Farm.owner_id == current_user.id)
        .order_by(ImageUpload.created_at.desc())
    ).all()
    return DiagnosisHistoryResponse(items=[_build_diagnosis_response(upload) for upload in uploads])
