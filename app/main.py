from fastapi import FastAPI

from app.api import routes
from app.core.exceptions import FileTooLargeException, file_too_large_exception_handler

app = FastAPI(
    title="Data Converter API",
    description="Convert CSV/Excel <-> JSON",
    version="1.0.0",
)

app.include_router(routes.router)

app.add_exception_handler(FileTooLargeException, file_too_large_exception_handler)
