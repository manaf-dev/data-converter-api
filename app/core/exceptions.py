from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.status import HTTP_413_CONTENT_TOO_LARGE


class FileTooLargeException(Exception):
    def __init__(self, size: int, limit: int):
        self.size = size
        self.limit = limit


async def file_too_large_exception_handler(
    request: Request, exc: FileTooLargeException
):
    return JSONResponse(
        status_code=HTTP_413_CONTENT_TOO_LARGE,
        content={
            "error": "File too large",
            "size_bytes": exc.size,
            "max_allowed_bytes": exc.limit,
        },
    )
