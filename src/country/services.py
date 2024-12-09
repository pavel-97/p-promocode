from src.utility.services import Service

from .repositories import CountryRepository


class CounryService(Service):
    repository = CountryRepository
