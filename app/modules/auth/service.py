
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.modules.auth.repository import AuthRepository
from app.modules.auth.schemas import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)
from app.modules.utilisateurs.models import Role


class AuthService:
    def __init__(self, repository: AuthRepository) -> None:
        self.repository = repository

    def register(self, data: RegisterRequest) -> UserResponse:
        email = data.email.strip().lower()

        if self.repository.get_user_by_email(email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )

        client_data = data.model_dump(
            exclude={"password"},
        )
        client_data["email"] = email

        password_hashed = hash_password(data.password)

        try:
            user = self.repository.create_sender_and_user(
                client_data,
                password_hashed,
            )
        except IntegrityError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )

        return UserResponse.model_validate(user)

    def login(self, data: LoginRequest) -> TokenResponse:
        email = data.email.strip().lower()
        user = self.repository.get_user_by_email(email)

        if user is None or not verify_password(
            data.password,
            user.mot_de_passe_hash,
        ):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="invalid email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if not user.actif:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="accoutn is inactive"
            )

        token = create_access_token(
            user_id=user.id,
            role=user.role.value
        )
        return TokenResponse(access_token=token)