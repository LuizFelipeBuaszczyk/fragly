import os

class Settings:
    """
    Configurações base para os agentes
    """
    LLM_MODEL=os.getenv("LLM_MODEL", "")
    LLM_BASE_URL=os.getenv("LLM_BASE_URL", "")

    COMMITTER_MODEL=os.getenv("COMMITTER_MODEL", LLM_MODEL) # TODO: Committer agent deve receber esse modelo
    FALLEN_MODEL=os.getenv("FALLEN_MODEL", LLM_MODEL)

