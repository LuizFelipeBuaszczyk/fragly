from pydantic import BaseModel

class RequestCommits(BaseModel):
    hash: str
    message: str

class RequestCreatePullRequest(BaseModel):
   id_pull_request: str
   commits: list[RequestCommits]
