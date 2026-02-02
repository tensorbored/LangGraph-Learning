from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
# from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
import os

load_dotenv()

# llm = ChatOpenAI()
groq_api_key = os.getenv("GROQ_API_KEY")
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.7, api_key=groq_api_key)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    messages = state['messages']
    response = llm.invoke(messages)
    return {"messages": [response]}

# Checkpointer
checkpointer = InMemorySaver()

graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpointer)

# TESING FOR STREAMING
# # stream=
# for message_chunk, metadata in chatbot.stream(
#     {'messages': [HumanMessage(content='What is the recipe to make pasta')]},
#     config= {'configurable': {'thread_id': 'thread-1'}},
#     stream_mode= 'messages'
#     ):
#     if message_chunk.content:
#         print(message_chunk.content, end='', flush=True)

# # print(type(stream))