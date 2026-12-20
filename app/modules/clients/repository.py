from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.clients.models import ClientExpediteur


class ClientRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, client: ClientExpediteur) -> ClientExpediteur:
        self.db.add(client)
        self.db.commit()
        self.db.refresh(client)
        return client

    def get_by_id(self, client_id: int) -> ClientExpediteur | None:
        return self.db.get(ClientExpediteur, client_id)

    def get_all(self, skip: int, limit: int, sort_by: str) -> list[ClientExpediteur]:
        sortable_columns = {
            "id": ClientExpediteur.id,
            "nom": ClientExpediteur.nom,
            "prenom": ClientExpediteur.prenom,
            "email": ClientExpediteur.email,
        }
        column = sortable_columns.get(sort_by, ClientExpediteur.id)
        statement = select(ClientExpediteur).order_by(column).offset(skip).limit(limit)
        return list(self.db.scalars(statement).all())

    def update(self, client: ClientExpediteur) -> ClientExpediteur:
        self.db.commit()
        self.db.refresh(client)
        return client

    def delete(self, client: ClientExpediteur) -> None:
        self.db.delete(client)
        self.db.commit()
