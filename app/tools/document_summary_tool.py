from app.retrieval.retrieval_service import retrieve_documents
from app.services.llm_service import get_llm


def document_summary_tool():

    docs = retrieve_documents(
        "What is this document about?",
        k=6
    )

    context = "\n\n".join(
        doc.page_content[:1000]
        for doc in docs
    )

    llm = get_llm()

    prompt = f"""
You are a document analyst.

Summarize this document.

Provide:

1. Document purpose
2. Main topics
3. Key policies

Context:

{context}
"""

    response = llm.invoke(
        prompt
    )

    return response.content