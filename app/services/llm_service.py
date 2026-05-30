# llm_service.py

from langchain_ollama import ChatOllama

LLM = ChatOllama(
    model="llama3.2:3b",
    temperature=0,
    num_predict=512
)

def get_llm():
    return LLM