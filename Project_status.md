# AI Workflow Orchestration Assistant

Current Phase: Phase 5 Complete

## Completed

### Phase 1
- Project setup
- Virtual environment
- LangChain
- ChromaDB
- HuggingFace Embeddings
- PDF ingestion
- Chunking
- Retrieval

### Phase 2
- Ollama integration
- Llama 3.2 local model
- RAG pipeline
- Conversational memory

### Phase 3
- LangGraph setup
- Workflow state
- Router node
- Conditional routing
- Retrieval route
- Memory route
- General route

### Phase 4
- Tool orchestration
- Calculator tool
- KB stats tool
- Document tool
- Structured tool selection
- LLM-driven tool routing

### Phase 5
- Document Intelligence Tool
- Document summarization workflow
- Retrieval + analysis pipeline

## Current Architecture

User Query
↓
LangGraph Router
↓
Retrieval | Memory | General | Tool
↓
Response

## Tools

- calculator
- kb_stats
- document_tool
- document_summary

## Vector Store

ChromaDB

Collection:
enterprise_knowledge_base

Current Chunks:
169

## Local LLM

Ollama

Model:
llama3.2:3b

## Next Phase

Phase 6:
LangSmith Observability

Planned:
- Tracing
- Monitoring
- Workflow visibility
- Prompt inspection

Future:
FastAPI
Streamlit
Docker
Kubernetes
Pinecone