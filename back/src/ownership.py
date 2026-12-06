"""Ownership checks shared by the controllers.

Every resource belongs to one user. A request for a resource that exists but belongs to someone else answers
404, exactly like a missing one, so identifiers cannot be probed.
"""
from typing import Optional

from fastapi import HTTPException, status

from src.auth import TokenData


def owned_or_404(resource, current_user: TokenData, label: str, resource_id: str):
    """Return the resource when it exists and belongs to the current user, else raise 404."""
    if resource is None or getattr(resource, "user_id", None) != current_user.user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{label} with id {resource_id} not found",
        )
    return resource


def require_self(user_id: str, current_user: TokenData) -> None:
    """Allow an operation on a user account only for that same user."""
    if user_id != current_user.user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only access your own account",
        )


def only_owned(items, current_user: TokenData, owner_of: Optional[callable] = None):
    """Keep the items that belong to the current user."""
    owner_of = owner_of or (lambda item: getattr(item, "user_id", None))
    return [item for item in items if owner_of(item) == current_user.user_id]
