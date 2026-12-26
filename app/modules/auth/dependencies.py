
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import decode_access_token
from app.modules.auth.repository import AuthRepository
from app.modules.utilisateurs.models import Role, Utilisateur


bearer_scheme = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> Utilisateur:
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired authentication token",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = decode_access_token(credentials.credentials)
        user_id = int(payload["sub"])
        Role(payload["role"])
    except (jwt.InvalidTokenError, KeyError, TypeError, ValueError):
        raise unauthorized

    user = AuthRepository(db).get_user_by_id(user_id)

    if user is None or not user.actif:
        raise unauthorized

    return user


def require_roles(*roles: Role):
    def role_checker(
        current_user: Utilisateur = Depends(get_current_user),
    ) -> Utilisateur:
        if current_user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return current_user

    YouLogiX - Plateforme - Int - gr - e - de - Gestion - Logistique
    main  ? ❯ git
    add
    app / requirements.txt
    migrations / versions /.env.example & & git
    commit - m
    "feat(auth): implement authentication and JWT security foundation" & & git
    push
    origin
    main
    On
    branch
    main
    Your
    branch is up
    to
    date
    with 'origin/main'.

    Changes
    not staged
    for commit:
        (use "git add <file>..." to update what will be committed)
        (use "git restore <file>..." to discard changes in working directory)
        modified:.idea / YouLogiX - Plateforme - Int - gr - e - de - Gestion - Logistique.iml
        modified: README.md
        modified: migrations / env.py


Untracked
files:
(use "git add <file>..." to include in what will be committed)
.idea / misc.xml

no
changes
added
to
commit(use
"git add" and / or "git commit -a")
    return role_checker
