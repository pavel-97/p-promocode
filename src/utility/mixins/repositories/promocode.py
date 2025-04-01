import logging
from datetime import datetime

from pydantic import BaseModel
from sqlalchemy import Select, select
from sqlalchemy.orm import joinedload, selectinload, with_loader_criteria

from src.config import settings
from src.core.logger import log_decorator
from src.models.country import Country
from src.models.laboratory import Laboratory
from src.models.promocode import Promocode, UserPromocode

from ...paginator import Paginator, PaginatorOrderBy


class MixinPaginatorRepository:
    """Class mixin"""

    query_all: Select

    @log_decorator(logging.DEBUG)
    async def all(self, paginator: Paginator) -> tuple[int, list[BaseModel]]:
        """Recreate method all to limit data set and add elements total count"""

        query = self.query_all.offset(paginator.offset).limit(paginator.count)
        result = (await self.session.execute(query)).scalars().all()  # type: ignore
        total_items = await super().count  # type: ignore
        return total_items, result


class MixinPaginatorOrderByRepository:
    """Class mixin"""

    query_all: Select

    @log_decorator(logging.DEBUG)
    async def all(
        self, paginator: PaginatorOrderBy
    ) -> tuple[int, list[BaseModel]]:
        """Recreate method all to limit ordered data set and add elements total count"""

        models = {
            "laboratory": (Laboratory, "name"),
            "country": (Country, "name"),
            "user": (UserPromocode, "user_id"),
        }

        try:
            field = object.__getattribute__(self.model, paginator.field)  # type: ignore
            order = object.__getattribute__(field, paginator.order)
        except AttributeError:
            model, attr = models.get(paginator.field.split("_")[0])  # type: ignore
            order = object.__getattribute__(
                object.__getattribute__(model, attr), paginator.order
            )

        query_fields = {
            "id": self.query_all,
            "laboratory_id": self.query_all,
            "discount": self.query_all,
            "laboratory_name": self.query_all.join(Laboratory),
            "country_name": self.query_all.join(Laboratory).join(Country),
            "user_id": self.query_all.join(UserPromocode).execution_options(
                include_deleted=True
            ),
        }

        query = (
            query_fields.get(paginator.field)  # type: ignore
            .offset(paginator.offset)
            .limit(paginator.count)
            .order_by(order())
        )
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
