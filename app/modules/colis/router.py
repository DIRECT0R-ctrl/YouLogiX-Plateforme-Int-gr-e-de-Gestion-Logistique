from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.colis.repository import ColisRepository
from app.modules.colis.schemas import (
    ColisAssignment,
    ColisCreate,
    ColisResponse,
    ColisUpdate,
    HistoriqueStatutResponse,
    StatutColis,
)
from app.modules.colis.service import ColisService


router = APIRouter(prefix="/colis", tags=["Colis"])


def get_colis_service(db: Session = Depends(get_db)) -> ColisService:
    return ColisService(ColisRepository(db))


@router.post("", response_model=ColisResponse, status_code=status.HTTP_201_CREATED)
def create_colis(
    data: ColisCreate,
    service: ColisService = Depends(get_colis_service),
) -> ColisResponse:
    return service.create_colis(data)


@router.get("", response_model=list[ColisResponse])
def list_colis(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    sort_by: str = Query(default="id", pattern="^(id|poids|statut|ville_destination)$"),
    statut: StatutColis | None = None,
    zone_id: int | None = Query(default=None, ge=1),
    client_id: int | None = Query(default=None, ge=1),
    livreur_id: int | None = Query(default=None, ge=1),
    service: ColisService = Depends(get_colis_service),
) -> list[ColisResponse]:
    return service.list_colis(
        skip,
        limit,
        sort_by,
        statut,
        zone_id,
        client_id,
        livreur_id,
    )


@router.get("/client/{client_id}", response_model=list[ColisResponse])
def list_colis_by_client(
    client_id: int,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    service: ColisService = Depends(get_colis_service),
) -> list[ColisResponse]:
    return service.list_colis(skip, limit, "id", None, None, client_id, None)


@router.get("/livreur/{livreur_id}", response_model=list[ColisResponse])
def list_colis_by_livreur(
    livreur_id: int,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    service: ColisService = Depends(get_colis_service),
) -> list[ColisResponse]:
    return service.list_colis(skip, limit, "id", None, None, None, livreur_id)


@router.get("/{colis_id}", response_model=ColisResponse)
def get_colis(
    colis_id: int,
    service: ColisService = Depends(get_colis_service),
) -> ColisResponse:
    return service.get_colis(colis_id)


@router.patch("/{colis_id}", response_model=ColisResponse)
def update_colis(
    colis_id: int,
    data: ColisUpdate,
    service: ColisService = Depends(get_colis_service),
) -> ColisResponse:
    return service.update_colis(colis_id, data)


@router.patch("/{colis_id}/assign", response_model=ColisResponse)
def assign_livreur(
    colis_id: int,
    data: ColisAssignment,
    service: ColisService = Depends(get_colis_service),
) -> ColisResponse:
    return service.assign_livreur(colis_id, data.id_livreur)


@router.get("/{colis_id}/historique", response_model=list[HistoriqueStatutResponse])
def get_history(
    colis_id: int,
    service: ColisService = Depends(get_colis_service),
) -> list[HistoriqueStatutResponse]:
    return service.get_history(colis_id)


@router.delete("/{colis_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_colis(
    colis_id: int,
    service: ColisService = Depends(get_colis_service),
) -> None:
    service.delete_colis(colis_id)
