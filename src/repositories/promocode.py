from datetime import datetime
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import joinedload, selectinload

from src.config import settings
from src.exceptions import NotFoundError, PromocodeError
from src.models.laboratory import Laboratory
from src.models.promocode import Promocode, UserPromocode
from src.pyds.paginator import SPaginator
from src.utility.mixins import MixinPaginatorRepository
from src.utility.repositoty import Repository


class PromocodeRepository(MixinPaginatorRepository, Repository):
    model = Promocode

    async def all(
        self, paginator: SPaginator
    ) -> tuple[int, Sequence[Promocode]]:
        query = select(Promocode).options(
            selectinload(Promocode.laboratory).options(
                selectinload(Laboratory.country)
            )
        )
        if all([paginator.count, paginator.page]):
            query = query.offset(paginator.count * (paginator.page - 1)).limit(  # type: ignore
                paginator.count
            )

        result = (await self.session.execute(query)).scalars().all()
        total_items = await super().count
        return total_items, result

    async def get(self, id: int) -> Promocode | None:
        query = (
            select(Promocode)
            .options(
                selectinload(Promocode.laboratory).options(
                    selectinload(Laboratory.country)
                )
            )
            .where(Promocode.id == id)
        )
        result = (await self.session.execute(query)).scalar_one_or_none()
        return result

    async def delete(self, id: int) -> Promocode:
        query_get_promocode = select(Promocode).where(Promocode.id == id)
        promocode = (
            await self.session.execute(query_get_promocode)
        ).scalar_one_or_none()
        if promocode is None:
            raise NotFoundError(
                f"Not found promocode with id = {id}", "promocode"
            )
        promocode.update(deleted_at=datetime.now())
        await self.session.commit()
        return promocode

    async def give(self, user_id: int, laboratory_id: int) -> Promocode:
        query_user_promocode = select(UserPromocode).where(
            UserPromocode.user_id == user_id
        )
        user_promocode = (
            await self.session.execute(query_user_promocode)
        ).scalar_one_or_none()

        if user_promocode is None:
            user_promocode = UserPromocode(user_id=user_id)
            self.session.add(user_promocode)

        query_get_promocode = (
            select(Promocode)
            .options(
                selectinload(Promocode.laboratory).options(
                    selectinload(Laboratory.country)
                )
            )
            .where(Promocode.laboratory_id == laboratory_id)
        )
        promocode = (
            (await self.session.execute(query_get_promocode)).scalars().first()
        )

        if promocode is None:
            raise PromocodeError(
                f"No promocodes for laboratory id = {laboratory_id}",
                "Please, try again later.",
            )

        promocode.update(
            user_promocode_id=user_promocode.id,
            timestamp=int(datetime.now().timestamp()),
            is_activated=True,
            deleted_at=datetime.now(),
        )

        await self.session.commit()
        return promocode

    async def get_user_promocodes(self, user_id: int) -> UserPromocode:
        query = (
            select(UserPromocode)
            .options(
                joinedload(UserPromocode.promocodes).options(
                    selectinload(Promocode.laboratory).options(
                        selectinload(Laboratory.country)
                    )
                )
            )
            .where(UserPromocode.user_id == user_id)
        )
        result = (
            (await self.session.execute(query)).unique().scalar_one_or_none()
        )
        if result is None:
            self.session.add(UserPromocode(user_id=user_id))
            await self.session.commit()
            return await self.get_user_promocodes(user_id=user_id)
        return result

    async def check_user_promocode(self, user_id: int) -> bool:
        result = await self.get_user_promocodes(user_id=user_id)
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
