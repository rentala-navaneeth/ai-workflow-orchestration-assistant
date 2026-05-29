from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


VECTOR_DB_PATH = "data/vectorstore"


def get_vector_store():

    Path(VECTOR_DB_PATH).mkdir(
        parents=True,
        exist_ok=True
    )

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return Chroma(
        collection_name="enterprise_knowledge_base",
        persist_directory=VECTOR_DB_PATH,
        embedding_function=embeddings
    )