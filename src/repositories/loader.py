from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.exceptions import NotFoundError
from src.models.laboratory import Laboratory
from src.models.promocode import Promocode
from src.utility.file_reader import FileReader


class LoaderRepository:

    def __init__(self, session: AsyncSession) -> None:
        self.session: AsyncSession = session

    async def load(
        self, file, laboratory_id: int, discount: int, expiration_date
    ) -> None:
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
                expiration_date=expiration_date,
            )
            self.session.add(new_promocode)

        await self.session.commit()
