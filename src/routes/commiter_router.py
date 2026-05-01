
from fastapi import APIRouter

from src.controllers.commiter_controller import CommitterController

router = APIRouter(
        prefix="/commiter",
        tags=["Commiter Agent"]
)

@router.post("/pull-request")
def create_pull_request():
    return CommitterController.create_pull_request()
