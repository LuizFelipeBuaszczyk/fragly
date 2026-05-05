from pydantic import BaseModel


class RequestCallFallen(BaseModel):
    prompt: str
