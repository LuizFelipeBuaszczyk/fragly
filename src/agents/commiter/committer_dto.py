from pydantic import BaseModel

class Commit(BaseModel):
    hash: str
    message: str

class CreatePullRequest(BaseModel):
    id_template: str
    commits: list[Commit]
