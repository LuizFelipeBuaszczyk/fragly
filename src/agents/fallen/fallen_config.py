from langchain.chat_models import init_chat_model

from src.settings import Settings
from src.agents.fallen.tools import list_of_tools

def load_llm_model():
    return init_chat_model(
       Settings.FALLEN_MODEL,
       base_url=Settings.LLM_BASE_URL
    )

def load_tools():
    return list_of_tools
