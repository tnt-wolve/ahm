from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.jwt import create_access_token
from app.auth.schemas import LoginRequest, TokenResponse, UserCreate
from app.database.session import get_db
from app.services.user_service import UserService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest, db: AsyncSession = Depends(get_db)) -> TokenResponse:
    service = UserService(db)
    user = await service.authenticate(payload.username, payload.password)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    return TokenResponse(access_token=create_access_token(str(user.id)))


@router.post("/users")
async def create_user(payload: UserCreate, db: AsyncSession = Depends(get_db)) -> dict:
    service = UserService(db)
    user = await service.create_user(payload.username, payload.password, payload.email)

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
    }