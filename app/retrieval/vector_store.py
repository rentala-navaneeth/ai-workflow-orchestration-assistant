from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


VECTOR_DB_PATH = "data/vectorstore"

EMBEDDINGS = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

VECTOR_STORE = None


def get_vector_store():

    global VECTOR_STORE

    if VECTOR_STORE is None:

        Path(VECTOR_DB_PATH).mkdir(
            parents=True,
            exist_ok=True
        )

        VECTOR_STORE = Chroma(
            collection_name="enterprise_knowledge_base",
            persist_directory=VECTOR_DB_PATH,
            embedding_function=EMBEDDINGS
        )

    return VECTOR_STORE