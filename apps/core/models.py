"""
Base models and shared utilities for all apps
"""

from sqlalchemy import Column, DateTime
from datetime import datetime
from database import Base


class TimestampedModel(Base):
    """
    Abstract base model with created_at and updated_at fields
    All app models can inherit from this
    """
    __abstract__ = True
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
