from fastapi.routing import APIRouter

from .health_router import router as health_router
from .committer_router import router as commiter_router
from .fallen_router import router as fallen_router

router = APIRouter()

router.include_router(health_router)
router.include_router(commiter_router)
router.include_router(fallen_router)
