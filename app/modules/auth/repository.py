from sqlalchemy.orm import Session
from sqlalchemy import select

from app.modules import utilisateurs
from app.modules.clients.models import ClientExpediteur
from app.modules.utilisateurs.models import Role, Utilisateur

class AuthRepository:
    def __init__(self,db:Session) -> None:
        self.db = db

    def get_user_by_email(self, email:str) -> Utilisateur | None:
        statement=select(Utilisateur).where(Utilisateur.email==email)
        return self.db.scalar(statement)

    def get_user_by_id(self, user_id:int)-> Utilisateur | None:
        return self.db.get(Utilisateur, user_id)

    def create_sender_and_user(
            self,
            client_data: dict,
            password_hash: str
    ) -> Utilisateur :
        try:
            client = ClientExpediteur(**client_data)
            self.db.add(client)
            self.db.flush()

            user = Utilisateur(
                email=client.email,
                mot_de_passe_hash=password_hash,
                role=Role.CLIENT_EXPEDITEUR,
                id_client_expediteur=client.id,
            )

            self.db.add(user)
            self.db.commit()
            self.db.refresh(user)

            return user

        except Exception:
            self.db.rollback()
            raise

