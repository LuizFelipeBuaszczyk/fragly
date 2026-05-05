
from src.agents.fallen.fallen_builder import agent


class FallenAgent:
    
    def __init__(self):
        self.model = agent

    async def call_agent(self, prompt: str):
        return {"message": "ok"}
