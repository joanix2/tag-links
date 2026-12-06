"""
Authentication controller for login and registration
"""
import os
from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr, Field

from src.auth import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    Token,
    TokenData,
    create_access_token,
    create_password_reset_token,
    get_current_active_user,
    password_fingerprint_matches,
    read_password_reset_token,
    verify_password,
)
from src.database import get_driver
from src.mailer import send_mail
from src.models.url import DOCUMENT_TYPES
from src.models.user import User, UserCreate, UserUpdate
from src.repositories.tag_repository import TagRepository
from src.repositories.user_repository import UserRepository

router = APIRouter(prefix="/auth", tags=["Authentication"])

# Color for document type tags
DOCUMENT_TYPE_TAG_COLOR = "#92400E"


def get_user_repository():
    """Dependency to get user repository"""
    driver = get_driver()
    return UserRepository(driver)


def get_tag_repository():
    """Dependency to get tag repository"""
    driver = get_driver()
    return TagRepository(driver)


def initialize_document_type_tags(user_id: str, tag_repo: TagRepository):
    """Create all document type tags for a new user"""
    from src.models.tag import TagCreate

    # Get existing tags to avoid duplicates
    existing_tags = tag_repo.get_all_by_user(user_id)
    existing_tag_names = {tag.name for tag in existing_tags}

    # Create missing document type tags
    for doc_type in DOCUMENT_TYPES:
        if doc_type not in existing_tag_names:
            tag_repo.create(TagCreate(
                name=doc_type,
                description=f"Type de document : {doc_type}",
                color=DOCUMENT_TYPE_TAG_COLOR,
                user_id=user_id,
                is_system=True,  # type tags are system tags, hidden from the normal lists
            ))


@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register(
    user: UserCreate,
    user_repo: UserRepository = Depends(get_user_repository),
    tag_repo: TagRepository = Depends(get_tag_repository)
):
    """Register a new user"""
    # Check if username already exists
    existing_user = user_repo.get_by_username(user.username)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )

    # Create the user
    new_user = user_repo.create(user)

    # Initialize document type tags for the new user
    initialize_document_type_tags(new_user.id, tag_repo)

    return new_user


@router.post("/token", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    user_repo: UserRepository = Depends(get_user_repository)
):
    """Login and get JWT token"""
    # Get user with password
    user = user_repo.get_user_with_password(form_data.username)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Verify password
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Check if user is active
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user"
        )

    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username, "user_id": user.id},
        expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me", response_model=User)
async def read_users_me(
    current_user: TokenData = Depends(get_current_active_user),
    user_repo: UserRepository = Depends(get_user_repository)
):
    """Get current user information"""
    user = user_repo.get_by_id(current_user.user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_account(
    current_user: TokenData = Depends(get_current_active_user),
    user_repo: UserRepository = Depends(get_user_repository)
):
    """
    Delete user account and all associated data (URLs, tags, API tokens).
    This action is irreversible.
    """
    try:
        # Delete user will cascade delete all associated data in Neo4j
        user_repo.delete(current_user.user_id)
        return None
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete account: {str(e)}"
        )


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str
    password: str = Field(..., min_length=6)


@router.post("/forgot-password", status_code=status.HTTP_202_ACCEPTED)
async def forgot_password(body: ForgotPasswordRequest, user_repo: UserRepository = Depends(get_user_repository)):
    """Mail a reset link. The answer is the same whether or not the address is known (no account enumeration)."""
    user = user_repo.get_by_email(body.email)
    if user and user.is_active:
        token = create_password_reset_token(user.id, user.hashed_password)
        base = os.getenv("APP_URL", "https://mylinks.fun").rstrip("/")
        send_mail(
            user.email,
            "Réinitialisation de votre mot de passe MyLinks",
            f"Bonjour {user.username},\n\nPour choisir un nouveau mot de passe (lien valable 30 minutes) :\n"
            f"{base}/reset-password?token={token}\n\n"
            "Si vous n'êtes pas à l'origine de cette demande, ignorez ce message.\n",
        )
    return {"detail": "If this address belongs to an account, a reset link has been sent."}


@router.post("/reset-password")
async def reset_password(body: ResetPasswordRequest, user_repo: UserRepository = Depends(get_user_repository)):
    """Set a new password from a valid, unused reset token."""
    invalid = HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid or expired reset link")
    claims = read_password_reset_token(body.token)
    if not claims:
        raise invalid
    current_hash = user_repo.get_password_hash_by_id(claims["user_id"])
    if not current_hash or not password_fingerprint_matches(claims, current_hash):
        raise invalid
    user_repo.update(claims["user_id"], UserUpdate(password=body.password))
    return {"detail": "Password updated"}
