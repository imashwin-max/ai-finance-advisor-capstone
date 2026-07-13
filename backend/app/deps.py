from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.auth import decode_access_token
from app.crud import get_user_by_email
from app.database import get_db
from app.errors import unauthorized
from app.models import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    email = decode_access_token(token)
    if email is None:
        raise unauthorized("Invalid credentials")

    user = get_user_by_email(db, email)
    if user is None:
        raise unauthorized("User not found")
    return user
