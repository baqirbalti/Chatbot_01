from pydantic import BaseModel
from typing import List

class DocumentMetadata(BaseModel):
    filename: str
    upload_date: str
    file_hash: str

class DeleteResponse(BaseModel):
    filename: str
    status: str