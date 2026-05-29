from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen3:4b",
    temperature=0
)

response = llm.invoke(
    "What is an enterprise knowledge base?"
)

print(response.content)