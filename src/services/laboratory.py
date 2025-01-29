from src.repositories.laboratory import LaboratoryRepository
from src.utility.mixins import MixinPaginator
from src.utility.services import Service


class LaboratoryService(MixinPaginator, Service):
    repository = LaboratoryRepository
