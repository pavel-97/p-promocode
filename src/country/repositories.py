from src.utility.repositoty import Repository

from .models import Country


class CountryRepository(Repository):
    model = Country
