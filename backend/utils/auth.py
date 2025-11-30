import secrets
from datetime import datetime, timedelta, timezone
from typing import Optional
from fastapi import HTTPException, Depends, Header
from models import User, MagicLink, Session
from config import get_settings

settings = get_settings()


def generate_token(length: int = 32) -> str:
    """Generate a secure random token"""
    return secrets.token_urlsafe(length)


async def create_magic_link(email: str) -> MagicLink:
    """Create a magic link for email authentication"""
    token = generate_token()
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=settings.magic_link_expiry_minutes)

    magic_link = await MagicLink.create(
        email=email,
        token=token,
        expires_at=expires_at
    )

    return magic_link


async def verify_magic_link(token: str, mark_as_used: bool = True) -> Optional[str]:
    """Verify a magic link token and return the email if valid"""
    magic_link = await MagicLink.get_or_none(token=token)

    if not magic_link:
        return None

    if magic_link.used:
        return None

    if magic_link.is_expired():
        return None

    if mark_as_used:
        magic_link.used = True
        await magic_link.save()

    return magic_link.email


async def create_session(user: User) -> Session:
    """Create a new session for a user"""
    token = generate_token()
    expires_at = datetime.now(timezone.utc) + timedelta(days=30)

    session = await Session.create(
        user=user,
        token=token,
        expires_at=expires_at
    )

    return session


async def get_current_user(authorization: Optional[str] = Header(None)) -> User:
    """Get the current authenticated user from session token"""
    if not authorization:
        raise HTTPException(status_code=401, detail="Not authenticated")

    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authentication scheme")

    token = authorization.replace("Bearer ", "")

    session = await Session.get_or_none(token=token, is_active=True).prefetch_related("user")

    if not session:
        raise HTTPException(status_code=401, detail="Invalid session")

    if session.is_expired():
        session.is_active = False
        await session.save()
        raise HTTPException(status_code=401, detail="Session expired")

    if not session.user.is_active:
        raise HTTPException(status_code=401, detail="User account is inactive")

    return session.user


async def logout_session(token: str) -> bool:
    """Invalidate a session"""
    session = await Session.get_or_none(token=token, is_active=True)

    if not session:
        return False

    session.is_active = False
    await session.save()

    return True
