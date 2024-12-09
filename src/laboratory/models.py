from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.country.models import Country
from src.database import Base, SoftDeleteMixin


class Laboratory(Base, SoftDeleteMixin):
    __tablename__ = "laboratory"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(unique=True)
    country_id: Mapped[int] = mapped_column(ForeignKey("country.id"))

    country: Mapped["Country"] = relationship("Country")
