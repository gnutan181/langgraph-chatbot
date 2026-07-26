from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage ,HumanMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3

# store memory on RAM
# import operator
from dotenv import load_dotenv
load_dotenv()
from langgraph.graph.message import add_messages


class ChatState(TypedDict):

    messages : Annotated[list[BaseMessage],add_messages]


llm = ChatGroq( model="openai/gpt-oss-safeguard-20b")

def chat_node(state : ChatState):
    #take user query from state
    messages = state['messages']

    # send to llm
    response = llm.invoke(messages)

    # response store state

    return {'messages': [response]}


conn = sqlite3.connect(database='chatbot.db',check_same_thread=False)

checkpointer = SqliteSaver(conn=conn)

graph = StateGraph(ChatState)

graph.add_node('chat_node',chat_node)

graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)

chatbot = graph.compile(checkpointer=checkpointer)
# config= {'configurable':{'thread_id' : 'thread_3'}}
# response = chatbot.invoke({'messages': [HumanMessage(content="Hii, My name is shekhar.")],}, config =config)
# print(response)
def retrive_all_threads():
    all_threads  = set()
    for checkpoint in checkpointer.list(None):
    #    print(checkpoint)
       all_threads.add(checkpoint.config['configurable']['thread_id'])

    return list(all_threads)
    # print(list(all_threads))
