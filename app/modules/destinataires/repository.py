from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.destinataires.models import Destinataire


class DestinataireRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, destinataire: Destinataire) -> Destinataire:
        self.db.add(destinataire)
        self.db.commit()
        self.db.refresh(destinataire)
        return destinataire

    def get_by_id(self, destinataire_id: int) -> Destinataire | None:
        return self.db.get(Destinataire, destinataire_id)

    def get_all(self, skip: int, limit: int, sort_by: str) -> list[Destinataire]:
        sortable_columns = {
            "id": Destinataire.id,
            "nom": Destinataire.nom,
            "prenom": Destinataire.prenom,
            "email": Destinataire.email,
        }
        column = sortable_columns.get(sort_by, Destinataire.id)
        statement = select(Destinataire).order_by(column).offset(skip).limit(limit)
        return list(self.db.scalars(statement).all())

    def update(self, destinataire: Destinataire) -> Destinataire:
        self.db.commit()
        self.db.refresh(destinataire)
        return destinataire

    def delete(self, destinataire: Destinataire) -> None:
        self.db.delete(destinataire)
        self.db.commit()
