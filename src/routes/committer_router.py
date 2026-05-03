from fastapi import APIRouter

from src.controllers.committer_controller import CommitterController
from src.dto import committer_dto as dto

router = APIRouter(
        prefix="/commiter",
        tags=["Commiter Agent"]
)

@router.post("/pull-request")
def create_pull_request(payload: dto.RequestCreatePullRequest):
    return CommitterController.create_pull_request(payload)
