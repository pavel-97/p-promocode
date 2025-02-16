from datetime import date

from sqlalchemy import TIMESTAMP, BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from src.database import Base, SoftDeleteMixin

from .laboratory import Laboratory


class Promocode(Base, SoftDeleteMixin):
    __tablename__ = "promocode"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, index=True)
    code: Mapped[str] = mapped_column(unique=True)
    discount: Mapped[int]
    created_at: Mapped[date] = mapped_column(
        TIMESTAMP(timezone=False), server_default=func.now()
    )
    expiration_date: Mapped[date] = mapped_column(
        TIMESTAMP(timezone=False), server_default=func.now()
    )
    laboratory_id: Mapped[int] = mapped_column(ForeignKey("laboratory.id"))
    user_promocode_id: Mapped[int | None] = mapped_column(
        ForeignKey("user_promocode.id")
    )

    timestamp: Mapped[int | None] = mapped_column(default=None)
    is_activated: Mapped[bool] = mapped_column(default=False)

    laboratory: Mapped["Laboratory"] = relationship("Laboratory")
    user_promocode: Mapped["UserPromocode"] = relationship(
        "UserPromocode", back_populates="promocodes"
    )

    def update(self, **data):
        for i in data:
            setattr(self, i, data.get(i))

    def __rsub__(self, other):
        return other - self.timestamp


class UserPromocode(Base):
    __tablename__ = "user_promocode"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int | None]

    promocodes: Mapped[list["Promocode"]] = relationship(
        back_populates="user_promocode"
    )
