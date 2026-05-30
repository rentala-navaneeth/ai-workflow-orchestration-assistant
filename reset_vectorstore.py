import shutil

shutil.rmtree(
    "data/vectorstore",
    ignore_errors=True
)

print("Vector store deleted.")