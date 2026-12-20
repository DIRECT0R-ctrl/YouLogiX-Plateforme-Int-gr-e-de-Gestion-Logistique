from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.livreur.models import Livreur


class LivreurRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, livreur: Livreur) -> Livreur:
        self.db.add(livreur)
        self.db.commit()
        self.db.refresh(livreur)
        return livreur

    def get_by_id(self, livreur_id: int) -> Livreur | None:
        return self.db.get(Livreur, livreur_id)

    def get_all(self, skip: int, limit: int, sort_by: str) -> list[Livreur]:
        sortable_columns = {
            "id": Livreur.id,
            "nom": Livreur.nom,
            "prenom": Livreur.prenom,
            "zone_assignee": Livreur.zone_assignee,
        }
        column = sortable_columns.get(sort_by, Livreur.id)
        statement = select(Livreur).order_by(column).offset(skip).limit(limit)
        return list(self.db.scalars(statement).all())

    def update(self, livreur: Livreur) -> Livreur:
        self.db.commit()
        self.db.refresh(livreur)
        return livreur

    def delete(self, livreur: Livreur) -> None:
        self.db.delete(livreur)
        self.db.commit()
