from fastapi.responses import JSONResponse

from src.dto.committer_dto import RequestCreatePullRequest
from src.agents.committer import commiter

class CommitterController:

    @staticmethod
    def create_pull_request(payload: RequestCreatePullRequest):
        """
        Crie um PR com base no histório de commits de uma branch e um template para *Pull Request*
        
        """   
        result: str = commiter.create_pull_request(payload)
    
        return JSONResponse(
            content={
                "response": result},
            status_code=200
        ) 
