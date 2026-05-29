from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


def load_pdf(file_path: str):

    file = Path(file_path)

    if not file.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    if file.stat().st_size == 0:
        raise ValueError(
            f"PDF is empty: {file_path}"
        )

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    return documents