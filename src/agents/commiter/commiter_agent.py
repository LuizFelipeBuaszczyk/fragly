from langchain_core.language_models.chat_models import BaseChatModel
from langchain.chat_models import init_chat_model

from src.settings import Settings 
from src.agents.agents_exceptions import LLMNotConfigurated

class Committer:
    model = None

    def __init__(self):
        if not Settings.LLM_MODEL:
            raise LLMNotConfigurated("LLM Model not configurated")

        print(Settings.LLM_MODEL)
        init_model: BaseChatModel = init_chat_model(
            model=Settings.LLM_MODEL,
            base_url=Settings.LLM_BASE_URL
        )

        model_with_tools = init_model.bind_tools(self._load_tool())

        self.model = model_with_tools

    def _load_tool(self) -> list:
        return []

