from pydantic import BaseModel, ConfigDict, Field

class RegisterRequest(BaseModel):
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str
    password: str = Field(min_length=8)

    model_config = ConfigDict(str_strip_whitespace=True)


class LoginRequest(BaseModel):
    email: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserResponse(BaseModel):
    id: int
    email: str
    role: str
    actif: bool

    model_config = ConfigDict(from_attributes=True)