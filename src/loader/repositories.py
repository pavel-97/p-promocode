from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.exceptions import NotFoundError
from src.laboratory.models import Laboratory
from src.promocode.models import Promocode

from .file_reader import FileReader


class LoaderRepository:

    def __init__(self, session: AsyncSession) -> None:
        self.session: AsyncSession = session

    async def load(self, file, laboratory_id: int, discount: int):
        query_get_laboratory = (
            select(Laboratory)
            .options(selectinload(Laboratory.country))
            .where(Laboratory.id == laboratory_id)
        )
        laboratory_object = (
            await self.session.execute(query_get_laboratory)
        ).scalar_one_or_none()

        if laboratory_object is None:
            raise NotFoundError(
                f"Not found laboratory with id ={laboratory_id}", "laboratory"
            )

        for code in FileReader(file=file).read_file():
            new_promocode = Promocode(
                code=code,
                laboratory_id=laboratory_object.id,
                discount=discount,
            )
            self.session.add(new_promocode)

        await self.session.commit()
