from app.retrieval.vector_store import get_vector_store


def kb_stats_tool():

    vector_store = get_vector_store()

    count = (
        vector_store._collection.count()
    )

    return (
        f"Knowledge base contains "
        f"{count} chunks."
    )