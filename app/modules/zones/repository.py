from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.zones.models import Zone


class ZoneRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, zone: Zone) -> Zone:
        self.db.add(zone)
        self.db.commit()
        self.db.refresh(zone)
        return zone

    def get_by_id(self, zone_id: int) -> Zone | None:
        return self.db.get(Zone, zone_id)

    def get_all(self, skip: int, limit: int, sort_by: str) -> list[Zone]:
        sortable_columns = {
            "id": Zone.id,
            "nom": Zone.nom,
            "code_postal": Zone.code_postal,
        }
        column = sortable_columns.get(sort_by, Zone.id)
        statement = select(Zone).order_by(column).offset(skip).limit(limit)
        return list(self.db.scalars(statement).all())

    def update(self, zone: Zone) -> Zone:
        self.db.commit()
        self.db.refresh(zone)
        return zone

    def delete(self, zone: Zone) -> None:
        self.db.delete(zone)
        self.db.commit()
