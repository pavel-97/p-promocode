import logging
from datetime import datetime
from typing import Any

from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import joinedload, selectinload, with_loader_criteria

from src.config import settings
from src.core.logger import log_decorator
from src.models.laboratory import Laboratory
from src.models.promocode import Promocode, UserPromocode

from ...paginator import Paginator


class MixinPaginatorRepository:
    """Class mixin"""

    query_all: Any

    @log_decorator(logging.DEBUG)
    async def all(self, paginator: Paginator) -> tuple[int, list[BaseModel]]:
        """Recreate method all to limit data set and add elements total count"""

        query = self.query_all.offset(paginator.offset).limit(paginator.count)
        result = (await self.session.execute(query)).scalars().all()  # type: ignore
        total_items = await super().count  # type: ignore
        return total_items, result


class CheckUserPromocodeMixin:
    """Class mixin"""

    async def check_user_promocode(self, user_id: int) -> bool:
        result = await self.get_user_promocodes(user_id=user_id)  # type: ignore
        try:
            promocode1, promocode2 = (
                result.promocodes[-1],
                result.promocodes[-2],
            )
            time = datetime.now().timestamp()
            dt_1, dt_2 = time - promocode1, time - promocode2
            if dt_1 > (settings.waiting_time) or dt_2 > (
                settings.waiting_time
            ):
                return True
            return False
        except (IndexError, AttributeError):
            return True


class CheckUserPromocodeByLaboratoryMixin:
    """Class mixin"""

    async def check_user_promocode(
        self, user_id: int, laboratory_id: int
    ) -> bool:
        result = await self.get_user_promocodes_by_laboratory_id(
            user_id=user_id, laboratory_id=laboratory_id
        )
        try:
            promocode1, promocode2 = (
                result.promocodes[-1],
                result.promocodes[-2],
            )
            time = datetime.now().timestamp()
            dt_1, dt_2 = time - promocode1, time - promocode2
            if dt_1 > (settings.waiting_time) or dt_2 > (
                settings.waiting_time
            ):
                return True
            return False
        except (IndexError, AttributeError):
            return True

    async def get_user_promocodes_by_laboratory_id(
        self, user_id: int, laboratory_id: int
    ) -> UserPromocode:
        query = (
            select(UserPromocode)
            .options(
                joinedload(UserPromocode.promocodes).options(
                    selectinload(Promocode.laboratory).options(
                        selectinload(Laboratory.country)
                    )
                ),
                with_loader_criteria(
                    Promocode, Promocode.laboratory_id == laboratory_id
                ),
            )
            .execution_options(include_deleted=True)
            .filter(UserPromocode.user_id == user_id)
        )
        result = (
            (await self.session.execute(query)).unique().scalar_one_or_none()  # type: ignore
        )

        if result is None:
            self.session.add(UserPromocode(user_id=user_id))  # type: ignore
            await self.session.commit()  # type: ignore
            return await self.get_user_promocodes_by_laboratory_id(
                user_id=user_id, laboratory_id=laboratory_id
            )
        return result
