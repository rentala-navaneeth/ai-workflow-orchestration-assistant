from app.services.llm_service import get_llm

llm = get_llm()

response = llm.invoke(
    "What types of leave exist?"
)

print(type(response))
print(response)
print(response.content)