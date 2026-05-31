from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class MasterProfile(Base):
    __tablename__ = "master_profiles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True, nullable=False)
    specialization: Mapped[str] = mapped_column(String(255), nullable=False)
    experience_years: Mapped[int] = mapped_column(Integer, default=0)
    bio: Mapped[str | None] = mapped_column(Text, nullable=True)
    photo_url: Mapped[str | None] = mapped_column(Text, nullable=True)

    user: Mapped["User"] = relationship(back_populates="master_profile", lazy="joined")  # noqa: F821
    working_hours: Mapped[list["WorkingHour"]] = relationship(back_populates="master")  # noqa: F821
    appointments: Mapped[list["Appointment"]] = relationship(back_populates="master")  # noqa: F821
    reviews: Mapped[list["Review"]] = relationship(back_populates="master")  # noqa: F821
