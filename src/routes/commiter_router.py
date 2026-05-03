
from fastapi import APIRouter
from pydantic_core.core_schema import model_schema

from src.controllers.commiter_controller import CommitterController
from src.dto import commiter_dto as dto

router = APIRouter(
        prefix="/commiter",
        tags=["Commiter Agent"]
)

@router.post("/pull-request")
def create_pull_request(payload: dto.RequestCreatePullRequest):
    return CommitterController.create_pull_request(payload)
