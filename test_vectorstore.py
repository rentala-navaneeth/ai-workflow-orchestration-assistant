# test_vectorstore.py

from app.retrieval.vector_store import get_vector_store

vector_store = get_vector_store()

print(
    "Total Chunks:",
    vector_store._collection.count()
)