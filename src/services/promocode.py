from src.core.logger import logger
from src.exceptions import DatabaseError, PromocodeError
from src.repositories.promocode import (
    PromocodeOrderByFieldRepository,
    PromocodeRepository,
)
from src.utility.mixins.services.paginator import (
    MixinPaginatorOrderByService,
    MixinPaginatorService,
)
from src.utility.services import Service


class PromocodeService(MixinPaginatorService, Service):
    repository = PromocodeRepository

    async def give_promocode(self, user_id: int, data):
        try:
            if await self.repository(
                session=self.session
            ).check_user_promocode(
                user_id=user_id, laboratory_id=data.get("laboratory_id")
            ):
                result = await self.repository(session=self.session).give(
                    user_id=user_id,
                    laboratory_id=data.get("laboratory_id"),  # type: ignore
                )
            else:
                raise PromocodeError(
                    f"user (id={data.get('user_id')}"
                    " have two valid promocodes)",
                    "You have got valid promocodes, use them.",
                )
        except Exception as e:
            logger.error(e)
            raise e
        return result

    async def get_user_promocode(self, user_id: int):
        try:
            results = await self.repository(
                session=self.session
            ).get_user_promocodes(user_id=user_id)
        except DatabaseError as e:
            logger.error(e)
            raise e
        return results


class PromocodeOrderByService(MixinPaginatorOrderByService, Service):
    repository = PromocodeOrderByFieldRepository
