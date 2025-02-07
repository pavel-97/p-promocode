from typing import Sequence

from sqlalchemy import insert, select
from sqlalchemy.orm import selectinload

from src.exceptions import NotFoundError
from src.models.country import Country
from src.models.laboratory import Laboratory
from src.utility.mixins import MixinPaginatorRepository
from src.utility.paginator import Paginator
from src.utility.repositoty import Repository


class LaboratoryRepository(MixinPaginatorRepository, Repository):
    model = Laboratory

    async def get(self, id: int) -> Laboratory | None:
        """
        SELECT laboratory.name, country.name AS "country" FROM laboratory
        JOIN city ON laboratory.country_id=country.id
        WHERE city.id=id
        """

        query = (
            select(Laboratory)
            .options(selectinload(Laboratory.country))
            .where(Laboratory.id == id)
        )
        result = (await self.session.execute(query)).scalar_one_or_none()
        return result

    async def all(
        self, paginator: Paginator
    ) -> tuple[int, Sequence[Laboratory]]:
        """
        SELECT laboratory.name, country.name AS "country" FROM laboratory
        JOIN city ON laboratory.country_id=country.id
        """

        query = select(Laboratory).options(selectinload(Laboratory.country))
        result = (
            (
                await self.session.execute(
                    query.offset(paginator.offset).limit(  # type: ignore
                        paginator.count
                    )  # type: ignore
                )
            )
            .scalars()
            .all()
        )
        total_items = await super().count
        return total_items, result

    async def create(self, name: str, country_id: int) -> Laboratory:
        """
        SELECT * FROM country
        WHERE country.id=country_id

        INSERT INTO laboratory (name, country_id)
        VALUES (name, country_id)

        SELECT laboratory.name, country.name AS "country" FROM laboratory
        JOIN country ON laboratory.country_id=country.id
        WHERE laboratory.name=name
        """

        query_get_country = select(Country).where(Country.id == country_id)
        country_object = (
            await self.session.execute(query_get_country)
        ).scalar_one_or_none()
        if country_object is None:
            raise NotFoundError(
                f"Country with id {country_id} not found", "Country"
            )

        query_create_laboratory = (
            insert(Laboratory).values(name=name, country_id=country_object.id)
        ).returning(Laboratory)
        await self.session.execute(query_create_laboratory)
        await self.session.commit()

        query_get_laboratories_with_city = (
            select(Laboratory)
            .options(selectinload(Laboratory.country))
            .where(Laboratory.name == name)
        )

        result = (
            await self.session.execute(query_get_laboratories_with_city)
        ).scalar_one()
        return result

    async def update(self, id: int, data: dict) -> Laboratory | None:
        query_get_laboratories = select(Laboratory).where(Laboratory.id == id)
        query_get_country = select(Country).where(
            Country.name == data.get("country")
        )

        laboratory = (
            await self.session.execute(query_get_laboratories)
        ).scalar()

        if data.get("name") is not None:
            laboratory.name = data.get("name")  # type: ignore

        if data.get("country") is not None:
            country = (
                await self.session.execute(query_get_country)
            ).scalar_one_or_none()
            if country is None:
                raise NotFoundError(
                    f"Not found country with name = {data.get('country')}",
                    "country",
                )
            laboratory.country_id = country.id  # type: ignore

        await self.session.commit()

        get_laboratory = (
            select(Laboratory)
            .options(selectinload(Laboratory.country))
            .where(Laboratory.id == id)
        )

        laboratory = (await self.session.execute(get_laboratory)).scalar()

        return laboratory
