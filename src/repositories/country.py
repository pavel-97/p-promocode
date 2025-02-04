from src.models.country import Country
from src.utility.mixins import MixinPaginatorRepository
from src.utility.repositoty import Repository


class CountryRepository(MixinPaginatorRepository, Repository):
    model = Country
    