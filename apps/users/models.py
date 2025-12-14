"""
User models - database schema for users app
"""

from sqlalchemy import Column, Integer, String, Boolean
from apps.core.models import TimestampedModel


class User(TimestampedModel):
    """User model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    is_active = Column(Boolean, default=True)
