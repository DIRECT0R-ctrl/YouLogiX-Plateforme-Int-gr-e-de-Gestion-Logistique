from app.modules.livreur.models import Livreur
from app.modules.livreur.schemas import LivreurResponse


def livreur_to_response(livreur: Livreur) -> LivreurResponse:
    return LivreurResponse.model_validate(livreur)
