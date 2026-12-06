from typing import List

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from neo4j import Driver

from src.auth import TokenData, get_current_active_user
from src.database import get_db
from src.models.user import User, UserUpdate, UserWithContent
from src.ownership import require_self
from src.repositories.user_repository import UserRepository
from src.services.image_service import ImageService, get_image_service

router = APIRouter(prefix="/users", tags=["users"])


def get_user_repository(driver: Driver = Depends(get_db)) -> UserRepository:
    return UserRepository(driver)


@router.get("/", response_model=List[User])
def get_users(
    repo: UserRepository = Depends(get_user_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Accounts are private: the list only ever contains the current user"""
    user = repo.get_by_id(current_user.user_id)
    return [user] if user else []


@router.get("/{user_id}", response_model=User)
def get_user(
    user_id: str,
    repo: UserRepository = Depends(get_user_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Get a user by ID"""
    require_self(user_id, current_user)
    user = repo.get_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return user


@router.get("/{user_id}/content", response_model=UserWithContent)
def get_user_with_content(
    user_id: str,
    repo: UserRepository = Depends(get_user_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Get a user with all their URLs and Files"""
    require_self(user_id, current_user)
    user = repo.get_with_content(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return user


@router.put("/{user_id}", response_model=User)
def update_user(
    user_id: str,
    user: UserUpdate,
    repo: UserRepository = Depends(get_user_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Update a user"""
    require_self(user_id, current_user)
    updated_user = repo.update(user_id, user)
    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return updated_user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: str,
    repo: UserRepository = Depends(get_user_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Delete a user and all their content"""
    require_self(user_id, current_user)
    if not repo.delete(user_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )


@router.post("/{user_id}/profile-picture", response_model=User)
async def upload_profile_picture(
    user_id: str,
    file: UploadFile = File(...),
    repo: UserRepository = Depends(get_user_repository),
    image_service: ImageService = Depends(get_image_service),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Upload a profile picture for a user"""
    require_self(user_id, current_user)
    # Check if user exists
    user = repo.get_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )

    # Delete old profile picture if exists
    if user.profile_picture:
        image_service.delete_profile_picture(user.profile_picture)

    # Save new profile picture
    filename = await image_service.save_profile_picture(file, user_id)

    # Update user with new profile picture
    updated_user = repo.update(user_id, UserUpdate(profile_picture=filename))

    return updated_user


@router.delete("/{user_id}/profile-picture", response_model=User)
def delete_profile_picture(
    user_id: str,
    repo: UserRepository = Depends(get_user_repository),
    image_service: ImageService = Depends(get_image_service),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Delete a user's profile picture"""
    require_self(user_id, current_user)
    user = repo.get_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )

    # Delete profile picture file
    if user.profile_picture:
        image_service.delete_profile_picture(user.profile_picture)

    # Update user to remove profile picture
    updated_user = repo.update(user_id, UserUpdate(profile_picture=None))

    return updated_user
