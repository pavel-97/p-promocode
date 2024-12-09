from src.utility.services import Service

from .repositories import LaboratoryRepository


class LaboratoryService(Service):
    repository = LaboratoryRepository
