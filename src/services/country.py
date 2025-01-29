from src.repositories.country import CountryRepository
from src.utility.mixins import MixinPaginator
from src.utility.services import Service


class CounryService(MixinPaginator, Service):
    repository = CountryRepository
        
    
