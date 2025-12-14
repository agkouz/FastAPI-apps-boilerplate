"""
Global dependencies shared across all apps
"""

from fastapi import Depends
from sqlalchemy.orm import Session
from database import get_db

# Re-export get_db for convenience
__all__ = ['get_db']
