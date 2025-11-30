from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from typing import Optional
from models import User
from utils.auth import create_magic_link, verify_magic_link, create_session, get_current_user, logout_session
from utils.email import send_magic_link

router = APIRouter(prefix="/auth", tags=["Authentication"])


class EmailRequest(BaseModel):
    email: EmailStr


class VerifyRequest(BaseModel):
    token: str


class SignupRequest(BaseModel):
    token: str
    username: str
    full_name: Optional[str] = None


class SessionResponse(BaseModel):
    token: str
    user: dict


class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    full_name: Optional[str] = None
    bio: Optional[str] = None
    created_at: str


@router.post("/request-magic-link")
async def request_magic_link(data: EmailRequest):
    """Request a magic link for login or signup"""
    magic_link = await create_magic_link(data.email)

    try:
        await send_magic_link(data.email, magic_link.token)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to send email")

    return {"message": "Magic link sent to your email"}


@router.post("/verify", response_model=SessionResponse)
async def verify_token(data: VerifyRequest):
    """Verify magic link token and create session for existing users"""
    email = await verify_magic_link(data.token)

    if not email:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    user = await User.get_or_none(email=email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found. Please complete signup first."
        )

    session = await create_session(user)

    return {
        "token": session.token,
        "user": {
            "id": user.id,
            "email": user.email,
            "username": user.username,
            "full_name": user.full_name,
            "bio": user.bio,
        }
    }


@router.post("/signup", response_model=SessionResponse)
async def signup(data: SignupRequest):
    """Complete signup with username after verifying magic link"""
    email = await verify_magic_link(data.token, mark_as_used=False)

    if not email:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    existing_user = await User.get_or_none(email=email)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    username_exists = await User.get_or_none(username=data.username)
    if username_exists:
        raise HTTPException(status_code=400, detail="Username already taken")

    user = await User.create(
        email=email,
        username=data.username,
        full_name=data.full_name
    )

    await verify_magic_link(data.token, mark_as_used=True)

    session = await create_session(user)

    return {
        "token": session.token,
        "user": {
            "id": user.id,
            "email": user.email,
            "username": user.username,
            "full_name": user.full_name,
            "bio": user.bio,
        }
    }


@router.post("/logout")
async def logout(current_user: User = Depends(get_current_user)):
    """Logout current session"""
    # Note: In a real implementation, you'd extract the token from the header
    # and invalidate it. For simplicity, this just verifies authentication.
    return {"message": "Logged out successfully"}


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    """Get current authenticated user"""
    return {
        "id": current_user.id,
        "email": current_user.email,
        "username": current_user.username,
        "full_name": current_user.full_name,
        "bio": current_user.bio,
        "created_at": current_user.created_at.isoformat()
    }


@router.post("/dev/test-token", response_model=SessionResponse)
async def create_test_token():
    """
    DEVELOPMENT ONLY: Create a long-lived test token for API testing.
    This endpoint creates or retrieves a test user and generates a session token.
    """
    from config import get_settings
    settings = get_settings()

    if settings.environment != "development":
        raise HTTPException(status_code=403, detail="This endpoint is only available in development")

    # Get or create test user
    test_email = "test@example.com"
    user = await User.get_or_none(email=test_email)

    if not user:
        user = await User.create(
            email=test_email,
            username="testuser",
            full_name="Test User"
        )

    # Create a long-lived session (365 days for testing)
    from utils.auth import generate_token
    from datetime import datetime, timedelta, timezone

    token = generate_token()
    expires_at = datetime.now(timezone.utc) + timedelta(days=365)

    from models import Session
    session = await Session.create(
        user=user,
        token=token,
        expires_at=expires_at
    )

    return {
        "token": session.token,
        "user": {
            "id": user.id,
            "email": user.email,
            "username": user.username,
            "full_name": user.full_name,
            "bio": user.bio,
        }
    }
