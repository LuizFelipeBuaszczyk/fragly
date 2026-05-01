from fastapi import Request
from fastapi.responses import JSONResponse

from src.exceptions import BaseAPIException

async def exception_handler(request: Request, exc: Exception):

    if isinstance(exc, BaseAPIException):
        return JSONResponse(
            content={
                "detail": exc.default_detail
            },
            status_code=exc.default_status_code
        )
    
    return JSONResponse(
        content={
            "detail": "Internal Server Error"
        },
        status_code=500
    )
