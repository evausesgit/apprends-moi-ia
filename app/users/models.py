import enum
from datetime import datetime

from sqlalchemy import DateTime, Enum, String, func
from sqlalchemy.dialects.postgresql import JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class ProfileType(str, enum.Enum):
    enfant = "enfant"
    ado = "ado"
    etudiant = "etudiant"
    jeune_pro = "jeune_pro"
    professionnel = "professionnel"
    senior = "senior"


class User(Base):
    __tablename__ = "users"

    oauth_provider: Mapped[str] = mapped_column(String(50))
    oauth_id: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(255))
    avatar_url: Mapped[str | None] = mapped_column(String(500), nullable=True)

    profile_type: Mapped[ProfileType | None] = mapped_column(
        Enum(ProfileType, name="profile_type"), nullable=True
    )
    preferences: Mapped[dict | None] = mapped_column(JSON, nullable=True, default=dict)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    progress: Mapped[list["UserProgress"]] = relationship(
        "UserProgress", back_populates="user"
    )
