from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Colis(Base):
    __tablename__ = "colis"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    description: Mapped[str] = mapped_column(String(255), nullable=False)
    poids: Mapped[float] = mapped_column(Float, nullable=False)
    statut: Mapped[str] = mapped_column(String(30), nullable=False, default="Créé")
    id_livreur: Mapped[int | None] = mapped_column(ForeignKey("livreurs.id", ondelete="SET NULL"), nullable=True)
    id_client_expediteur: Mapped[int] = mapped_column(ForeignKey("clients_expediteurs.id", ondelete="RESTRICT"), nullable=False)
    id_destinataire: Mapped[int] = mapped_column(ForeignKey("destinataires.id", ondelete="RESTRICT"), nullable=False)
    id_zone: Mapped[int] = mapped_column(ForeignKey("zones.id", ondelete="RESTRICT"), nullable=False)
    ville_destination: Mapped[str] = mapped_column(String(100), nullable=False)

    livreur = relationship("Livreur")
    client_expediteur = relationship("ClientExpediteur")
    destinataire = relationship("Destinataire")
    zone = relationship("Zone")
    historique = relationship("HistoriqueStatut", back_populates="colis", cascade="all, delete-orphan")


class HistoriqueStatut(Base):
    __tablename__ = "historiques_statut"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    id_colis: Mapped[int] = mapped_column(ForeignKey("colis.id", ondelete="CASCADE"), nullable=False, index=True)
    ancien_statut: Mapped[str | None] = mapped_column(String(30), nullable=True)
    nouveau_statut: Mapped[str] = mapped_column(String(30), nullable=False)
    timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    id_livreur: Mapped[int | None] = mapped_column(ForeignKey("livreurs.id", ondelete="SET NULL"), nullable=True)

    colis = relationship("Colis", back_populates="historique")
