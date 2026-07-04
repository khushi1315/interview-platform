from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.models.user import User
from app.schemas.request import LoginRequest, SignupRequest
from app.schemas.response import LoginResponse
from app.core.supabase_client import get_supabase_client
from datetime import timedelta
from passlib.context import CryptContext
from jose import jwt
from app.core.config import settings

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

async def get_password_hash(password):
    return pwd_context.hash(password)

# Register user
@router.post("/register", response_model=LoginResponse, status_code=201)
async def register(request: SignupRequest, db: AsyncSession = Depends(get_db)):
    supabase = get_supabase_client()

    # Check if email already exists in Supabase
    response = supabase.auth.sign_up({
        "email": request.email,
        "password": request.password
    })

    if response.error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists or registration failed"
        )

    # Create user in PostgreSQL
    hashed_password = await get_password_hash(request.password)
    user = User(
        email=request.email,
        name=request.name,
        password_hash=hashed_password
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    # Create JWT token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = jwt.encode(
        {"sub": user.email, "user_id": str(user.id)},
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": str(user.id),
            "email": user.email,
            "name": user.name
        }
    }

# Login user
@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    supabase = get_supabase_client()

    # First authenticate with Supabase
    response = supabase.auth.sign_in_with_password({
        "email": request.email,
        "password": request.password
    })

    if response.error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    # Check if user exists in our database
    result = await db.execute(
        select(User).where(User.email == request.email)
    )
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Create JWT token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = jwt.encode(
        {"sub": user.email, "user_id": str(user.id)},
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": str(user.id),
            "email": user.email,
            "name": user.name
        }
    }

# Get current user
@router.get("/user")
async def get_user():
    # In a real implementation, this would extract user from JWT token
    return {"message": "User data"}

# Logout
@router.post("/logout")
async def logout():
    # In a real implementation, this would invalidate the token
    return {"message": "Logged out"}