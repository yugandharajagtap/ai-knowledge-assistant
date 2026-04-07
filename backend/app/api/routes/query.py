from fastapi import APIRouter
from app.models.request_models import QueryRequest
from app.models.response_models import QueryResponse
from app.services.retrieval_service import retrieve_chunks
from app.services.rag_service import generate_answer

router = APIRouter()

@router.post("/ask", response_model=QueryResponse)
def ask_question(request: QueryRequest):
    docs = retrieve_chunks(request.question)

    answer = generate_answer(request.question, docs)

    return {
        "answer": answer,
        "sources": docs
    }