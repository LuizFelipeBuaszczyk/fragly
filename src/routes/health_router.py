from fastapi.responses import JSONResponse
from fastapi.routing import APIRoute, APIRouter

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)

@router.get("")
def healthcheck():
    return JSONResponse(
        content={
            "status": "ok"
        },
        status_code=200
    ) 
