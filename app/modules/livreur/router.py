from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.livreur.repository import LivreurRepository
from app.modules.livreur.schemas import LivreurCreate, LivreurResponse, LivreurUpdate
from app.modules.livreur.service import LivreurService


router = APIRouter(prefix="/livreurs", tags=["Livreurs"])


def get_livreur_service(db: Session = Depends(get_db)) -> LivreurService:
    return LivreurService(LivreurRepository(db))


@router.post("", response_model=LivreurResponse, status_code=status.HTTP_201_CREATED)
def create_livreur(
    data: LivreurCreate,
    service: LivreurService = Depends(get_livreur_service),
) -> LivreurResponse:
    return service.create_livreur(data)


@router.get("", response_model=list[LivreurResponse])
def list_livreurs(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    sort_by: str = Query(default="id", pattern="^(id|nom|prenom|zone_assignee)$"),
    service: LivreurService = Depends(get_livreur_service),
) -> list[LivreurResponse]:
    return service.list_livreurs(skip, limit, sort_by)


@router.get("/{livreur_id}", response_model=LivreurResponse)
def get_livreur(
    livreur_id: int,
    service: LivreurService = Depends(get_livreur_service),
) -> LivreurResponse:
    return service.get_livreur(livreur_id)


@router.patch("/{livreur_id}", response_model=LivreurResponse)
def update_livreur(
    livreur_id: int,
    data: LivreurUpdate,
    service: LivreurService = Depends(get_livreur_service),
) -> LivreurResponse:
    return service.update_livreur(livreur_id, data)


@router.delete("/{livreur_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_livreur(
    livreur_id: int,
    service: LivreurService = Depends(get_livreur_service),
) -> None:
    service.delete_livreur(livreur_id)
