from app.retrieval.retrieval_service import retrieve_documents

results = retrieve_documents(
    "What is the onboarding process?"
)

for i, doc in enumerate(results, start=1):

    print(f"\n----- Document {i} -----\n")

    print(f"Source: {doc.metadata}")

    print(doc.page_content[:500])