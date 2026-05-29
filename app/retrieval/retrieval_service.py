from app.retrieval.vector_store import get_vector_store


def retrieve_documents(
    query: str,
    k: int = 4
):

    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": k,
            "fetch_k": 10
        }
    )

    return retriever.invoke(query)