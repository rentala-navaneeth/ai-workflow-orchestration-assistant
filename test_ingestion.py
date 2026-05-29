from app.retrieval.ingestion_service import ingest_document

result = ingest_document(
    "data/uploads/employee_handbook.pdf"
)

print(result)