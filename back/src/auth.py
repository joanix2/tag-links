"""
Authentication utilities for JWT tokens
"""
import hashlib
import os
from datetime import datetime, timedelta
from typing import Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel

# Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-this-in-production-123456789")
# Values shipped in the repository (code default, docker-compose default, .env.example): anyone can forge a login
# token with them, so they must never reach production.
INSECURE_SECRET_KEYS = {
    "your-secret-key-change-this-in-production-123456789",
    "change-this-in-production",
    "change-this-to-a-secure-random-string-min-32-chars",
    "",
}


def secret_key_is_insecure(secret_key: str = SECRET_KEY) -> bool:
    """True when the signing key is a known default or too short to resist guessing."""
    return secret_key in INSECURE_SECRET_KEYS or len(secret_key) < 32


ALGORITHM = "HS256"
# Sessions last 7 days by default; override with ACCESS_TOKEN_EXPIRE_MINUTES
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", str(7 * 24 * 60)))

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None
    user_id: Optional[str] = None


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against a hash"""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hash a password"""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT access token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


RESET_TOKEN_EXPIRE_MINUTES = 30


def _password_fingerprint(hashed_password: str) -> str:
    return hashlib.sha256(hashed_password.encode()).hexdigest()[:16]


def create_password_reset_token(user_id: str, hashed_password: str) -> str:
    """Short-lived token that is only good for resetting a password.

    It carries no `sub` claim, so it cannot be used as a login token, and it embeds a fingerprint of the current
    password hash, so it stops working as soon as the password changes (single use).
    """
    return create_access_token(
        {"purpose": "reset", "user_id": user_id, "fp": _password_fingerprint(hashed_password)},
        timedelta(minutes=RESET_TOKEN_EXPIRE_MINUTES),
    )


def read_password_reset_token(token: str) -> Optional[dict]:
    """Return the token claims when it is a valid reset token, else None."""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None
    if payload.get("purpose") != "reset" or not payload.get("user_id") or not payload.get("fp"):
        return None
    return payload


def password_fingerprint_matches(claims: dict, hashed_password: str) -> bool:
    return claims.get("fp") == _password_fingerprint(hashed_password)


def decode_access_token(token: str) -> TokenData:
    """Decode and verify a JWT token"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        user_id: str = payload.get("user_id")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username, user_id=user_id)
        return token_data
    except JWTError:
        raise credentials_exception


async def get_current_user(token: str = Depends(oauth2_scheme)) -> TokenData:
    """Get current user from JWT token"""
    return decode_access_token(token)


async def get_current_active_user(current_user: TokenData = Depends(get_current_user)) -> TokenData:
    """Get current active user (can be extended to check user status in DB)"""
    return current_user


async def get_user_from_api_token(authorization: str) -> Optional[str]:
    """
    Verify an API token from Authorization header and return user_id
    Format: Bearer <token>
    """
    if not authorization or not authorization.startswith("Bearer "):
        return None

    token = authorization.replace("Bearer ", "").strip()

    from src.database import get_driver
    from src.repositories.api_token_repository import APITokenRepository

    driver = get_driver()
    token_repo = APITokenRepository(driver)

    user_id = token_repo.verify_token(token)
    return user_id
