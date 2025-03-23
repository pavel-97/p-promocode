from sqlalchemy import select

from src.models.country import Country
from src.utility.mixins.repositories.promocode import MixinPaginatorRepository
from src.utility.repositoty import Repository


class CountryRepository(MixinPaginatorRepository, Repository):
    model = Country
    query_all = select(model)
