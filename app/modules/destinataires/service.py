import logging

from app.core.exceptions import NotFoundException
from app.modules.destinataires.mapper import destinataire_to_response
from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireResponse,
    DestinataireUpdate,
)


logger = logging.getLogger("youlogix.destinataires")


class DestinataireService:
    def __init__(self, repository: DestinataireRepository) -> None:
        self.repository = repository

    def create_destinataire(self, data: DestinataireCreate) -> DestinataireResponse:
        destinataire = Destinataire(**data.model_dump())
        created_destinataire = self.repository.create(destinataire)
        logger.info("Destinataire created: id=%s", created_destinataire.id)
        return destinataire_to_response(created_destinataire)

    def get_destinataire(self, destinataire_id: int) -> DestinataireResponse:
        destinataire = self.repository.get_by_id(destinataire_id)
        if destinataire is None:
            raise NotFoundException("Destinataire", destinataire_id)
        return destinataire_to_response(destinataire)

    def list_destinataires(
        self,
        skip: int,
        limit: int,
        sort_by: str,
    ) -> list[DestinataireResponse]:
        destinataires = self.repository.get_all(skip, limit, sort_by)
        return [destinataire_to_response(item) for item in destinataires]

    def update_destinataire(
        self,
        destinataire_id: int,
        data: DestinataireUpdate,
    ) -> DestinataireResponse:
        destinataire = self.repository.get_by_id(destinataire_id)
        if destinataire is None:
            raise NotFoundException("Destinataire", destinataire_id)

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(destinataire, field, value)

        updated_destinataire = self.repository.update(destinataire)
        logger.info("Destinataire updated: id=%s", destinataire_id)
        return destinataire_to_response(updated_destinataire)

    def delete_destinataire(self, destinataire_id: int) -> None:
        destinataire = self.repository.get_by_id(destinataire_id)
        if destinataire is None:
            raise NotFoundException("Destinataire", destinataire_id)

        self.repository.delete(destinataire)
        logger.info("Destinataire deleted: id=%s", destinataire_id)
