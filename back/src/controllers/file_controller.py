from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from neo4j import Driver

from src.auth import TokenData, get_current_active_user
from src.database import get_db
from src.models.file import File, FileCreate, FileUpdate, FileWithTags
from src.ownership import only_owned, owned_or_404, require_self
from src.repositories.file_repository import FileRepository
from src.repositories.tag_repository import TagRepository

router = APIRouter(prefix="/files", tags=["files"])


def get_file_repository(driver: Driver = Depends(get_db)) -> FileRepository:
    return FileRepository(driver)


def get_tag_repository(driver: Driver = Depends(get_db)) -> TagRepository:
    return TagRepository(driver)


@router.post("/", response_model=File, status_code=status.HTTP_201_CREATED)
def create_file(
    file: FileCreate,
    repo: FileRepository = Depends(get_file_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Create a new file owned by the current user"""
    file.user_id = current_user.user_id
    try:
        return repo.create(file)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User not found: {str(e)}"
        ) from e


@router.get("/", response_model=List[File])
def get_files(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    repo: FileRepository = Depends(get_file_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Get the current user's files with pagination"""
    return repo.get_by_user(current_user.user_id)[skip:skip + limit]


@router.get("/by-user/{user_id}", response_model=List[File])
def get_files_by_user(
    user_id: str,
    repo: FileRepository = Depends(get_file_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Get all files of the current user"""
    require_self(user_id, current_user)
    return repo.get_by_user(user_id)


@router.get("/by-tag/{tag_id}", response_model=List[File])
def get_files_by_tag(
    tag_id: str,
    repo: FileRepository = Depends(get_file_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Get the current user's files that carry a specific tag"""
    return only_owned(repo.get_by_tag(tag_id), current_user)


@router.get("/{file_id}", response_model=File)
def get_file(
    file_id: str,
    repo: FileRepository = Depends(get_file_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Get one of the current user's files"""
    return owned_or_404(repo.get_by_id(file_id), current_user, "File", file_id)


@router.get("/{file_id}/tags", response_model=FileWithTags)
def get_file_with_tags(
    file_id: str,
    repo: FileRepository = Depends(get_file_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Get one of the current user's files with all its tags"""
    return owned_or_404(repo.get_with_tags(file_id), current_user, "File", file_id)


@router.put("/{file_id}", response_model=File)
def update_file(
    file_id: str,
    file: FileUpdate,
    repo: FileRepository = Depends(get_file_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Update one of the current user's files"""
    owned_or_404(repo.get_by_id(file_id), current_user, "File", file_id)
    updated_file = repo.update(file_id, file)
    if not updated_file:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"File with id {file_id} not found"
        )
    return updated_file


@router.delete("/{file_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_file(
    file_id: str,
    repo: FileRepository = Depends(get_file_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Delete one of the current user's files"""
    owned_or_404(repo.get_by_id(file_id), current_user, "File", file_id)
    if not repo.delete(file_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"File with id {file_id} not found"
        )


@router.post("/{file_id}/tags/{tag_id}", status_code=status.HTTP_201_CREATED)
def add_tag_to_file(
    file_id: str,
    tag_id: str,
    repo: FileRepository = Depends(get_file_repository),
    tag_repo: TagRepository = Depends(get_tag_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Add one of the current user's tags to one of the current user's files"""
    owned_or_404(repo.get_by_id(file_id), current_user, "File", file_id)
    owned_or_404(tag_repo.get_by_id(tag_id), current_user, "Tag", tag_id)
    if not repo.add_tag(file_id, tag_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File or Tag not found"
        )
    return {"message": "Tag added to file successfully"}


@router.delete("/{file_id}/tags/{tag_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_tag_from_file(
    file_id: str,
    tag_id: str,
    repo: FileRepository = Depends(get_file_repository),
    current_user: TokenData = Depends(get_current_active_user)
):
    """Remove a tag from one of the current user's files"""
    owned_or_404(repo.get_by_id(file_id), current_user, "File", file_id)
    if not repo.remove_tag(file_id, tag_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found on this file"
        )
