from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.api.deps import get_current_user
from app.db import get_db
from app.models import Farm, Field, User
from app.schemas.farm import FarmCreate, FarmResponse, FieldCreate, FieldResponse

router = APIRouter()


@router.post("", response_model=FarmResponse, status_code=status.HTTP_201_CREATED)
def create_farm(
    payload: FarmCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> FarmResponse:
    farm = Farm(
        name=payload.name.strip(),
        location=payload.location.strip() if payload.location else None,
        notes=payload.notes.strip() if payload.notes else None,
        owner_id=current_user.id,
    )
    db.add(farm)
    db.commit()
    db.refresh(farm)
    return FarmResponse.model_validate(farm)


@router.get("", response_model=list[FarmResponse])
def list_farms(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[FarmResponse]:
    farms = db.scalars(
        select(Farm)
        .options(selectinload(Farm.fields))
        .where(Farm.owner_id == current_user.id)
        .order_by(Farm.created_at.desc())
    ).all()
    return [FarmResponse.model_validate(farm) for farm in farms]


@router.post("/{farm_id}/fields", response_model=FieldResponse, status_code=status.HTTP_201_CREATED)
def create_field(
    farm_id: int,
    payload: FieldCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> FieldResponse:
    farm = db.scalar(select(Farm).where(Farm.id == farm_id, Farm.owner_id == current_user.id))
    if not farm:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Farm not found.")

    field = Field(
        name=payload.name.strip(),
        crop_name=payload.crop_name.strip(),
        planting_date=payload.planting_date,
        notes=payload.notes.strip() if payload.notes else None,
        farm_id=farm.id,
    )
    db.add(field)
    db.commit()
    db.refresh(field)
    return FieldResponse.model_validate(field)
