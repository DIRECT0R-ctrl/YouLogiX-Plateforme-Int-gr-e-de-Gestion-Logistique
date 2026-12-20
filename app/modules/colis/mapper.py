from app.modules.colis.models import Colis, HistoriqueStatut
from app.modules.colis.schemas import ColisResponse, HistoriqueStatutResponse


def colis_to_response(colis: Colis) -> ColisResponse:
    return ColisResponse.model_validate(colis)


def historique_to_response(historique: HistoriqueStatut) -> HistoriqueStatutResponse:
    return HistoriqueStatutResponse.model_validate(historique)
