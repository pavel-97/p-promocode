from src.repositories.country import CountryRepository
from src.utility.services import Service


class CounryService(Service):
    repository = CountryRepository
