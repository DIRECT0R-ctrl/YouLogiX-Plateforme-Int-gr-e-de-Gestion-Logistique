from pydantic import BaseModel, ConfigDict


class ClientCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str


class ClientUpdate(BaseModel):
    nom: str | None = None
    prenom: str | None = None
    email: str | None = None
    telephone: str | None = None
    adresse: str | None = None


class ClientResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str

    model_config = ConfigDict(from_attributes=True)
