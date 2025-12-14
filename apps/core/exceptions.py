"""
Custom exceptions used across all apps
"""


class AppException(Exception):
    """Base exception for application errors"""
    pass


class ValidationError(AppException):
    """Raised when business validation fails"""
    pass


class NotFoundError(AppException):
    """Raised when resource is not found"""
    pass


class DuplicateError(AppException):
    """Raised when trying to create duplicate resource"""
    pass
