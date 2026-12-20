from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireResponse,
    DestinataireUpdate,
)
from app.modules.destinataires.service import DestinataireService


router = APIRouter(prefix="/destinataires", tags=["Destinataires"])


def get_destinataire_service(db: Session = Depends(get_db)) -> DestinataireService:
    return DestinataireService(DestinataireRepository(db))


@router.post("", response_model=DestinataireResponse, status_code=status.HTTP_201_CREATED)
def create_destinataire(
    data: DestinataireCreate,
    service: DestinataireService = Depends(get_destinataire_service),
) -> DestinataireResponse:
    return service.create_destinataire(data)


@router.get("", response_model=list[DestinataireResponse])
def list_destinataires(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    sort_by: str = Query(default="id", pattern="^(id|nom|prenom|email)$"),
    service: DestinataireService = Depends(get_destinataire_service),
) -> list[DestinataireResponse]:
    return service.list_destinataires(skip, limit, sort_by)


@router.get("/{destinataire_id}", response_model=DestinataireResponse)
def get_destinataire(
    destinataire_id: int,
    service: DestinataireService = Depends(get_destinataire_service),
) -> DestinataireResponse:
    return service.get_destinataire(destinataire_id)


@router.patch("/{destinataire_id}", response_model=DestinataireResponse)
def update_destinataire(
    destinataire_id: int,
    data: DestinataireUpdate,
    service: DestinataireService = Depends(get_destinataire_service),
) -> DestinataireResponse:
    return service.update_destinataire(destinataire_id, data)


@router.delete("/{destinataire_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_destinataire(
    destinataire_id: int,
    service: DestinataireService = Depends(get_destinataire_service),
) -> None:
    service.delete_destinataire(destinataire_id)
