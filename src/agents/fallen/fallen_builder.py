from os import wait
from langgraph.graph import START, END, StateGraph
from langchain.messages import SystemMessage

from src.agents.fallen.fallen_state import MessagesState
from src.agents.fallen.fallen_config import load_llm_model, load_tools
from src.agents.fallen.fallen_prompts import SYSTEM_PROMPT

# Definição do Modelo
model = load_llm_model()
model_with_tools = model.bind_tools(load_tools())

#TODO: Como organizar melhor esse nodes?
# Nodes 
def llm_call(state: MessagesState):
    return {
        "messages": [
            model_with_tools.invoke(
                [
                    SystemMessage(content=SYSTEM_PROMPT)
                ] + state['messages']
            ) 
        ],
        "llm_calls": state.get('llm_calls', 0) + 1
    }


# Construindo o Workflow do agente
agent_builder = StateGraph(MessagesState)

# Add nodes
agent_builder.add_node("llm_call", llm_call) 

# Add edges
agent_builder.add_edge(START, "llm_call")


agent = agent_builder.compile()
