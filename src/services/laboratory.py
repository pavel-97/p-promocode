from src.repositories.laboratory import LaboratoryRepository
from src.utility.services import Service


class LaboratoryService(Service):
    repository = LaboratoryRepository
