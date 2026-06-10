from datetime import datetime, timedelta, timezone

from jose import jwt

from app.core.config import get_settings


ALGORITHM = "HS256"


def create_access_token(subject: str, minutes: int = 60 * 24) -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=minutes)
    payload = {"sub": subject, "exp": expires_at}
    return jwt.encode(payload, get_settings().jwt_secret, algorithm=ALGORITHM)
