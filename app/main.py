from fastapi import FastAPI

app = FastAPI(
    title="AI Workflow Orchestration Assistant"
)

@app.get("/")
def root():
    return {
        "message": "AI Workflow Orchestration Assistant Running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }