from app.modules.zones.models import Zone 
from app.modules.zones.schemas import ZoneResponse


def zone_to_response(zone: Zone) -> ZoneResponse:
    return ZoneResponse.model_validate(zone)
