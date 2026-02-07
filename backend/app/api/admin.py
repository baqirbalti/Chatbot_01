from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
import os
from app.ingestion import manager
from app.core.config import settings

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        result = await manager.process_upload(file)
        return {"status": "success", "details": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents")
def list_documents():
    # Helper to list files in raw directory
    if not os.path.exists(settings.RAW_DIR):
        return []
    return [{"filename": f} for f in os.listdir(settings.RAW_DIR)]

@router.delete("/documents/{filename}")
def delete_doc(filename: str):
    success = manager.delete_document(filename)
    if not success:
         raise HTTPException(status_code=404, detail="File not found")
    return {"status": "deleted", "filename": filename}