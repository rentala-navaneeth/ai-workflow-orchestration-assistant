from app.retrieval.retrieval_service import retrieve_documents
from app.services.llm_service import get_llm


def generate_rag_response(question: str):

    docs = retrieve_documents(
        question,
        k=4
    )

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = f"""
You are an enterprise knowledge assistant.

Answer ONLY using the provided context.

If the answer cannot be found in the context,
say:

"I could not find this information in the knowledge base."

Context:
{context}

Question:
{question}
"""

    llm = get_llm()

    response = llm.invoke(prompt)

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