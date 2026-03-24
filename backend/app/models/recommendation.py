from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Recommendation(TimestampMixin, Base):
    __tablename__ = "recommendations"

    id: Mapped[int] = mapped_column(primary_key=True)
    prediction_id: Mapped[int] = mapped_column(
        ForeignKey("predictions.id", ondelete="CASCADE"),
        unique=True,
        index=True,
    )
    action_level: Mapped[str] = mapped_column(String(32))
    summary: Mapped[str] = mapped_column(String(255))
    guidance: Mapped[str] = mapped_column(Text)

    prediction = relationship("Prediction", back_populates="recommendation")
