from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


StatutColis = Literal["Créé", "Collecté", "En stock", "En transit", "Livré"]


class ColisCreate(BaseModel):
    description: str
    poids: float = Field(gt=0)
    id_client_expediteur: int
    id_destinataire: int
    id_zone: int
    ville_destination: str


class ColisUpdate(BaseModel):
    description: str | None = None
    poids: float | None = Field(default=None, gt=0)
    statut: StatutColis | None = None
    id_livreur: int | None = None
    id_client_expediteur: int | None = None
    id_destinataire: int | None = None
    id_zone: int | None = None
    ville_destination: str | None = None


class ColisAssignment(BaseModel):
    id_livreur: int


class HistoriqueStatutResponse(BaseModel):
    id: int
    id_colis: int
    ancien_statut: str | None
    nouveau_statut: str
    timestamp: datetime
    id_livreur: int | None

    model_config = ConfigDict(from_attributes=True)


class ColisResponse(BaseModel):
    id: int
    description: str
    poids: float
    statut: str
    id_livreur: int | None
    id_client_expediteur: int
    id_destinataire: int
    id_zone: int
    ville_destination: str

    model_config = ConfigDict(from_attributes=True)
