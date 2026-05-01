from fastapi.responses import JSONResponse

from src.agents.commiter import model

class CommitterController:

    @staticmethod
    def create_pull_request():
        """
        Crie um PR com base no histório de commits de uma branch e um template para *Pull Request*
        
        """    
    
        return JSONResponse(
            content={"message": "Ok"},
            status_code=200
        ) 
