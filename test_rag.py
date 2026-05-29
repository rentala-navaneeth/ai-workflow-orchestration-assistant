from app.services.rag_service import generate_rag_response


response = generate_rag_response(
    "What types of leave are available?"
)

print("\nANSWER:\n")
print(response["answer"])

print("\nSOURCES:\n")
print(response["sources"])