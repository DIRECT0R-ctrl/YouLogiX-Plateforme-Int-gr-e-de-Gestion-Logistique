import logging

from fastapi import Request
from fastapi.responses import JSONResponse


logger = logging.getLogger("youlogix")


class YouLogiXException(Exception):
    """Base exception for YouLogiX business errors."""

    def __init__(self, message: str, status_code: int = 400) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class NotFoundException(YouLogiXException):
    def __init__(self, resource: str, resource_id: int) -> None:
        super().__init__(f"{resource} with id {resource_id} not found", 404)


class DuplicateException(YouLogiXException):
    def __init__(self, message: str) -> None:
        super().__init__(message, 409)


async def youlogix_exception_handler(
    request: Request,
    exception: YouLogiXException,
) -> JSONResponse:
    logger.warning(
        "%s %s: %s",
        request.method,
        request.url.path,
        exception.message,
    )
    return JSONResponse(
        status_code=exception.status_code,
        content={"detail": exception.message},
    )
