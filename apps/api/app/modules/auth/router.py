from fastapi import APIRouter

from app.core.security import create_access_token
from app.modules.auth.schemas import AuthResponse, LoginRequest, RegisterRequest

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=AuthResponse)
def register(payload: RegisterRequest) -> AuthResponse:
    token = create_access_token(payload.email)
    return AuthResponse(access_token=token, user={"email": payload.email, "name": payload.name})


@router.post("/login", response_model=AuthResponse)
def login(payload: LoginRequest) -> AuthResponse:
    token = create_access_token(payload.email)
    return AuthResponse(access_token=token, user={"email": payload.email, "name": "Demo User"})


@router.post("/logout")
def logout() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/me")
def me() -> dict[str, str]:
    return {"email": "demo@example.com", "name": "Demo User"}
