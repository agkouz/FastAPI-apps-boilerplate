"""
User dependencies - dependency injection for users app
"""

from fastapi import Depends
from sqlalchemy.orm import Session
from apps.core.dependencies import get_db
from .repository import UserRepository
from .services import UserService


def get_user_repository(db: Session = Depends(get_db)) -> UserRepository:
    """Dependency for UserRepository"""
    return UserRepository(db)


def get_user_service(
    user_repo: UserRepository = Depends(get_user_repository)
) -> UserService:
    """Dependency for UserService"""
    return UserService(user_repo)
