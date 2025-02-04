from src.repositories.country import CountryRepository
from src.utility.mixins import MixinPaginatorService
from src.utility.services import Service


class CounryService(MixinPaginatorService, Service):
    repository = CountryRepository
    