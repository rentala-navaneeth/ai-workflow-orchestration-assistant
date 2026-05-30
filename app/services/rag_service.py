from app.retrieval.retrieval_service import retrieve_documents
from app.services.llm_service import get_llm
from app.memory.memory_store import memory


def generate_rag_response(question: str):

    docs = retrieve_documents(
        question,
        k=4
    )

    print("\n==================== RETRIEVED DOCS ====================")

    for idx, doc in enumerate(docs, start=1):

        print(f"\n----- DOCUMENT {idx} -----")

        print("METADATA:")
        print(doc.metadata)

        print("\nCONTENT:")
        print(doc.page_content[:500])

    print("\n========================================================\n")

    context = "\n\n".join(
        doc.page_content[:500]
        for doc in docs
    )

    conversation = "\n".join(
        [
            f"{msg['role']}: {msg['content']}"
            for msg in memory.get_history()[-4:]
        ]
    )

    prompt = f"""
You are an enterprise knowledge assistant.

Answer ONLY using the information provided in CONTEXT.

If the answer is not found in CONTEXT, respond exactly:

I could not find that information in the uploaded documents.

Do not use outside knowledge.
Do not guess.
Do not make assumptions.

Conversation History:
{conversation}

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    llm = get_llm()

    response = llm.invoke(prompt)

    memory.add_message(
        "user",
        question
    )

    memory.add_message(
        "assistant",
        response.content
    )

    return {
        "answer": response.content,
        "sources": [
            {
                "page": doc.metadata.get("page"),
                "source": doc.metadata.get("source")
            }
            for doc in docs
        ]
    }