
from datetime import datetime
from enum import Enum

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Enum as SQLAlchemyEnum,
    ForeignKey,
    String,
    func,
    true
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Role(str, Enum):
    GESTIONNAIRE = "GESTIONNAIRE"
    LIVREUR = "LIVREUR"
    CLIENT_EXPEDITEUR = "CLIENT_EXPEDITEUR"


class Utilisateur(Base):
    __tablename__ = "utilisateurs"

    __table_args__ = (
        CheckConstraint(
            """
            (role = 'GESTIONNAIRE'
                AND id_client_expediteur IS NULL
                AND id_livreur IS NULL)
            OR
            (role = 'CLIENT_EXPEDITEUR'
                AND id_client_expediteur IS NOT NULL
                AND id_livreur IS NULL)
            OR
            (role = 'LIVREUR'
                AND id_livreur IS NOT NULL
                AND id_client_expediteur IS NULL)
            """,
            name="ck_utilisateur_role_profil",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False, index=True
    )

    mot_de_passe_hash: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    role: Mapped[Role] = mapped_column(
        SQLAlchemyEnum(
            Role,
            name="role_utilisateur",
            native_enum=False,
            create_constraint=True,
            values_callable=lambda enum: [item.value for item in enum],
        ),
        nullable=False,
    )

    actif: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=true(),
        nullable=False,
    )


    date_creation: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    id_client_expediteur: Mapped[int | None] = mapped_column(
        ForeignKey("clients_expediteurs.id", ondelete="RESTRICT"),
        unique=True,
        nullable=True,
    )

    id_livreur: Mapped[int | None] = mapped_column(
        ForeignKey("livreurs.id", ondelete="RESTRICT"),
        unique=True,
        nullable=True,
    )

    client_expediteur = relationship("ClientExpediteur")
    livreur = relationship("Livreur")
