from app.exceptions.exception import AppError

class ServiceError(AppError):
    """Base exception for business rule or workflow failures."""


class BusinessRuleError(ServiceError):
    """Raised when an operation violates a business rule."""


class PermissionDeniedError(ServiceError):
    """Raised when a user/actor is not allowed to perform an action."""