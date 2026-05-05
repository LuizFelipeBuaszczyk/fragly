from fastapi.routing import APIRouter

from src.controllers.fallen_controller import FallenController
from src.dto import fallen_dto as dto

router = APIRouter(
    prefix='/fallen',
    tags= ['Fallen']     
)


@router.post('/')
async def call_fallen(payload: dto.RequestCallFallen):
   return await FallenController.call_fallen(payload) 
