from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.colis.models import Colis, HistoriqueStatut


class ColisRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, colis: Colis) -> Colis:
        self.db.add(colis)
        self.db.flush()
        history = HistoriqueStatut(
            id_colis=colis.id,
            ancien_statut=None,
            nouveau_statut="Créé",
            id_livreur=colis.id_livreur,
        )
        self.db.add(history)
        self.db.commit()
        self.db.refresh(colis)
        return colis

    def get_by_id(self, colis_id: int) -> Colis | None:
        return self.db.get(Colis, colis_id)

    def get_all(
        self,
        skip: int,
        limit: int,
        sort_by: str,
        statut: str | None,
        zone_id: int | None,
        client_id: int | None,
        livreur_id: int | None,
    ) -> list[Colis]:
        sortable_columns = {
            "id": Colis.id,
            "poids": Colis.poids,
            "statut": Colis.statut,
            "ville_destination": Colis.ville_destination,
        }
        statement = select(Colis)

        if statut is not None:
            statement = statement.where(Colis.statut == statut)
        if zone_id is not None:
            statement = statement.where(Colis.id_zone == zone_id)
        if client_id is not None:
            statement = statement.where(Colis.id_client_expediteur == client_id)
        if livreur_id is not None:
            statement = statement.where(Colis.id_livreur == livreur_id)

        column = sortable_columns.get(sort_by, Colis.id)
        statement = statement.order_by(column).offset(skip).limit(limit)
        return list(self.db.scalars(statement).all())

    def update(self, colis: Colis) -> Colis:
        self.db.commit()
        self.db.refresh(colis)
        return colis

    def delete(self, colis: Colis) -> None:
        self.db.delete(colis)
        self.db.commit()

    def add_status_history(
        self,
        colis: Colis,
        ancien_statut: str | None,
        nouveau_statut: str,
    ) -> HistoriqueStatut:
        history = HistoriqueStatut(
            id_colis=colis.id,
            ancien_statut=ancien_statut,
            nouveau_statut=nouveau_statut,
            id_livreur=colis.id_livreur,
        )
        self.db.add(history)
        self.db.commit()
        self.db.refresh(colis)
        return history

    def get_history(self, colis_id: int) -> list[HistoriqueStatut]:
        statement = (
            select(HistoriqueStatut)
            .where(HistoriqueStatut.id_colis == colis_id)
            .order_by(HistoriqueStatut.timestamp.asc(), HistoriqueStatut.id.asc())
        )
        return list(self.db.scalars(statement).all())

    def related_id_exists(self, model: type, record_id: int) -> bool:
        return self.db.get(model, record_id) is not None
