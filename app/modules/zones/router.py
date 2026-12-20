from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.zones.repository import ZoneRepository
from app.modules.zones.schemas import (
    ZoneCreate,
    ZoneResponse,
    ZoneUpdate,
)
from app.modules.zones.service import ZoneService


router = APIRouter(prefix="/zones", tags=["Zones"])


def get_zone_service(db: Session = Depends(get_db)) -> ZoneService:
    repository = ZoneRepository(db)
    return ZoneService(repository)


@router.post("", response_model=ZoneResponse, status_code=status.HTTP_201_CREATED)
def create_zone(
    data: ZoneCreate,
    service: ZoneService = Depends(get_zone_service),
) -> ZoneResponse:
    return service.create_zone(data)


@router.get("", response_model=list[ZoneResponse])
def list_zones(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    sort_by: str = Query(default="id", pattern="^(id|nom|code_postal)$"),
    service: ZoneService = Depends(get_zone_service),
) -> list[ZoneResponse]:
    return service.list_zones(skip, limit, sort_by)


@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(
    zone_id: int,
    service: ZoneService = Depends(get_zone_service),
) -> ZoneResponse:
    return service.get_zone(zone_id)


@router.patch("/{zone_id}", response_model=ZoneResponse)
def update_zone(
    zone_id: int,
    data: ZoneUpdate,
    service: ZoneService = Depends(get_zone_service),
) -> ZoneResponse:
    return service.update_zone(zone_id, data)


@router.delete("/{zone_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_zone(
    zone_id: int,
    service: ZoneService = Depends(get_zone_service),
) -> None:
    service.delete_zone(zone_id)
