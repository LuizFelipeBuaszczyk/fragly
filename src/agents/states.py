import operator

from langchain_core.messages import BaseMessage
from typing_extensions import TypedDict, Annotated


class MessagesState(TypedDict):
    messages: Annotated[list[BaseMessage], operator.add]
    llm_calls: int
