from app.retrieval.document_loader import load_pdf
from app.retrieval.chunking import chunk_documents
from app.retrieval.vector_store import get_vector_store


def ingest_document(file_path: str):

    documents = load_pdf(file_path)

    chunks = chunk_documents(documents)

    vector_store = get_vector_store()

    vector_store.add_documents(chunks)

    return {
        "documents_loaded": len(documents),
        "chunks_created": len(chunks)
    }