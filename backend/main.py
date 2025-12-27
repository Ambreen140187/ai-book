from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uvicorn
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import RAG components
from api.rag.qdrant_client import QdrantClient
from api.rag.rag_service import RAGService

# Import agent components
from api.agents.agent_orchestrator import AgentOrchestrator, QuestionAnsweringAgent

# Import context-aware components
from api.rag.context_aware_service import ContextAwareService

app = FastAPI(
    title="AI-Native Book RAG API",
    description="API for Retrieval-Augmented Generation system for the AI-Native Book",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
qdrant_client = QdrantClient()
rag_service = RAGService(qdrant_client)
context_aware_service = ContextAwareService(rag_service)
agent_orchestrator = AgentOrchestrator(rag_service)
qa_agent = QuestionAnsweringAgent(agent_orchestrator)

class QueryRequest(BaseModel):
    query: str
    user_id: Optional[str] = None
    context: Optional[Dict[str, Any]] = None
    language: str = "en"  # Add language parameter with default to English

class QueryResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]]
    context_used: List[str]
    query: str

class Document(BaseModel):
    id: str
    content: str
    metadata: Dict[str, Any]

@app.get("/")
def read_root():
    return {"message": "AI-Native Book RAG API"}

@app.post("/api/rag/query", response_model=QueryResponse)
async def query_rag(request: QueryRequest):
    """
    Query the RAG system with a question and get a contextual answer
    """
    try:
        result = await rag_service.query(
            query=request.query,
            user_id=request.user_id,
            context=request.context,
            language=request.language  # Pass the language parameter
        )
        return QueryResponse(
            answer=result["answer"],
            sources=result["sources"],
            context_used=result["context_used"],
            query=request.query
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/rag/embed_documents")
async def embed_documents(documents: List[Document]):
    """
    Embed documents into the vector database
    """
    try:
        results = await rag_service.embed_documents(documents)
        return {"success": True, "embedded_count": len(results)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class AgentQueryRequest(BaseModel):
    query: str
    user_id: str
    conversation_id: Optional[str] = None
    context: Optional[Dict[str, Any]] = None
    language: str = "en"  # Add language parameter for agents

class AgentQueryResponse(BaseModel):
    conversation_id: str
    answer: str
    sources: List[Dict[str, Any]]
    usage: Dict[str, Any]

@app.post("/api/agents/query", response_model=AgentQueryResponse)
async def query_agent(request: AgentQueryRequest):
    """
    Query the AI agent system with a question and get a contextual answer
    """
    try:
        result = await qa_agent.answer(
            user_id=request.user_id,
            query=request.query,
            context=request.context,
            language=request.language  # Pass the language parameter
        )
        return AgentQueryResponse(
            conversation_id=result["conversation_id"],
            answer=result["answer"],
            sources=result["sources"],
            usage=result["usage"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class ContextAwareQueryRequest(BaseModel):
    query: str
    selected_text: str
    user_id: Optional[str] = None
    context: Optional[Dict[str, Any]] = None
    language: str = "en"  # Add language parameter for context-aware queries

class ContextAwareQueryResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]]
    selected_text: str
    context_used: List[str]

@app.post("/api/rag/context_aware_query", response_model=ContextAwareQueryResponse)
async def context_aware_query(request: ContextAwareQueryRequest):
    """
    Query the RAG system with additional context from selected text
    """
    try:
        result = await context_aware_service.process_selected_text_query(
            query=request.query,
            selected_text=request.selected_text,
            user_id=request.user_id,
            additional_context=request.context,
            language=request.language  # Pass the language parameter
        )
        return ContextAwareQueryResponse(
            answer=result["answer"],
            sources=result["sources"],
            selected_text=result["selected_text"],
            context_used=result["context_used"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/agents/conversation/{conversation_id}")
async def get_conversation(conversation_id: str):
    """
    Get the history of a conversation
    """
    try:
        history = await agent_orchestrator.get_conversation_history(conversation_id)
        return {"conversation_id": conversation_id, "history": history}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/rag/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "service": "RAG API"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )