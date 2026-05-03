import os

class Settings:
    """
    Configurações base para os agentes
    """
    LLM_MODEL=os.getenv("LLM_MODEL", "")
    LLM_BASE_URL=os.getenv("LLM_BASE_URL", "")
