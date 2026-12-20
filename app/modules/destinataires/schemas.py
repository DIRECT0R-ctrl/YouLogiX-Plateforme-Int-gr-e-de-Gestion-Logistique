from pydantic import BaseModel, ConfigDict


class DestinataireCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str


class DestinataireUpdate(BaseModel):
    nom: str | None = None
    prenom: str | None = None
    email: str | None = None
    telephone: str | None = None
    adresse: str | None = None


class DestinataireResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str

    model_config = ConfigDict(from_attributes=True)
