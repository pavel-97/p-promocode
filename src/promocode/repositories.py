from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import joinedload, selectinload

from src.config import settings
from src.exceptions import PromocodeError
from src.laboratory.models import Laboratory
from src.utility.repositoty import Repository

from .models import Promocode, UserPromocode


class PromocodeRepository(Repository):
    model = Promocode

    async def all(self):
        query = select(Promocode).options(
            selectinload(Promocode.laboratory).options(
                selectinload(Laboratory.country)
            )
        )

        result = (await self.session.execute(query)).scalars().all()
        return result

    async def get(self, id: int):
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

    async def delete(self, id):
        query_get_promocode = select(Promocode).where(Promocode.id == id)
        promocode = (
            await self.session.execute(query_get_promocode)
        ).scalar_one_or_none()
        promocode.update(deleted_at=datetime.now())
        await self.session.commit()
        return promocode

    async def give(self, user_id, laboratory_id):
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

    async def get_user_promocodes(self, user_id):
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

    async def check_user_promocode(self, user_id):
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
