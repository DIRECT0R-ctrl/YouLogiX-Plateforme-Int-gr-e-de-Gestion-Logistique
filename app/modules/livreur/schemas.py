from pydantic import BaseModel, ConfigDict


class LivreurCreate(BaseModel):
    nom: str
    prenom: str
    telephone: str
    vehicule: str
    zone_assignee: str


class LivreurUpdate(BaseModel):
    nom: str | None = None
    prenom: str | None = None
    telephone: str | None = None
    vehicule: str | None = None
    zone_assignee: str | None = None


class LivreurResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    vehicule: str
    zone_assignee: str

    model_config = ConfigDict(from_attributes=True)
