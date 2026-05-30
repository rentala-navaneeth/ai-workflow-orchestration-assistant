import time

from app.services.rag_service import generate_rag_response


while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    start = time.time()

    response = generate_rag_response(question)

    end = time.time()

    print("\nAssistant:")
    print(response["answer"])

    print(
        f"\nResponse Time: {end-start:.2f} seconds"
    )