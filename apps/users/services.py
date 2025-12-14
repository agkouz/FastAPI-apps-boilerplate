"""
User service - business logic for users app
"""

from passlib.context import CryptContext
from typing import Optional
from .repository import UserRepository
from .schemas import UserCreate, UserUpdate
from .models import User
from apps.core.exceptions import ValidationError, NotFoundError

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserService:
    """Service layer for User business logic"""
    
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo
    
    def get_user(self, user_id: int) -> Optional[User]:
        """Get user by ID"""
        return self.user_repo.get_by_id(user_id)
    
    def get_all_users(self, skip: int = 0, limit: int = 100):
        """Get all users with pagination"""
        return self.user_repo.get_all(skip, limit)
    
    def create_user(self, user_data: UserCreate) -> User:
        """
        Create new user with business logic:
        - Check email uniqueness
        - Hash password
        - Create user
        """
        # Business rule: Email must be unique
        existing_user = self.user_repo.get_by_email(user_data.email)
        if existing_user:
            raise ValidationError("Email already registered")
        
        # Business logic: Hash password before storing
        hashed_password = pwd_context.hash(user_data.password)
        
        # Create user via repository
        return self.user_repo.create(
            email=user_data.email,
            hashed_password=hashed_password,
            full_name=user_data.full_name
        )
    
    def update_user(self, user_id: int, user_data: UserUpdate) -> User:
        """
        Update user with business logic
        """
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError("User not found")
        
        # Business rule: If email is being changed, check uniqueness
        if user_data.email and user_data.email != user.email:
            existing_user = self.user_repo.get_by_email(user_data.email)
            if existing_user:
                raise ValidationError("Email already in use")
            user.email = user_data.email
        
        # Update full name if provided
        if user_data.full_name is not None:
            user.full_name = user_data.full_name
        
        # Business logic: Hash new password if provided
        if user_data.password:
            user.hashed_password = pwd_context.hash(user_data.password)
        
        return self.user_repo.update(user)
    
    def delete_user(self, user_id: int) -> None:
        """Delete user"""
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError("User not found")
        
        self.user_repo.delete(user)
