from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class ImageUpload(TimestampMixin, Base):
    __tablename__ = "image_uploads"

    id: Mapped[int] = mapped_column(primary_key=True)
    original_filename: Mapped[str] = mapped_column(String(255))
    stored_filename: Mapped[str] = mapped_column(String(255), unique=True)
    content_type: Mapped[str] = mapped_column(String(100))
    file_size_bytes: Mapped[int]
    file_path: Mapped[str] = mapped_column(String(500))
    uploader_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    farm_id: Mapped[int] = mapped_column(ForeignKey("farms.id", ondelete="CASCADE"), index=True)
    field_id: Mapped[int] = mapped_column(ForeignKey("fields.id", ondelete="CASCADE"), index=True)

    uploader = relationship("User", back_populates="uploads")
    farm = relationship("Farm", back_populates="uploads")
    field = relationship("Field", back_populates="uploads")
    prediction = relationship(
        "Prediction",
        back_populates="image_upload",
        cascade="all, delete-orphan",
        uselist=False,
    )
