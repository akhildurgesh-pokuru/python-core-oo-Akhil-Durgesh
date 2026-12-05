
import logging

logging.basicConfig(level=logging.ERROR)


class AppError(Exception):
    status_code = 500
    error_code = "INTERNAL"

    def __init__(self, message):
        super().__init__(message)
        self.message = message


class UserNotFound(AppError):
    status_code = 404
    error_code = "USER_NOT_FOUND"

    def __init__(self, user_id):
        super().__init__(f"User {user_id} not found")


class ServiceUnavailable(AppError):
    status_code = 503
    error_code = "SERVICE_UNAVAILABLE"

    def __init__(self, service):
        super().__init__(f"{service} is unavailable")


def call_orders_service():
    try:
        # Simulate a low-level service timeout
        raise TimeoutError("Internal database connection timed out")

    except TimeoutError as exc:
        raise ServiceUnavailable("orders") from exc


def to_response(exc):
    if isinstance(exc, AppError):
        # Log the original cause internally, if one exists
        if exc.__cause__ is not None:
            logging.error(
                "Original cause: %s",
                exc.__cause__,
                exc_info=(
                    type(exc.__cause__),
                    exc.__cause__,
                    exc.__cause__.__traceback__
                )
            )

        return (
            exc.status_code,
            {
                "error": {
                    "code": exc.error_code,
                    "message": exc.message
                }
            }
        )

    # Do not expose unexpected internal exception details
    logging.error(
        "Unexpected application error",
        exc_info=(type(exc), exc, exc.__traceback__)
    )

    return (
        500,
        {
            "error": {
                "code": "INTERNAL",
                "message": "Internal server error"
            }
        }
    )


print(to_response(UserNotFound(42)))

try:
    call_orders_service()
except ServiceUnavailable as e:
    print(to_response(e))

print(to_response(ValueError("db password is x")))
