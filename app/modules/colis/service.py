import logging

from app.core.exceptions import NotFoundException
from app.modules.clients.models import ClientExpediteur
from app.modules.colis.mapper import colis_to_response, historique_to_response
from app.modules.colis.models import Colis
from app.modules.colis.repository import ColisRepository
from app.modules.colis.schemas import (
    ColisCreate,
    ColisResponse,
    ColisUpdate,
    HistoriqueStatutResponse,
)
from app.modules.destinataires.models import Destinataire
from app.modules.livreur.models import Livreur
from app.modules.zones.models import Zone


logger = logging.getLogger("youlogix.colis")


class ColisService:
    def __init__(self, repository: ColisRepository) -> None:
        self.repository = repository

    def create_colis(self, data: ColisCreate) -> ColisResponse:
        self._check_related_records(data)
        colis = Colis(**data.model_dump(), statut="Créé")
        created_colis = self.repository.create(colis)
        logger.info("Colis created: id=%s", created_colis.id)
        return colis_to_response(created_colis)

    def get_colis(self, colis_id: int) -> ColisResponse:
        colis = self.repository.get_by_id(colis_id)
        if colis is None:
            raise NotFoundException("Colis", colis_id)
        return colis_to_response(colis)

    def list_colis(
        self,
        skip: int,
        limit: int,
        sort_by: str,
        statut: str | None,
        zone_id: int | None,
        client_id: int | None,
        livreur_id: int | None,
    ) -> list[ColisResponse]:
        colis_list = self.repository.get_all(
            skip,
            limit,
            sort_by,
            statut,
            zone_id,
            client_id,
            livreur_id,
        )
        return [colis_to_response(colis) for colis in colis_list]

    def update_colis(self, colis_id: int, data: ColisUpdate) -> ColisResponse:
        colis = self.repository.get_by_id(colis_id)
        if colis is None:
            raise NotFoundException("Colis", colis_id)

        self._check_update_related_records(data)
        old_status = colis.statut
        updates = data.model_dump(exclude_unset=True)

        for field, value in updates.items():
            setattr(colis, field, value)

        updated_colis = self.repository.update(colis)
        if "statut" in updates and updates["statut"] != old_status:
            self.repository.add_status_history(
                updated_colis,
                ancien_statut=old_status,
                nouveau_statut=updates["statut"],
            )
            logger.info(
                "Colis status changed: id=%s from=%s to=%s",
                colis_id,
                old_status,
                updates["statut"],
            )

        logger.info("Colis updated: id=%s", colis_id)
        return colis_to_response(updated_colis)

    def assign_livreur(self, colis_id: int, livreur_id: int) -> ColisResponse:
        colis = self.repository.get_by_id(colis_id)
        if colis is None:
            raise NotFoundException("Colis", colis_id)
        if not self.repository.related_id_exists(Livreur, livreur_id):
            raise NotFoundException("Livreur", livreur_id)

        colis.id_livreur = livreur_id
        updated_colis = self.repository.update(colis)
        logger.info("Colis assigned: colis_id=%s livreur_id=%s", colis_id, livreur_id)
        return colis_to_response(updated_colis)

    def delete_colis(self, colis_id: int) -> None:
        colis = self.repository.get_by_id(colis_id)
        if colis is None:
            raise NotFoundException("Colis", colis_id)

        self.repository.delete(colis)
        logger.info("Colis deleted: id=%s", colis_id)

    def get_history(self, colis_id: int) -> list[HistoriqueStatutResponse]:
        colis = self.repository.get_by_id(colis_id)
        if colis is None:
            raise NotFoundException("Colis", colis_id)

        history = self.repository.get_history(colis_id)
        return [historique_to_response(item) for item in history]

    def _check_related_records(self, data: ColisCreate) -> None:
        if not self.repository.related_id_exists(ClientExpediteur, data.id_client_expediteur):
            raise NotFoundException("Client expéditeur", data.id_client_expediteur)
        if not self.repository.related_id_exists(Destinataire, data.id_destinataire):
            raise NotFoundException("Destinataire", data.id_destinataire)
        if not self.repository.related_id_exists(Zone, data.id_zone):
            raise NotFoundException("Zone", data.id_zone)

    def _check_update_related_records(self, data: ColisUpdate) -> None:
        if data.id_client_expediteur is not None:
            if not self.repository.related_id_exists(ClientExpediteur, data.id_client_expediteur):
                raise NotFoundException("Client expéditeur", data.id_client_expediteur)
        if data.id_destinataire is not None:
            if not self.repository.related_id_exists(Destinataire, data.id_destinataire):
                raise NotFoundException("Destinataire", data.id_destinataire)
        if data.id_zone is not None:
            if not self.repository.related_id_exists(Zone, data.id_zone):
                raise NotFoundException("Zone", data.id_zone)
        if data.id_livreur is not None:
            if not self.repository.related_id_exists(Livreur, data.id_livreur):
                raise NotFoundException("Livreur", data.id_livreur)
