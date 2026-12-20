from app.modules.clients.models import ClientExpediteur
from app.modules.clients.schemas import ClientResponse


def client_to_response(client: ClientExpediteur) -> ClientResponse:
    return ClientResponse.model_validate(client)
