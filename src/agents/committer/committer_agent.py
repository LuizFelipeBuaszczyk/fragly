from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage, AIMessage
from langchain_core.language_models.chat_models import BaseChatModel
from langchain.chat_models import init_chat_model


from src.settings import Settings 
from src.agents.states import MessagesState
from src.agents.agents_exceptions import LLMNotConfigurated
from src.dto import committer_dto as dto

class Committer:
    model: BaseChatModel 

    def __init__(self):

        if not Settings.LLM_MODEL:
            raise LLMNotConfigurated("LLM Model not configurated")

        self.model: BaseChatModel = init_chat_model(
            model=Settings.LLM_MODEL,
            base_url=Settings.LLM_BASE_URL,
            temperature=0.7
        )

        #model_with_tools = init_model.bind_tools(self._load_tool())

        #self.model = model_with_tools

    def _load_tool(self) -> list:
        return []
    
    def call_llm(self, state: MessagesState) -> MessagesState:
        result: BaseMessage = self.model.invoke(state["messages"])
        
        return MessagesState(
            messages=[result],
            llm_calls=state.get('llm_calls', 0) + 1
        )

    def create_pull_request(self, create_pull_request: dto.RequestCreatePullRequest):
        """
        Cria um Pull Request baseado nos commits passados
        """
        
        from src.agents.committer.prompts import SYSTEM_PROMPT, SYSTEM_CREATE_PULL_REQUEST
        
        system_message = SystemMessage(SYSTEM_PROMPT)
        system_create_pr_message = SystemMessage(SYSTEM_CREATE_PULL_REQUEST)
        
        human_message = "## Lista de commits \n"
        for commit in create_pull_request.commits:
            human_message += commit.message + "\n"

        human_message = HumanMessage(human_message)
        messages = [system_message, system_create_pr_message, human_message]
       
        conteudo = None
        with open (f"src/agents/committer/data/{create_pull_request.id_pull_request}.md", "r", encoding="utf-8") as f:
            conteudo = f.read() 

        if not conteudo:
            raise Exception("Nenhum template encontrado")

        system_output_message = SystemMessage(f"""
        
        A saída deve ser um markdown escrito em português que será utilizado como um Pull Request esse markdown deve seguir a seguinte estrutura: 
        
        '''
        {conteudo}
        '''

        Retorne *apenas* o markdown, não inclua nada além do pull request escrito. 
        """)
        
        messages.append(system_output_message)

        state: MessagesState = MessagesState(
            messages=messages,
            llm_calls=0
        )
        
        result: MessagesState = self.call_llm(state)
        list_messages: list[AIMessage] = result.get('messages', [])
        ai_message: dict = list_messages[0]
        
        return ai_message.content 
