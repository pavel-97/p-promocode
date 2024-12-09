from sqlalchemy.orm import Mapped, mapped_column

from src.database import Base, SoftDeleteMixin


class Country(Base, SoftDeleteMixin):
    __tablename__ = "country"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
