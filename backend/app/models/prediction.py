from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Prediction(TimestampMixin, Base):
    __tablename__ = "predictions"

    id: Mapped[int] = mapped_column(primary_key=True)
    image_upload_id: Mapped[int] = mapped_column(
        ForeignKey("image_uploads.id", ondelete="CASCADE"),
        unique=True,
        index=True,
    )
    model_version: Mapped[str] = mapped_column(String(100))
    predicted_label: Mapped[str] = mapped_column(String(100))
    confidence: Mapped[float] = mapped_column(Float)
    severity: Mapped[str] = mapped_column(String(32))
    raw_top_predictions: Mapped[str] = mapped_column(String(2000))

    image_upload = relationship("ImageUpload", back_populates="prediction")
    recommendation = relationship(
        "Recommendation",
        back_populates="prediction",
        cascade="all, delete-orphan",
        uselist=False,
    )
