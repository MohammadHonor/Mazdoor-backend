from app.exceptions.exception import AppError
class RepositoryError(AppError):
    """Base exception for database or persistence failures."""
    
    
class RecordNotFoundError(RepositoryError):
    """Raised when an expected record is not found in storage."""


class DuplicateRecordError(RepositoryError):
    """Raised when a unique constraint or duplicate entry occurs."""