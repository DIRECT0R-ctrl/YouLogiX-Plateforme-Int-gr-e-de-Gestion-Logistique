import logging

from app.core.exceptions import NotFoundException
from app.modules.clients.mapper import client_to_response
from app.modules.clients.models import ClientExpediteur
from app.modules.clients.repository import ClientRepository
from app.modules.clients.schemas import ClientCreate, ClientResponse, ClientUpdate


logger = logging.getLogger("youlogix.clients")


class ClientService:
    def __init__(self, repository: ClientRepository) -> None:
        self.repository = repository

    def create_client(self, data: ClientCreate) -> ClientResponse:
        client = ClientExpediteur(**data.model_dump())
        created_client = self.repository.create(client)
        logger.info("Client expéditeur created: id=%s", created_client.id)
        return client_to_response(created_client)

    def get_client(self, client_id: int) -> ClientResponse:
        client = self.repository.get_by_id(client_id)
        if client is None:
            raise NotFoundException("Client expéditeur", client_id)
        return client_to_response(client)

    def list_clients(
        self,
        skip: int,
        limit: int,
        sort_by: str,
    ) -> list[ClientResponse]:
        clients = self.repository.get_all(skip, limit, sort_by)
        return [client_to_response(client) for client in clients]

    def update_client(self, client_id: int, data: ClientUpdate) -> ClientResponse:
        client = self.repository.get_by_id(client_id)
        if client is None:
            raise NotFoundException("Client expéditeur", client_id)

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(client, field, value)

        updated_client = self.repository.update(client)
        logger.info("Client expéditeur updated: id=%s", client_id)
        return client_to_response(updated_client)

    def delete_client(self, client_id: int) -> None:
        client = self.repository.get_by_id(client_id)
        if client is None:
            raise NotFoundException("Client expéditeur", client_id)

        self.repository.delete(client)
        logger.info("Client expéditeur deleted: id=%s", client_id)
