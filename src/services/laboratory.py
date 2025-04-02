from src.repositories.laboratory import LaboratoryRepository
from src.utility.mixins.services.paginator import MixinPaginatorService
from src.utility.services import Service


class LaboratoryService(MixinPaginatorService, Service):
    repository = LaboratoryRepository
