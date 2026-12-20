from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.schemas import DestinataireResponse


def destinataire_to_response(destinataire: Destinataire) -> DestinataireResponse:
    return DestinataireResponse.model_validate(destinataire)
