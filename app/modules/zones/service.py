import logging

from app.core.exceptions import NotFoundException
from app.modules.zones.mapper import zone_to_response
from app.modules.zones.models import Zone
from app.modules.zones.repository import ZoneRepository
from app.modules.zones.schemas import (
    ZoneCreate,
    ZoneResponse,
    ZoneUpdate,
)


logger = logging.getLogger("youlogix.zones")


class ZoneService:
    def __init__(self, repository: ZoneRepository) -> None:
        self.repository = repository

    def create_zone(self, data: ZoneCreate) -> ZoneResponse:
        zone = Zone(**data.model_dump())
        created_zone = self.repository.create(zone)
        logger.info("Zone created: id=%s", created_zone.id)
        return zone_to_response(created_zone)

    def get_zone(self, zone_id: int) -> ZoneResponse:
        zone = self.repository.get_by_id(zone_id)
        if zone is None:
            raise NotFoundException("Zone", zone_id)
        return zone_to_response(zone)

    def list_zones(
        self,
        skip: int,
        limit: int,
        sort_by: str,
    ) -> list[ZoneResponse]:
        zones = self.repository.get_all(skip, limit, sort_by)
        return [zone_to_response(zone) for zone in zones]

    def update_zone(self, zone_id: int, data: ZoneUpdate) -> ZoneResponse:
        zone = self.repository.get_by_id(zone_id)
        if zone is None:
            raise NotFoundException("Zone", zone_id)

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(zone, field, value)

        updated_zone = self.repository.update(zone)
        logger.info("Zone updated: id=%s", zone_id)
        return zone_to_response(updated_zone)

    def delete_zone(self, zone_id: int) -> None:
        zone = self.repository.get_by_id(zone_id)
        if zone is None:
            raise NotFoundException("Zone", zone_id)

        self.repository.delete(zone)
        logger.info("Zone deleted: id=%s", zone_id)
