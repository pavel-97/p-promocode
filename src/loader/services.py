from sqlalchemy.exc import IntegrityError

from src.core.logger import logger
from src.exceptions import AlreadyExistsError, UnvalidTableError

from .repositories import LoaderRepository


class LoaderService:

    def __init__(self, session) -> None:
        self.session = session

    async def load(self, file, laboratory_id, discount):
        try:
            await LoaderRepository(session=self.session).load(
                file=file, laboratory_id=laboratory_id, discount=discount
            )
        except IntegrityError as e:
            logger.error(f"from service: {e}")
            raise AlreadyExistsError(e, "promocode")
        except TypeError as e:
            raise UnvalidTableError(e)
