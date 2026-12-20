import logging

from app.core.exceptions import NotFoundException
from app.modules.livreur.mapper import livreur_to_response
from app.modules.livreur.models import Livreur
from app.modules.livreur.repository import LivreurRepository
from app.modules.livreur.schemas import LivreurCreate, LivreurResponse, LivreurUpdate


logger = logging.getLogger("youlogix.livreurs")


class LivreurService:
    def __init__(self, repository: LivreurRepository) -> None:
        self.repository = repository

    def create_livreur(self, data: LivreurCreate) -> LivreurResponse:
        livreur = Livreur(**data.model_dump())
        created_livreur = self.repository.create(livreur)
        logger.info("Livreur created: id=%s", created_livreur.id)
        return livreur_to_response(created_livreur)

    def get_livreur(self, livreur_id: int) -> LivreurResponse:
        livreur = self.repository.get_by_id(livreur_id)
        if livreur is None:
            raise NotFoundException("Livreur", livreur_id)
        return livreur_to_response(livreur)

    def list_livreurs(
        self,
        skip: int,
        limit: int,
        sort_by: str,
    ) -> list[LivreurResponse]:
        livreurs = self.repository.get_all(skip, limit, sort_by)
        return [livreur_to_response(livreur) for livreur in livreurs]

    def update_livreur(self, livreur_id: int, data: LivreurUpdate) -> LivreurResponse:
        livreur = self.repository.get_by_id(livreur_id)
        if livreur is None:
            raise NotFoundException("Livreur", livreur_id)

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(livreur, field, value)

        updated_livreur = self.repository.update(livreur)
        logger.info("Livreur updated: id=%s", livreur_id)
        return livreur_to_response(updated_livreur)

    def delete_livreur(self, livreur_id: int) -> None:
        livreur = self.repository.get_by_id(livreur_id)
        if livreur is None:
            raise NotFoundException("Livreur", livreur_id)

        self.repository.delete(livreur)
        logger.info("Livreur deleted: id=%s", livreur_id)
