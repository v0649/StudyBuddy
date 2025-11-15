# backend/app/schemas/upload.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UploadCreate(BaseModel):
    filename: str
    file_type: str

class UploadResponse(BaseModel):
    id: int
    filename: str
    file_type: str
    processed: bool
    created_at: datetime
    extracted_text: Optional[str] = None
    
    class Config:
        from_attributes = True