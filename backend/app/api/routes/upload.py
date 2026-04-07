from fastapi import APIRouter, UploadFile, File
from app.utils.file_handler import save_file
from app.services.document_processor import process_document
from app.services.retrieval_service import store_embeddings

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = save_file(file)

    chunks = process_document(file_path)
    store_embeddings(chunks)

    return {"message": "File processed successfully"}