from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class User(TimestampMixin, Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(32), default="farmer")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    farms = relationship("Farm", back_populates="owner", cascade="all, delete-orphan")
    uploads = relationship("ImageUpload", back_populates="uploader", cascade="all, delete-orphan")
