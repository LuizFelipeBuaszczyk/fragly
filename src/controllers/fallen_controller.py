
from src.dto import fallen_dto as dto
from src.agents.fallen.fallen_agent import FallenAgent 

class FallenController:


    @staticmethod
    async def call_fallen(payload: dto.RequestCallFallen):
        fallen = FallenAgent()
        
        return await fallen.call_agent(payload.prompt)
